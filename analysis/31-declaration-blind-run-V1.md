# 31 — Declaration for the blind run (V1, FROZEN at tag 1.4.0)

**Status: FROZEN** at tag `1.4.0`, 26 December 2026. Sections 3 to 6 are binding.
Departures are recorded under section 8. Section 9 carries the freeze record.

This is the pre-analysis plan for the 124-pair blind test. Its purpose is narrow and
specific: to fix every analysis choice in writing *before* anyone sees how the
correction performs on pairs it was not fitted on. The blind set has no value as
evidence unless this document predates the result.

---

## 1 · Scope

**This declaration covers** the application of the frozen Gasperini correction to the
124 registered blind pairs, and the scoring of H2.

**It does not cover** the MIT THINK work (prediction-powered inference), which is
proposed future work and must not be run before this test completes.

**It does not re-open H1.** The distance-dependent shrinkage is treated here as an
established input, published independently by Karollus, Mauermeier and Gagneur
(Genome Biology, 2023) and replicated in this project across three model families.

---

## 2 · What is being tested

**H2 (the blind test).** A correction for distance-dependent shrinkage, fitted on one
screen, reduces magnitude error on screens it has never seen.

This is the hypothesis that has never been tested. Earlier work fitted and evaluated
on overlapping data; the 124 pairs were registered precisely so that this test could
be run once, honestly.

**H3 (carried along).** Rank order of pairs by predicted effect is preserved under the
correction. Expected to hold trivially, since the correction is monotone in distance;
recorded so the expectation is on the record rather than claimed afterwards.

---

## 3 · The registered blind set

124 element–gene pairs across eight screens, built from the committed
`EPCrisprBenchmark_combined_data.heldout_5_cell_types.GRCh38.tsv.gz`.

| Property | Value |
| --- | --- |
| Pairs | 124 |
| Screens | GM12878, HCT116, Jurkat, K562_DC_TAP, Klann, Reilly, WTC11, Xie |
| Low-power pairs (`PowerAtEffectSize25` < 0.5, = `low_power_flag`) | 22 |
| Pairs beyond 70 kb | 34 |
| Distinct genes | 71 |
| Distinct elements | 116 |

These counts were reproduced from the committed benchmark independently of the build
script. Per-screen input hashes are recorded in each `BLIND/inputs_<Screen>/MANIFEST.json`.

PTGER4 was dropped from an earlier 125-pair version: `chromStart` equals `chromEnd`
(zero-length element) and `PowerAtEffectSize25` is 0.0. Recorded in `analysis/27`.

> **CORRECTION, 2026-12-26 — see `analysis/DEVIATIONS.md` entries D2 and D3.**
>
> Two errors in this section as frozen, both found by direct count across the eight input
> files and both recorded rather than silently fixed.
>
> **D2.** This table originally gave the low-power criterion as `PowerAtEffectSize25 = 0`.
> That is wrong. The criterion is `< 0.5`, matching the `low_power_flag` column and §8.12 of
> `analysis-choices.md`. The count of 22 was correct; the rule printed beside it was not.
> Under the literal criterion only 9 pairs would have been flagged, and 13 pairs with power
> strictly between 0 and 0.5 would have been wrongly treated as adequately powered.
>
> **D3.** PTGER4 was recorded as dropped but **was never removed from the input files**.
> The eight folders hold **125** rows, with GM12878 holding 15. The input files are not
> modified, because their hashes are the evidence that the registered set predates the result.
> PTGER4 is instead excluded at scoring time by explicit key — screen `GM12878`, gene
> `PTGER4`, `chr5`, `chromStart == chromEnd == 40490507` — with the excluded count reported
> as 1. Prediction outputs will therefore contain 125 rows of which 124 are analysed, and the
> coverage check should expect 125 scored / 124 analysed, not 124 / 124.
>
> Neither correction changes any decision, endpoint, comparator or decision rule in sections
> 4 to 6. They correct how this section describes the registered set.

> **CORRECTION, 2026-12-26 — see `analysis/DEVIATIONS.md` entry D7.**
>
> **WTC11 cannot be run on AlphaGenome 2.** The model has no WTC11 condition: querying
> `supported_conditions()` on `alphagenome 2.1.0` returns 2,799 conditions, none matching
> `wtc`, `ipsc`, `pluripotent` or `induced`. For the AlphaGenome arm the registered set is
> therefore **110 pairs across seven screens**, not 124 across eight.
>
> | Property | With WTC11 | AlphaGenome arm (without) |
> | --- | --- | --- |
> | Pairs | 124 | **110** |
> | Screens | 8 | **7** |
> | Distinct genes | 71 | **61** |
> | Distinct elements | 116 | **103** |
> | Low-power pairs | 22 | **22** |
> | Pairs beyond 70 kb | 34 | **33** |
> | Design effect | 1.359 | **1.386** |
> | Effective n | 91.2 | **79.3** |
>
> The 14 WTC11 pairs are almost all well-powered and close-range: the low-power count is
> unchanged at 22 and the beyond-70 kb count falls only from 34 to 33. The arm therefore loses
> easy pairs and keeps every hard one, which makes the transfer test harder, not easier.
>
> Effective n falls from 91.2 to 79.3, about 13%. Power at full transfer falls from
> 0.238 to **0.221**. Read together with D4, which already recorded
> a rejection rate of 0.250 at full transfer, the AlphaGenome arm is a descriptive estimate with
> an interval, not a test with a fair chance of rejecting. Stated here rather than discovered
> afterwards.
>
> The 14 pairs are **not deleted** from `BLIND/inputs_WTC11/`. They are excluded per-arm at
> scoring time, by the same principle as PTGER4: input hashes are the evidence that the
> registered set predates the result. Whether any other family supports WTC11 is an open item
> under section 7 and must be resolved per family before that family's arm is run.

---

## 4 · Primary specification

Everything in this section is fixed. Any departure is a deviation under section 8.

| Item | Decision |
| --- | --- |
| **Design** | **B (tilt only) is primary.** A (height and tilt) is secondary and reported alongside. |
| **Constants** | Loaded from `analysis/frozen_fit.json`. No script in the blind run may estimate them. |
| **Primary endpoint** | MACE — mean of `abs(log2(corrected / measured))` |
| **Secondary endpoint** | Slope of `lr` on `ld`, tested against the frozen slope by two-sided z on the pooled standard error |
| **Bootstrap unit** | **Gene.** Pairs sharing a gene are not independent; resampling genes respects that clustering. |
| **Inclusion** | **Low-power pairs are INCLUDED** in the primary analysis. Their exclusion is a pre-specified sensitivity analysis, not a primary filter. |
| **Models in scope** | All five families: AlphaGenome, Borzoi, Cerberus, Enformer, NTv3 |
| **Primary comparator** | **Level-only fitted on the target screen** (`raw * exp(-level)`, `h2b.py` `c_lvlonly`). Design B and this comparator both receive a target-fitted level, so the only thing separating them is the frozen shape. |
| **Secondary comparator** | Global mean from the fitting set (`raw * exp(-level_mean)`, `c_glob`) — what a naive user would apply with no target data |
| **Level for Design B** | Estimated **per screen** on the target screen: the mean residual in log space after the frozen centred shape is applied. Not a frozen constant. |

**Disclosure — one parameter is estimated on blind data.** Taking the level from the
target screen means Design B is not fully pre-specified by frozen constants: one level per
screen, eight in total across 124 pairs, is estimated on pairs the correction has not seen.
This is the design's premise rather than a lapse — the claim under test is that the *shape*
transfers while the level need not — but it is stated here plainly because a reviewer will
and should ask what was fitted on the blind set. Design A, reported alongside, is fully
frozen and estimates nothing on blind data; the pair of them brackets the question.

**Why the comparator had to change.** A target-fitted level gives Design B an advantage the
naive comparator lacks, so an improvement in MACE against the global mean could come entirely
from re-levelling with the frozen shape contributing nothing. The primary comparison is
therefore against a level-only correction fitted on the same screen. The difference between
them is attributable to the shape alone, and that difference is the H2 result.

**A consequence discovered while freezing the constants (26 Dec).** The centring constant
that Design B subtracts equals `level_mean` exactly — an identity of least squares, not a
coincidence. So if the level is also taken as `level_mean`, Design B reduces algebraically
to Design A and the two are the same correction under different names. Design B is a
distinct test **only** if the level is estimated on the target screen. That is a design
choice, not a constant, and it is open: see section 7, item 2.

**Why Design B is primary.** Design A carries the fitting screen's assay-level offset
to a new screen, which assumes the two assays sit at the same level. They need not.
Design B carries only the distance dependence and takes the level from the target
screen, which is the claim actually worth testing: that *the shape of the error
transfers*, whatever the level.

---

### 4a · Inclusion criterion (decision 1)

The −0.699 / −0.297 instability came from an undeclared inclusion choice, so this is
stated in full rather than left to the code.

**Denominator.** All 124 registered pairs. Every reported figure states its numerator
against this denominator, so any exclusion shows up as a visible shortfall rather than
hidden in a row count.

**Analysis set.** A pair enters the primary analysis if all three of
`pred_delta > 0`, `y_delta > 0` and `enh_dist > 0`. This is the same filter the fitting
set used (`analysis/scripts/h1.py`), and it is required rather than chosen: the ratio
`pred/meas` and its logarithm are undefined otherwise.

**Pairs failing it are excluded, counted and reported** — per screen, with the reason.
On the fitting set this removed 52 of 438. A comparable fraction of the blind set will
fail, and that count is itself a result: a model that predicts the wrong sign is a model
whose magnitude cannot be corrected.

**No other exclusion applies to the primary.** Low-power pairs are in, no significance
filter is applied to measured effects, and no distance cutoff is used. Each has a
pre-specified sensitivity analysis in section 5 instead.

**The one judgement here** is that wrong-sign pairs are excluded rather than scored as
maximal error. Excluding them is what the fitting set did, so comparability requires it,
but it flatters every method equally by removing the hardest pairs. The count is
reported for that reason.

### 4b · GM12878 provenance (decision 5)

Fourteen of the 124 pairs come from GM12878 and carry a truncated citation: the
`Reference` field ends in a bare "from" with no source following. Verified directly —
66 of 68 GM12878 rows in the benchmark are affected. An earlier project note claimed
Jurkat shared this defect; that was checked and is false, all 75 Jurkat rows carry a
complete citation.

**Decision: the 14 pairs stay in the primary analysis.** The defect is in a citation
string, not in the data. `chromStart`, `chromEnd`, `distanceToTSS`, `EffectSize` and
`PowerAtEffectSize25` are all present and in range for these rows, and the element
lengths (500–1649 bp) are unremarkable. Dropping 11% of the blind set over a formatting
fault in a metadata field would cost more than it protects.

**Their exclusion is a pre-specified sensitivity analysis** (section 5, item 7).

**Before the run**, one attempt is made to resolve the citation upstream from the
`CRISPR_comparison` source at the recorded commit. The attempt is recorded whether or
not it succeeds; if it fails, the pairs are reported as being of undetermined primary
provenance, which is the honest description.

## 5 · Pre-specified sensitivity analyses

Each is reported whatever it shows. None may be promoted to primary afterwards.

1. **Exclude low-power pairs** (22 of 124). The mirror of the inclusion decision.
2. **Exclude pairs beyond 70 kb** (34 of 124), where the correction extrapolates furthest.
3. **Bootstrap by element** rather than gene, as a check on the clustering choice.
4. **Design A in place of Design B**, to show what carrying the level costs.
5. **Per-screen breakdown.** Eight screens differ in assay and cell type; a pooled
   result that hides an eight-way split is not informative.
6. **Design B with a level pooled across screens** rather than per screen, as a check on
   the per-screen choice.
7. **Exclude the 14 GM12878 pairs** with truncated provenance (section 4b).

---

## 6 · Decision rules, written before the result

- **H2 supported** if Design B reduces MACE against the **level-only-on-target** comparator,
  with a gene-clustered bootstrap 95% interval excluding zero. This is the shape's own contribution.
- **Reported alongside, not as the test**: Design B against the global-mean comparator, which
  mixes the shape's contribution with the re-levelling and will look better for that reason.
- **H2 not supported** if the interval contains zero or the difference favours the
  comparator. This is reported as a negative result, in those words.
- **Shape transfer assessed separately**: whether the blind slope differs from the frozen
  −0.699. No difference detected is the supportive outcome; a detected difference says
  the shape does not transfer even if MACE improves.
- **Underpowered** is a permitted conclusion. With 124 pairs across eight screens and
  22 at zero power, some strata will not support a claim. Saying so is required, not optional.

No result here is a failure of the project. A correction that does not transfer is a
finding about the limits of distance-based correction, and is reported as such.

---

## 7 · What is NOT frozen, and must be before the run

These remain open. The run cannot start until each is closed.

| # | Open item | Effect if left open |
| --- | --- | --- |
| 1 | ~~`shape_centering_constant` missing~~ **RESOLVED 2026-12-26.** Equals `level_mean` exactly, by the OLS identity. Recorded in `frozen_fit.json`. | Closed |
| 2 | ~~Level source for Design B~~ **DECIDED 2026-12-26: level is estimated on the target screen, per screen.** | Closed. Consequences written into section 4. |
| 3 | ~~Decision 1 — inclusion criterion~~ **CLOSED 2026-12-26.** Specified in section 4a. | Closed |
| 4 | ~~Decision 5 — GM12878 provenance~~ **CLOSED 2026-12-26.** Pairs stay; exclusion is sensitivity 7. Section 4b. | Closed |
| 5 | Three reasoning paragraphs in §8.12 of `analysis-choices.md` | Currently drafted straw men awaiting Tarun; not blocking the run, but must be his words before submission |
| 6 | ~~AlphaGenome output Terms of Use~~ **CLOSED 2026-12-26.** Read in full from the official pages; publication is permitted with the prescribed conspicuous notice, saved as `LEGALLY_BINDING_TERMS_OF_USE.txt`. Non-commercial only; credentials are personal and not shareable. | Closed |
| 7 | ~~Per-screen `--api_condition` ontology terms~~ **CLOSED 2026-12-26.** Read off `supported_conditions()`, recorded in `frozen_fit.json` under `cell_type_conditions`. Jurkat resolved to `CLO:0007045` (Clone E6-1, measured) over `EFO:0002796` (imputed). | Closed. See D7. |
| 8 | ~~Per-model frozen constants~~ **CLOSED 2026-12-26.** All five families fitted on their own Gasperini predictions; `frozen_fit.json` `per_model`. `spec_curve.py --score` now requires `--model`. | Closed. See D6. |
| 9 | WTC11 support in the other four families | Open. Each family's arm must resolve this before it is run. Unknown for Borzoi, Cerberus, Enformer, NTv3. |

---

> **AMENDMENT, 2026-12-26 — see `analysis/DEVIATIONS.md` entry D1.**
>
> This document was tagged `1.4.0` with two of §8.12's four stated preconditions unmet: the
> gene-level bootstrap does not exist in any script in this repository, and the MACE endpoint
> has not been power-simulated against the real gene-cluster structure. Until both are done,
> the intervals required by section 6 cannot be computed as specified, and there is no basis
> for distinguishing a null result from an underpowered one. The tag has not been moved or
> recreated. **No blind pair may be scored until both are complete.**

## 8 · Deviation policy

Any departure from sections 3 to 6 after the freeze is recorded in
`analysis/DEVIATIONS.md` — what changed, when, why, and what the result was both before
and after. Deviations are not forbidden; silent deviations are. A deviation discovered
after the fact and recorded honestly costs far less than one found by a judge.

---

## 9 · Freeze record

This document is frozen at tag **1.4.0**. From this point sections 3 to 6 are binding and
any departure is recorded under section 8.

| Field | Value |
| --- | --- |
| Frozen by | Tarun Sathya (authorised by Sathya Krishnasamy, 26 Dec 2026) |
| Date | 2026-12-26 |
| Tag | `1.4.0` |
| Git commit | the commit `1.4.0` points at — recover with `git rev-parse 1.4.0`. A commit hash cannot be written inside the file it commits, so the tag is the record. |
| `analysis/frozen_fit.json` SHA-256 | `4a4e9b59bb3f02cd0a52db441aea120d1b6e476705ff2cce7deaaec672af137c` (5,842 bytes) |
| Open items 1–4 | Closed. 1 and 2 resolved on evidence; 3 and 4 drafted in sections 4a and 4b and signed off 26 Dec 2026. |
| Open items 5–6 | Noted, not blocking the run. Item 5 (Tarun's reasoning paragraphs) is required before submission, not before the run. Item 6 (AlphaGenome output terms) blocks publication of AlphaGenome results only. |

### Blind input manifest hashes, verified at freeze

Each screen's `MANIFEST.json` records the generating script, its arguments, pair counts,
drops, and SHA-256 of the input files it produced. The manifests themselves hash as:

| Screen | Bytes | SHA-256 |
| --- | --- | --- |
| GM12878 | 2,057 | `1b796dfd06cfaa3f4fc337e95bf1c8f0d66236dd753fccefbeb95f70c8445893` |
| HCT116 | 4,337 | `2e15b130b7aca3965ad006eca013a0c322af56816e1bc259b11eb190655991b5` |
| Jurkat | 1,875 | `c3f3014f798b7c64074623d2256497d714b0fa2e7e810e476ad2f9d7b81f729d` |
| K562_DC_TAP | 2,417 | `5c0b9435351f095ab3ce687ff5b4ac4d4382275bd8a8377613d145066cd1fc34` |
| Klann | 2,752 | `6e7d8ad44b2cb15fef1672cefd0da14484407528ed83dc427f678d0ecacab3b5` |
| Reilly | 1,868 | `968735e3d83856ec14b97edc59d2a6d06095ae8a812e99720862296eb865cae6` |
| WTC11 | 2,059 | `e2186412fdc4b1e9612f5956dfc3a1b881dbec430386437a124361d8866ed9a9` |
| Xie | 2,924 | `6e7efd04682166c4b2afc674b0cf690fbcfac9ba2ebc07a7e8f48c28cf2df1b5` |

Any later change to an input file or to the frozen constants will break one of these
hashes, which is the point of recording them here rather than trusting that nothing moved.

### Constants reproduced independently at freeze

All five frozen values were recomputed on 2026-12-26 from
`DATA/seq2func_crispri_eval/results/test_Gasperini_alphagenome/Gasperini_AlphaGenome2_api_rna_seq_results.csv`
following the construction in `analysis/scripts/h1.py`, and matched the recorded values
bit-for-bit: 438 rows, 52 wrong-sign, 386 fitting pairs, intercept +2.396636095536679,
slope −0.6991691943691843, slope_se 0.12004789608467711, level_mean −0.6613081270536667,
level_median −0.15828877799726554. The centring constant was derived in the same pass as
−0.6613081270536667 and shown identical to `level_mean`.
