import numpy as np, pandas as pd, os, sys
ROOT=sys.argv[1]
SCREENS=["GM12878","HCT116","Jurkat","K562_DC_TAP","Klann","Reilly","Xie"]
ALPHA=0.10
def load(root):
    fr=[]
    for s in SCREENS:
        d=pd.read_csv(os.path.join(root,"BLIND","RESULTS",s,
            "Morris_AlphaGenome2_api_rna_seq_results.csv")); d["screen"]=s; fr.append(d)
    r=pd.concat(fr,ignore_index=True); r=r[r["gene_name"]!="PTGER4"]
    r=r[np.sign(r["y_delta"])==np.sign(r["pred_delta"])]
    return r.dropna(subset=["y_delta","pred_delta","enh_dist"]).copy()
def cq(res,alpha=ALPHA):
    n=len(res); lvl=np.ceil((n+1)*(1-alpha))/n
    return (np.inf if lvl>1 else np.quantile(res,lvl,method="higher"))

df=load(ROOT)
fit=pd.read_csv(os.path.join(ROOT,"DATA","seq2func_crispri_eval","results",
    "test_Gasperini_alphagenome","Gasperini_AlphaGenome2_api_rna_seq_results.csv"))
fit=fit.dropna(subset=["y_delta","pred_delta","enh_dist"])
fit=fit[np.sign(fit["y_delta"])==np.sign(fit["pred_delta"])]
qf=cq(np.abs(fit["y_delta"].to_numpy()-fit["pred_delta"].to_numpy()))
df["abs_err"]=np.abs(df["y_delta"]-df["pred_delta"])
df["inside"]=df["abs_err"]<=qf
df["ratio"]=df["pred_delta"]/df["y_delta"]

print("="*66); print("COVERAGE BY SIZE OF THE MEASURED EFFECT"); print("="*66)
df["bin"]=pd.cut(df["y_delta"],[0,.1,.2,.4,.6,10],
                 labels=["0-10%","10-20%","20-40%","40-60%",">60%"])
g=df.groupby("bin",observed=True).agg(n=("inside","size"),cov=("inside","mean"),
        med_ratio=("ratio","median"))
print(g.to_string(float_format=lambda x:f"{x:8.3f}"))
print()
print("median pred/measured ratio overall :",f"{df['ratio'].median():.3f}")
print("   (1.0 = calibrated, <1 = model under-predicts)")

print(); print("="*66); print("THE MISSES — every pair outside the Gasperini interval"); print("="*66)
m=df[~df["inside"]].sort_values("y_delta",ascending=False)
print(m[["screen","gene_name","enh_dist","y_delta","pred_delta","abs_err"]]
      .to_string(index=False,float_format=lambda x:f"{x:9.4f}"))
print(f"\n{len(m)} misses of {len(df)}")
print("misses by screen:"); print(m.groupby("screen").size().to_string())

print(); print("="*66); print("IS IT REILLY, OR IS IT BIG EFFECTS?"); print("="*66)
noR=df[df["screen"]!="Reilly"]
print(f"excluding Reilly      : n={len(noR):>3}  transfer coverage {noR['inside'].mean():.4f}")
big=df[df["y_delta"]>0.4]
print(f"measured effect >40%  : n={len(big):>3}  transfer coverage {big['inside'].mean():.4f}")
bigR=big[big["screen"]!="Reilly"]
print(f"  same, minus Reilly  : n={len(bigR):>3}  transfer coverage {bigR['inside'].mean():.4f}")
sml=df[df["y_delta"]<=0.4]
print(f"measured effect <=40% : n={len(sml):>3}  transfer coverage {sml['inside'].mean():.4f}")

print(); print("="*66); print("GLOBIN PAIRS ANYWHERE IN THE BLIND SET"); print("="*66)
gl=df[df["gene_name"].str.contains("HB",na=False)]
print(gl[["screen","gene_name","enh_dist","y_delta","pred_delta","inside"]]
      .to_string(index=False,float_format=lambda x:f"{x:9.4f}") if len(gl)
      else "none")
