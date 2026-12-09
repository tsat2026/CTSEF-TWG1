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
R=_RESULTS
rng=np.random.default_rng(20261206)

def load(screen,model):
    p={"Borzoi":{"Fulco":"test_Fulco_borzoi/Fulco_Borzoi_base_flashzoi_rna_ensemble_results.csv",
                 "Gasperini":"test_Gasperini_borzoi/Gasperini_Borzoi_base_flashzoi_rna_ensemble_results.csv"},
       "AlphaGenome2":{"Fulco":"test_Fulco_alphagenome/Fulco_AlphaGenome2_api_rna_seq_results.csv",
                 "Gasperini":"test_Gasperini_alphagenome/Gasperini_AlphaGenome2_api_rna_seq_results.csv"}}[model][screen]
    d=pd.read_csv(R+p).dropna(subset=["enh_dist","y_delta","pred_delta"])
    d=d[(d.y_delta>0)&(d.pred_delta>0)&(d.enh_dist>0)].copy()
    d["ld"]=np.log10(d.enh_dist); d["lr"]=np.log(d.pred_delta)-np.log(d.y_delta)
    return d

def fit_iso(tr):
    iso=IsotonicRegression(increasing=False,out_of_bounds="clip")
    iso.fit(tr.ld.values,tr.lr.values); return iso

def mace(corr,meas):           # mean |log2(corrected/measured)| : 0 = perfect
    return float(np.mean(np.abs(np.log2(corr/meas))))

def report(model):
    tr=load("Gasperini",model); te=load("Fulco",model)
    print("="*86); print(f"MODEL: {model}")
    print(f"  FIT   on Gasperini n={len(tr)}  distance {10**tr.ld.min()/1e3:.1f}-{10**tr.ld.max()/1e3:.0f} kb")
    print(f"  TEST  on Fulco     n={len(te)}  distance {10**te.ld.min()/1e3:.1f}-{10**te.ld.max()/1e3:.0f} kb")
    print(f"        Fulco pairs >70kb: {(te.enh_dist>70000).sum()}")
    iso=fit_iso(tr)
    g=float(np.exp(-np.median(tr.lr)))                      # global rescale factor from fit set
    raw=te.pred_delta.values; meas=te.y_delta.values
    c_dist=raw*np.exp(-iso.predict(te.ld.values))
    c_glob=raw*g
    print(f"\n  global rescale factor learned on Gasperini: x{g:.2f}")
    print(f"  distance correction range on Fulco: x{np.exp(-iso.predict(te.ld.values)).min():.2f} to x{np.exp(-iso.predict(te.ld.values)).max():.2f}")
    rows=[]
    for lbl,v in [("raw (no correction)",raw),("global rescale  [BASELINE]",c_glob),("distance correction",c_dist)]:
        sl=stats.linregress(v,meas).slope
        rows.append(dict(variant=lbl,MACE_log2=round(mace(v,meas),4),
                         median_ratio=round(float(np.median(v/meas)),3),
                         slope_meas_on_pred=round(sl,3),
                         spearman=round(float(stats.spearmanr(v,meas).statistic),4)))
    print(); print(pd.DataFrame(rows).to_string(index=False))
    # primary endpoint: MACE(distance) - MACE(global), bootstrap over Fulco pairs
    n=len(te); d0=mace(c_dist,meas)-mace(c_glob,meas); bs=[]
    for _ in range(4000):
        i=rng.integers(0,n,n); bs.append(mace(c_dist[i],meas[i])-mace(c_glob[i],meas[i]))
    lo,hi=np.percentile(bs,[2.5,97.5])
    print(f"\n  PRIMARY ENDPOINT  dMACE = MACE(distance) - MACE(global) = {d0:+.4f}")
    print(f"    95% bootstrap CI [{lo:+.4f}, {hi:+.4f}]  -> {'BEATS baseline' if hi<0 else ('WORSE than baseline' if lo>0 else 'INCONCLUSIVE (CI spans 0)')}")
    # shuffle control
    sh=[]
    for _ in range(200):
        t2=tr.copy(); t2["ld"]=rng.permutation(t2.ld.values)
        cs=raw*np.exp(-fit_iso(t2).predict(te.ld.values))
        sh.append(mace(cs,meas)-mace(c_glob,meas))
    slo,shi=np.percentile(sh,[2.5,97.5])
    print(f"  SHUFFLE CONTROL   dMACE median {np.median(sh):+.4f}  95% [{slo:+.4f}, {shi:+.4f}]  -> {'control OK (spans 0)' if slo<0<shi else 'CONTROL FAILS'}")
    # per-band
    te=te.assign(band=pd.cut(te.enh_dist,[0,10e3,30e3,70e3,1e9],labels=["<10kb","10-30","30-70",">70kb"]))
    out=[]
    for b,s in te.groupby("band",observed=True):
        idx=s.index; m=meas[[te.index.get_loc(i) for i in idx]]
        out.append(dict(band=b,n=len(s),
            raw=round(float(np.median(raw[[te.index.get_loc(i) for i in idx]]/m)),3),
            global_=round(float(np.median(c_glob[[te.index.get_loc(i) for i in idx]]/m)),3),
            distance=round(float(np.median(c_dist[[te.index.get_loc(i) for i in idx]]/m)),3)))
    print("\n  median ratio by band on the HELD-OUT set (1.00 = perfect):")
    print(pd.DataFrame(out).to_string(index=False))

for m in ["Borzoi","AlphaGenome2"]: report(m)
