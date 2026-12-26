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
