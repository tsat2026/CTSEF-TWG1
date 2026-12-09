#!/usr/bin/env python3
"""
make_morris_inputs.py -- build Morris 2023 (STING-seq) inputs for seq2func_crispri_eval.

Reads the Gschwind et al. 2025 held-out CRISPR benchmark (CRISPR_comparison repo),
keeps the Morris et al. 2023 K562 pairs, and writes three tables in the same
format the repo's GasperiniDataset / Borzoi runner already consume:

  Morris_pairs_hg38.csv       one row per enhancer-gene pair (+ QC flags)
  Morris_gene_tss_hg38.csv    Ensembl-style gene bounds + strand (Gasperini TSS-file columns)
  Morris_gene_exons_hg38.csv  [gene_id, chrom, start, end], 0-based half-open (repo exon format)
  MANIFEST.json               counts, dropped pairs, flags used, SHA-256 of every input/output

Conventions copied from the repo (seq2func_crispri_eval, commit 3628b604):
  * fold change   = 1 + EffectSize           (datasets.py FulcoDataset, line ~651)
    runner then scores y_delta = 1 - fold_change = -EffectSize (positive = knockdown)
  * TSS           = Ensembl 1-based "Gene start" on + strand, "Gene end" on - strand
                    (datasets.py GasperiniDataset._prepare_gasperini_data)
  * receptive-field filter: |TSS - enhancer midpoint| <= seq_len // 2, and > min_enh_dist
                    (datasets.py GasperiniDataset._filt_enh_receptive_field)
  * exons         = Ensembl REST /overlap/id/<ENSG>?feature=exon, start-1, end
                    (scripts/test_gasperini_alphagenome.py _fetch_exons_from_ensembl)

Gene bounds come from CRISPR_comparison/resources/genome_annotations/CollapsedGeneBounds.hg38.bed
(0-based BED -> converted to 1-based Ensembl-style "Gene start (bp)").

No model is run here. Needs network access only for the exon fetch (--exon-source ensembl).
"""

import argparse
import hashlib
import json
import os
import sys
import time
import urllib.request
from datetime import datetime, timezone

import numpy as np
import pandas as pd


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fetch_exons_ensembl(gene_ids, server, sleep_s, timeout_s):
    """Same query and coordinate convention as the repo's _fetch_exons_from_ensembl.

    Note (repo behaviour, kept for comparability): /overlap/id returns every exon that
    overlaps the gene's span, which can include exons of an overlapping neighbour gene.
    The Parent transcript's gene is not filtered, exactly as in the Fulco/Gasperini tables.
    """
    rows, failures = [], []
    for gid in gene_ids:
        url = "{}/overlap/id/{}?feature=exon;content-type=application/json".format(server, gid)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=timeout_s) as resp:
                data = json.loads(resp.read())
            exons = sorted({
                (str(e.get("seq_region_name", "")), int(e["start"]) - 1, int(e["end"]))
                for e in data if "start" in e and "end" in e
            })
            if not exons:
                failures.append(gid)
            for c, s, e in exons:
                rows.append({"gene_id": gid, "chrom": c, "start": s, "end": e})
        except Exception as exc:  # recorded, not silently swallowed
            failures.append(gid)
            print("WARN: exon fetch failed for {}: {}".format(gid, exc), file=sys.stderr)
        time.sleep(sleep_s)
    return pd.DataFrame(rows, columns=["gene_id", "chrom", "start", "end"]), failures


def fetch_gene_bounds_ensembl(gene_ids, server, sleep_s, timeout_s):
    """Ensembl gene start/end (1-based) and current symbol, via /lookup/id. Failures -> NaN."""
    rows = {}
    for gid in gene_ids:
        url = "{}/lookup/id/{}?content-type=application/json".format(server, gid)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=timeout_s) as resp:
                d = json.loads(resp.read())
            rows[gid] = {"ens_start": int(d["start"]), "ens_end": int(d["end"]),
                         "ens_symbol": d.get("display_name", "")}
        except Exception as exc:
            print("WARN: gene lookup failed for {}: {}".format(gid, exc), file=sys.stderr)
            rows[gid] = {"ens_start": np.nan, "ens_end": np.nan, "ens_symbol": ""}
        time.sleep(sleep_s)
    return pd.DataFrame.from_dict(rows, orient="index")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--benchmark", required=True,
                   help="EPCrisprBenchmark_combined_data.heldout_5_cell_types.GRCh38.tsv.gz")
    p.add_argument("--gene-bounds", required=True, help="CollapsedGeneBounds.hg38.bed")
    p.add_argument("--dataset-label", default="Morris", help="Value of the Dataset column to keep.")
    p.add_argument("--cell-type", default="K562", help="Value of the CellType column to keep.")
    p.add_argument("--regulated-only", type=lambda s: str(s).lower() in ("1", "true", "yes"),
                   default=True, help="Keep only Regulated==TRUE pairs (significant knockdowns).")
    p.add_argument("--seq-len", type=int, default=524_288,
                   help="Model input length; pairs need |TSS-mid| <= seq_len//2. Borzoi = 524288.")
    p.add_argument("--min-enh-dist", type=int, default=990, help="Drop pairs with distance <= this (bp).")
    p.add_argument("--low-power-col", default="PowerAtEffectSize25")
    p.add_argument("--low-power-threshold", type=float, default=0.5,
                   help="Flag (not drop) significant pairs whose power is below this.")
    p.add_argument("--tss-source", choices=["collapsed", "ensembl"], default="collapsed",
                   help="collapsed: CollapsedGeneBounds.hg38.bed (the benchmark's own TSS; "
                        "distanceToTSS matches). ensembl: Ensembl REST gene start/end "
                        "(the Gasperini biomart convention). Both are recorded in the pairs file.")
    p.add_argument("--exon-source", choices=["ensembl", "skip"], default="ensembl")
    p.add_argument("--ensembl-server", default="https://rest.ensembl.org")
    p.add_argument("--ensembl-sleep", type=float, default=0.1, help="Seconds between REST calls.")
    p.add_argument("--ensembl-timeout", type=int, default=30)
    p.add_argument("--out-dir", required=True)
    args = p.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)

    bench = pd.read_csv(args.benchmark, sep="\t")
    m = bench[(bench["Dataset"] == args.dataset_label) & (bench["CellType"] == args.cell_type)].copy()
    n_label = len(m)
    if args.regulated_only:
        m = m[m["Regulated"] == True].copy()  # noqa: E712
    n_selected = len(m)
    if n_selected == 0:
        sys.exit("No rows for Dataset={} CellType={}".format(args.dataset_label, args.cell_type))

    gb = pd.read_csv(args.gene_bounds, sep="\t")
    gb = gb.rename(columns={"#chr": "chr"})
    gb = gb.drop_duplicates("Ensembl_ID")
    m = m.merge(gb[["Ensembl_ID", "chr", "start", "end", "strand"]],
                left_on="measuredGeneEnsemblId", right_on="Ensembl_ID", how="left")
    missing_bounds = m.loc[m["start"].isna(), "measuredGeneEnsemblId"].tolist()
    m = m[m["start"].notna()].copy()

    # Ensembl-style (1-based, inclusive) gene bounds, as in the Gasperini biomart TSS file
    m["Gene stable ID"] = m["measuredGeneEnsemblId"]
    m["Chromosome/scaffold name"] = m["chr"].str.replace("chr", "", n=1)
    m["Strand"] = np.where(m["strand"] == "+", 1, -1)
    col_s, col_e = m["start"].astype(int) + 1, m["end"].astype(int)
    m["tss_collapsed"] = np.where(m["Strand"] >= 1, col_s, col_e)

    ens = fetch_gene_bounds_ensembl(sorted(m["measuredGeneEnsemblId"].unique()), args.ensembl_server,
                                    args.ensembl_sleep, args.ensembl_timeout)
    m = m.merge(ens, left_on="measuredGeneEnsemblId", right_index=True, how="left")
    m["tss_ensembl"] = np.where(m["Strand"] >= 1, m["ens_start"], m["ens_end"])
    m["tss_source_diff_bp"] = (m["tss_collapsed"] - m["tss_ensembl"]).abs()
    if args.tss_source == "collapsed":
        m["Gene start (bp)"], m["Gene end (bp)"] = col_s, col_e
    else:
        if m["ens_start"].isna().any():
            sys.exit("Ensembl gene bounds missing for: {}".format(
                m.loc[m["ens_start"].isna(), "measuredGeneEnsemblId"].tolist()))
        m["Gene start (bp)"], m["Gene end (bp)"] = m["ens_start"].astype(int), m["ens_end"].astype(int)
    m["tss_pos"] = np.where(m["Strand"] >= 1, m["Gene start (bp)"], m["Gene end (bp)"])

    m["enh_loc"] = m["chrom"] + ":" + m["chromStart"].astype(str) + "-" + m["chromEnd"].astype(str)
    m["enh_middle"] = (m["chromStart"].astype(int) + m["chromEnd"].astype(int)) // 2
    m["enh_dist"] = (m["tss_pos"] - m["enh_middle"]).abs()
    m["enh_len"] = m["chromEnd"] - m["chromStart"]
    m["dist_check_bp"] = (m["enh_dist"] - m["distanceToTSS"]).abs()

    m["Diff_expression_test_fold_change"] = 1.0 + m["EffectSize"]
    m["low_power_flag"] = m[args.low_power_col] < args.low_power_threshold
    m["element_id"] = m["enh_loc"]
    m["n_genes_sharing_element"] = m.groupby("element_id")["measuredGeneEnsemblId"].transform("nunique")

    half = args.seq_len // 2
    out_of_window = m[m["enh_dist"] > half]
    near_promoter = m[m["enh_dist"] <= args.min_enh_dist]
    keep = m[(m["enh_dist"] <= half) & (m["enh_dist"] > args.min_enh_dist)].copy()

    pairs_cols = ["ENSG", "target_gene_short", "Diff_expression_test_fold_change", "EffectSize",
                  "pValueAdjusted", "enh_loc", "element_id", "n_genes_sharing_element",
                  "chrom", "chromStart", "chromEnd", "enh_len", "enh_middle", "tss_pos", "Strand",
                  "enh_dist", "distanceToTSS", "dist_check_bp", "tss_collapsed", "tss_ensembl",
                  "tss_source_diff_bp", "ens_symbol", args.low_power_col, "low_power_flag", "Reference"]
    keep = keep.rename(columns={"measuredGeneEnsemblId": "ENSG", "measuredGeneSymbol": "target_gene_short"})
    keep = keep.sort_values("enh_dist").reset_index(drop=True)
    pairs_path = os.path.join(args.out_dir, "Morris_pairs_hg38.csv")
    keep[pairs_cols].to_csv(pairs_path, index=False)

    tss = keep[["Gene stable ID", "Chromosome/scaffold name", "Gene start (bp)", "Gene end (bp)", "Strand"]]
    tss = tss.drop_duplicates("Gene stable ID")
    tss_path = os.path.join(args.out_dir, "Morris_gene_tss_hg38.csv")
    tss.to_csv(tss_path, index=False)

    exon_failures, exon_path = [], None
    if args.exon_source == "ensembl":
        ex, exon_failures = fetch_exons_ensembl(sorted(keep["ENSG"].unique()), args.ensembl_server,
                                                args.ensembl_sleep, args.ensembl_timeout)
        exon_path = os.path.join(args.out_dir, "Morris_gene_exons_hg38.csv")
        ex.to_csv(exon_path, index=False)

    drop = lambda df, why: [{"gene": r.measuredGeneSymbol, "ensg": r.measuredGeneEnsemblId,
                             "enh_loc": r.enh_loc, "enh_dist": int(r.enh_dist), "reason": why}
                            for r in df.itertuples()]
    manifest = {
        "created_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "script": os.path.basename(__file__),
        "args": vars(args),
        "counts": {
            "rows_with_label_and_celltype": n_label,
            "selected_after_regulated_filter": n_selected,
            "missing_gene_bounds": len(missing_bounds),
            "dropped_out_of_window": len(out_of_window),
            "dropped_near_promoter": len(near_promoter),
            "kept_pairs": len(keep),
            "kept_unique_genes": int(keep["ENSG"].nunique()),
            "kept_unique_elements": int(keep["element_id"].nunique()),
            "kept_low_power_flagged": int(keep["low_power_flag"].sum()),
            "max_dist_mismatch_vs_benchmark_bp": int(keep["dist_check_bp"].max()),
            "pairs_tss_sources_differ_gt_1kb": int((keep["tss_source_diff_bp"] > 1000).sum()),
            "exon_fetch_failures": len(exon_failures),
        },
        "dropped": drop(out_of_window, "outside seq_len//2") + drop(near_promoter, "<= min_enh_dist"),
        "missing_gene_bounds": missing_bounds,
        "exon_fetch_failures": exon_failures,
        "sha256": {os.path.basename(pth): sha256(pth)
                   for pth in [args.benchmark, args.gene_bounds, pairs_path, tss_path, exon_path] if pth},
    }
    with open(os.path.join(args.out_dir, "MANIFEST.json"), "w") as f:
        json.dump(manifest, f, indent=2)
    print(json.dumps(manifest["counts"], indent=2))


if __name__ == "__main__":
    main()
