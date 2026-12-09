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
from sklearn.isotonic import IsotonicRegression
from scipy import stats
R=_RESULTS; rng=np.random.default_rng(7)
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
