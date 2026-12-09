# CSEF 2027 Research Plan — v4 (form blocks, 1000-word limit)

As of 2026-12-01 · Owner: Sathya (operator) / Tarun Sathya (student)
Live doc: https://claude.ai/artifact/3a12PLfn1QHK9WFjEaqyco

> **THIS IS THE ONE TO PASTE INTO THE REGISTRATION FORM.**
> Four blocks, **943 words measured** against the 1000-word ceiling. Headroom 57.
> v3 is kept as `03-research-plan-v3-FORM-BLOCKS.md` for history.

Title registered separately (176 characters, 20 words — both measured):

*Trustworthy Genomic AI: Deterministic Correction of Distance-Dependent Error in AI Prediction of Disease-Causing Regulatory Variants, with Independent Validation and Provenance*

---

## Block 1 · Problem or question being addressed

*267 words*

Most disease-associated genetic variation lies outside genes, in regulatory elements called enhancers that can sit hundreds of kilobases from the gene they control. Deciding which noncoding variant in a patient's genome matters therefore requires predicting how much an enhancer contributes to a gene's expression, not merely whether it does.

Deep learning models now predict this from DNA sequence alone. The newest, such as AlphaGenome, read a megabase and outperform prior models on most variant-effect benchmarks [3].

These models share a documented failure. Karollus and colleagues found that Enformer captures promoter determinants but misses the causal effects of enhancers, particularly at medium and long distances [2]. Later work reproduced the same distance decay independently [5]. Benchmarking six sequence-to-function models against CRISPR interference screens found that all underpredict knockdown magnitude, and that the shortfall widens with enhancer-to-gene distance [6].

So the models rank enhancers approximately correctly while systematically shrinking the size of their effects.

Why this matters now. Large budgets now follow a few groups' AI models in judging which genetic variants matter. Those verdicts are rarely checked independently. A confidently wrong magnitude misdirects patients and research alike. Knowing where they can be trusted, and where they cannot, turns that power into dependable medicine.

Measuring this bias is established. Correcting it is not: the benchmarks quantify the gap and stop there. My question is whether the bias can be corrected by a rule that transfers — fitted on one laboratory's dataset, then applied unchanged to a dataset produced by a different laboratory using a different assay — and whether every number produced can be made reproducible and independently checkable.

---

## Block 2 · Hypothesis

*168 words*

H1. The shortfall is structured, not noise. The discrepancy between predicted and measured effect magnitude varies systematically with enhancer-to-transcription-start-site distance, and that relationship can be estimated as a monotone function from a single dataset. Whether that shortfall is bias or variance is itself a result. This fails if no reliable distance dependence survives accounting for measurement error.

H2. The correction transfers. A distance-aware correction fitted on one dataset and applied unchanged to a dataset from a different laboratory using a different assay will reduce magnitude error, moving the slope of measured on predicted effects toward 1 and lowering mean absolute calibration error. This fails if the correction improves only the dataset it was fitted on. The project lives or dies here: a correction can learn one assay's artifacts rather than a property of the model.

H3. Correcting magnitudes does not cost ranking. Spearman correlation between predicted and measured effects will not degrade materially after correction. This fails if it does, which would make the correction a bad trade.

---

## Block 3 · Method or procedure

*385 words*

No chemicals, drugs, biological materials, human participants or animals are involved, so concentrations and dosages are not applicable. All work is computational, using published measurements and public sequence data, performed on a personal computer and on free or low-cost hosted computing services.

Design. A fit-and-transfer test. The correction is estimated on one dataset and applied, without refitting, to a second dataset never examined during fitting.

Datasets. Fitting set: the Fulco et al. CRISPR interference screen with flow-sorted RNA fluorescence in situ hybridisation, covering 3,744 candidate element–gene pairs across 28 genes in five genomic regions in K562 cells [1]. Held-out set: the HCR-FlowFISH screen, over 325,000 perturbations, released on the ENCODE portal under accession ENCSR455UGU [4]. A different laboratory, assay and analysis model, so transfer is tested rather than re-split. Other published screens or assays may be substituted if needed.

Prediction. For each element–gene pair I compute the distance from element midpoint to annotated transcription start site using GENCODE annotations, then generate predicted effects by scoring reference sequence against sequence with the element ablated. The primary model is Borzoi or Enformer, whose weights are openly released; AlphaGenome may serve as a second model where its terms of use permit. Model version, output head and run date are recorded.

Bias characterisation. For the fitting set I compute the predicted-to-measured ratio per pair and regress it on log distance, fitting a monotone function by isotonic regression with a monotone spline as cross-check, so that sparse distance bins cannot produce non-monotone artifacts.

Correction. Inverting the fitted function gives a multiplicative correction depending only on distance.

Transfer and scoring. The frozen correction is applied to the held-out screen. Before and after correction I report the slope of measured on predicted effect, mean absolute calibration error, and Spearman rank correlation, overall and within distance bins.

Controls. A label-shuffle control destroys the distance relationship and should remove any gain. A within-screen random-split fit gives the optimistic upper bound. A single global rescaling is the naive baseline that the distance-aware correction must beat.

Uncertainty. Pairs are bootstrapped to give confidence intervals on every metric; a gain whose interval includes zero is reported as unresolved.

Provenance. Each run emits a signed manifest listing data URLs, file hashes, model version and code commit, so that a third party can reproduce and verify every reported number.

---

## Block 4 · Bibliography

*123 words. Six references, all peer-reviewed journals or primary repositories.*

1. Fulco CP, Nasser J, Jones TR, et al. Activity-by-contact model of enhancer–promoter regulation from thousands of CRISPR perturbations. *Nature Genetics*. 2019;51(12):1664–1669. doi:10.1038/s41588-019-0538-0

2. Karollus A, et al. Current sequence-based models capture gene expression determinants in promoters but mostly ignore distal enhancers. *Genome Biology*. 2023. doi:10.1186/s13059-023-02899-9

3. Advancing regulatory variant effect prediction with AlphaGenome. *Nature*. 2025. doi:10.1038/s41586-025-10014-0

4. HCR-FlowFISH characterisation of CRISPR-perturbed cis-regulatory elements. *Nature Genetics*. 2021. doi:10.1038/s41588-021-00900-4. Data: ENCODE accession ENCSR455UGU

5. Interpreting cis-regulatory interactions from large-scale deep neural networks. PubMed Central PMC12065635

6. Benchmarking sequence-to-function models on distal enhancer effects with CRISPR interference screens. *Zenodo*. 2026. Record 24198935

All six satisfy CSEF's requirement for credible sources: four journal articles, a PubMed Central record, and a Zenodo deposit with a persistent identifier.

---

## Before pasting

**Word count.** 943 words measured 2026-12-01. Per-block: 267 / 168 / 385 / 123. Headroom 57.
**Do not trim the Controls paragraph** — all three controls are load-bearing and the cheapest
credibility in the project. If the form's counter disagrees with mine, trim the monotone-spline clause
under Bias characterisation instead.

**Author lists.** References 3, 4, 5 and 6 are missing their author lists; reference 2 shows only the
first author. All four add roughly 60 to 80 words against 57 of headroom — **complete at most two
tonight**, or trim further first. The plan is complete and citable without them.

**Citation style.** CSEF's research-plan page requires no particular inline style
(read 2026-12-01), so bracketed numerals are used. Its bibliography line reads "at least three (5)
major references" — internally inconsistent; six satisfies either reading, and it accepts journal
articles, books or internet sites.

**The questionnaire.** CSEF's page states registration must include the form, the **research plan
questionnaire** and the research plan, and that the online questionnaire "describes what additional
forms are needed for life science and possibly hazardous projects." **It is completed online inside
registration — there is nothing to pre-write**, and its output should answer whether Forms 2B and 2C
apply.

**Still open for a reviewer.** Reference 4's title is descriptive rather than the paper's exact title —
verify on the publisher page. Blocks 1 and 3 name ENCODE and Zenodo; both are open and credible, but
neither is on the authorised-source list in Tarun's own project context (GEO, GDC, cBioPortal, NCBI,
IGV). That list is his constraint, not a CSEF rule.

---

## What changed from v3

- **Impact statement** added at the end of Block 1 — the stakes, in plain language
- **"screen" → "dataset"** in the closing question and in H1 and H2, so the plan survives a change of
  assay without re-registration
- **Datasets** permits substitution of other published screens or assays
- **Compute** allows free or low-cost hosted services
- **AlphaGenome** is now conditional on its terms of use, which bar commercial entities and bar
  training other models on its outputs
- **H1** now reports whether the shortfall is **bias or variance** — a result either way
- **Inline citations** bracketed
- **Five redundancies cut**: the Block 4 closing sentence, Karollus's test methodology, the AlphaGenome
  resolution clause, H2's duplicated uncertainty clause, and the benchmark sentence's repetition
- **Not cut:** the Controls paragraph, against v3's own advice

---

*v4. 943 words measured 2026-12-01. Live doc: https://claude.ai/artifact/3a12PLfn1QHK9WFjEaqyco*
