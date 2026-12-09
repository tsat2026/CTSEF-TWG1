import pandas as pd, numpy as np
from scipy import stats
R="/home/claude/data/seq2func/results/"
sets={
 "Fulco / Borzoi 4-fold ens":R+"test_Fulco_borzoi/Fulco_Borzoi_base_flashzoi_rna_ensemble_results.csv",
 "Fulco / AlphaGenome":R+"test_Fulco_alphagenome/Fulco_AlphaGenome_base_rna_seq_results.csv",
 "Fulco / AlphaGenome2":R+"test_Fulco_alphagenome/Fulco_AlphaGenome2_api_rna_seq_results.csv",
 "Gasperini / Borzoi 4-fold ens":R+"test_Gasperini_borzoi/Gasperini_Borzoi_base_flashzoi_rna_ensemble_results.csv",
 "Gasperini / AlphaGenome":R+"test_Gasperini_alphagenome/Gasperini_AlphaGenome_base_rna_seq_results.csv",
 "Gasperini / AlphaGenome2":R+"test_Gasperini_alphagenome/Gasperini_AlphaGenome2_api_rna_seq_results.csv",
}
for name,p in sets.items():
    d=pd.read_csv(p)
    n0=len(d)
    d=d.dropna(subset=["enh_dist","y_delta","pred_delta"])
    print("="*78); print(name); print(f"  rows={n0}  usable={len(d)}")
    print(f"  distance kb: min={d.enh_dist.min()/1e3:.2f}  median={d.enh_dist.median()/1e3:.1f}  max={d.enh_dist.max()/1e3:.1f}")
    print(f"  y_delta: min={d.y_delta.min():.4f} median={d.y_delta.median():.4f} max={d.y_delta.max():.4f}  (<=0: {(d.y_delta<=0).sum()})")
    print(f"  pred_delta: median={d.pred_delta.median():.4f}  wrong sign (<=0 while y>0): {((d.pred_delta<=0)&(d.y_delta>0)).sum()} of {(d.y_delta>0).sum()}")
    m=d[(d.y_delta>0)&(d.pred_delta>0)&(d.enh_dist>0)].copy()
    m["ratio"]=m.pred_delta/m.y_delta
    m["logratio"]=np.log(m.pred_delta)-np.log(m.y_delta)
    m["ld"]=np.log10(m.enh_dist)
    print(f"  --- positive-both subset n={len(m)} (ratio defined)")
    print(f"  ratio pred/meas: median={m.ratio.median():.3f}  (so model predicts ~{1/m.ratio.median():.1f}x too small)")
    if len(m)>8:
        sr,sp=stats.spearmanr(m.ld,m.logratio); pr,pp=stats.pearsonr(m.ld,m.logratio)
        print(f"  logratio vs log10(dist): Spearman={sr:+.3f} p={sp:.2g} | Pearson={pr:+.3f} p={pp:.2g}")
        sl,ic,rv,pv,se=stats.linregress(m.ld,m.logratio)
        print(f"  slope={sl:+.3f} per decade of distance (p={pv:.2g}) -> ratio x{np.exp(sl):.2f} per 10x distance")
        q=pd.qcut(m.enh_dist,4,duplicates="drop")
        g=m.groupby(q,observed=True).agg(n=("ratio","size"),med_kb=("enh_dist",lambda s:s.median()/1e3),med_ratio=("ratio","median"))
        print(g.to_string())
        if len(g)>=2:
            f=g.med_ratio.iloc[0]/g.med_ratio.iloc[-1]
            print(f"  shortfall worsens {f:.2f}x from nearest quartile to farthest")
