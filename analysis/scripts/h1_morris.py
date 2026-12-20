"""H1 on Morris -- identical logic to analysis/scripts/h1.py, applied to the 18 Dec held-out run.
Flags: --results --morris"""
import argparse, os
import pandas as pd, numpy as np
from scipy import stats
p=argparse.ArgumentParser()
p.add_argument("--results",default="/mnt/user-data/uploads/CTSEF-TWG1/DATA/seq2func_crispri_eval/results")
p.add_argument("--morris", default="/mnt/user-data/uploads/CTSEF-TWG1/MORRIS/results/test_Morris_alphagenome/Morris_AlphaGenome2_api_rna_seq_results.csv")
a=p.parse_args(); R=os.path.join(a.results,"")

sets={
 "Gasperini / AlphaGenome2  (FIT SET)": R+"test_Gasperini_alphagenome/Gasperini_AlphaGenome2_api_rna_seq_results.csv",
 "Fulco / AlphaGenome2  (first test)" : R+"test_Fulco_alphagenome/Fulco_AlphaGenome2_api_rna_seq_results.csv",
 "Morris / AlphaGenome2  (HELD OUT)"  : a.morris,
}
summary=[]
for name,path in sets.items():
    d=pd.read_csv(path); n0=len(d)
    d=d.dropna(subset=["enh_dist","y_delta","pred_delta"])
    print("="*86); print(name); print(f"  rows={n0}  usable={len(d)}")
    print(f"  distance kb: min={d.enh_dist.min()/1e3:.2f}  median={d.enh_dist.median()/1e3:.1f}  max={d.enh_dist.max()/1e3:.1f}")
    wrong=((d.pred_delta<=0)&(d.y_delta>0)).sum(); pos=(d.y_delta>0).sum()
    print(f"  wrong sign (pred<=0 while measured>0): {wrong} of {pos}")
    m=d[(d.y_delta>0)&(d.pred_delta>0)&(d.enh_dist>0)].copy()
    m["ratio"]=m.pred_delta/m.y_delta
    m["logratio"]=np.log(m.pred_delta)-np.log(m.y_delta)
    m["ld"]=np.log10(m.enh_dist)
    print(f"  --- positive-both subset n={len(m)}")
    print(f"  ratio pred/meas median={m.ratio.median():.3f}  -> model predicts ~{1/m.ratio.median():.2f}x too small")
    if len(m)>8:
        sr,sp=stats.spearmanr(m.ld,m.logratio); pr,pp=stats.pearsonr(m.ld,m.logratio)
        print(f"  logratio vs log10(dist): Spearman={sr:+.3f} p={sp:.3g} | Pearson={pr:+.3f} p={pp:.3g}")
        sl,ic,rv,pv,se=stats.linregress(m.ld,m.logratio)
        print(f"  SLOPE={sl:+.3f} +/- {se:.3f} per decade (p={pv:.3g}) -> ratio x{np.exp(sl):.2f} per 10x distance")
        q=pd.qcut(m.enh_dist,4,duplicates="drop")
        g=m.groupby(q,observed=True).agg(n=("ratio","size"),med_kb=("enh_dist",lambda s:round(s.median()/1e3,1)),
                                         med_ratio=("ratio","median"))
        print(g.to_string())
        if len(g)>=2:
            print(f"  shortfall worsens {g.med_ratio.iloc[0]/g.med_ratio.iloc[-1]:.2f}x nearest->farthest quartile")
        summary.append((name,len(m),sl,se,pv,sr,sp,float(m.ratio.median())))
    print()
print("="*86); print("H1 SUMMARY  (slope < 0 = shortfall worsens with distance)")
print(f"{'set':38s} {'n':>4s} {'slope':>8s} {'se':>6s} {'p':>9s} {'rho':>7s} {'p(rho)':>9s} {'med ratio':>9s}")
for nm,n,sl,se,pv,sr,sp,mr in summary:
    print(f"{nm:38s} {n:4d} {sl:+8.3f} {se:6.3f} {pv:9.3g} {sr:+7.3f} {sp:9.3g} {mr:9.3f}")
