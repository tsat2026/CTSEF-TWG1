import pandas as pd, numpy as np
B="/home/claude/data/crispr_comparison/resources/crispr_data/"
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
