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

> **SUPERSEDED 2026-12-24.** The correspondence this section calls unconfirmed is now
> confirmed: ENCSR455UGU is Reilly et al. 2021. The text below is kept unchanged as the
> record of what was known on 2026-12-20. See 8.9 and
> `analysis/29-model-comparison-and-pair-inclusion-V1.md` section 4.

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

### 8.9 ENCSR455UGU — CONFIRMED as Reilly et al. 2021 (supersedes 8.7)

Added 2026-12-24. The correspondence left unconfirmed in 8.7 is established, from the
publication rather than from the ENCODE portal:

- Reilly et al. 2021, *Direct characterization of cis-regulatory elements and functional
  dissection of complex genetic associations using HCR–FlowFISH*, **Nature Genetics**,
  doi 10.1038/s41588-021-00900-4, PMID 34326544; ENCODE Functional Characterization Center
  award UM1HG009435.
- That paper's data-availability statement gives ENCODE accession **ENCSR455UGU** for all raw
  CRISPRi screening data, MPRA data and processed files from the screen.
- The curated benchmark's `Reference` string for these rows is `Reilly et al., 2021`.

So the registered held-out set was never missing: it is already inside the blind set as the 8
curated Reilly pairs in `BLIND/inputs_Reilly/`. Section 5's row "ENCSR455UGU (registered
held-out) — 8 in benchmark — never obtained" should be read as **8 in benchmark, obtained, and
already in `BLIND/`**.

A direct read of the ENCODE portal was attempted again on 2026-12-24 and again returned a client
error. The accession serves raw sequencing files, not pair-level results; pair-level effects are
in the paper's supplement. Obtaining and reprocessing them would place this project's own
analysis choices inside the held-out set.

**The interaction with section 6 item 3 is now decisive, not incidental.** All 8 Reilly pairs are
flagged low-power. Excluding low-power pairs removes the registered held-out set in full. Item 3
and the ENCSR455UGU question are one question and must be answered together, before any model is
run.

**Inference, not verified.** Section 3 quotes the submitted plan: "141 pairs at FDR<0.05: the 109
decreases are modelled, the 32 increases reported separately". 109 + 32 = 141. On that arithmetic
the 32 wrong-sign pairs the plan promises to report separately belong to ENCSR455UGU, not to
Fulco, whose wrong-sign count is 14 of 63 (section 2). Not checked against the paper's supplement.

### 8.10 Five model families are on disk, not two

Added 2026-12-24. `DATA/seq2func_crispri_eval/results/` holds predictions from **five** model
families for both Gasperini and Fulco, all git-tracked, all carrying the columns the analysis
reads (`enh_dist`, `y_delta`, `pred_delta`):

| Family | Variants | Gasperini rows |
|---|---|---|
| AlphaGenome | 3 | 438 |
| Borzoi (flashzoi) | 10 | 417 |
| Cerberus | 4 | 427 |
| Enformer | 1 | 352 |
| NTv3 | 2 | 438 |

Cerberus, Enformer and NTv3 appear in no earlier file. Section 6 item 2 asks for the primary
model and whether p-values are corrected across models; the available field is five families,
not two, and the fitting side costs no compute.

The row sets are **strictly nested**: Enformer 352 ⊂ Borzoi 417 ⊂ Cerberus 427 ⊂ AlphaGenome 438
= NTv3 438. Common to all five: 352. Union: 438.

Two consequences for choices already listed:

- **Item 4 (TSS source).** Borzoi and Cerberus each ship a TSS-anchored variant beside the
  gene-body variant, so the TSS choice can be exercised inside one model.
- **Item 5 and the uncertainty question.** Borzoi carries `rep1`, `rep2`, `rep3` and an
  `ensemble`. These are genuine run-to-run replicates, unlike
  `debug_crispri_std / |pred_crispri_mean|`, which is computed from the prediction it describes.
  Nothing has been computed from them.

### 8.11 Pair inclusion is an undeclared specification dimension

Added 2026-12-24. Carried forward from a handoff note; **the numbers below were not re-computed
in this session and the script that produced them is lost (8.5).**

AlphaGenome 2 on Gasperini gives a tilt of −0.699 ± 0.120 on its own 386 usable pairs and
−0.297 ± 0.114 on the 344 that Borzoi also predicts. A factor of 2.3, decided by 42 pairs that
are farther away (median 67 kb against 24 kb, p = 0.008) and far worse predicted (median ratio
0.19 against 0.93, p = 5.25e-13).

Verified in this session: 438 rows less the 52 wrong-sign pairs of section 2 is exactly 386, and
the raw AlphaGenome/Borzoi row overlap is **417**, not 344 — so the gap to 344 is a further
filter in the lost script, not absence from the Borzoi file.

Neither figure is privileged: the matched set is selected on the second model succeeding, and
that success correlates with the outcome. The point of record is that this dimension moves the
answer more than any of the four that the lost specification curve did vary, and it was not one
of them.

**This adds a fourteenth open choice to section 6:**

14. Pair inclusion — all usable pairs for the primary model, or only pairs common to a stated
    set of models: ______

Because the five sets are nested, a `--pairs all|common` switch is too coarse; the knob has at
least five settings. This is the question put to Sathya on 2026-12-24 — whether to add pair
inclusion as a specification dimension, taking the grid from 24 to 48 — which has not been
answered. No assumption has been made and nothing has been built on one.

### 8.12 Three decisions taken 2026-12-24 — recorded now; NOT the declaration

**What this section is.** Three of the open choices were decided by Sathya on the evening of
2026-12-24. They are recorded here, dated, for one reason: a decision with no timestamp cannot
later be shown to have preceded the result.

**What this section is not.** It is **not** the pre-analysis declaration. That is a separate
commit, tagged `1.4.0`, and it cannot be written until all of the following exist:

- decisions 1 (inclusion criterion) and 5 (GM12878 provenance) are taken — both still open;
- `spec_curve.py` is rebuilt with a gene-level bootstrap and a pair-inclusion switch, neither of
  which exists in the code today;
- the **primary** endpoint (MACE) has been power-simulated with the real gene-cluster structure;
- a summary rule that can fail is fixed in writing.

No model may be run on any pair in `BLIND/` before that tag.

---

#### (a) Low-power pairs — **IN, as primary**

22 of the 124 pairs are flagged `PowerAtEffectSize25 < 0.5`. The primary analysis retains them.
Their exclusion, leaving 102 pairs, is **pre-specified here as a secondary sensitivity analysis**
and will be reported alongside the primary result whichever way each comes out.

> **REASONING — to be written by Tarun, in his own words. The paragraph below is a drafted straw
> man written by an assistant on 2026-12-24 and must be replaced, not adopted.**
>
> Low power is a property of the laboratory experiment, not of the correction: it means that
> measurement was too noisy to reliably detect a 25% effect, not that it is wrong. Two things
> settle it. Excluding them would delete the Reilly screen in full, and Reilly is the held-out set
> the submitted plan registered — that would mean abandoning the project's own registration to
> obtain a cleaner number. And low-power pairs skew toward the distant enhancers, which is the
> subject of the project; cutting them would cut the region where the effect is supposed to live.

Commitment attached to this choice: if the result is stronger with low-power pairs excluded, the
primary result remains the one with them included, because that was fixed first.

#### (b) Bootstrap unit — **GENE**

Resampling is by gene, not by enhancer or by pair. All genes' pairs travel together in a draw.

> **REASONING — to be written by Tarun. Drafted straw man, 2026-12-24, to be replaced.**
>
> A bootstrap must resample whatever genuinely repeats, or the confidence interval is narrower
> than the data earns. This set has 116 elements against 71 genes, and in HCT116 twenty pairs sit
> on three genes, ten of them on SSFA2 alone. Ten enhancers measured against the same gene, in the
> same cell line, in the same run, are not ten independent observations: they share a locus and
> they share their noise. An enhancer-level resample would treat them as independent, and would do
> so worst in HCT116 — the screen with the most distance leverage on the slope. Gene is the
> conservative unit, and a wider interval that is true is preferable to a narrow one that is not.

Commitment attached: this makes significance **harder** to reach than the enhancer-level
resample the code currently performs. It is chosen before any blind result exists.

Implementation note: **a gene-level bootstrap does not exist anywhere in this repository.** It
must be written as part of the `spec_curve.py` rebuild. Until then this decision is declared but
not executable.

#### (c) Models in scope — **all five families**

AlphaGenome, Borzoi/flashzoi, Cerberus, Enformer and NTv3 (see 8.10). All five are declared
before any of them sees a blind pair.

> **REASONING — to be written by Tarun. Drafted straw man, 2026-12-24, to be replaced.**
>
> The claim is that the error has a structure — that the height belongs to the laboratory and the
> tilt belongs to the model. That is a claim about the task rather than about one network, so it
> should be tested on as many architectures as are available. All five already have predictions on
> the fitting screens, so including them costs nothing there. Naming them in advance is what
> prevents one being dropped later because it disagreed.

Commitment attached: if one of the five disagrees with the others, that is reported as a finding,
not resolved by dropping it.

---

#### Feasibility of (c), researched 2026-12-24 — read this before tagging

The benchmark protocol is **not one forward pass per pair**. Per the source project's write-up it
takes a TSS-centred window at each model's native context and dinucleotide-shuffles the 2 kb
enhancer slice **50 times**, so each pair costs **51 passes**. This is corroborated by this
repository's own record: section 7 logs 1,633 AlphaGenome API calls on 18 Dec for 32 Morris pairs,
and 32 × 51 = 1,632.

For 124 blind pairs, 124 × 51 = 6,324 evaluations per fold:

| Model | Folds | Passes for 124 pairs | Status |
|---|---|---|---|
| Enformer | 1 | 6,324 | runs on a free Colab T4 |
| NTv3 | 1 | 6,324 | **access-gated** — HuggingFace request required |
| Borzoi / flashzoi | 4 | 25,296 | **will not run on a T4** — FlashAttention-2 requires Ampere or newer; T4 is Turing |
| Cerberus | 8 | **50,592** | runs, but ~1.4 h on an A100; 57% of total compute |
| AlphaGenome 2 | API | 6,324 calls | no GPU; needs an API key |

Approximately **88,500 local GPU passes plus 6,324 API calls**. A free Colab tier is not
sufficient; an Ampere-class GPU and most of a day are.

**Three checks to complete before the tag, none of which touches a blind pair:**

1. Submit the NTv3 access request. Approval time is not under this project's control, and
   declaring a model that cannot be run is the failure the declaration exists to prevent.
2. Confirm the upstream repo (`github.com/Al-Murphy/seq2func_crispri_eval`, commit `3628b60`,
   MIT — see `DATA/SOURCE.md`) contains runnable inference for all five.
3. Run **one pair** end-to-end through each of the five, on a spent screen (Fulco or Morris),
   and check the output reproduces the published values.

If any model fails these checks, the declaration names the subset that will be run, with the
reason, **before** the tag. It is not reduced afterwards.

**Not verified, 2026-12-24.** GitHub was rate-limited, so the upstream repository itself was not
read; the per-model details above come from the source project's write-up and the model
publications. NTv3's current gate status is unconfirmed. Note also that `AlphaGenome_base` in
`DATA/seq2func_crispri_eval/results/` is AlphaGenome **1** run locally from a PyTorch port,
whereas `AlphaGenome2_api` is the hosted v2 — one named family spanning two access routes.

**AlphaGenome terms (section 7, partly closed).** The official FAQ states that direct API outputs
are for non-commercial research use only, must not be used to train machine-learning models or for
clinical decision-making, and require citation. On that reading a science-fair entry is permitted.
**But the binding terms page itself is JavaScript-gated and still has not been read**, and the
submitted plan conditioned AlphaGenome use on its terms. Treat this item as narrowed, not closed.

---

#### Still open after this section

| # | Choice | State |
|---|---|---|
| 1 | Inclusion criterion — `Regulated` (124) or `Significant` (~172, full rebuild) | **open** |
| 5 | GM12878's 14 provenance-incomplete pairs — primary, secondary or footnote | **open** |
| 6.1–6.13 | The thirteen choices of section 6, other than items 3 and 5 settled above | **blank** |
| 14 | Pair inclusion as a declared spec dimension (8.11) | **open — question put 24 Dec, unanswered** |
