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
| Design effect | 1.350 | 1.374 |
| Effective n | 91.9 | 80.0 |

The lost pairs are the easy ones — low-power is unchanged and beyond-70 kb falls by one — so the
arm keeps every hard pair and sheds well-powered close-range ones. Effective n falls about 13%.
With D4's measured rejection rate of 0.250 at full transfer, this arm is a descriptive estimate
with an interval, not a test with a fair chance of rejecting. Recorded before the run.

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
