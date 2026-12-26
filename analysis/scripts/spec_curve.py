#!/usr/bin/env python3
"""
spec_curve.py - specification curve, gene-level bootstrap and MACE power simulation
for the CTSEF-TWG1 blind run.

Written to satisfy the two preconditions in analysis-choices.md section 8.12 that tag
1.4.0 was issued without (see analysis/DEVIATIONS.md, D1):

  (2) a gene-level bootstrap and a pair-inclusion switch;
  (3) a MACE power simulation using the real gene-cluster structure.

It also implements the PTGER4 scoring-time exclusion required by D3.

Three modes, selected by flag. None of them refits the frozen constants.

  --selftest   Reproduce the frozen fit from the fitting-set predictions and check it
               against analysis/frozen_fit.json. Runs on fitting-set data only. This is
               the regression test for the data pipeline: if it fails, nothing else in
               this file should be trusted.

  --power      MACE power simulation. Uses the REAL gene-cluster structure of the blind
               set (cluster sizes, per-screen membership, ld values) with variance
               components estimated from the fitting set. Needs no blind predictions,
               so it can and must be run BEFORE the blind run.

  --score      Full blind scoring. Requires blind predictions on disk. Applies the frozen
               correction, computes the primary and secondary endpoints with a gene-level
               bootstrap, and emits the specification curve.

Every behavioural choice is a flag with a default matching the frozen declaration.
Defaults are the PRIMARY specification; departures must be requested explicitly.
"""

import argparse, json, os, sys, glob
import numpy as np
import pandas as pd
from scipy import stats

# ---------------------------------------------------------------- CLI

def build_parser():
    p = argparse.ArgumentParser(
        description="Specification curve, gene-level bootstrap and MACE power for CTSEF-TWG1.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter)

    m = p.add_argument_group("mode (choose exactly one)")
    m.add_argument("--selftest", action="store_true", help="reproduce and verify the frozen fit")
    m.add_argument("--power", action="store_true", help="MACE power simulation on the real gene structure")
    m.add_argument("--score", action="store_true", help="score the blind run (needs predictions)")

    d = p.add_argument_group("data locations")
    d.add_argument("--frozen", default=os.path.join("analysis", "frozen_fit.json"),
                   help="frozen constants; LOADED, never refitted")
    d.add_argument("--blind", default="BLIND", help="folder holding inputs_<Screen>/ subfolders")
    d.add_argument("--fitting", default=os.path.join(
        "DATA", "seq2func_crispri_eval", "results", "test_Gasperini_alphagenome",
        "Gasperini_AlphaGenome2_api_rna_seq_results.csv"),
        help="fitting-set predictions the frozen constants came from")
    d.add_argument("--predictions", default=None,
                   help="blind prediction CSVs, glob or folder (required for --score)")
    d.add_argument("--out", default=None, help="write results here as CSV (optional)")

    s = p.add_argument_group("specification (defaults = the frozen PRIMARY specification)")
    s.add_argument("--design", choices=["B", "A"], default="B",
                   help="B = tilt only with target-screen level (primary); A = height and tilt, fully frozen")
    s.add_argument("--shape-model", choices=["linear", "isotonic"], default="linear",
                   help="linear uses the frozen constants; isotonic refits a monotone shape on the FITTING set only")
    s.add_argument("--comparator", choices=["level-only", "global-mean"], default="level-only",
                   help="level-only is the primary comparator: isolates the shape's own contribution")
    s.add_argument("--include-low-power", dest="include_low_power", action="store_true", default=True,
                   help="primary: low-power pairs are INCLUDED")
    s.add_argument("--exclude-low-power", dest="include_low_power", action="store_false",
                   help="sensitivity 1: drop pairs with PowerAtEffectSize25 < --low-power-cut")
    s.add_argument("--low-power-cut", type=float, default=0.5,
                   help="low-power threshold on PowerAtEffectSize25; 0.5 matches low_power_flag and section 8.12")
    s.add_argument("--max-distance", type=float, default=None,
                   help="sensitivity 2: drop pairs with distanceToTSS above this (e.g. 70000)")
    s.add_argument("--bootstrap-unit", choices=["gene", "element", "pair"], default="gene",
                   help="gene is the declared primary unit")
    s.add_argument("--screens", default=None,
                   help="comma-separated subset of screens; default is all eight")

    b = p.add_argument_group("numerics")
    b.add_argument("--n-boot", type=int, default=4000, help="bootstrap resamples")
    b.add_argument("--n-sim", type=int, default=2000, help="power simulation replicates")
    b.add_argument("--alpha", type=float, default=0.05, help="two-sided level")
    b.add_argument("--seed", type=int, default=20261226, help="RNG seed; recorded in output")

    x = p.add_argument_group("exclusions required by the declaration")
    x.add_argument("--exclude-key", action="append",
                   default=["GM12878:PTGER4:chr5:40490507"],
                   help="screen:gene:chrom:position to exclude at scoring time (D3). Repeatable.")
    x.add_argument("--no-key-exclusions", action="store_true",
                   help="disable key exclusions entirely; NOT permitted for the primary analysis")
    return p

# ---------------------------------------------------------------- helpers

def mace(corrected, measured):
    """Primary endpoint. Identical to analysis/scripts/h2b.py line 26."""
    return float(np.mean(np.abs(np.log2(corrected / measured))))


def load_frozen(path):
    with open(path) as f:
        fz = json.load(f)
    fit = fz["fit"]
    need = ["intercept", "slope", "slope_se", "level_mean", "shape_centering_constant"]
    missing = [k for k in need if k not in fit]
    if missing:
        sys.exit(f"FATAL: {path} is missing {missing}. Refitting is not permitted; fix the file.")
    return fz


def load_blind_pairs(blind_dir, screens=None):
    """The registered set, exactly as the input files hold it. Nothing is dropped here."""
    frames = []
    for path in sorted(glob.glob(os.path.join(blind_dir, "inputs_*", "Morris_pairs_hg38.csv"))):
        screen = os.path.basename(os.path.dirname(path)).replace("inputs_", "")
        if screens and screen not in screens:
            continue
        d = pd.read_csv(path)
        d["screen"] = screen
        frames.append(d)
    if not frames:
        sys.exit(f"FATAL: no inputs_*/Morris_pairs_hg38.csv found under {blind_dir}")
    return pd.concat(frames, ignore_index=True)


def apply_key_exclusions(df, keys, disabled):
    """D3: PTGER4 is excluded here, at scoring time. Input files are never modified,
    because their hashes are the evidence that the registered set predates the result."""
    if disabled:
        print("  WARNING: key exclusions disabled. This is NOT the primary specification.")
        return df, 0
    before = len(df)
    for key in keys:
        screen, gene, chrom, pos = key.split(":")
        pos = int(pos)
        hit = ((df.screen == screen) & (df.target_gene_short == gene) &
               (df.chrom == chrom) & (df.chromStart == pos) & (df.chromEnd == pos))
        n = int(hit.sum())
        print(f"  key exclusion {key}: {n} row(s)")
        df = df[~hit]
    return df.reset_index(drop=True), before - len(df)


def apply_inclusion(df, args):
    """The declared inclusion criterion (declaration section 4a), as flags."""
    report = {"registered": len(df)}
    if not args.include_low_power:
        keep = df.PowerAtEffectSize25 >= args.low_power_cut
        report["dropped_low_power"] = int((~keep).sum())
        df = df[keep]
    if args.max_distance is not None:
        keep = df.distanceToTSS <= args.max_distance
        report["dropped_far"] = int((~keep).sum())
        df = df[keep]
    report["analysed"] = len(df)
    return df.reset_index(drop=True), report


def load_fitting_set(path):
    """Fitting set, built exactly as analysis/scripts/h1.py builds it."""
    d = pd.read_csv(path).dropna(subset=["enh_dist", "y_delta", "pred_delta"])
    d = d[(d.y_delta > 0) & (d.pred_delta > 0) & (d.enh_dist > 0)].copy()
    d["ld"] = np.log10(d.enh_dist)
    d["lr"] = np.log(d.pred_delta) - np.log(d.y_delta)
    return d


def cluster_bootstrap_indices(groups, rng):
    """Resample whole clusters with replacement; return row positions.
    This is the gene-level bootstrap that section 8.12 required and that did not
    previously exist anywhere in the repository."""
    uniq = groups.unique()
    drawn = rng.choice(uniq, size=len(uniq), replace=True)
    idx = []
    by = {g: np.flatnonzero((groups == g).values) for g in uniq}
    for g in drawn:
        idx.append(by[g])
    return np.concatenate(idx)

# ---------------------------------------------------------------- modes

def run_selftest(args):
    print("=" * 78)
    print("SELFTEST - reproduce the frozen fit from the fitting-set predictions")
    print("=" * 78)
    fz = load_frozen(args.frozen)
    m = load_fitting_set(args.fitting)
    print(f"  fitting pairs: {len(m)}")
    s = stats.linregress(m.ld, m.lr)
    got = {"intercept": s.intercept, "slope": s.slope, "slope_se": s.stderr,
           "level_mean": float(m.lr.mean()),
           "shape_centering_constant": float((s.intercept + s.slope * m.ld).mean())}
    ok = True
    for k, v in got.items():
        exp = fz["fit"][k]
        same = abs(v - exp) < 1e-9
        ok &= same
        print(f"  {k:28s} got {v!r:28s} expected {exp!r:28s} {'OK' if same else 'MISMATCH'}")
    ident = abs(got["shape_centering_constant"] - got["level_mean"]) < 1e-12
    print(f"  centring constant == level_mean (OLS identity): {ident}")
    print("\n  RESULT:", "PASS" if ok else "FAIL - do not proceed")
    return 0 if ok else 1


def variance_components(fit, args):
    """One-way random-effects decomposition of the residual log ratio on the FITTING set.

    A naive estimator - var(group means) for 'between' - is badly biased upward when most
    groups are singletons, because a singleton's mean IS its residual. The fitting set has
    291 genes over 386 pairs, so most are singletons and the naive estimator returns a
    between-gene sd close to the total sd and an intraclass correlation near 1, which is
    an artifact of the cluster sizes rather than a property of the data.

    This uses the standard unequal-size ANOVA estimator instead:
        sigma2_within  = MSW
        sigma2_between = max(0, (MSB - MSW) / n0),  n0 = (N - sum(n_i^2)/N) / (k - 1)
    """
    s = stats.linregress(fit.ld, fit.lr)
    resid = (fit.lr - (s.intercept + s.slope * fit.ld)).values
    gene = (fit.gene_id if "gene_id" in fit.columns else fit.gene_name).values
    df = pd.DataFrame({"r": resid, "g": gene})
    k = df.g.nunique()
    N = len(df)
    grand = df.r.mean()
    gm = df.groupby("g").r.agg(["mean", "size"])
    ssb = float((gm["size"] * (gm["mean"] - grand) ** 2).sum())
    ssw = float(((df.r - df.g.map(gm["mean"])) ** 2).sum())
    dfb, dfw = k - 1, N - k
    msb = ssb / dfb if dfb > 0 else 0.0
    msw = ssw / dfw if dfw > 0 else 0.0
    n_i = gm["size"].values.astype(float)
    n0 = (N - (n_i ** 2).sum() / N) / dfb if dfb > 0 else 1.0
    s2_between = max(0.0, (msb - msw) / n0) if n0 > 0 else 0.0
    s2_within = msw
    return {"sd_total": float(resid.std(ddof=1)),
            "sd_between_gene": s2_between ** 0.5,
            "sd_within_gene": s2_within ** 0.5,
            "n_genes": int(k), "n_pairs": int(N), "n0": float(n0),
            "msb": msb, "msw": msw,
            "singletons": int((n_i == 1).sum())}


def run_power(args):
    print("=" * 78)
    print("POWER - MACE power for the primary endpoint, on the real gene-cluster structure")
    print("=" * 78)
    fz = load_frozen(args.frozen)
    fit = load_fitting_set(args.fitting)
    vc = variance_components(fit, args)
    print(f"  variance components from the fitting set "
          f"({vc['n_genes']} genes over {vc['n_pairs']} pairs, {vc['singletons']} singletons):")
    print(f"    residual sd total        {vc['sd_total']:.4f}")
    print(f"    between-gene sd          {vc['sd_between_gene']:.4f}   (ANOVA, n0={vc['n0']:.3f})")
    print(f"    within-gene sd           {vc['sd_within_gene']:.4f}")
    print(f"    MSB {vc['msb']:.4f}  MSW {vc['msw']:.4f}")

    screens = args.screens.split(",") if args.screens else None
    blind = load_blind_pairs(args.blind, screens)
    blind, n_key = apply_key_exclusions(blind, args.exclude_key, args.no_key_exclusions)
    blind, rep = apply_inclusion(blind, args)
    print(f"  blind set: {rep}")

    gene = blind.ENSG.values
    ld = np.log10(blind.distanceToTSS.clip(lower=1)).values
    n = len(blind)
    uniq, counts = np.unique(gene, return_counts=True)
    print(f"  clusters: {len(uniq)} genes over {n} pairs; "
          f"largest {counts.max()}, median {int(np.median(counts))}")
    icc = vc["sd_between_gene"] ** 2 / (vc["sd_between_gene"] ** 2 + vc["sd_within_gene"] ** 2)
    deff = 1 + (counts.mean() - 1) * icc
    print(f"  intraclass correlation   {icc:.4f}")
    print(f"  design effect            {deff:.3f}  ->  effective n {n / deff:.1f} of {n}")

    rng = np.random.default_rng(args.seed)
    slope = fz["fit"]["slope"]
    groups = pd.Series(gene)
    uniq_list = list(uniq)
    # cluster membership as a flat layout, so the bootstrap is a vector operation
    order = np.concatenate([np.flatnonzero(gene == g) for g in uniq_list])
    sizes = np.array([int((gene == g).sum()) for g in uniq_list])
    starts = np.concatenate([[0], np.cumsum(sizes)[:-1]])
    K = len(uniq_list)
    LN2 = np.log(2.0)
    shape_c = slope * (ld - ld.mean())

    def boot_ci(delta):
        """Gene-level bootstrap of mean(delta). With measured == 1, dMACE is exactly
        mean(delta), so resampling clusters means summing per-cluster totals."""
        csum = np.add.reduceat(delta[order], starts)
        draw = rng.integers(0, K, size=(args.n_boot, K))
        num = csum[draw].sum(axis=1)
        den = sizes[draw].sum(axis=1)
        return np.percentile(num / den, [100 * args.alpha / 2, 100 * (1 - args.alpha / 2)])

    def boot_ci_pair(delta):
        idx = rng.integers(0, n, size=(args.n_boot, n))
        return np.percentile(delta[idx].mean(axis=1),
                             [100 * args.alpha / 2, 100 * (1 - args.alpha / 2)])

    print(f"\n  power at alpha={args.alpha}, {args.n_sim} simulations, "
          f"{args.bootstrap_unit}-level bootstrap ({args.n_boot} resamples):\n")
    print(f"  {'transfer fidelity':>18s} {'true dMACE':>11s} {'power':>8s}")
    rows = []
    rep_idx = np.repeat(np.arange(K), sizes)
    for fidelity in [0.0, 0.25, 0.5, 0.75, 1.0]:
        hits = 0
        dm = np.empty(args.n_sim)
        for s_i in range(args.n_sim):
            ge = rng.normal(0, vc["sd_between_gene"], K)
            noise = np.empty(n)
            noise[order] = ge[rep_idx] + rng.normal(0, vc["sd_within_gene"], n)
            lr_true = fidelity * slope * (ld - ld.mean()) + noise
            lvl = float(lr_true.mean())
            a_B = np.abs(lr_true - shape_c - lvl) / LN2
            a_lo = np.abs(lr_true - lvl) / LN2
            delta = a_B - a_lo
            dm[s_i] = delta.mean()
            lo, hi = boot_ci(delta) if args.bootstrap_unit == "gene" else boot_ci_pair(delta)
            if hi < 0:
                hits += 1
        power = hits / args.n_sim
        rows.append(dict(fidelity=fidelity, true_dMACE=float(dm.mean()), power=power))
        print(f"  {fidelity:18.2f} {dm.mean():+11.4f} {power:8.3f}")
    print("\n  Read this as: fidelity 0 is the null (no tilt in the target screen), so its")
    print("  'power' column is the false-positive rate and should sit near alpha. Fidelity 1")
    print("  is the frozen tilt transferring in full.")
    if args.out:
        pd.DataFrame(rows).to_csv(args.out, index=False)
        print(f"\n  wrote {args.out}")
    return 0


def run_score(args):
    print("=" * 78)
    print("SCORE - blind run")
    print("=" * 78)
    if not args.predictions:
        sys.exit("FATAL: --score needs --predictions. Blind predictions do not exist yet;\n"
                 "       run --selftest and --power first, then the Colab inference.")
    sys.exit("NOT YET IMPLEMENTED: blind predictions do not exist, so the scoring path\n"
             "cannot be tested against real output. Implementing it untested would be the\n"
             "same fault as the gene-level bootstrap that tag 1.4.0 assumed existed.\n"
             "Write this path when the first screen's predictions land, and validate it\n"
             "by reproducing a fitting-set number before trusting a blind one.")

# ---------------------------------------------------------------- main

def main():
    args = build_parser().parse_args()
    modes = sum([args.selftest, args.power, args.score])
    if modes != 1:
        sys.exit("Choose exactly one of --selftest, --power, --score.")
    print(f"seed={args.seed}  design={args.design}  shape={args.shape_model}  "
          f"comparator={args.comparator}  low_power={'in' if args.include_low_power else 'out'}  "
          f"bootstrap={args.bootstrap_unit}")
    if args.selftest:
        return run_selftest(args)
    if args.power:
        return run_power(args)
    return run_score(args)


if __name__ == "__main__":
    sys.exit(main())
