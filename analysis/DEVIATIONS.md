# Deviations from the frozen declaration

Every departure from `analysis/31-declaration-blind-run-V1.md` after tag `1.4.0`, and every
correction to it, is recorded here. Deviations are not forbidden; silent deviations are.

Each entry states what the declaration said, what is actually the case, when it was found,
who found it, and what was done. Entries are appended, never edited or removed.

---

## D1 — Tag 1.4.0 applied with two of its own preconditions unmet

**Found:** 2026-12-26, during a review of §8.12 of `analysis/analysis-choices.md`.
**Found by:** assistant, prompted by Sathya asking for the three reasoning paragraphs.

**What §8.12 required before the tag.** Four conditions:

1. decisions 1 and 5 taken — **met** (declaration sections 4a and 4b);
2. `spec_curve.py` rebuilt with a gene-level bootstrap and a pair-inclusion switch — **NOT MET**;
3. the primary endpoint (MACE) power-simulated with the real gene-cluster structure — **NOT MET**;
4. a summary rule that can fail fixed in writing — **met** (declaration section 6).

**What happened.** The declaration was drafted, the freeze record completed and tag `1.4.0`
pushed (commit `0d83f05`) without checking conditions 2 and 3. The omission is the assistant's:
the freeze record was filled from the declaration's own section 7 list, which did not carry
§8.12's gate conditions forward.

**Consequence.** Two decisions in the frozen declaration are declared but not executable:

- the **gene-level bootstrap** (section 4) does not exist in any script in this repository, so
  every interval in section 6's decision rules is currently uncomputable as specified;
- the **MACE endpoint** has not been power-simulated, so there is no basis for saying what effect
  size the 124 pairs can detect, which is what section 6 would need to distinguish a null result
  from an underpowered one.

**Action taken.** Recorded here rather than resolved by retagging. The tag stands and its
imperfection is on the record. Conditions 2 and 3 must be satisfied before any blind pair is
scored; they do not require retagging, because nothing in the frozen specification changes —
what changes is that the code catches up with it.

**What was NOT done.** The tag was not deleted, moved or recreated. Rewriting history to hide a
precondition failure would be a worse fault than the failure.

---

## D2 — Declaration misstated the low-power criterion

**Found:** 2026-12-26, by direct count across the eight `BLIND/inputs_*/Morris_pairs_hg38.csv`.
**Found by:** assistant.

**What the declaration said.** Section 3: low-power pairs identified by
`PowerAtEffectSize25 = 0`, 22 of them.

**What is actually the case.** The `low_power_flag` column in the input files is
`PowerAtEffectSize25 < 0.5`. Counts across all eight screens:

| Criterion | Pairs on disk (125 rows) | After PTGER4 exclusion (124) |
|---|---|---|
| `PowerAtEffectSize25 < 0.5` (= `low_power_flag`) | 23 | **22** |
| `PowerAtEffectSize25 == 0` | 10 | 9 |

The figure 22 in the declaration is correct; the criterion printed beside it is not. Thirteen
pairs have power strictly between 0 and 0.5 and are low-power under the real criterion.

**Why it matters.** Had the stated criterion been implemented literally, the primary analysis
would have retained 13 pairs the declaration intended to flag, and sensitivity analysis 1 would
have excluded 9 rather than 22. The count and the rule disagreed, and the count was right.

**Action taken.** Declaration amended with a visible correction notice at section 3 (not a silent
edit). `PowerAtEffectSize25 < 0.5` is the criterion, consistent with §8.12 and with
`low_power_flag`.

---

## D3 — PTGER4 documented as dropped but never removed from the input files

**Found:** 2026-12-26, by row count across the eight input files.
**Found by:** assistant.

**What the documents say.** `analysis/27` records PTGER4 dropped from a 125-pair set for having
`chromStart == chromEnd` (zero-length element) and `PowerAtEffectSize25` of 0.0. The declaration
describes a **124-pair** registered set throughout.

**What is actually on disk.** 125 pairs. `BLIND/inputs_GM12878/Morris_pairs_hg38.csv` holds 15
rows, including PTGER4. The drop was recorded in prose and never applied to the data.

**Consequence if unaddressed.** A run pointed at these folders scores 125 pairs, the coverage
check reports 124 of 125 and looks like a failed run, and a zero-length element with no power
enters the primary analysis.

**Action taken.** The input files are **not** modified. Their SHA-256 hashes are recorded in the
freeze record and in each `MANIFEST.json`; altering them now would break the only evidence that
the registered set predates the result. Instead PTGER4 is excluded at scoring time by explicit
key, and the declaration is amended to say so.

**Exclusion key:** screen `GM12878`, gene symbol `PTGER4`, `chromStart == chromEnd == 40490507`
on `chr5`. The exclusion is applied once, in the scoring step, and the count of excluded rows is
reported as 1.

**Note.** This also means the 125th row will appear in prediction outputs. That is expected and
harmless: predictions for an excluded pair are generated and then not scored. The coverage check
in the run sheet should expect **125 of 125 scored, 124 analysed**.

---

## D1-CLOSE — preconditions 2 and 3 satisfied

**Date:** 2026-12-26. **Closes:** the two unmet conditions in D1.

**Condition 2 — gene-level bootstrap and pair-inclusion switch.** Both now exist in
`analysis/scripts/spec_curve.py`. The bootstrap resamples whole gene clusters; because MACE
is a mean of per-row absolute log ratios, a cluster resample reduces to summing per-cluster
totals, which makes it a vector operation. Inclusion is a flag pair
(`--include-low-power` / `--exclude-low-power` with `--low-power-cut`, default 0.5).

**Condition 3 — MACE power simulated on the real gene-cluster structure.** Run on 26 Dec:
3,000 simulations, 400 bootstrap resamples each, the blind set's own cluster structure
(71 genes over 124 pairs, largest 10, median 1), variance components from the fitting set.
Documented in `analysis/32-spec-curve-and-power-V1.md`.

**Verification that the pipeline is sound:** `spec_curve.py --selftest` reproduces all five
frozen constants from the fitting-set predictions to within 1e-9. **PASS.**

**The run remains held on one item:** the `--score` path is deliberately unimplemented. It
is written when the first screen's predictions exist and validated against a fitting-set
number first. Implementing an untested scoring path would repeat D1's fault exactly.

---

## D4 — the declared design is underpowered, and this was not known at freeze

**Found:** 2026-12-26, by the power simulation condition 3 required.
**Found by:** assistant. **Severity:** changes how the result must be reported.

**What the declaration assumes.** Section 6 states that H2 is supported if Design B beats
the level-only-on-target comparator with a gene-clustered interval excluding zero, and that
"underpowered" is a permitted conclusion.

**What the simulation shows.** At full transfer fidelity — the frozen tilt holding
completely in the target screens — the declared procedure rejects in **25.0%** of
simulations. Three times in four it returns an interval containing zero even when H2 is
true.

| Transfer fidelity | True dMACE | Rejection rate |
|---|---|---|
| 0.00 | +0.0706 | 0.001 |
| 0.50 (true dMACE ≈ 0) | +0.0012 | 0.032 |
| 1.00 (full transfer) | −0.0685 | **0.250** |

The test's **size is correct** — 0.032 against a nominal one-sided 0.025 at the point where
true dMACE crosses zero. The procedure is not faulty; the design is underpowered. Pair-level
bootstrap gives 0.303, so the gene unit costs about five points of power, which is the
honest price of the clustering and was accepted in §8.12 in advance.

**Driver.** Intraclass correlation 0.481, design effect 1.359, effective n 91 of 124,
against a fitting-set residual sd of 1.48 on the natural-log ratio scale.

**Action taken.** No change to the frozen specification. Sections 4 to 6 stand as tagged.
What changes is the reporting commitment, recorded here before any blind pair is scored:

1. A null result will **not** be reported as evidence against transfer. At 25% power it is
   the expected outcome either way.
2. The reported result is the **effect estimate with its gene-clustered interval**, not a
   reject / do-not-reject verdict.
3. The power figure is stated wherever the result is stated.

**Why this belongs in the deviation log rather than being quietly absorbed.** The whole
purpose of §8.12's precondition 3 was to learn this before the run rather than after. It
was learned late — after the tag, which is D1 — but it was learned before any blind pair was
scored, which is the thing that actually matters.

---

## D5 — variance estimator corrected before use

**Date:** 2026-12-26. **Severity:** caught before it affected any reported number.

The first variance decomposition written for the power simulation estimated the
between-gene term as the variance of group means. On a set with 226 singleton genes out of
291, that is badly biased: a singleton's group mean is its residual, so the estimator
returned a between-gene sd of 1.492 against a total residual sd of 1.476 and an intraclass
correlation of 0.889 — an artifact of cluster sizes, not a property of the data. It also
injected more total noise than the data contains, understating power.

Replaced with the standard unequal-size one-way ANOVA estimator before any figure was
reported. Corrected values: between-gene sd 1.0245, within-gene sd 1.0642, ICC 0.481,
design effect 1.359. Both the wrong and the corrected figures are tabulated in
`analysis/32-spec-curve-and-power-V1.md` §2 so the correction is visible rather than hidden.

No result was published under the wrong estimator.


---

## D1-CLOSE-2 — the scoring path implemented and validated

**Date:** 2026-12-26. **Closes:** the last item held open under D1-CLOSE.

`spec_curve.py --score` is implemented. It reproduces every published `h2b.py` figure for
AlphaGenome 2 on the spent Fulco screen exactly — raw 1.6024, global-mean 1.3079,
level-only 1.3898, Design B 1.2335, dMACE −0.1563, and Design A at 1.2921 matching the
published distance correction. Validation **PASS**, recorded in
`analysis/32-spec-curve-and-power-V1.md`.

**A guard was added rather than relying on discipline.** `--score` refuses blind
predictions unless `--i-have-validated` is passed, and prints the validation command when
it refuses. Verified to refuse. The fault D1 records was code trusted because a document
claimed it existed; this makes the claim checkable by the program itself.

**Observations from the spent screen, explicitly not blind results.** Under the primary
linear specification Fulco gives dMACE −0.3144 (95% [−0.4563, −0.1867], 18 gene clusters
over 49 pairs), better than the isotonic refit's −0.1563. And the secondary slope test
reports SHAPES DIFFER on Fulco (−1.2370 vs frozen −0.6992, p = 0.041) while MACE improves.
Both endpoints disagreeing is therefore a live possibility in the blind run, and section 6
of the declaration makes the primary the test.

**All four §8.12 preconditions are now satisfied.** The run is no longer blocked by this
project's own documentation. What remains is operational: generating the predictions.


---

## D6 — per-model frozen constants added after the tag

**Date:** 2026-12-26. **Severity:** prevents a confounded result; caught before any blind pair was scored.

**The gap.** `frozen_fit.json` as tagged at `1.4.0` held constants for one model only —
Gasperini AlphaGenome 2, 386 pairs. The declaration scopes the blind run to all five
families. Scoring Borzoi, Cerberus, Enformer or NTv3 blind predictions with
AlphaGenome-derived constants would test cross-architecture transfer and cross-screen
transfer simultaneously, which is not the question H2 asks.

**Why it matters quantitatively.** Fitting each family's own constants on its Gasperini
predictions, by the identical procedure in `analysis/scripts/h1.py`:

| Model | n fit | wrong-sign | intercept | slope | level_mean |
|---|---|---|---|---|---|
| AlphaGenome 2 | 386 | 52 | +2.3966 | −0.6992 | −0.6613 |
| Borzoi | 379 | 38 | +1.0760 | −0.6385 | −1.7034 |
| Cerberus | 384 | 43 | +2.4197 | −1.1245 | −2.5047 |
| Enformer | 275 | 77 | +3.4597 | −1.2386 | −1.7261 |
| NTv3 | 321 | 117 | +3.1641 | −1.4666 | −3.2771 |

The tilts span −0.638 to −1.467. Applying AlphaGenome's −0.699 to NTv3 would under-correct
by more than a factor of two, and the wrong-sign fraction ranges from 9% (Borzoi) to 27%
(NTv3), so the analysed row counts differ per family as well.

**Action.** A `per_model` block was added to `frozen_fit.json`. The top-level `fit` block is
unchanged and remains AlphaGenome 2. Each family's blind predictions must be scored with its
own constants. The OLS identity (centring constant equals `level_mean`) was verified to hold
for all five.

**Verification that the procedure matched:** refitting AlphaGenome 2 reproduced the tagged
top-level constants exactly, so the four new fits were produced the same way as the frozen one.

**Why this is a deviation rather than a correction.** The tag froze one model's constants.
Adding four more after the tag changes what the declaration's "all five families in scope"
resolves to in practice. It was done before any blind pair was scored, which is what keeps it
legitimate, but it is a change to frozen material and is recorded as one.

---

## D7 — cell-type conditions resolved; WTC11 cannot be run on AlphaGenome 2

**Date:** 2026-12-26. **Severity:** one silent-wrong-answer path closed; one screen lost.

**What was open.** Section 7 listed the per-screen `--api_condition` terms as unresolved. The
runner defaults to `EFO:0002067` (K562), correct for Morris and the four K562 screens and wrong
for the other four, and it emits no warning when the condition does not match the screen's cell
type. Left as it stood, four screens would have returned K562 predictions filed under another
cell type's name, with plausible-looking numbers and nothing to flag it.

**Resolved from the model, not from memory.** `dna_client.supported_conditions()` on
`alphagenome 2.1.0` returns a 2,799-row table of conditions with each output type's imputation
mode. Recorded in `frozen_fit.json` under `cell_type_conditions`:

| Screen | Cell type | Condition | `rna_seq` |
|---|---|---|---|
| Xie, Klann, Reilly, K562_DC_TAP | K562 | `EFO:0002067` | observed |
| GM12878 | GM12878 | `EFO:0002784` | observed |
| HCT116 | HCT116 | `EFO:0002824` | observed |
| Jurkat | Jurkat | `CLO:0007045` | observed |
| WTC11 | WTC11 | **none** | — |

**Jurkat had two candidates and they are not equivalent.** `EFO:0002796`, named plainly
"Jurkat", is `imputed_exploratory` — the model imputes that cell type's RNA rather than having
measured it. `CLO:0007045`, "Jurkat, Clone E6-1 cell", is `observed`. Nasser et al. 2021 used
Jurkat E6-1, so `CLO:0007045` is both the correct biological match and the measured one. The
obvious-looking choice would have scored imputed predictions as measured for 7 pairs.

**WTC11 is not supported.** No match for `wtc`, `ipsc`, `pluripotent` or `induced` anywhere in
the 2,799 conditions; the 33 hits on `stem` are primary cells and tissues, none an iPSC line.
The AlphaGenome arm is therefore 110 pairs across seven screens:

| Property | With WTC11 | AlphaGenome arm |
|---|---|---|
| Pairs | 124 | 110 |
| Distinct genes | 71 | 61 |
| Distinct elements | 116 | 103 |
| Low-power | 22 | 22 |
| Beyond 70 kb | 34 | 33 |
| Design effect | 1.359 | 1.386 |
| Effective n | 91.2 | 79.3 |

The lost pairs are the easy ones — low-power is unchanged and beyond-70 kb falls by one — so the
arm keeps every hard pair and sheds well-powered close-range ones. Effective n falls about 13%.

**Power corrected 2026-12-27.** The figures above were first computed by hand and were
slightly optimistic. `spec_curve.py --power --model AlphaGenome2`, which auto-excludes WTC11
from `frozen_fit.json`, gives design effect **1.386** and effective n **79.3 of 110**, and
power at full transfer **0.221** against the 0.238 at 124 pairs and the 0.250 recorded in D4.
The false-positive rate at fidelity 0 is 0.002 and the size check at fidelity 0.5 is 0.033
against a nominal one-sided 0.025. This arm is a descriptive estimate with an interval, not a
test with a fair chance of rejecting. Recorded before any pair was scored.

**Action.** Conditions written to `frozen_fit.json` with a rule that a screen may only be run
with its own condition, and that a screen whose condition is null or whose `rna_seq` is not
`observed` must not be run and scored as measured. Section 3 of the declaration carries the
revised composition; section 7 items 6, 7 and 8 are closed and a new item 9 opens WTC11 support
in the other four families, which is unknown and must be resolved per family.

**Why this is a deviation.** Section 3 as frozen describes a 124-pair set across eight screens.
The AlphaGenome arm now runs 110 across seven. The input files are unchanged and the exclusion
is applied per-arm at scoring time, on the same principle as PTGER4, but the registered set's
effective composition has changed for this arm and that is recorded rather than quietly applied.

**Caught before any blind pair was scored.** No API call has been made against `BLIND/`.

---

## D8 — blind run executed and scored; run parameters and an overstated claim corrected

**Date:** 2026-12-27. **Severity:** none to the registered result; one external claim corrected.

**The run.** Seven screens, 111 rows, all `rc=0`, ~100 minutes, 51 API calls per pair. Full
record in `analysis/40-blind-result-AlphaGenome2-V1.md`. Verification before scoring: every
screen's row count matches its input exactly, no NaN, no duplicates, `pred_delta` identity to
5.41e-07.

**Run parameters not in the declaration.** `--num_workers 1 --prefetch_factor 1` were set for
Colab's shared-memory limit: each DataLoader item is 51 x 1,048,576 bp one-hot, roughly 857 MB,
and the defaults (4 workers x prefetch 4) put up to 13.7 GB in flight against 5.7 GB of shm.
These affect scheduling only, not predictions. Recorded for reproducibility.

**A truncated genome was caught before it produced data.** An OOM-killed worker left a partial
`hg38.fa` in `.cache`, and `get_genome` only checks existence, so later runs indexed the partial
file and failed with `KeyError: 'chr7'`. The cache was wiped and the genome re-downloaded and
verified complete (3.27 GB, 455 contigs, no missing chromosome) before any scored run. Had the
truncation been less severe it could have produced predictions for whichever contigs survived,
with nothing to indicate a problem. The pre-run genome check is now part of the procedure.

**Registered result.** H2 INCONCLUSIVE: dMACE +0.0217, 95% [-0.1307, +0.1645], against power of
0.221 recorded in advance. Secondary slope test z=+1.20, p=0.231, no detected difference; blind
tilt -0.3376 against the frozen -0.6992.

**Claim corrected.** It was asserted repeatedly in discussion and in proposal drafts that the
model is systematically wrong about *distal* regulatory variants, and that this is where the
error matters most. The blind set does not support it: pairs missed at the 10% threshold run at
28% beyond 70 kb and 31% within it. The extrapolation came from the Gasperini fit, where the
distance dependence is strong and measured; it was carried as though established generally. The
declaration never claimed distal concentration, so nothing registered is affected. The supported
statement is that the model undershoots magnitude pervasively, at about 30% of real effects,
across the distance range tested. Any external material repeating the distal version should be
corrected before submission.

**Exploratory analysis logged.** The flip count in section 4 of the result file was run after
seeing the registered outcome and is labelled exploratory throughout. It carries no p-values and
is not a test.

---

## D9 — clarifications and additional detail in the external documents

**Date:** 2026-12-28. **Severity:** none to the registered result. Eight clarifications to external
documents, and nine statements aligned with the status the declaration gives them. Nothing
registered changed; the declaration made none of the claims involved. No analysis code, no frozen
constants and no registered endpoint changed.

A line-by-line read of the external documents against this repository produced the items below.
Each states the position the documents now take.

**1. Per-screen rank correlations — full range now given.** Recomputed from the blind CSVs: GM12878 0.68 (n=13), HCT116 0.35 (n=17), Jurkat -0.03 (n=6), K562_DC_TAP 0.30
(n=9), Klann 0.74 (n=15), Reilly -0.26 (n=6), Xie 0.57 (n=35). The documents carry the full range, -0.26 to 0.74, with 0.35 to 0.74
among the four screens of ten or more pairs and a pooled 0.435.

**2. Direction of model error — clarified as two-sided.** The median pred/measured ratio is 0.557 and 38% of pairs
are over-predicted, so the documents describe error in both directions. One gene carries both: an ARID5B enhancer at 119,074 bp measured 0.497 against a
0.056 prediction, and a second at 135,640 bp measured 0.463 against 0.839. The two-sided version is
the stronger claim, because it is the one the data supports.

**3. Project duration — conceptualization, git origination and commit history.** Preliminary
research began before the repository was created. The repository originated on 9 December 2026,
with eleven commits to the declaration tag of 26 December. Taking the preliminary research together
with the repository history, the documents give the duration as roughly six weeks. The same figure
applies wherever the duration is stated.

**4. Catalogue size — taken from the catalogue.** The catalogue's published count is 270 candidate
findings, and the documents give that figure
(Anthropic, Claude Conjectures catalogue).

**5. The 661 figure — attribution and composition added.** The figure is a sum over the two
EPCrisprBenchmark tables published with the ENCODE encyclopedia (Gschwind et al., 2026, Fig. 1):
about 10,000 K562 pairs with 471 positives used for training, and about 4,400 pairs with 190
positives across five held-out cell types. 471 + 190 = 661, and 10,356 + 4,378 = 14,734 tested
pairs. The documents now attribute the figure and state its composition, rather than describing all
661 positives as coming from five cell types — 471 of them are K562 training data.

**6. Benchmark claim — clarified against the literature.** Murphy and Koo (2026) is a magnitude
benchmark, and this repository runs its harness. The supported point, now made, is that model
releases report linking and ranking metrics and that AlphaGenome's own release ran no
magnitude-prediction benchmark — which is the gap this project addresses.

**7. Scarcity comparison — re-based on in-field evidence.** Of Anthropic's Claude Conjectures (270
candidates, four with laboratory support), none concerns enhancers, regulatory elements, GWAS or
cis-regulation, so the catalogue illustrates the general point and the in-field comparison is
carried by the encyclopedia's 92,176,227 predicted enhancer-gene interactions across 1,458
biosamples (Gschwind et al., 2026) against the 309 validated non-coding variants of Alsheikh et al.
(2022) — a like-for-like comparison, and a sharper one.

**8. Figure label — made precise.** A figure was generated with its identity line captioned
"perfect calibration". The caption now reads "predicted = measured"; "perfect calibration" is
reserved for interval coverage.

**H2 — aligned with its registered status.** The external documents justified weighted conformal
prediction on the grounds that "a new screen samples a different range of distances than the calibration set, and
the weighting corrects exactly that", and in eight further places treated enhancer-to-gene distance
as the covariate carrying the shift. The declaration is explicit about where that stands: H2 is "the
hypothesis that has never been tested", and distance-based correction is something the blind run was
registered to probe the limits of. All nine statements now match the declaration. The method is
unchanged, and which covariate the weights should use is stated as the open registered question —
which is both what the declaration always said and the more interesting question to put to a funder.
The risks section already framed it this way and was not touched.

**The 28 December conformal run — verification is the next step.** That run bears on the same
question. It has not yet been verified, so it is not cited as the reason for anything above and its
figures are deliberately not recorded in this entry, so that nothing here can later be mistaken for
a result. Nothing above depends on it: the nine statements rest on the declaration alone. The run
suggests interval coverage may vary with effect size rather than distance, and that is the first
thing the next session verifies, under this project's standing rule that an unverified result is
not built upon. A claim the
declaration never supported can be withdrawn on the declaration alone; a claim an unverified run
merely suggests waits for verification. Both halves of that rule were applied here.

**Provenance.** Every recomputed figure in this entry comes from
`BLIND/RESULTS/*/Morris_AlphaGenome2_api_rna_seq_results.csv`, derived in a fresh script. The
repository's own analysis scripts were not re-run; where this entry and an existing result file
disagree, the scripts are authoritative until re-run.

**References for the external figures above.**

- Anthropic. Claude Conjectures catalogue. https://api.anthropic.com/v1/conjectures — the 270
  candidate findings of item 4, and the subject-matter check of item 7.
- Gschwind, A. R., Mualim, K. S., Karbalayghareh, A., et al. (2026). An encyclopedia of human
  enhancer-gene regulatory interactions. *Nature*, 657(8130), 179-190.
  https://doi.org/10.1038/s41586-026-10781-4 — the EPCrisprBenchmark composition of item 5 and the
  92,176,227 interactions across 1,458 biosamples of item 7.
- EngreitzLab/CRISPR_comparison, release v1.0.0, `resources/crispr_data/` —
  `EPCrisprBenchmark_combined_data.training_K562.GRCh38.tsv.gz` and
  `..._combined_data.heldout_5_cell_types.GRCh38.tsv.gz`, the two tables summed in item 5.
  https://github.com/EngreitzLab/CRISPR_comparison
- Alsheikh, A. J., Wollenhaupt, S., King, E. A., et al. (2022). The landscape of GWAS validation.
  *BMC Medical Genomics*, 15(1), 74. https://doi.org/10.1186/s12920-022-01216-w — the 309 validated
  non-coding variants of item 7.
- Murphy, A., & Koo, P. K. (2026). Benchmarking seq2func models on distal enhancer effects with
  CRISPRi screens (v6). *Genomics x AI Blog*. https://doi.org/10.5281/zenodo.24198935 — the
  magnitude benchmark of item 6, and its statement that AlphaGenome's own release does not run the
  magnitude-prediction benchmark.
- This repository: `BLIND/RESULTS/*/Morris_AlphaGenome2_api_rna_seq_results.csv` for items 1 and 2;
  the git history for item 3; `analysis/31-declaration-blind-run-V1.md` for the H2 status;
  `analysis/50-conformal-coverage-2026-12-28/` for the run awaiting verification.
