# CONTINUATION HANDOFF — Tarun MIT THINK V5
## Verification of the 28 Dec 2026 conformal run

Paste this as the first message of the new chat. Name that chat **Tarun-Comp-15**.
Attach alongside it: `step1.py`, `step3.py`, `step4.py`, `RESULTS-2026-12-28.txt`
(they are also on disk — see section 3).

---

## 1. PROJECT AND ROOT

MIT THINK Scholars proposal. Deadline 1 Jan 2027, filing target 29 Dec 2026.

Repo root:
`C:\SATHYA\chainaim3003\mcp-servers\TARUN\RESEARCH\CTSEF-TWG\CTSEF-TWG1\`

**Read `CLAUDE.md` at that root FIRST.** Its six rules govern this work, in particular:

- Rule 1 — evidence before assertion; primary sources; mark provenance as
  *read directly* / *from the repo* / *secondary* / *unverified*; stop and ask when
  a source cannot be reached.
- Rule 2 — numbers recomputed, not quoted.
- Rule 3 — novelty claims only at the width the evidence supports.
- Rule 4 — pre-registration discipline (tag `1.4.0`, per-screen hashes).
- Rule 5 — always write "prediction-powered inference" in full. Never "PPI";
  genetics readers parse it as protein–protein interaction.
- Rule 6 — report, then wait.

Standing rule added 28 Dec: for Tarun's research work, when a result needs
verifying, write the handoff first and stop there. Build nothing on top of an
unverified result.

---

## 2. WHAT WE WERE DOING

On the evening of 28 Dec a split-conformal coverage analysis was run on the
already-spent blind set, to turn the proposal from "I propose to build intervals"
into a measured result.

It produced a suggestive finding: **interval coverage fails as a function of
effect size, not distance.** That finding has NOT been verified and must not
enter the proposal until it is.

---

## 3. FILES EXAMINED (all read directly)

```
BLIND\RESULTS\{GM12878,HCT116,Jurkat,K562_DC_TAP,Klann,Reilly,Xie}\
    Morris_AlphaGenome2_api_rna_seq_results.csv
    columns: gene_id, gene_name, enh_loc, tss, tss_seq_index, strand,
             enh_dist, y_delta, pred_delta, pred_wt, pred_crispri_mean
    111 data rows total (15, 20, 7, 9, 16, 8, 36)

DATA\seq2func_crispri_eval\results\test_Gasperini_alphagenome\
    Gasperini_AlphaGenome2_api_rna_seq_results.csv    (438 rows, 386 scored)
```

Read in earlier sessions: `analysis\31-declaration-blind-run-V1.md`,
`analysis\DEVIATIONS.md`, `analysis\40-blind-result-AlphaGenome2-V1.md`,
`BLIND\README.md`, `DESIGN\MIT-THINK-Proposal-V3.docx`.

**Tonight's scripts and output are saved on disk at:**
`analysis\50-conformal-coverage-2026-12-28\`
containing `README.md`, `step1.py`, `step3.py`, `step4.py`,
`RESULTS-2026-12-28.txt`. On disk, **not committed to git**.

---

## 4. WHAT THE RUN PRODUCED — verify every line of this

**Count reconciliation — MATCHES the declaration exactly:**
111 on disk → 110 after PTGER4 removed → 9 wrong-sign dropped → **101 scored**

**Per-screen scored pairs:**
Xie 35, HCT116 17, Klann 15, GM12878 13, K562_DC_TAP 9, Jurkat 6, Reilly 6

**Admissibility:** Pearson r(y_delta, pred_delta) = 0.3591 vs threshold
1/√(n−2) = 0.1005 → second layer admissible

**CONTROL** (calibrate on half the blind set, test on the other half):
qhat 0.4972 · coverage **0.9020** (46/51) · width 0.9944
200 splits: mean 0.9236, 95% [0.8039, 1.0000], mean width 1.0320

**TRANSFER** (calibrate on the 386 Gasperini pairs, test on all 101 blind):
qhat 0.3939 · coverage **0.8515** (86/101)

**SHIFT DIAGNOSTIC (distance only):**
classifier AUC 0.3287 (5-fold) · effective sample size after weighting
385.9 of 386 · reweighted qhat 0.3861 → coverage 0.8317 (slightly WORSE)

**DISTANCE STRATIFIED:**
within 70 kb n=72 cov 0.8194 · beyond 70 kb n=29 cov 0.9310

**EFFECT-SIZE STRATIFIED (post-hoc bands):**

| Measured effect | n | Coverage | Median pred/measured |
|---|---|---|---|
| 0–10% | 16 | 0.938 | 0.44 |
| 10–20% | 25 | 0.920 | 0.23 |
| 20–40% | 41 | 0.951 | 0.74 |
| 40–60% | 13 | 0.615 | 0.78 |
| >60% | 6 | 0.167 | 0.23 |

Median predicted/measured ratio overall: **0.557**

**SUBSETS:**
effect ≤40% n=82 cov 0.9390 · effect >40% n=19 cov 0.4737 ·
>40% excluding Reilly n=13 cov 0.6154 · excluding Reilly entirely n=95 cov 0.8947 ·
well-powered screens only (Xie, HCT116, Klann) n=67 cov 0.8955

**15 misses:** 8 gross under-predictions clustered at large measured effects,
7 over-predictions clustered at small ones → compression toward the middle.

**GLOBIN:**
Reilly HBG1 (26.2 kb) measured 0.691, predicted 0.021 — OUTSIDE
Reilly HBG2 (5.8 kb) measured 0.608, predicted 0.006 — OUTSIDE
K562_DC_TAP HBD ×2 — both predicted accurately, both inside

---

## 5. KNOWN HOLES — THIS IS THE NEXT SESSION'S JOB

- **(a)** Code written 28 Dec, one clean run, **nobody has reviewed it**.
  Re-derive independently rather than re-running the same script.
- **(b)** The effect-size bands were chosen AFTER seeing the result. Exploratory.
  Re-cut with different boundaries, and with a continuous logistic regression of
  `inside ~ y_delta`, to see whether the pattern survives.
- **(c)** No confidence interval on any stratified coverage figure. Bootstrap,
  clustered by gene — the gene is the declaration's bootstrap unit.
- **(d)** 13 pairs in the 40–60% band, 6 above 60%. A single mislabelled row moves
  these several points. Check those 19 rows by hand against source.
- **(e)** The shift diagnostic tested `enh_dist` ONLY. "Not covariate shift"
  currently means "not distance-driven". Test other covariates before concluding.
- **(f)** Possible arithmetic artifact: check whether symmetric ±qhat intervals
  misbehave at large `y_delta`, and whether a log or logit scale changes it.
- **(g)** `y_delta` assumed measured and `pred_delta` assumed predicted, from
  column naming rather than documentation. Confirm.
- **(h)** Reilly screen design unverified — was the globin locus deliberately
  targeted?

---

## 6. EXACT NEXT STEP

**Verify the run before anything else.** Do not edit the proposal, the run sheet,
or the portfolio page until (a) through (h) are closed or explicitly parked.

---

## 7. STATE OF THE DELIVERABLES

No edits were made after the run.

| Deliverable | Link |
|---|---|
| Proposal V5 doc (rev 27) | https://claude.ai/artifact/AJTQ2ZdLkxYtXx9teArNwj |
| Run sheet | https://claude.ai/artifact/DxZeuyAJqPsqd7Q3dWpPyP |
| Method families explainer | https://claude.ai/artifact/7cb8cfa9-7def-4d3e-a107-4bb51a3446d8 |
| V4 vs V5 comparison | https://claude.ai/artifact/2ae72cb3-e581-476d-b0c6-934030649911 |
| Enhancer screens — what exists | https://claude.ai/artifact/3114f454-e56a-4949-92b8-420122558367 |
| Screens excluded — and why | https://claude.ai/artifact/53683431-b21c-4610-a176-7953bdbee379 |
| Tarun Research hub | artifact KkjUHStHyqnWCva8jojBKs |
| Submitted research plan | artifact 961E4XdtFWS1WkpLV5P3XF |

Changes made to V5 on 28 Dec:

- Stake rewritten around **fragmentation**, not scarcity
- **334 spent / 327 remaining** replaces the wrong "roughly 500"
- **661 attributed to the Engreitz Lab EPCrisprBenchmark**, not "the field"
- Huang, Huang & Han astrocyte paper cited as the 5th prior effort
- "108 screens, >540,000 perturbations" replaces "more than a hundred screens"
- References added: Yao et al. 2024 (*Nature Methods*), Sheth et al. 2026
  (*Nature Genetics*), Dong et al. 2026 (IGVF Catalog Knowledge Graph)

---

## 8. STILL OUTSTANDING BEFORE FILING

- **ABSTRACT IS 483 WORDS AGAINST A 250 CAP.** Highest priority after verification.
- Gschwind reference still says "preprint"; should be *Nature*,
  doi 10.1038/s41586-026-10781-4
- BCL11A sentence: narrow to "the erythroid-specific enhancer of *BCL11A*"
- PERSONAL section still marked `[TARUN TO WRITE]`. Also unconfirmed whether THINK
  2026-27 requires that section at all — the PDF that was read was the 2025-26 cycle
- 2026-27 guidelines PDF unconfirmed (abstract cap, required sections).
  think.mit.edu is JavaScript-rendered and returned no links
- Narration / audio for the method families explainer: **NOT STARTED**.
  General voice, not Tarun's own voice
- Tarun Research hub: Steps tab and Big picture tab are several pieces behind.
  Every version from V16 on must carry the link to the submitted research plan
- **Deviations log entry owed** for the 28 Dec post-hoc analysis on already-spent
  data (would be the 11th entry). NOT YET WRITTEN
- The 15,171 figure from the IGVF Catalog paper is **unverified** — it came from a
  search snippet and the table it sits in could not be retrieved in either the PDF
  or the HTML. Do not cite it

---

## 9. ANALYSIS CONSTANTS AS RUN

```
ALPHA = 0.10
SEED  = 20261229                      # the single reported split
stability loop seeds = range(200)
conformal level = ceil((n+1)*(1-ALPHA))/n, np.quantile(..., method="higher")

exclusions, in order:
    gene_name != "PTGER4"
    then sign(y_delta) == sign(pred_delta)
    then dropna on y_delta, pred_delta, enh_dist

effect-size bands = [0, .1, .2, .4, .6, 10]    <-- POST-HOC
shift features    = ["enh_dist"] only
```

CPU only. No GPU, no API calls. Seconds per script.
Requires numpy, pandas, scikit-learn.

Run with: `python3 -I step1.py <repo-root>` (same for step3, step4).

---

## 10. NOTE ON THE PRE-REGISTRATION QUESTION

Sathya asked before the run whether anything needed registering, and was told no.

For the coverage test that was right — a fixed procedure with one number out.
But the work did not stop there. Coverage came back low, and the analysis then went
looking for what explained it: distance was tried and did not fit, effect-size bands
were tried and something was found. **Those bands were chosen after seeing the
result.** That is exploratory analysis, and it should have been flagged the moment
the scope widened past the coverage check.

It does not make the result worthless — exploratory findings are how the next
hypothesis is formed. It does mean it cannot be reported as confirmed. The clean fix
is to make the pattern the **pre-registered hypothesis for the funded work**, tested
on data Tarun has not touched.
