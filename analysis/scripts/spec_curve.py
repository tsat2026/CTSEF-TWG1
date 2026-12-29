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
    d.add_argument("--model", default=None,
                   choices=["AlphaGenome2", "Borzoi", "Cerberus", "Enformer", "NTv3"],
                   help="which family's frozen constants to apply; REQUIRED for --score. "
                        "Each family has its own intercept/slope in frozen_fit.json per_model. "
                        "Scoring one family with another's constants confounds cross-architecture "
                        "with cross-screen transfer (DEVIATIONS.md D6).")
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
    s.add_argument("--exclude-screen", action="append", default=None, metavar="SCREEN",
                   help="drop a whole screen from this arm (repeatable). With "
                        "--model AlphaGenome2 this defaults to WTC11, which that family "
                        "does not support (DEVIATIONS.md D7). For any other family, "
                        "per-family screen support is declaration section 7 item 9 and is "
                        "UNRESOLVED: pass this explicitly or accept the printed warning.")

    b = p.add_argument_group("numerics")
    b.add_argument("--n-boot", type=int, default=4000, help="bootstrap resamples")
    b.add_argument("--n-sim", type=int, default=2000, help="power simulation replicates")
    b.add_argument("--alpha", type=float, default=0.05, help="two-sided level")
    b.add_argument("--seed", type=int, default=20261226, help="RNG seed; recorded in output")

    v = p.add_argument_group("scoring")
    v.add_argument("--pairs-from", choices=["blind", "none"], default="blind",
                   help="blind joins predictions to BLIND inputs; none scores a spent screen alone")
    v.add_argument("--validate", action="store_true",
                   help="check the computed MACE values against the published h2b.py figures")
    v.add_argument("--i-have-validated", action="store_true",
                   help="required before --score will touch blind predictions")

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


def load_frozen(path, model=None):
    """Load frozen constants. With `model`, take that family's own block from `per_model`.

    D6: the top-level `fit` is AlphaGenome 2. Applying it to another family's predictions
    tests cross-architecture and cross-screen transfer at once, which is not what H2 asks.
    """
    with open(path) as f:
        fz = json.load(f)

    if model is not None:
        pm = fz.get("per_model") or {}
        if model not in pm:
            sys.exit(f"FATAL: --model {model!r} not in {path}. "
                     f"Available: {sorted(pm) or '(none - per_model block absent)'}")
        fit = dict(pm[model])
        source = f"per_model[{model}]"
    else:
        fit = dict(fz["fit"])
        source = "fit (top-level, AlphaGenome 2)"

    need = ["intercept", "slope", "slope_se", "level_mean", "shape_centering_constant"]
    missing = [k for k in need if k not in fit]
    if missing:
        sys.exit(f"FATAL: {path} {source} is missing {missing}. "
                 "Refitting is not permitted; fix the file.")

    fz = dict(fz)
    fz["fit"] = fit
    fz["_constants_source"] = source
    return fz


def resolve_excluded_screens(fz, model, explicit):
    """Which whole screens this arm must drop, and why.

    D7: AlphaGenome 2 has no WTC11 condition, so that screen is not runnable for it.
    frozen_fit.json records support per screen for AlphaGenome only; for the other
    four families this is declaration s7 item 9 and is unresolved, so nothing is
    assumed on their behalf.
    """
    if explicit:
        return set(explicit), "given on the command line"

    cond = fz.get("cell_type_conditions") or {}
    if model == "AlphaGenome2" and cond:
        out = {s for s, v in cond.items()
               if not s.startswith("_")
               and (v.get("condition") is None or v.get("rna_seq") != "observed")}
        if out:
            return out, "frozen_fit.json cell_type_conditions (D7)"
    return set(), "none"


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
    fz = load_frozen(args.frozen, getattr(args, 'model', None))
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
    fz = load_frozen(args.frozen, getattr(args, 'model', None))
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

    drop, why = resolve_excluded_screens(fz, getattr(args, "model", None),
                                         getattr(args, "exclude_screen", None))
    if drop:
        n_before = len(blind)
        blind = blind[~blind.screen.isin(drop)].reset_index(drop=True)
        print(f"  screens excluded: {sorted(drop)} ({why}) "
              f"-- {n_before - len(blind)} pairs dropped")
    elif getattr(args, "model", None) not in (None, "AlphaGenome2"):
        print(f"  WARNING: no screen exclusions for {args.model}. Per-family screen "
              "support is declaration s7 item 9 and is UNRESOLVED. If this family does "
              "not support every screen, this arm is overstated. Pass --exclude-screen.")
    print(f"  screens analysed: {sorted(blind.screen.unique())}")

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


def load_predictions(spec):
    """Prediction CSVs in the pipeline's own schema: gene_id, enh_loc, enh_dist,
    y_delta, pred_delta. Accepts a file, a folder, or a glob."""
    if os.path.isdir(spec):
        files = sorted(glob.glob(os.path.join(spec, "**", "*_results.csv"), recursive=True))
    else:
        files = sorted(glob.glob(spec))
    files = [f for f in files if not os.path.basename(f).startswith("ALL_shards")]
    if not files:
        sys.exit(f"FATAL: no prediction CSVs matched {spec!r}")
    frames = []
    for f in files:
        d = pd.read_csv(f)
        d["_src"] = os.path.basename(f)
        frames.append(d)
    d = pd.concat(frames, ignore_index=True)
    key = ["gene_id", "enh_loc"] if "gene_id" in d.columns else ["ENSG", "enh_loc"]
    before = len(d)
    d = d.drop_duplicates(subset=key, keep="first")
    if len(d) != before:
        print(f"  note: dropped {before - len(d)} duplicate pair rows across shards")
    print(f"  loaded {len(d)} prediction rows from {len(files)} file(s)")
    return d


def prepare_scoring_frame(args):
    """Returns (frame, report). Frame carries raw, meas, ld and a cluster column."""
    pred = load_predictions(args.predictions)
    gcol = "gene_id" if "gene_id" in pred.columns else "ENSG"
    report = {"prediction_rows": len(pred)}

    if args.pairs_from == "blind":
        screens = args.screens.split(",") if args.screens else None
        pairs = load_blind_pairs(args.blind, screens)

        _fz = load_frozen(args.frozen, getattr(args, "model", None))
        drop, why = resolve_excluded_screens(_fz, getattr(args, "model", None),
                                             getattr(args, "exclude_screen", None))
        if drop:
            n_before = len(pairs)
            pairs = pairs[~pairs.screen.isin(drop)].reset_index(drop=True)
            print(f"  screens excluded: {sorted(drop)} ({why}) "
                  f"-- {n_before - len(pairs)} pairs dropped")
        elif getattr(args, "model", None) != "AlphaGenome2":
            print(f"  WARNING: no screen exclusions for {args.model}. Per-family screen "
                  "support is declaration s7 item 9 and is UNRESOLVED. Pass "
                  "--exclude-screen if this family cannot run every screen.")
        print(f"  screens analysed: {sorted(pairs.screen.unique())}")
        report["screens_excluded"] = sorted(drop)

        pairs, _ = apply_key_exclusions(pairs, args.exclude_key, args.no_key_exclusions)
        pairs, rep = apply_inclusion(pairs, args)
        report.update(rep)
        m = pairs.merge(pred, left_on=["ENSG", "enh_loc"], right_on=[gcol, "enh_loc"],
                        how="inner", suffixes=("", "_pred"))
        report["joined"] = len(m)
        unmatched = rep["analysed"] - len(m)
        if unmatched:
            print(f"  WARNING: {unmatched} analysed pair(s) have no prediction yet")
        m["cluster_gene"] = m["ENSG"]
        m["cluster_element"] = m["element_id"]
    else:
        m = pred.copy()
        m["cluster_gene"] = m[gcol]
        m["cluster_element"] = m["enh_loc"]
        report["joined"] = len(m)

    before = len(m)
    m = m[(m.y_delta > 0) & (m.pred_delta > 0) & (m.enh_dist > 0)].copy()
    report["dropped_undefined_ratio"] = before - len(m)
    report["scored"] = len(m)
    m["ld"] = np.log10(m.enh_dist)
    m["lr"] = np.log(m.pred_delta) - np.log(m.y_delta)
    return m.reset_index(drop=True), report


def shape_function(args, fz, fit, ld_out):
    """Returns (shape_at_ld_out, centering_constant).

    linear   - the FROZEN constants. Nothing is estimated.
    isotonic - a monotone shape refit on the FITTING set only. Permitted because the
               fitting set is spent; it is a specification axis, not the primary.
    """
    if args.shape_model == "linear":
        a, b = fz["fit"]["intercept"], fz["fit"]["slope"]
        return a + b * ld_out, fz["fit"]["shape_centering_constant"]
    from sklearn.isotonic import IsotonicRegression
    iso = IsotonicRegression(increasing=False, out_of_bounds="clip")
    iso.fit(fit.ld.values, fit.lr.values)
    return iso.predict(ld_out), float(np.mean(iso.predict(fit.ld.values)))


def run_score(args):
    print("=" * 78)
    print("SCORE")
    print("=" * 78)
    if not args.predictions:
        sys.exit("FATAL: --score needs --predictions.")
    if args.model is None:
        sys.exit("REFUSED: --score requires --model. Each family has its own frozen constants "
                 "(frozen_fit.json per_model); scoring with another family's constants "
                 "confounds cross-architecture with cross-screen transfer. See DEVIATIONS.md D6.")
    if args.pairs_from == "blind" and not args.i_have_validated:
        sys.exit(
            "REFUSED: scoring blind predictions requires --i-have-validated.\n"
            "  Run the validation first, on a spent screen where the answer is known:\n"
            "    --score --validate --pairs-from none --shape-model isotonic \\\n"
            "            --predictions DATA/.../Fulco_AlphaGenome2_api_rna_seq_results.csv\n"
            "  It must reproduce the published h2b.py figures. Only then pass\n"
            "  --i-have-validated. An untested scoring path is the fault DEVIATIONS.md D1\n"
            "  records; this guard exists so it cannot recur silently.")

    fz = load_frozen(args.frozen, getattr(args, 'model', None))
    fit = load_fitting_set(args.fitting)
    m, report = prepare_scoring_frame(args)
    print(f"  {report}")
    if len(m) == 0:
        sys.exit("FATAL: nothing left to score.")

    raw = m.pred_delta.values
    meas = m.y_delta.values
    ld = m.ld.values

    shape, cc = shape_function(args, fz, fit, ld)
    lvl_target = float(np.mean(np.log(raw) - np.log(meas)))   # target-screen level
    gm_fit = fz["fit"]["level_mean"]                            # fitting-set global mean

    variants = {
        "raw": raw,
        "global-mean (fitting set)": raw * np.exp(-gm_fit),
        "level-only (target screen)": raw * np.exp(-lvl_target),
        "A: height+tilt (frozen)": raw * np.exp(-shape),
        "B: tilt only + target level": raw * np.exp(-(shape - cc) - lvl_target),
    }
    print(f"\n  level estimated on the target data: {lvl_target:+.4f}"
          f"   (fitting-set level_mean {gm_fit:+.4f})")
    rows = [dict(variant=k, MACE=round(mace(v, meas), 4),
                 median_ratio=round(float(np.median(v / meas)), 3))
            for k, v in variants.items()]
    print("\n" + pd.DataFrame(rows).to_string(index=False))

    chosen = variants["B: tilt only + target level"] if args.design == "B" \
        else variants["A: height+tilt (frozen)"]
    comp = variants["level-only (target screen)"] if args.comparator == "level-only" \
        else variants["global-mean (fitting set)"]

    delta = (np.abs(np.log2(chosen / meas)) - np.abs(np.log2(comp / meas)))
    d0 = float(delta.mean())

    rng = np.random.default_rng(args.seed)
    col = {"gene": "cluster_gene", "element": "cluster_element"}.get(args.bootstrap_unit)
    if col:
        groups = m[col]
        uniq = groups.unique()
        order = np.concatenate([np.flatnonzero((groups == g).values) for g in uniq])
        sizes = np.array([int((groups == g).sum()) for g in uniq])
        starts = np.concatenate([[0], np.cumsum(sizes)[:-1]])
        csum = np.add.reduceat(delta[order], starts)
        draw = rng.integers(0, len(uniq), size=(args.n_boot, len(uniq)))
        stat = csum[draw].sum(axis=1) / sizes[draw].sum(axis=1)
        print(f"\n  bootstrap unit: {args.bootstrap_unit} "
              f"({len(uniq)} clusters over {len(m)} pairs, largest {sizes.max()})")
    else:
        idx = rng.integers(0, len(m), size=(args.n_boot, len(m)))
        stat = delta[idx].mean(axis=1)
        print(f"\n  bootstrap unit: pair ({len(m)} pairs)")
    lo, hi = np.percentile(stat, [100 * args.alpha / 2, 100 * (1 - args.alpha / 2)])
    verdict = "BEATS" if hi < 0 else ("WORSE" if lo > 0 else "INCONCLUSIVE")
    print(f"  PRIMARY  Design {args.design} vs {args.comparator}: "
          f"dMACE {d0:+.4f}  95% [{lo:+.4f},{hi:+.4f}]  -> {verdict}")
    if verdict == "INCONCLUSIVE":
        print("  Reminder (DEVIATIONS.md D4): at ~25% power an inconclusive interval is the")
        print("  expected outcome whether or not the tilt transfers. Report the interval.")

    s = stats.linregress(m.ld, m.lr)
    se = float(np.hypot(s.stderr, fz["fit"]["slope_se"]))
    z = (s.slope - fz["fit"]["slope"]) / se if se > 0 else np.nan
    p = 2 * stats.norm.sf(abs(z)) if se > 0 else np.nan
    print(f"\n  SECONDARY  slope here {s.slope:+.4f}  vs frozen {fz['fit']['slope']:+.4f}"
          f"   diff {s.slope - fz['fit']['slope']:+.4f} +/- {se:.4f}  z={z:+.2f}  p={p:.3g}"
          f"  -> {'SHAPES DIFFER' if p < args.alpha else 'no detected difference'}")

    if args.validate:
        print("\n" + "-" * 78)
        print("  VALIDATION against the published h2b.py figures (AlphaGenome2 on Fulco)")
        ref = {"level-only (target screen)": 1.3898, "B: tilt only + target level": 1.2335,
               "global-mean (fitting set)": 1.3079, "raw": 1.6024}
        ok = True
        for k, exp in ref.items():
            got = mace(variants[k], meas)
            same = abs(got - exp) < 5e-4
            ok &= same
            print(f"    {k:30s} got {got:.4f}  expected {exp:.4f}  {'OK' if same else 'MISMATCH'}")
        d_exp = -0.1563
        same = abs(d0 - d_exp) < 5e-4
        ok &= same
        print(f"    {'dMACE shape vs level-only':30s} got {d0:+.4f}  expected {d_exp:+.4f}"
              f"  {'OK' if same else 'MISMATCH'}")
        print(f"\n  VALIDATION: {'PASS' if ok else 'FAIL'}")
        if not ok:
            return 1

    if args.out:
        pd.DataFrame(rows).assign(
            primary_dMACE=d0, ci_lo=lo, ci_hi=hi, verdict=verdict,
            design=args.design, shape=args.shape_model, comparator=args.comparator,
            bootstrap=args.bootstrap_unit, seed=args.seed, n_scored=len(m)
        ).to_csv(args.out, index=False)
        print(f"\n  wrote {args.out}")
    return 0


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
