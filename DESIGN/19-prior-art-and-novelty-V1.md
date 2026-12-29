# 19 — Prior art and novelty audit (V1)

Date: 2026-12-27. Prompted by: "I do not want to put out something that is going to be widely criticized."
Source marking: [V] verified against a source read this session. [U] not verified.

## 1. The headline finding is already published

**Murphy, A. & Koo, P. K. "Benchmarking seq2func models on distal enhancer effects with
CRISPRi screens." Genomics x AI Blog, 25 June 2026. Version v6. Zenodo DOI
10.5281/zenodo.24198935.** Alan Murphy is a postdoc in Peter Koo's lab at CSHL. [V]

Their stated finding: all six models systematically underpredict knockdown magnitude, and the
gap to experimental measurements widens with enhancer-to-TSS distance. Models tested:
Enformer, Borzoi, Cerberus, NTv3, AlphaGenome, AlphaGenome 2. [V]

**The evaluation harness this project runs is theirs**: `Al-Murphy/seq2func_crispri_eval`,
pinned at commit 3628b6044da053e4109e603be14f6086c4c823a1. [V]

Their scope: two K562 screens only — Fulco et al. 2019 (~60 pairs) and Gasperini et al. 2019. [V]

Timeline: first published 25 June 2026 (predates this project). The v6 version carrying
AlphaGenome 2 went up around mid-November 2026 — roughly concurrent with our blind run. [V]

### Consequence
H1 (shrinkage exists) is NOT a discovery of this project. It is Murphy & Koo's published
headline, extending Karollus 2023. The proposal must cite them and position as building on.

## 2. The origin paper

**Karollus, A., Mauermeier, T. & Gagneur, J. "Current sequence-based models capture gene
expression determinants in promoters but mostly ignore distal enhancers." Genome Biology
24(1):56, 27 March 2023. DOI 10.1186/s13059-023-02899-9.** [V]

Defined the in-silico CRISPRi benchmark on Fulco 2019 and Gasperini 2019; found Enformer and
Basenji2 substantially undershoot measured enhancer effects. [V]

## 3. Independent corroboration of underprediction

- "Causal variant underestimation is a major overlooked driver of sequence-to-function model
  underperformance" — reports AlphaGenome severely underestimates high-magnitude eQTLs. [V]
- A Genomics x AI post reports AlphaGenome r = -0.01 past 10 kb for distal regulation. [V]
- Counter-evidence to weigh: the AlphaGenome paper itself claims improved magnitude prediction
  over Borzoi, with high-confidence eQTL effects at Spearman rho = 0.73. [V]

## 4. SIREN — adjacent, NOT a scoop

`github.com/Gabriele-Bambini/siren`. Gabriele Bambini, MSc student, Bocconi/Humanitas. GitHub
only, no journal. [V]

- Data: EPCrisprBenchmark K562, 10,356 pairs. One cell type. [V]
- Model under test: Enformer ISD. Not AlphaGenome. [V]
- Task: binary enhancer-gene calling / ranking. NOT magnitude. [V]
- Baseline: distance + cell-type-matched ATAC, gradient boosting, split-conformal intervals. [V]

**Its "specificity wall" finding is RETRACTED by its own author.** PR #3: the previously
reported cross-cell-type collapse (rho 0.18 K562 held-out vs 0.014 HCT116, 0.040 WTC11) scored
every cell type with K562 ATAC peaks and summarised with raw whole-panel rho — "Both choices
manufacture the collapse." [V]

Overlap with this project is methodological only, and striking: PR #4 describes a frozen
pre-specification committed before reading outcomes, with deviations logged in
`analysis/DEVIATIONS.md` — the same discipline and the same filename. [V]

### Consequence
Cite SIREN as convergent practice, not competition. But "nobody pre-registers in this field"
is NOT claimable. The proposal's transfer claim was softened to "I am not aware of a published
test of whether a correction fitted on one screen transfers to another" (V3).

## 5. A candidate explanation for the failed transfer — HYPOTHESIS ONLY

"Escaping cells dilute CRISPR screen responses unequally across cell types." Xuanrui Huang,
National University of Singapore. Preprint, no journal, no date on page. [V]

- Escape fraction e = share of a perturbation's measured cells whose target was not effectively
  knocked down. Response falls to (1-e)^2 of knocked-down cells'. [V]
- Values, most essential genes: ~half hESC, ~1/3 K562 day 8 and Jurkat, <=1/5 RPE1, HepG2,
  K562 day 6. Non-essential genes: 0.07-0.17. [V]
- Cell types covered: hESC, K562 (d6/d8), RPE1, Jurkat, HepG2, resting CD4+ T. GM12878 absent.
  HCT116 only in a side comparison. [V]
- **Covers gene knockdown/knockout screens. Enhancer screens are NOT mentioned.** Activation,
  drug, in vivo and combinatorial screens explicitly excluded. [V]
- Transfer analogy, directly relevant: predicting hESC from K562, the single-coefficient model
  learned 0.27 using all cells vs 0.45 using knocked-down cells only — all-cell coefficient
  1.65x smaller (95% CI 1.53-1.79), attributable to dilution of the target's ground truth. [V]

### Consequence
Two readings, both useful. (a) If measured < true, then predicted < measured < true, so the
underprediction is WORSE than measured, not an artifact. (b) Escape fraction differs by cell
type, so part of the failed transfer may be differing dilution rather than model behaviour.

**State it as a hypothesis.** The mechanism needs fitness depletion from essential genes;
enhancer CRISPRi on non-essential targets sits in the 0.07-0.17 band, and the paper does not
test enhancer screens.

## 6. Missing citation found

The project tested AlphaGenome 2. The proposal cites only the AlphaGenome 1 Nature paper.
A separate AlphaGenome 2 preprint exists ("AlphaGenome 2 predicts regulatory activity and
variant effects across cell states", ~mid-Nov 2026). Cite what was actually run. [V]

## 7. What survives as this project's own

1. **Four cell types.** Murphy & Koo: K562 only. SIREN: K562 only. No one else has left K562
   on the magnitude question.
2. **Correction, not just measurement.** Murphy & Koo document the bias; nobody corrects it.
3. **The transfer test.** Pre-registered, hashed, powered in advance. SIREN's analogue was
   ranking-based and is retracted.
4. **The flip count.** 30/101 real effects called negligible. Nobody converts magnitude error
   into the decision quantity: what fraction of genuine hits a lab discards.
5. **Specification curve.** Headline moves 2.3x on inclusion rule alone; 2 of 5 variants would
   have "won" post hoc.
6. **A result that disagrees with Murphy & Koo.** Misses not distance-concentrated: 28% beyond
   70 kb vs 31% within. Different metric from theirs, so not a clean contradiction — but
   unexplained, and a reviewer will probe it.

## Open / not checked
- Overlap between the 386-pair fitting set and the 471 K562 benchmark positives — needs
  checking against repo files, not literature.
- Whether AlphaGenome supports primary astrocytes as a condition.
- Whether anyone has applied weighted conformal prediction to CRISPRi effect magnitude.
