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
from scipy import stats
R=_RESULTS; rng=np.random.default_rng(20261206)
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
