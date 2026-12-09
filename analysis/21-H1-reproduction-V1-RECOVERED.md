# H1 reproduction: distance-dependent magnitude shortfall (RECOVERED)

RECOVERED 2026-12-08. The original (2026-12-06, Tarun-Comp-4) was lost with the session zip. This file is rebuilt the same way: header, h1.py output, script. The output below is the 8 Dec rerun.
Source: github.com/Al-Murphy/seq2func_crispri_eval @ 3628b60, committed prediction CSVs under results/. Columns used: enh_dist, y_delta, pred_delta. No model was run; these are the authors' published predictions.
Units: pred_delta = (WT - mean(shuffle)) / WT, linear fractional change.

```
==============================================================================
Fulco / Borzoi 4-fold ens
  rows=63  usable=63
  distance kb: min=1.30  median=14.0  max=105.8
  y_delta: min=0.0261 median=0.1515 max=0.9007  (<=0: 0)
  pred_delta: median=0.0106  wrong sign (<=0 while y>0): 17 of 63
  --- positive-both subset n=46 (ratio defined)
  ratio pred/meas: median=0.174  (so model predicts ~5.8x too small)
  logratio vs log10(dist): Spearman=-0.634 p=2.3e-06 | Pearson=-0.591 p=1.5e-05
  slope=-1.424 per decade of distance (p=1.5e-05) -> ratio x0.24 per 10x distance
                      n   med_kb  med_ratio
enh_dist                                   
(1296.999, 3626.75]  12   1.7780   0.370155
(3626.75, 14606.0]   11   6.8380   0.349286
(14606.0, 25815.0]   11  23.0070   0.115300
(25815.0, 105832.0]  12  47.8405   0.034936
  shortfall worsens 10.60x from nearest quartile to farthest
==============================================================================
Fulco / AlphaGenome
  rows=63  usable=63
  distance kb: min=1.30  median=14.0  max=105.8
  y_delta: min=0.0261 median=0.1515 max=0.9007  (<=0: 0)
  pred_delta: median=0.0207  wrong sign (<=0 while y>0): 11 of 63
  --- positive-both subset n=52 (ratio defined)
  ratio pred/meas: median=0.286  (so model predicts ~3.5x too small)
  logratio vs log10(dist): Spearman=-0.474 p=0.00038 | Pearson=-0.410 p=0.0025
  slope=-1.005 per decade of distance (p=0.0025) -> ratio x0.37 per 10x distance
                      n  med_kb  med_ratio
enh_dist                                  
(1296.999, 4235.75]  13   1.803   0.658622
(4235.75, 15569.5]   13   6.838   0.399730
(15569.5, 26251.0]   13  23.007   0.150197
(26251.0, 105832.0]  13  51.628   0.093105
  shortfall worsens 7.07x from nearest quartile to farthest
==============================================================================
Fulco / AlphaGenome2
  rows=63  usable=63
  distance kb: min=1.30  median=14.0  max=105.8
  y_delta: min=0.0261 median=0.1515 max=0.9007  (<=0: 0)
  pred_delta: median=0.0346  wrong sign (<=0 while y>0): 14 of 63
  --- positive-both subset n=49 (ratio defined)
  ratio pred/meas: median=0.515  (so model predicts ~1.9x too small)
  logratio vs log10(dist): Spearman=-0.606 p=3.9e-06 | Pearson=-0.609 p=3.4e-06
  slope=-1.237 per decade of distance (p=3.4e-06) -> ratio x0.29 per 10x distance
                      n   med_kb  med_ratio
enh_dist                                   
(1296.999, 4489.0]   13   2.7720   0.853510
(4489.0, 19723.0]    12   8.5720   0.705997
(19723.0, 27414.0]   12  23.7165   0.230058
(27414.0, 105832.0]  12  65.5220   0.146664
  shortfall worsens 5.82x from nearest quartile to farthest
==============================================================================
Gasperini / Borzoi 4-fold ens
  rows=417  usable=417
  distance kb: min=1.03  median=28.1  max=261.2
  y_delta: min=0.0791 median=0.2660 max=0.9751  (<=0: 0)
  pred_delta: median=0.0531  wrong sign (<=0 while y>0): 38 of 417
  --- positive-both subset n=379 (ratio defined)
  ratio pred/meas: median=0.221  (so model predicts ~4.5x too small)
  logratio vs log10(dist): Spearman=-0.231 p=5.7e-06 | Pearson=-0.257 p=4e-07
  slope=-0.638 per decade of distance (p=4e-07) -> ratio x0.53 per 10x distance
                      n    med_kb  med_ratio
enh_dist                                    
(1029.999, 8283.5]   95    3.5130   0.224255
(8283.5, 26023.0]    95   15.9750   0.285427
(26023.0, 67343.5]   94   45.0025   0.267563
(67343.5, 259220.0]  95  106.6430   0.097703
  shortfall worsens 2.30x from nearest quartile to farthest
==============================================================================
Gasperini / AlphaGenome
  rows=438  usable=438
  distance kb: min=1.03  median=32.1  max=505.1
  y_delta: min=0.0791 median=0.2626 max=0.9751  (<=0: 0)
  pred_delta: median=0.1021  wrong sign (<=0 while y>0): 44 of 438
  --- positive-both subset n=394 (ratio defined)
  ratio pred/meas: median=0.421  (so model predicts ~2.4x too small)
  logratio vs log10(dist): Spearman=-0.248 p=5.9e-07 | Pearson=-0.356 p=3e-13
  slope=-0.978 per decade of distance (p=3e-13) -> ratio x0.38 per 10x distance
                       n    med_kb  med_ratio
enh_dist                                     
(1029.999, 8969.25]   99    3.6640   0.463468
(8969.25, 29461.0]    98   17.1985   0.548113
(29461.0, 73858.25]   98   49.7710   0.436477
(73858.25, 505081.0]  99  133.0670   0.160318
  shortfall worsens 2.89x from nearest quartile to farthest
==============================================================================
Gasperini / AlphaGenome2
  rows=438  usable=438
  distance kb: min=1.03  median=32.1  max=505.1
  y_delta: min=0.0791 median=0.2626 max=0.9751  (<=0: 0)
  pred_delta: median=0.1828  wrong sign (<=0 while y>0): 52 of 438
  --- positive-both subset n=386 (ratio defined)
  ratio pred/meas: median=0.854  (so model predicts ~1.2x too small)
  logratio vs log10(dist): Spearman=-0.169 p=0.00084 | Pearson=-0.285 p=1.2e-08
  slope=-0.699 per decade of distance (p=1.2e-08) -> ratio x0.50 per 10x distance
                      n   med_kb  med_ratio
enh_dist                                   
(1029.999, 7760.0]   97    3.513   0.889860
(7760.0, 26721.0]    96   16.002   0.910417
(26721.0, 68633.5]   96   44.946   0.945437
(68633.5, 504085.0]  97  116.053   0.515732
  shortfall worsens 1.73x from nearest quartile to farthest
```

## Script (original, 6 Dec)
```python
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
```
