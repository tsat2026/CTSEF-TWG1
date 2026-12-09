# H2 transfer test, first run (RECOVERED)

RECOVERED 2026-12-08. Original computed 2026-12-06 (Tarun-Comp-4). Rebuilt the same way from the 8 Dec rerun.
Source: github.com/Al-Murphy/seq2func_crispri_eval @ 3628b60 (published predictions; no model run).

## Result
```
H2 TRANSFER TEST  -- fit on Gasperini, freeze, apply unchanged to Fulco
Estimator: UNCONSTRAINED linear fit of log(pred/meas) on log10(distance).
Isotonic was rejected: its monotone constraint survives a label shuffle (see note).
Metric: MACE = mean |log2(corrected/measured)|, 0 = perfect. Baseline = single global multiplier.

======================================================================================
MODEL Borzoi
  fit set  Gasperini n=379  1.0-259 kb
  test set Fulco     n=46  1.3-106 kb, 3 pairs >70kb
  FROZEN correction: multiply by exp(-(+1.076 -0.638*log10 d))  -> x2.81 at 2kb, x8.30 at 100kb

                  variant   MACE  median_ratio  spearman
                      raw 2.9886         0.174    0.4679
global rescale [BASELINE] 1.5467         0.955    0.4679
      distance correction 1.3621         0.796    0.4485

  PRIMARY ENDPOINT dMACE -0.1846  95% CI [-0.3250,-0.0391]  -> BEATS baseline
  SHUFFLE CONTROL  dMACE median +0.0003  95% [-0.0896,+0.1060]  -> VALID (spans 0)
  H3 RANKING  Spearman raw 0.4679 -> corrected 0.4485  (change -0.0194)
  SHAPE TRANSFER  Gasperini slope -0.638  vs  Fulco slope -1.424
    difference -0.785 +/- 0.318  z=-2.47  p=0.0135  -> SHAPES DIFFER

  median ratio by band on the held-out set (1.00 = perfect):
 band  n   raw  baseline  corrected
<10kb 20 0.349     1.917      1.272
10-30 17 0.152     0.834      0.839
30-70  6 0.040     0.219      0.270
>70kb  3 0.016     0.086      0.122
======================================================================================
MODEL AlphaGenome2
  fit set  Gasperini n=386  1.0-504 kb
  test set Fulco     n=49  1.3-106 kb, 6 pairs >70kb
  FROZEN correction: multiply by exp(-(+2.397 -0.699*log10 d))  -> x0.92 at 2kb, x3.00 at 100kb

                  variant   MACE  median_ratio  spearman
                      raw 1.6024         0.515    0.6486
global rescale [BASELINE] 1.3079         0.997    0.6486
      distance correction 1.1504         0.694    0.6258

  PRIMARY ENDPOINT dMACE -0.1575  95% CI [-0.3012,-0.0117]  -> BEATS baseline
  SHUFFLE CONTROL  dMACE median -0.0037  95% [-0.0812,+0.1330]  -> VALID (spans 0)
  H3 RANKING  Spearman raw 0.6486 -> corrected 0.6258  (change -0.0228)
  SHAPE TRANSFER  Gasperini slope -0.699  vs  Fulco slope -1.237
    difference -0.538 +/- 0.264  z=-2.04  p=0.0413  -> SHAPES DIFFER

  median ratio by band on the held-out set (1.00 = perfect):
 band  n   raw  baseline  corrected
<10kb 20 0.743     1.440      0.938
10-30 17 0.329     0.638      0.668
30-70  6 0.192     0.371      0.455
>70kb  6 0.147     0.284      0.442
```

## Why isotonic regression was rejected
```
DIAGNOSIS: does the monotone constraint survive a label shuffle?

====================================================================================
Borzoi
  isotonic (monotone-constrained)
    fitted span of log-correction: REAL 0.773  |  SHUFFLED median 0.550
    real dMACE vs global -0.0497   shuffle dMACE median -0.0525 95%[-0.1338,+0.0000] -> CONTROL FAILS
  linear (unconstrained)
    fitted span of log-correction: REAL 1.221  |  SHUFFLED median 0.187
    real dMACE vs global -0.1846   shuffle dMACE median +0.0088 95%[-0.0921,+0.1262] -> control OK
  SHAPE COMPARISON  slope of log(pred/meas) on log10(distance):
    Gasperini -0.638 (p=4e-07, n=379)   Fulco -1.424 (p=2e-05, n=46)
    difference -0.785 +/- 0.318  z=-2.47  p=0.0135
====================================================================================
AlphaGenome2
  isotonic (monotone-constrained)
    fitted span of log-correction: REAL 0.708  |  SHUFFLED median 0.593
    real dMACE vs global -0.0158   shuffle dMACE median -0.0421 95%[-0.1052,+0.0003] -> control OK
  linear (unconstrained)
    fitted span of log-correction: REAL 1.337  |  SHUFFLED median 0.169
    real dMACE vs global -0.1575   shuffle dMACE median -0.0019 95%[-0.0785,+0.1097] -> control OK
  SHAPE COMPARISON  slope of log(pred/meas) on log10(distance):
    Gasperini -0.699 (p=1e-08, n=386)   Fulco -1.237 (p=3e-06, n=49)
    difference -0.538 +/- 0.264  z=-2.04  p=0.0413
```

## Scripts (original, 6 Dec)
### h2final.py
```python
import pandas as pd, numpy as np
from scipy import stats
R="/home/claude/data/seq2func/results/"; rng=np.random.default_rng(20261206)
P={"Borzoi":("test_Gasperini_borzoi/Gasperini_Borzoi_base_flashzoi_rna_ensemble_results.csv",
             "test_Fulco_borzoi/Fulco_Borzoi_base_flashzoi_rna_ensemble_results.csv"),
   "AlphaGenome2":("test_Gasperini_alphagenome/Gasperini_AlphaGenome2_api_rna_seq_results.csv",
             "test_Fulco_alphagenome/Fulco_AlphaGenome2_api_rna_seq_results.csv")}
def load(p):
    d=pd.read_csv(R+p).dropna(subset=["enh_dist","y_delta","pred_delta"])
    d=d[(d.y_delta>0)&(d.pred_delta>0)&(d.enh_dist>0)].copy()
    d["ld"]=np.log10(d.enh_dist); d["lr"]=np.log(d.pred_delta)-np.log(d.y_delta); return d
def mace(c,m): return float(np.mean(np.abs(np.log2(c/m))))
print("H2 TRANSFER TEST  -- fit on Gasperini, freeze, apply unchanged to Fulco")
print("Estimator: UNCONSTRAINED linear fit of log(pred/meas) on log10(distance).")
print("Isotonic was rejected: its monotone constraint survives a label shuffle (see note).")
print("Metric: MACE = mean |log2(corrected/measured)|, 0 = perfect. Baseline = single global multiplier.\n")
for model,(gp,fp) in P.items():
    tr=load(gp); te=load(fp); raw=te.pred_delta.values; meas=te.y_delta.values
    s=stats.linregress(tr.ld,tr.lr)                       # FIT, then FREEZE
    corr=lambda ld: np.exp(-(s.intercept+s.slope*ld))
    c_dist=raw*corr(te.ld.values); c_glob=raw*np.exp(-float(np.mean(tr.lr)))
    print("="*86); print(f"MODEL {model}")
    print(f"  fit set  Gasperini n={len(tr)}  {10**tr.ld.min()/1e3:.1f}-{10**tr.ld.max()/1e3:.0f} kb")
    print(f"  test set Fulco     n={len(te)}  {10**te.ld.min()/1e3:.1f}-{10**te.ld.max()/1e3:.0f} kb, {(te.enh_dist>70000).sum()} pairs >70kb")
    print(f"  FROZEN correction: multiply by exp(-({s.intercept:+.3f} {s.slope:+.3f}*log10 d))  -> x{corr(np.log10(2e3)):.2f} at 2kb, x{corr(np.log10(1e5)):.2f} at 100kb")
    t=[]
    for lbl,v in [("raw",raw),("global rescale [BASELINE]",c_glob),("distance correction",c_dist)]:
        t.append(dict(variant=lbl,MACE=round(mace(v,meas),4),median_ratio=round(float(np.median(v/meas)),3),
                      spearman=round(float(stats.spearmanr(v,meas).statistic),4)))
    print(); print(pd.DataFrame(t).to_string(index=False))
    N=len(te); d0=mace(c_dist,meas)-mace(c_glob,meas)
    b=[mace(c_dist[i],meas[i])-mace(c_glob[i],meas[i]) for i in (rng.integers(0,N,N) for _ in range(4000))]
    lo,hi=np.percentile(b,[2.5,97.5])
    print(f"\n  PRIMARY ENDPOINT dMACE {d0:+.4f}  95% CI [{lo:+.4f},{hi:+.4f}]  -> {'BEATS baseline' if hi<0 else ('WORSE' if lo>0 else 'INCONCLUSIVE')}")
    sh=[]
    for _ in range(1000):
        sp=stats.linregress(rng.permutation(tr.ld.values),tr.lr.values)
        sh.append(mace(raw*np.exp(-(sp.intercept+sp.slope*te.ld.values)),meas)-mace(c_glob,meas))
    slo,shi=np.percentile(sh,[2.5,97.5])
    print(f"  SHUFFLE CONTROL  dMACE median {np.median(sh):+.4f}  95% [{slo:+.4f},{shi:+.4f}]  -> {'VALID (spans 0)' if slo<0<shi else 'FAILS'}")
    print(f"  H3 RANKING  Spearman raw {stats.spearmanr(raw,meas).statistic:.4f} -> corrected {stats.spearmanr(c_dist,meas).statistic:.4f}  (change {stats.spearmanr(c_dist,meas).statistic-stats.spearmanr(raw,meas).statistic:+.4f})")
    sf=stats.linregress(te.ld,te.lr); se=np.hypot(s.stderr,sf.stderr); z=(sf.slope-s.slope)/se
    print(f"  SHAPE TRANSFER  Gasperini slope {s.slope:+.3f}  vs  Fulco slope {sf.slope:+.3f}")
    print(f"    difference {sf.slope-s.slope:+.3f} +/- {se:.3f}  z={z:+.2f}  p={2*stats.norm.sf(abs(z)):.3g}  -> {'SHAPES DIFFER' if 2*stats.norm.sf(abs(z))<0.05 else 'no detected difference'}")
    te2=te.assign(band=pd.cut(te.enh_dist,[0,10e3,30e3,70e3,1e9],labels=["<10kb","10-30","30-70",">70kb"]))
    pos={ix:k for k,ix in enumerate(te.index)}; o=[]
    for bb,sub in te2.groupby("band",observed=True):
        k=[pos[i] for i in sub.index]
        o.append(dict(band=bb,n=len(k),raw=round(float(np.median(raw[k]/meas[k])),3),
            baseline=round(float(np.median(c_glob[k]/meas[k])),3),corrected=round(float(np.median(c_dist[k]/meas[k])),3)))
    print("\n  median ratio by band on the held-out set (1.00 = perfect):"); print(pd.DataFrame(o).to_string(index=False))
```
### h2c.py (control diagnosis)
```python
import pandas as pd, numpy as np
from sklearn.isotonic import IsotonicRegression
from scipy import stats
R="/home/claude/data/seq2func/results/"; rng=np.random.default_rng(7)
P={"Borzoi":("test_Gasperini_borzoi/Gasperini_Borzoi_base_flashzoi_rna_ensemble_results.csv",
             "test_Fulco_borzoi/Fulco_Borzoi_base_flashzoi_rna_ensemble_results.csv"),
   "AlphaGenome2":("test_Gasperini_alphagenome/Gasperini_AlphaGenome2_api_rna_seq_results.csv",
             "test_Fulco_alphagenome/Fulco_AlphaGenome2_api_rna_seq_results.csv")}
def load(p):
    d=pd.read_csv(R+p).dropna(subset=["enh_dist","y_delta","pred_delta"])
    d=d[(d.y_delta>0)&(d.pred_delta>0)&(d.enh_dist>0)].copy()
    d["ld"]=np.log10(d.enh_dist); d["lr"]=np.log(d.pred_delta)-np.log(d.y_delta); return d
def mace(c,m): return float(np.mean(np.abs(np.log2(c/m))))

print("DIAGNOSIS: does the monotone constraint survive a label shuffle?\n")
for model,(gp,fp) in P.items():
    tr=load(gp); te=load(fp); raw=te.pred_delta.values; meas=te.y_delta.values
    gm=float(np.mean(tr.lr)); c_glob=raw*np.exp(-gm)
    print("="*84); print(f"{model}")
    # how steep is the fit on REAL vs SHUFFLED distances, for each estimator?
    for est in ["isotonic (monotone-constrained)","linear (unconstrained)"]:
        def fit_pred(ld,lr,ld_out):
            if est.startswith("iso"):
                i=IsotonicRegression(increasing=False,out_of_bounds="clip"); i.fit(ld,lr); return i.predict(ld_out)
            s=stats.linregress(ld,lr); return s.intercept+s.slope*ld_out
        real=fit_pred(tr.ld.values,tr.lr.values,te.ld.values)
        span_real=real.max()-real.min()
        spans=[];dm=[]
        for _ in range(300):
            ldp=rng.permutation(tr.ld.values); p=fit_pred(ldp,tr.lr.values,te.ld.values)
            spans.append(p.max()-p.min()); dm.append(mace(raw*np.exp(-p),meas)-mace(c_glob,meas))
        lo,hi=np.percentile(dm,[2.5,97.5])
        print(f"  {est}")
        print(f"    fitted span of log-correction: REAL {span_real:.3f}  |  SHUFFLED median {np.median(spans):.3f}")
        d0=mace(raw*np.exp(-real),meas)-mace(c_glob,meas)
        print(f"    real dMACE vs global {d0:+.4f}   shuffle dMACE median {np.median(dm):+.4f} 95%[{lo:+.4f},{hi:+.4f}] -> {'control OK' if lo<0<hi else 'CONTROL FAILS'}")
    # do the two screens even have the same shape?
    s_g=stats.linregress(tr.ld,tr.lr); s_f=stats.linregress(te.ld,te.lr)
    print(f"  SHAPE COMPARISON  slope of log(pred/meas) on log10(distance):")
    print(f"    Gasperini {s_g.slope:+.3f} (p={s_g.pvalue:.1g}, n={len(tr)})   Fulco {s_f.slope:+.3f} (p={s_f.pvalue:.1g}, n={len(te)})")
    se=np.hypot(s_g.stderr,s_f.stderr); z=(s_f.slope-s_g.slope)/se
    print(f"    difference {s_f.slope-s_g.slope:+.3f} +/- {se:.3f}  z={z:+.2f}  p={2*stats.norm.sf(abs(z)):.3g}")
```
