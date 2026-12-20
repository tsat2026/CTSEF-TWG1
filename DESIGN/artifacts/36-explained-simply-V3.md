A guide for Mr. Kyle Courtemanche · Tarun's CSEF 2027 project · 9 Dec 2026

# The AI gets the order right and the size wrong

AI models predict how strongly a DNA "switch" turns a gene on. When the switch is far from the gene, they badly underestimate it. Tarun builds a correction, then tests whether it still works on a different lab's experiment.

[Read the picture](#s0) [Step by step (30)](#steps30) [1 Problem](#s1) [2 The screens](#s2) [3 The data](#s3) [4 Hypotheses](#s4) [5 The code](#s5) [6 Results](#s6) [7 Please check](#s7)

## How to read the picture above

**White bar** (on the black band) = what the lab measured: the real answer **Rose bar** = what the AI predicted

Voice Browser voice

**About Tarun's voice:** this audio is AI-generated (Chatterbox voice clone) from Tarun's own recording, in his natural accent. It is not Tarun reading. The words are exactly the text below.

### The story of one gene and two switches

Imagine a gene sitting on a long strand of DNA. The gene's job is to make something the cell needs, and how much it makes depends on switches along the DNA. One switch sits right next to the gene. The other sits far away, more than 100,000 DNA letters down the strand. Even so, the DNA folds over so the far switch can reach across and touch the gene. That is the dashed curve in the picture.

Now a scientist asks a simple question about each switch: if I turn this switch off, how much does the gene go down?

### The white bar: the lab's answer

Scientists turn the switch off in living cells, using CRISPR, and measure how much the gene drops. That is a real measurement, the true answer. A long white bar means turning off that switch made the gene drop a lot, so the switch matters a lot.

### The rose bar: the AI's guess

The AI never touches a cell. It reads the DNA letters and predicts how much the gene would drop. If the AI were perfect, the rose bar would be exactly as long as the white bar. It isn't.

### Near switch: “AI: too small”

The rose bar is shorter than the white bar. The AI knows the switch matters but guesses too low: the right idea, the wrong size.

### Far switch: “AI: almost nothing”

The white bar is still long, because the lab says this switch really matters. But the rose bar is just a sliver. The AI thinks turning it off would do almost nothing, so it nearly misses the switch entirely.

### Why it matters, and what Tarun does

The AI always guesses too low, and the farther the switch is from the gene, the worse its guess gets. Many disease-causing DNA changes sit in switches, often far ones. If the AI says a far switch barely matters, a researcher might ignore the very change that causes the disease.

Tarun's idea is to measure how far short the AI falls at each distance, then stretch the rose bars back up by the right amount. Then he checks whether that same stretch still works on a different lab's experiment.

The bars in the top picture are a drawing to show the idea, not measured lengths. Real numbers are in section 1 (gene FTL): at 1.4 kb the lab measured a 90% drop and the AI predicted 21%; at 86.9 kb the lab measured 18% and the AI predicted 0.05%.

## The whole project, step by step

30 short steps in six groups, from "what is a switch?" to what happens next. Each step has one picture and a narration you can play. Group **E** is what we worked out this week (distance, folding, the 70 kb number). Group **F** is the new next steps.

**A** The problem

**B** The experiments and the data

**C** What we did

**D** What we found

**E** New this week: distance, folding, honesty

**F** Next steps

A · The problem

Step 1 of 30

### A gene and its switches

Every cell carries DNA, a very long string of letters. Some stretches are genes, recipes for things the cell needs. Other stretches are switches, called enhancers. A switch makes nothing itself. It turns a gene up. Some switches sit right next to their gene. Others sit tens or hundreds of thousands of letters away.

Narration uses your browser's built-in voice. Keys: ← → to move, space to play or pause.

## 1 · The problem, in plain words

Genes are switched on by stretches of DNA called **enhancers**. Think of them as dimmer switches. A switch can sit far from the gene it controls, sometimes hundreds of thousands of DNA letters away. The DNA folds so the two touch.

New AI models (Borzoi, AlphaGenome) read the DNA letters and predict: *if we turn this switch off, how much does the gene drop?*

**What's wrong:** the AI usually picks the right switches as "more important" or "less important" (the **order**). But its **size** is far too small, and the farther the switch, the worse it gets.

**Why it matters:** most DNA differences linked to disease sit in switches, not in genes. To decide whether one is worth a doctor's attention, you need to know *how much* it matters, not just its rank.

**What's new:** published papers measured this error. None corrected it, or tested whether a correction works on another lab's data. That's Tarun's project.

### Three real rows from the data file

Gene FTL, Fulco screen, Borzoi model. "Drop" means how much the gene went down when the switch was turned off.

1.4 kb away

lab 90.1%

AI 20.5%

2.9 kb away

lab 66.9%

AI 2.2%

86.9 kb away

lab 17.8%

AI 0.05%

Source: `DATA\seq2func_crispri_eval\results\test_Fulco_borzoi\Fulco_Borzoi_base_flashzoi_rna_ensemble_results.csv`, columns `enh_dist`, `y_delta` (lab) and `pred_delta` (AI). These are three single examples; the full pattern is in section 6.

## 2 · What a "screen" is, and what Gasperini and Fulco mean

**Gasperini** and **Fulco** are the first authors of two 2019 lab experiments. Each is called a **CRISPRi screen**, and the project uses each one's results as the "right answer" to check the AI against.

### Gasperini screen (2019)

**How it measures:** each cell gets a few random guides. Then the RNA of every gene is read in each single cell, so one experiment tests many switches at once.

**Role here:** the **training set**. The correction is learned from it, because it has the most pairs, including far ones (379 usable pairs with Borzoi, 87 beyond 70 kb).

### Fulco screen (2019)

**How it measures:** a fluorescent probe makes one gene's RNA glow. Cells are sorted by brightness, and the guides found in the dim cells show which switches matter. This method is called FlowFISH.

**Role here:** the **test set**. It's a different lab and a different method, and it is never used for learning (46 usable pairs with Borzoi, only 3 beyond 70 kb).

### Why two screens?

A correction learned from one experiment might just memorise that experiment's quirks. Learning on Gasperini, then testing unchanged on Fulco, is like studying from one teacher's practice test and sitting another teacher's exam.

NOT RE-CHECKED TODAY The method details (single-cell readout, FlowFISH sorting) are summarised from the two 2019 papers, not re-read for this page. The pair counts are MEASURED from the files.

## 3 · What data we actually have

We did **not** run any AI model and did not use raw lab files. We downloaded **published result tables**: one row per switch–gene pair, giving the lab's measured drop beside each model's predicted drop.

### One row, explained

| Column | Example | Meaning |
| --- | --- | --- |
| `gene_name` | FTL | The gene |
| `enh_loc` | chr19:48,962,248–48,962,768 | Where the switch is |
| `enh_dist` | 2,864 | Distance from switch to gene start, in DNA letters |
| `y_delta` | 0.669 | **Lab:** the gene dropped 67% |
| `pred_delta` | 0.022 | **AI:** predicted a 2.2% drop |

The AI's drop comes from two columns in the same row: `pred_wt` (gene level with the switch) and `pred_crispri_mean` (without it). Checked on the FTL 1.4 kb row: (514,184 − 408,525) / 514,184 = 0.2055, which matches `pred_delta`.

### Where each file came from

| What | From | Rows |
| --- | --- | --- |
| Gasperini, Borzoi predictions | Alan Murphy's public repo `seq2func_crispri_eval` (MIT licence), commit 3628b60 | 417 |
| Gasperini, AlphaGenome 2 | same | 438 |
| Fulco, Borzoi | same | 63 |
| Fulco, AlphaGenome 2 | same | 63 |
| Lists of all screens (used to count far pairs) | Engreitz lab benchmark `CRISPR_comparison` (MIT) | 2 files |

Every file's SHA-256 fingerprint matches the original: `DATA\SOURCE.md`.

**Rows dropped before analysis:** a ratio needs both numbers above zero. Rows where the AI predicted zero or a *rise* are left out, for example 17 of 63 on Fulco with Borzoi. That's a choice worth discussing (section 7).

## 4 · The three hypotheses, in simple terms

### H1 · The error has a pattern

The AI's shortfall isn't random. It gets worse in a steady way as the switch gets farther from the gene.

**Fails if:** the shortfall doesn't change with distance.

### H2 · The fix travels

A correction learned on Gasperini, then frozen, still improves the AI's sizes on Fulco, a different lab's experiment. It has to do better than the simplest fix: multiplying everything by one number.

**Fails if:** on Fulco it is no better than the one-number fix.

### H3 · The order is kept

Fixing the sizes doesn't scramble which switches the AI ranks as most important.

**Fails if:** the ranking against the lab gets clearly worse.

## 5 · The Python code, as a step-by-step recipe

There are two scripts that matter. **Click a step on the left.** The middle pane explains it in plain words and says what to check. The right pane shows the **complete real file** from the repo, with that step's lines highlighted in green. The full files are `analysis\scripts\h1.py` and `analysis\scripts\h2final.py`. They were written with an AI assistant (Claude) and disclosed on Form 2A, which is exactly why a human check matters.

1. **1.** Load the training and test sets
2. **2.** Learn the correction from Gasperini only
3. **3.** Freeze it and apply it to Fulco
4. **4.** The simple rival: one number for everything
5. **5.** Score all three on Fulco
6. **6.** Main test, with error bars
7. **7.** Safety check: shuffle
8. **8.** H3: is the order kept?
9. **9.** Does the steepness travel?
10. **10.** Results by distance band

h2final.py · step 1 of 10

### Load the training and test sets

Training = Gasperini. Test = Fulco. Same row filter as h1 (both drops above zero).

Real Python (shortened where marked "...")

```
tr=load(gasperini_file)   # training
te=load(fulco_file)       # test
raw=te.pred_delta; meas=te.y_delta
```

**Please check:** Make sure nothing from Fulco is used before step 6.

Highlighted in green on the right →

**The real file**

CTSEF-TWG1\\analysis\\scripts\\h2final.py

61 lines, 5,001 bytes. Byte-identical to the repo copy. Lines 1–10 are the 8 Dec path patch; the rest is the 6 Dec original.

| 1 | # --- RECOVERY PATCH (2026-12-08): the only change from the 6 Dec original is that the |
| --- | --- |
| 2 | # --- hardcoded cloud paths are now flags. Run from the project root (the folder holding DATA\\), or pass the flags. |
| 3 | import argparse as \_ap, os as \_os |
| 4 | \_p=\_ap.ArgumentParser() |
| 5 | \_p.add_argument("--results",default=\_os.path.join("DATA","seq2func_crispri_eval","results"),help="seq2func_crispri_eval/results folder") |
| 6 | \_p.add_argument("--bench",default=\_os.path.join("DATA","CRISPR_comparison","resources","crispr_data"),help="CRISPR_comparison/resources/crispr_data folder") |
| 7 | \_p.add_argument("--out",default="22-CRISPRi-predictions-explained-V1.xlsx",help="build_xl.py output workbook path") |
| 8 | \_a=\_p.parse_args() |
| 9 | \_RESULTS=\_os.path.join(\_a.results,""); \_BENCH=\_os.path.join(\_a.bench,"") |
| 10 | # --- end patch |
| 11 | import pandas as pd, numpy as np |
| 12 | from scipy import stats |
| 13 | R=\_RESULTS; rng=np.random.default_rng(20261206) |
| 14 | P={"Borzoi":("test_Gasperini_borzoi/Gasperini_Borzoi_base_flashzoi_rna_ensemble_results.csv", |
| 15 | "test_Fulco_borzoi/Fulco_Borzoi_base_flashzoi_rna_ensemble_results.csv"), |
| 16 | "AlphaGenome2":("test_Gasperini_alphagenome/Gasperini_AlphaGenome2_api_rna_seq_results.csv", |
| 17 | "test_Fulco_alphagenome/Fulco_AlphaGenome2_api_rna_seq_results.csv")} |
| 18 | def load(p): |
| 19 | d=pd.read_csv(R+p).dropna(subset=\["enh_dist","y_delta","pred_delta"\]) |
| 20 | d=d\[(d.y_delta>0)&(d.pred_delta>0)&(d.enh_dist>0)\].copy() |
| 21 | d\["ld"\]=np.log10(d.enh_dist); d\["lr"\]=np.log(d.pred_delta)-np.log(d.y_delta); return d |
| 22 | def mace(c,m): return float(np.mean(np.abs(np.log2(c/m)))) |
| 23 | print("H2 TRANSFER TEST -- fit on Gasperini, freeze, apply unchanged to Fulco") |
| 24 | print("Estimator: UNCONSTRAINED linear fit of log(pred/meas) on log10(distance).") |
| 25 | print("Isotonic was rejected: its monotone constraint survives a label shuffle (see note).") |
| 26 | print("Metric: MACE = mean \|log2(corrected/measured)\|, 0 = perfect. Baseline = single global multiplier.\\n") |
| 27 | for model,(gp,fp) in P.items(): |
| 28 | tr=load(gp); te=load(fp); raw=te.pred_delta.values; meas=te.y_delta.values |
| 29 | s=stats.linregress(tr.ld,tr.lr) # FIT, then FREEZE |
| 30 | corr=lambda ld: np.exp(-(s.intercept+s.slope\*ld)) |
| 31 | c_dist=raw\*corr(te.ld.values); c_glob=raw\*np.exp(-float(np.mean(tr.lr))) |
| 32 | print("="\*86); print(f"MODEL {model}") |
| 33 | print(f" fit set Gasperini n={len(tr)} {10\*\*tr.ld.min()/1e3:.1f}-{10\*\*tr.ld.max()/1e3:.0f} kb") |
| 34 | print(f" test set Fulco n={len(te)} {10\*\*te.ld.min()/1e3:.1f}-{10\*\*te.ld.max()/1e3:.0f} kb, {(te.enh_dist>70000).sum()} pairs >70kb") |
| 35 | print(f" FROZEN correction: multiply by exp(-({s.intercept:+.3f} {s.slope:+.3f}\*log10 d)) -> x{corr(np.log10(2e3)):.2f} at 2kb, x{corr(np.log10(1e5)):.2f} at 100kb") |
| 36 | t=\[\] |
| 37 | for lbl,v in \[("raw",raw),("global rescale \[BASELINE\]",c_glob),("distance correction",c_dist)\]: |
| 38 | t.append(dict(variant=lbl,MACE=round(mace(v,meas),4),median_ratio=round(float(np.median(v/meas)),3), |
| 39 | spearman=round(float(stats.spearmanr(v,meas).statistic),4))) |
| 40 | print(); print(pd.DataFrame(t).to_string(index=False)) |
| 41 | N=len(te); d0=mace(c_dist,meas)-mace(c_glob,meas) |
| 42 | b=\[mace(c_dist\[i\],meas\[i\])-mace(c_glob\[i\],meas\[i\]) for i in (rng.integers(0,N,N) for \_ in range(4000))\] |
| 43 | lo,hi=np.percentile(b,\[2.5,97.5\]) |
| 44 | print(f"\\n PRIMARY ENDPOINT dMACE {d0:+.4f} 95% CI \[{lo:+.4f},{hi:+.4f}\] -> {'BEATS baseline' if hi\<0 else ('WORSE' if lo>0 else 'INCONCLUSIVE')}") |
| 45 | sh=\[\] |
| 46 | for \_ in range(1000): |
| 47 | sp=stats.linregress(rng.permutation(tr.ld.values),tr.lr.values) |
| 48 | sh.append(mace(raw\*np.exp(-(sp.intercept+sp.slope\*te.ld.values)),meas)-mace(c_glob,meas)) |
| 49 | slo,shi=np.percentile(sh,\[2.5,97.5\]) |
| 50 | print(f" SHUFFLE CONTROL dMACE median {np.median(sh):+.4f} 95% \[{slo:+.4f},{shi:+.4f}\] -> {'VALID (spans 0)' if slo\<0\<shi else 'FAILS'}") |
| 51 | print(f" H3 RANKING Spearman raw {stats.spearmanr(raw,meas).statistic:.4f} -> corrected {stats.spearmanr(c_dist,meas).statistic:.4f} (change {stats.spearmanr(c_dist,meas).statistic-stats.spearmanr(raw,meas).statistic:+.4f})") |
| 52 | sf=stats.linregress(te.ld,te.lr); se=np.hypot(s.stderr,sf.stderr); z=(sf.slope-s.slope)/se |
| 53 | print(f" SHAPE TRANSFER Gasperini slope {s.slope:+.3f} vs Fulco slope {sf.slope:+.3f}") |
| 54 | print(f" difference {sf.slope-s.slope:+.3f} +/- {se:.3f} z={z:+.2f} p={2\*stats.norm.sf(abs(z)):.3g} -> {'SHAPES DIFFER' if 2\*stats.norm.sf(abs(z))\<0.05 else 'no detected difference'}") |
| 55 | te2=te.assign(band=pd.cut(te.enh_dist,\[0,10e3,30e3,70e3,1e9\],labels=\["\<10kb","10-30","30-70",">70kb"\])) |
| 56 | pos={ix:k for k,ix in enumerate(te.index)}; o=\[\] |
| 57 | for bb,sub in te2.groupby("band",observed=True): |
| 58 | k=\[pos\[i\] for i in sub.index\] |
| 59 | o.append(dict(band=bb,n=len(k),raw=round(float(np.median(raw\[k\]/meas\[k\])),3), |
| 60 | baseline=round(float(np.median(c_glob\[k\]/meas\[k\])),3),corrected=round(float(np.median(c_dist\[k\]/meas\[k\])),3))) |
| 61 | print("\\n median ratio by band on the held-out set (1.00 = perfect):"); print(pd.DataFrame(o).to_string(index=False)) |

## 6 · What came out, and how to read it

All numbers are MEASURED, copied from `analysis\runs\h1.txt` and `h2final.txt`, and reproduced on 8 Dec (30 of 30 numbers match). The examples below use Borzoi; AlphaGenome 2 shows the same direction.

### H1 · supported

5.8×

On Fulco, Borzoi's typical prediction is 5.8 times too small (median ratio 0.174). Every time the distance gets 10 times bigger, the ratio shrinks to about a quarter (×0.24, p = 1.5×10⁻⁵).

On Gasperini (379 pairs) it is **flat, then a cliff**: the ratio is about 0.22–0.29 up to roughly 70 kb, then falls to 0.10.

### H2 · half supported

8× → 2.6×

**Score used:** MACE, the average "off by how many doublings". 2MACE is the typical fold-error. On Fulco: raw 2.99 (about 8× off), one-number fix 1.55 (2.9×), distance correction 1.36 (2.6×).

Improvement over the one-number fix: −0.185, 95% range \[−0.325, −0.039\]. The whole range is below zero, so it **beats the baseline**.

### H3 · supported

−0.02

The ranking score (Spearman) goes from 0.468 to 0.449. The order barely moves.

### The safety check passed

When the distances are shuffled at random and the fit is redone 1,000 times, the "improvement" averages +0.0003, which is zero. So the gain comes from real distance information, not from the method itself.

### But the steepness does not travel

Gasperini's slope is −0.64 and Fulco's is −1.42, so Fulco drops off about twice as fast (p = 0.014). The chart shows the result: the correction **over-shoots for near switches** (1.27, too big) and still **under-shoots far ones** (0.12, about 8× too small).

**Plain reading:** *that* there is a distance effect carries over between labs. *How steep* it is depends on the experiment. That's a real finding, and the next test, with five more screens, is built to check it.

raw AI one-number fix distance correction │ line = 1.00, perfect

**\<10 kb**\
n=20

1.27

**10–30**\
n=17

0.84

**30–70**\
n=6

0.27

**>70 kb**\
n=3

0.12

Median predicted ÷ measured on Fulco, by distance band (Borzoi). The number of pairs per band is shown beside each band; only 3 are beyond 70 kb.

## 7 · What Tarun is asking you to check

You don't need to know biology for these. Each one is a code or statistics judgement.

- [ ] Run both scripts and confirm the output matches the saved logs.
- [ ] h2final.py: Fulco (the test set) is never used to fit the correction or the baseline.
- [ ] Dropping rows where the AI predicted no drop or a rise: is that fair? Should those rows be reported separately?
- [ ] Resampling pairs vs resampling switches: since some switches control two or three genes, is the 95% range too narrow?
- [ ] Two models give two p-values (0.014 and 0.041). Should they be corrected for multiple testing?
- [ ] Only 3 Fulco pairs (Borzoi) are beyond 70 kb. Is it fair to draw any conclusion about far switches yet?
- [ ] Does the plain reading in section 6 ('the distance effect carries over, the steepness depends on the experiment') match the numbers?
- [ ] Before the next run: read and date the pre-analysis plan, so the rules are fixed before results exist.

Ticks are only kept on this screen while it's open.

### How to run it yourself (about 1 minute)

In PowerShell, from the project folder `CTSEF-TWG1`:

```
python -m pip install -r requirements.txt
python analysis\scripts\h1.py
python analysis\scripts\h2final.py
```

Compare the output with `analysis\runs\h1.txt` and `h2final.txt`. Only the first line, a timestamp, should differ.

### A hand check in Excel (5 minutes)

Open the Fulco Borzoi CSV from section 1. Take three rows and compute `pred_delta ÷ y_delta` by hand. Sort by `enh_dist`: the ratio should mostly fall as distance grows.

### What is not done yet

- The test on five more screens (101 pairs) needs a GPU and hasn't run.
- The disease part (Block 4) hasn't started.
- The pre-analysis plan (all rules fixed before that run) is being written this week.