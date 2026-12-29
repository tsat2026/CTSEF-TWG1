import numpy as np, pandas as pd, os, sys
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import cross_val_score

ROOT    = sys.argv[1]
SCREENS = ["GM12878","HCT116","Jurkat","K562_DC_TAP","Klann","Reilly","Xie"]
ALPHA, SEED = 0.10, 20261229

def load(root):
    fr=[]
    for s in SCREENS:
        d=pd.read_csv(os.path.join(root,"BLIND","RESULTS",s,
            "Morris_AlphaGenome2_api_rna_seq_results.csv")); d["screen"]=s; fr.append(d)
    r=pd.concat(fr,ignore_index=True)
    r=r[r["gene_name"]!="PTGER4"]
    r=r[np.sign(r["y_delta"])==np.sign(r["pred_delta"])]
    return r.dropna(subset=["y_delta","pred_delta","enh_dist"]).copy()

def cq(resid, alpha=ALPHA):
    n=len(resid); lvl=np.ceil((n+1)*(1-alpha))/n
    return (np.inf if lvl>1 else np.quantile(resid,lvl,method="higher"))

def wq(vals,w,level):
    o=np.argsort(vals); v,cw=vals[o],np.cumsum(w[o])
    j=np.searchsorted(cw,level)
    return v[min(j,len(v)-1)]

df=load(ROOT)
fit=pd.read_csv(os.path.join(ROOT,"DATA","seq2func_crispri_eval","results",
    "test_Gasperini_alphagenome","Gasperini_AlphaGenome2_api_rna_seq_results.csv"))
fit=fit.dropna(subset=["y_delta","pred_delta","enh_dist"])
fit=fit[np.sign(fit["y_delta"])==np.sign(fit["pred_delta"])]

res_f=np.abs(fit["y_delta"].to_numpy()-fit["pred_delta"].to_numpy())
qf=cq(res_f)
ya,pa=df["y_delta"].to_numpy(),df["pred_delta"].to_numpy()
err=np.abs(ya-pa)

print("="*66); print("IS IT COVARIATE SHIFT? (reweight Gasperini -> blind)"); print("="*66)

F=["enh_dist"]
X=np.vstack([fit[F].to_numpy(),df[F].to_numpy()])
z=np.r_[np.zeros(len(fit)),np.ones(len(df))]
clf=make_pipeline(StandardScaler(),LogisticRegression(max_iter=5000))
auc=cross_val_score(clf,X,z,cv=5,scoring="roc_auc").mean()
clf.fit(X,z)
p=clf.predict_proba(fit[F].to_numpy())[:,1]
w=p/np.clip(1-p,1e-9,None); w=w/w.sum()
ess=1/np.sum(w**2)
qw=wq(res_f,w,1-ALPHA)

print(f"shift classifier AUC (5-fold, distance only) : {auc:.4f}")
print(f"   0.50 = no detectable shift, 1.0 = fully separable")
print(f"effective sample size after weighting        : {ess:.1f} of {len(fit)}")
print()
print(f"qhat unweighted (Gasperini)   : {qf:.4f}  -> coverage {(err<=qf).mean():.4f}")
print(f"qhat reweighted to blind      : {qw:.4f}  -> coverage {(err<=qw).mean():.4f}")
print(f"qhat fitted on blind itself   : {cq(err):.4f}  (the honest width)")

print()
print("="*66); print("DISTANCE-STRATIFIED COVERAGE (Gasperini-calibrated)"); print("="*66)
near=df["enh_dist"]<=70000
print(f"   within 70 kb : n={near.sum():>3}   coverage {(err[near.to_numpy()]<=qf).mean():.4f}")
print(f"   beyond 70 kb : n={(~near).sum():>3}   coverage {(err[~near.to_numpy()]<=qf).mean():.4f}")

print()
print("="*66); print("WELL-POWERED SCREENS ONLY (n >= 15)"); print("="*66)
big=df[df["screen"].isin(["Xie","HCT116","Klann"])]
eb=np.abs(big["y_delta"].to_numpy()-big["pred_delta"].to_numpy())
print(f"   n = {len(big)}   transfer coverage = {(eb<=qf).mean():.4f}")
small=df[~df["screen"].isin(["Xie","HCT116","Klann"])]
es=np.abs(small["y_delta"].to_numpy()-small["pred_delta"].to_numpy())
print(f"   n = {len(small)}   (small screens)  = {(es<=qf).mean():.4f}")

print()
print("="*66); print("THE REILLY OUTLIER"); print("="*66)
rl=df[df["screen"]=="Reilly"][["gene_name","enh_dist","y_delta","pred_delta"]].copy()
rl["abs_err"]=np.abs(rl["y_delta"]-rl["pred_delta"])
rl["inside"]=rl["abs_err"]<=qf
print(rl.to_string(index=False,float_format=lambda x:f"{x:9.4f}"))
