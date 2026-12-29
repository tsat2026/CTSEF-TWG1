import numpy as np, pandas as pd, os, sys

ROOT    = sys.argv[1]
SCREENS = ["GM12878","HCT116","Jurkat","K562_DC_TAP","Klann","Reilly","Xie"]
ALPHA   = 0.10
SEED    = 20261229

def conformal_q(resid, alpha=ALPHA):
    n = len(resid)
    lvl = np.ceil((n + 1) * (1 - alpha)) / n
    if lvl > 1.0:
        return np.inf, n, lvl
    return np.quantile(resid, lvl, method="higher"), n, lvl

frames = []
for s in SCREENS:
    p = os.path.join(ROOT, "BLIND", "RESULTS", s,
                     "Morris_AlphaGenome2_api_rna_seq_results.csv")
    d = pd.read_csv(p); d["screen"] = s; frames.append(d)
raw = pd.concat(frames, ignore_index=True)

print("="*66)
print("COUNT RECONCILIATION")
print("="*66)
print(f"rows on disk                     : {len(raw)}")
reg = raw[raw["gene_name"] != "PTGER4"].copy()
print(f"after PTGER4 removed (registered): {len(reg)}")
same = np.sign(reg["y_delta"]) == np.sign(reg["pred_delta"])
print(f"wrong-sign rows dropped          : {(~same).sum()}")
df = reg[same].dropna(subset=["y_delta","pred_delta","enh_dist"]).copy()
print(f"scored                           : {len(df)}")

print()
print("per-screen scored pairs:")
sz = df.groupby("screen").size().sort_values(ascending=False)
for k, v in sz.items():
    print(f"   {k:<14} {v:>3}")

print()
print("="*66)
print("ADMISSIBILITY — is the prediction informative at all?")
print("="*66)
r  = np.corrcoef(df["y_delta"], df["pred_delta"])[0,1]
th = 1/np.sqrt(len(df)-2)
print(f"Pearson r (y_delta vs pred_delta) : {r:.4f}")
print(f"PPI++ threshold 1/sqrt(n-2)       : {th:.4f}")
print(f"second layer admissible           : {'YES' if r > th else 'NO'}")

print()
print("="*66)
print("STEP 1 — SPLIT CONFORMAL, WITHIN-SET (the control)")
print("="*66)
rng  = np.random.default_rng(SEED)
idx  = rng.permutation(len(df)); half = len(df)//2
cal, test = df.iloc[idx[:half]], df.iloc[idx[half:]]
resid = np.abs(cal["y_delta"].to_numpy() - cal["pred_delta"].to_numpy())
qhat, n, lvl = conformal_q(resid)
yt, pt = test["y_delta"].to_numpy(), test["pred_delta"].to_numpy()
inside = np.abs(yt - pt) <= qhat
print(f"calibration n = {n}  (quantile level {lvl:.4f})")
print(f"qhat                 : {qhat:.4f}")
print(f"interval width       : {2*qhat:.4f}")
print(f"coverage on held-out : {inside.mean():.4f}   (target {1-ALPHA:.2f})")
print(f"   {inside.sum()} of {len(inside)} inside")

print()
print("--- stability over 200 random splits ---")
cov, wid = [], []
for s in range(200):
    rr = np.random.default_rng(s)
    i  = rr.permutation(len(df)); h = len(df)//2
    c, t = df.iloc[i[:h]], df.iloc[i[h:]]
    rs = np.abs(c["y_delta"].to_numpy() - c["pred_delta"].to_numpy())
    q, _, _ = conformal_q(rs)
    a, b = t["y_delta"].to_numpy(), t["pred_delta"].to_numpy()
    cov.append((np.abs(a-b) <= q).mean()); wid.append(2*q)
cov, wid = np.array(cov), np.array(wid)
print(f"coverage mean : {cov.mean():.4f}")
print(f"coverage 95%  : [{np.percentile(cov,2.5):.4f}, {np.percentile(cov,97.5):.4f}]")
print(f"width    mean : {wid.mean():.4f}")

print()
print("="*66)
print("CROSS-SET — calibrate on Gasperini, test on the blind screens")
print("="*66)
fp = os.path.join(ROOT, "DATA","seq2func_crispri_eval","results",
                  "test_Gasperini_alphagenome",
                  "Gasperini_AlphaGenome2_api_rna_seq_results.csv")
fit = pd.read_csv(fp)
print(f"fitting rows on disk : {len(fit)}")
fit = fit.dropna(subset=["y_delta","pred_delta","enh_dist"])
fit = fit[np.sign(fit["y_delta"]) == np.sign(fit["pred_delta"])]
print(f"fitting scored       : {len(fit)}")

rf = np.abs(fit["y_delta"].to_numpy() - fit["pred_delta"].to_numpy())
qf, nf, lf = conformal_q(rf)
ya, pa = df["y_delta"].to_numpy(), df["pred_delta"].to_numpy()
ins = np.abs(ya - pa) <= qf
print(f"qhat from Gasperini  : {qf:.4f}   (within-blind qhat was {qhat:.4f})")
print(f"coverage on all 101  : {ins.mean():.4f}   <-- TRANSFER")
print(f"   {ins.sum()} of {len(ins)} inside")

print()
print("per-screen transfer coverage (Gasperini-calibrated):")
print(f"   {'screen':<14} {'n':>3} {'cov':>7}   {'median kb':>9}")
for s in SCREENS:
    d = df[df["screen"] == s]
    if len(d) == 0: continue
    a, b = d["y_delta"].to_numpy(), d["pred_delta"].to_numpy()
    c = (np.abs(a-b) <= qf).mean()
    flag = "" if len(d) >= 15 else "   (underpowered)"
    print(f"   {s:<14} {len(d):>3} {c:>7.3f}   {d['enh_dist'].median()/1000:>9.1f}{flag}")

print()
print("distance ranges:")
print(f"   fitting  median {fit['enh_dist'].median()/1000:7.1f} kb   "
      f"p95 {fit['enh_dist'].quantile(.95)/1000:7.1f} kb")
print(f"   blind    median {df['enh_dist'].median()/1000:7.1f} kb   "
      f"p95 {df['enh_dist'].quantile(.95)/1000:7.1f} kb")
