# --- RECOVERY PATCH (2026-12-08): the only change from the 6 Dec original is that the
# --- hardcoded cloud paths are now flags. Run from the project root (the folder holding DATA\), or pass the flags.
import argparse as _ap, os as _os
_p=_ap.ArgumentParser()
_p.add_argument("--results",default=_os.path.join("DATA","seq2func_crispri_eval","results"),help="seq2func_crispri_eval/results folder")
_p.add_argument("--bench",default=_os.path.join("DATA","CRISPR_comparison","resources","crispr_data"),help="CRISPR_comparison/resources/crispr_data folder")
_p.add_argument("--out",default="22-CRISPRi-predictions-explained-V1.xlsx",help="build_xl.py output workbook path")
_a=_p.parse_args()
_RESULTS=_os.path.join(_a.results,""); _BENCH=_os.path.join(_a.bench,"")
# --- end patch
import pandas as pd, numpy as np
B=_BENCH
for f,lbl in [("EPCrisprBenchmark_combined_data.training_K562.GRCh38.tsv.gz","training_K562"),
              ("EPCrisprBenchmark_combined_data.heldout_5_cell_types.GRCh38.tsv.gz","heldout_5_cell_types")]:
    d=pd.read_csv(B+f,sep="\t")
    print("="*90); print(f"{lbl}   rows={len(d)}")
    print("  Dataset values:", sorted(d.Dataset.unique()))
    print("  CellType values:", sorted(d.CellType.unique()))
    print()
    # regulated = significant AND negative effect
    g=d.groupby("Dataset",observed=True)
    rows=[]
    for name,sub in g:
        reg=sub[sub.Regulated==True]
        rows.append(dict(Dataset=name,pairs=len(sub),regulated=len(reg),
            reg_gt70kb=int((reg.distanceToTSS>70000).sum()),
            reg_gt100kb=int((reg.distanceToTSS>100000).sum()),
            reg_med_kb=round(reg.distanceToTSS.median()/1e3,1) if len(reg) else np.nan,
            reg_max_kb=round(reg.distanceToTSS.max()/1e3,1) if len(reg) else np.nan))
    print(pd.DataFrame(rows).sort_values("regulated",ascending=False).to_string(index=False))
    print()
    print("  --- References (verbatim, unique) ---")
    for r in sorted(d.Reference.astype(str).unique()): print("   ", r)
    print()
