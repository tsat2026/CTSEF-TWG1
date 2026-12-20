# analysis-choices.md — record of state before the H2 blind test

**Written:** 2026-12-20
**Status:** choices NOT yet made. This file records what exists. The decisions are blank.

---

## 1. What has been run, with dates

| Date | What ran | Script | Output |
|---|---|---|---|
| 2026-12-06 | H1 on Gasperini and Fulco, 6 screen×model combinations | `analysis/scripts/h1.py` | `analysis/runs/h1.txt` |
| 2026-12-06 | H2 transfer, isotonic | `analysis/scripts/h2.py` | `analysis/runs/h2.txt` |
| 2026-12-06 | H2, mean-based baseline, level vs shape split | `analysis/scripts/h2b.py` | `analysis/runs/h2b.txt` |
| 2026-12-06 | Shuffle-control diagnosis, isotonic vs linear | `analysis/scripts/h2c.py` | `analysis/runs/h2c.txt` |
| 2026-12-06 | H2 with unconstrained linear fit | `analysis/scripts/h2final.py` | `analysis/runs/h2final.txt` |
| 2026-12-08 | All seven scripts recovered and rerun | — | `analysis/VERIFY-REPORT.md`, 30/30 numbers reproduced |
| 2026-12-13 | Morris inputs built, 32 pairs | `MORRIS/make_morris_inputs.py` | `MORRIS/inputs/`, `MORRIS/inputs_alt_ensembl_tss/` |
| 2026-12-18 | AlphaGenome 2 on 32 Morris pairs, hosted API | `MORRIS/test_morris_alphagenome.py` | `MORRIS/results/test_Morris_alphagenome/` |
| 2026-12-20 | H1 on Morris | `analysis/scripts/h1_morris.py` | `analysis/runs/h1_morris.txt` |

Not run: Borzoi on any held-out set. `MORRIS/test_morris_borzoi.py` exists, has never been executed.

## 2. Measured numbers currently on record

H1 slopes of log(predicted/measured) on log10(distance), AlphaGenome 2:

| Screen | n | Slope ± SE | p | Spearman | Median ratio |
|---|---|---|---|---|---|
| Gasperini | 386 | −0.699 ± 0.120 | 1.2e-08 | −0.169 | 0.854 |
| Fulco | 49 | −1.237 ± 0.235 | 3.4e-06 | −0.606 | 0.515 |
| Morris | 26 | −1.024 ± 0.473 | 0.041 | −0.404 | 0.610 |

Slope differences against Gasperini: Fulco −0.538 ± 0.264, z = −2.04, p = 0.042.
Morris −0.325 ± 0.488, z = −0.67, p = 0.51.

H2 on Fulco (Borzoi), MACE: raw 2.989, global rescale 1.547, distance correction 1.362.
H3 Spearman change on Fulco: about 0.02.
Morris per-quartile median ratio: 1.403 (5.8 kb), 2.062 (31 kb), 0.474 (59 kb), 0.442 (118 kb).
Wrong-sign pairs: Gasperini 52/438, Fulco 14/63, Morris 6/32.
Power simulation: Morris alone ~33%, five pooled screens (101 pairs) ~82–83%.

## 3. What the submitted plan (1 Dec 2026) specifies

Quoting `DESIGN/03-research-plan-v5-SUBMITTED.txt`:

- Fitting set: "as planned, the fitting set is Fulco et al.'s CRISPRi-FlowFISH screen in K562"
- Held-out set: "the HCR-FlowFISH screen, ENCODE accession ENCSR455UGU"
- Estimator: "isotonic regression or a comparable estimator, cross-checked with a monotone spline"
- Pairs: "141 pairs at FDR<0.05: the 109 decreases are modelled, the 32 increases reported separately"
- Models: "The primary model is Borzoi or Enformer, openly released; AlphaGenome may serve as a second where its terms permit"
- Primary endpoint: "A single global rescaling is the naive baseline the correction must beat"
- Controls: label-shuffle; within-dataset random split as optimistic upper bound
- Uncertainty: "Pairs are bootstrapped for confidence intervals"
- Also specified and not yet done: monotone spline cross-check; within-dataset random split;
  decision layer re-ranking disease variants; signed provenance manifest

## 4. Where the current code differs from itself

`h2.py` computes the global baseline from the **median** of log-ratio.
`h2b.py` computes it from the **mean**, with the comment "FIX: baseline uses the MEAN of lr,
matching what isotonic fits". `h2final.py` uses the mean. Both are in the repo.

`h2c.py` measured that isotonic regression recovers 71% of its real fitted span from shuffled
distance labels; unconstrained linear loses about 85% of its span. `h2final.py` uses linear.

## 5. Data available

| Set | Pairs | Far >70 kb | Used for | Seen? |
|---|---|---|---|---|
| Gasperini | 386 | 87 | fitting | yes |
| Fulco | 49 | 3 | first test | yes — examined before the fitting set was chosen |
| Morris | 26 usable of 32 | 13 | H1 run 20 Dec | yes, as of 2026-12-20 |
| ENCSR455UGU (registered held-out) | 8 in benchmark | 1 | — | never obtained |
| Xie, Klann, Reilly, DC-TAP | 69 | 18 | — | no |

## 6. Choices still open — to be filled in by Tarun before the blind run

Each line below has more than one defensible answer, and each changes the result.

1. Blind set: ______
2. Primary model(s), and whether p-values are corrected across models: ______
3. Low-power pairs — included or excluded: ______
4. TSS source — benchmark or Ensembl: ______
5. Bootstrap unit — by pair or by enhancer: ______
6. Primary metric: ______
7. Baseline — mean or median of log-ratio: ______
8. Wrong-sign pairs — excluded, reported separately, or both: ______
9. Distance bands: ______
10. Corrector form — constrained or unconstrained: ______
11. Pass threshold: ______
12. What result counts as inconclusive: ______
13. What result counts as a failure: ______

## 7. Open items not covered above

- AlphaGenome Terms of Use have not been read from Google's own page. The submitted plan
  conditions AlphaGenome use on "where its terms permit". 1,633 API calls were made on 18 Dec.
- `MORRIS/README.md` states 10 of 32 genes pick up neighbour-gene exons; `check_morris.py`
  prints counts for all 32, up to 73. The two measures have not been reconciled.
- ENCFF616PUW and ENCFF080DPJ size and MD5 are unknown; both ENCODE page fetches failed.
- The project has not been run end to end from a clean clone by a third party.

---

## 8. Added 2026-12-20, later session — factual only

Sections 1-7 above are unchanged. The following are additions, not revisions.

### 8.1 Items now closed

- **Curated vs built counts.** Reconciled exactly; no discrepancy exists. See
  `analysis/26-count-reconciliation-V1.md`.
- **Overlap between sources.** Zero shared pairs between the 69, the 56 and Morris's 32.

### 8.2 Items now known to be wrong as previously recorded

- The merged declared test is **125 pairs** (69 + 56) under the filters that built the 69, not
  the ~172 previously recorded. 172 counts `Significant` rows against a set built on
  `Regulated`.
- HCT116 under consistent filters is 20 pairs, 12 beyond 70 kb, median 93 kb, 3 genes — not
  "40 sig, 29 >70kb, median 142 kb".
- The two curated benchmark `.tsv.gz` files are present in the repo, not uncommitted.

### 8.3 Addition to section 6, item 5 (bootstrap unit)

Section 6 item 5 offers "by pair or by enhancer". The 56 non-K562 pairs have 54 distinct
elements and 24 distinct genes; HCT116's 20 pairs measure 3 genes. An enhancer-level resample
on these pairs is very nearly a pair-level resample. A third option, resampling by gene, is
therefore available and is not currently listed. No choice is made here.

### 8.4 What ran on 2026-12-20, later session

| What ran | Script | Output |
|---|---|---|
| Count reconciliation and overlap check | ad hoc, from the committed benchmark file | `analysis/26-count-reconciliation-V1.md` |
| Build of 56 non-K562 input tables, 4 runs | `MORRIS/make_morris_inputs.py`, unmodified | `BLIND/inputs_{GM12878,HCT116,Jurkat,WTC11}/` |

### 8.5 Lost, not recovered

The specification-curve work from earlier on 2026-12-20 was never committed and its container
is gone: `spec_curve.py` and the 48-row `spec_curve_results.csv` no longer exist. The frozen
Gasperini fit (intercept +2.396636095536679, slope −0.6991691943691843, slope_se
0.12004789608467711, level_mean −0.6613081270536667, level_median −0.15828877799726554) is
recorded in a handoff note and is reconstructible. Any re-run is a new run and dated as such.

### 8.6 Still open, unchanged

Section 6's thirteen choices remain blank. Added to them: whether the inclusion criterion is
`Regulated` or `Significant`, and whether Borzoi is in scope alongside AlphaGenome 2.

### 8.7 ENCSR455UGU — the registered held-out set, still unresolved

`DESIGN/03-research-plan-v5-SUBMITTED.txt` names the held-out set as "the HCR-FlowFISH screen,
ENCODE accession ENCSR455UGU". It has never been obtained and no swap decision is recorded.

Verified: the string ENCSR455UGU appears in exactly one file in this repository — this one. The
curated benchmark carries no ENCODE accessions; its `Reference` column holds publication
strings only (Reilly et al. 2021, Klann et al. 2021, Xie et al. 2019, Ray et al. 2025,
Guckelberger et al. 2024, Nasser et al. 2021, Morris et al. 2023).

Not verified: section 5 of this file records ENCSR455UGU as having "8 in benchmark", which is
exactly the Reilly count. If HCR-FlowFISH corresponds to Reilly et al. 2021, the registered
held-out set is already inside the 69 as its curated 8 pairs. An attempt to confirm this
against `encodeproject.org/experiments/ENCSR455UGU/` on 2026-12-20 returned a client error and
retrieved nothing. The correspondence is therefore **unconfirmed and must not be asserted**
until the ENCODE record is read directly.

Note the interaction with section 6 item 3: all 8 Reilly pairs are flagged low-power. If
low-power pairs are excluded, the Reilly screen is removed in full. See
`analysis/28-blind-69-rebuild-V1.md` section 4.

### 8.8 The blind set is now complete in the repository

The 69 K562 pairs were rebuilt and committed; all eight screens are now under `BLIND/`.
125 pairs, 72 distinct genes, 117 distinct elements, 23 low-power flagged, 35 beyond 70 kb.
No model has been run on any of them. See `analysis/28-blind-69-rebuild-V1.md`.
