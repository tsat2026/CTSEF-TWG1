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
P={"Borzoi":{"Fulco":"test_Fulco_borzoi/Fulco_Borzoi_base_flashzoi_rna_ensemble_results.csv",
             "Gasperini":"test_Gasperini_borzoi/Gasperini_Borzoi_base_flashzoi_rna_ensemble_results.csv"},
   "AlphaGenome2":{"Fulco":"test_Fulco_alphagenome/Fulco_AlphaGenome2_api_rna_seq_results.csv",
             "Gasperini":"test_Gasperini_alphagenome/Gasperini_AlphaGenome2_api_rna_seq_results.csv"}}
def load(s,m):
    d=pd.read_csv(R+P[m][s]).dropna(subset=["enh_dist","y_delta","pred_delta"])
    d=d[(d.y_delta>0)&(d.pred_delta>0)&(d.enh_dist>0)].copy()
    d["ld"]=np.log10(d.enh_dist); d["lr"]=np.log(d.pred_delta)-np.log(d.y_delta); return d
def iso_fit(ld,lr):
    i=IsotonicRegression(increasing=False,out_of_bounds="clip"); i.fit(ld,lr); return i
def mace(c,m): return float(np.mean(np.abs(np.log2(c/m))))

for model in ["Borzoi","AlphaGenome2"]:
    tr=load("Gasperini",model); te=load("Fulco",model)
    raw=te.pred_delta.values; meas=te.y_delta.values
    iso=iso_fit(tr.ld.values,tr.lr.values)
    f_te=iso.predict(te.ld.values)
    # FIX: baseline uses the MEAN of lr, matching what isotonic fits (conditional means)
    gm=float(np.mean(tr.lr))
    c_glob=raw*np.exp(-gm)
    c_dist=raw*np.exp(-f_te)
    # shape-only: remove the fitted mean level, let the held-out set keep its own level
    f_c=f_te-float(np.mean(iso.predict(tr.ld.values)))
    lvl=float(np.mean(np.log(raw)-np.log(meas)))          # held-out's own global level
    c_shape=raw*np.exp(-f_c-lvl); c_lvlonly=raw*np.exp(-lvl)
    print("="*88); print(f"MODEL {model}   fit n={len(tr)} (Gasperini)   test n={len(te)} (Fulco, >70kb: {(te.enh_dist>70000).sum()})")
    rows=[("raw",raw),("global rescale (mean-matched) [BASELINE]",c_glob),("distance correction",c_dist),
          ("--- level given to held-out set ---",None),("level only [BASELINE2]",c_lvlonly),("level + distance SHAPE",c_shape)]
    out=[]
    for lbl,v in rows:
        if v is None: out.append(dict(variant=lbl,MACE="",med_ratio="",spearman="")); continue
        out.append(dict(variant=lbl,MACE=round(mace(v,meas),4),med_ratio=round(float(np.median(v/meas)),3),
                        spearman=round(float(stats.spearmanr(v,meas).statistic),4)))
    print(pd.DataFrame(out).to_string(index=False))
    def boot(a,b,n=4000):
        N=len(meas); d=[]
        for _ in range(n):
            i=rng.integers(0,N,N); d.append(mace(a[i],meas[i])-mace(b[i],meas[i]))
        return mace(a,meas)-mace(b,meas), *np.percentile(d,[2.5,97.5])
    for lbl,a,b in [("distance vs global",c_dist,c_glob),("shape vs level-only",c_shape,c_lvlonly)]:
        d0,lo,hi=boot(a,b)
        v="BEATS" if hi<0 else ("WORSE" if lo>0 else "INCONCLUSIVE")
        print(f"  ENDPOINT {lbl:22s} dMACE {d0:+.4f}  95% [{lo:+.4f},{hi:+.4f}]  -> {v}")
    for lbl,bl,use_shape in [("distance",c_glob,False),("shape",c_lvlonly,True)]:
        sh=[]
        for _ in range(300):
            ldp=rng.permutation(tr.ld.values); i2=iso_fit(ldp,tr.lr.values); p=i2.predict(te.ld.values)
            if use_shape: cs=raw*np.exp(-(p-float(np.mean(i2.predict(ldp))))-lvl)
            else: cs=raw*np.exp(-p)
            sh.append(mace(cs,meas)-mace(bl,meas))
        lo,hi=np.percentile(sh,[2.5,97.5])
        print(f"  SHUFFLE  {lbl:22s} dMACE median {np.median(sh):+.4f} 95% [{lo:+.4f},{hi:+.4f}] -> {'OK (spans 0)' if lo<0<hi else 'FAILS'}")
    te2=te.assign(band=pd.cut(te.enh_dist,[0,10e3,30e3,70e3,1e9],labels=["<10kb","10-30","30-70",">70kb"]))
    pos={ix:k for k,ix in enumerate(te.index)}
    o=[]
    for b,s in te2.groupby("band",observed=True):
        k=[pos[i] for i in s.index]
        o.append(dict(band=b,n=len(k),raw=round(float(np.median(raw[k]/meas[k])),3),
                      level_only=round(float(np.median(c_lvlonly[k]/meas[k])),3),
                      level_plus_shape=round(float(np.median(c_shape[k]/meas[k])),3)))
    print("  median ratio by band (1.00 = perfect):"); print(pd.DataFrame(o).to_string(index=False))
