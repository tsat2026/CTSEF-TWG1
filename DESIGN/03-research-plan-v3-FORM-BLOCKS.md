# CSEF 2027 Research Plan — v3 (form blocks, 1000-word limit)

As of 2026-11-30 · Owner: Sathya (operator) / Tarun Sathya (student)
Live doc: https://claude.ai/artifact/3a12PLfn1QHK9WFjEaqyco

> **THIS IS THE ONE TO PASTE INTO THE REGISTRATION FORM.**
> Four blocks, about 962 words against the 1000-word ceiling.

Title registered separately (176 characters):

*Trustworthy Genomic AI: Deterministic Correction of Distance-Dependent Error in AI Prediction of Disease-Causing Regulatory Variants, with Independent Validation and Provenance*

---

## Block 1 · Problem or question being addressed

*241 words*

Most disease-associated genetic variation lies outside genes, in regulatory elements called enhancers that can sit hundreds of kilobases from the gene they control. Deciding which noncoding variant in a patient's genome matters therefore requires predicting how much an enhancer contributes to a gene's expression, not merely whether it does.

Deep learning models now predict this from DNA sequence alone. AlphaGenome reads one megabase of sequence and predicts functional genomic measurements at single-base resolution, outperforming prior models on most variant-effect benchmarks (reference 3).

These models share a documented failure. Karollus and colleagues tested Enformer against observational studies and perturbation assays and found that it captures promoter determinants but misses the causal effects of enhancers, particularly at medium and long distances (reference 2). Later work reproduced the same distance decay independently (reference 5). Public benchmarking of six sequence-to-function models against CRISPR interference screens found that all six underpredict knockdown magnitude, and that the shortfall widens as enhancer-to-gene distance grows (reference 6).

So the models rank enhancers approximately correctly while systematically shrinking the size of their effects.

Measuring this bias is established. Correcting it is not: the benchmarks quantify the gap and stop there. My question is whether the bias can be corrected by a rule that transfers — fitted on one laboratory's screen, then applied unchanged to a screen produced by a different laboratory using a different assay — and whether every number produced can be made reproducible and independently checkable.

---

## Block 2 · Hypothesis

*166 words*

H1. The shortfall is structured, not noise. The ratio of predicted to measured knockdown magnitude varies systematically with enhancer-to-transcription-start-site distance, and that relationship can be estimated as a monotone function from a single screen. This fails if no reliable distance dependence survives accounting for measurement error.

H2. The correction transfers. A distance-aware correction fitted on one screen and applied unchanged to a screen from a different laboratory using a different assay will reduce magnitude error, moving the slope of measured on predicted effects toward 1 and lowering mean absolute calibration error. This fails if the correction improves only the screen it was fitted on. The project lives or dies here, and the outcome is uncertain: a correction can learn one assay's artifacts rather than a property of the model.

H3. Correcting magnitudes does not cost ranking. Spearman correlation between predicted and measured effects will not degrade materially after correction. This fails if it does, which would make the correction a bad trade.

---

## Block 3 · Method or procedure

*405 words*

No chemicals, drugs, biological materials, human participants or animals are involved, so concentrations and dosages are not applicable. All work is computational, using published measurements and public sequence data, performed on a personal computer and free hosted services.

Design. A fit-and-transfer test. The correction is estimated on one screen and applied, without refitting, to a second screen never examined during fitting.

Datasets. Fitting set: the Fulco et al. CRISPR interference screen with flow-sorted RNA fluorescence in situ hybridisation, covering 3,744 candidate element–gene pairs across 28 genes in five genomic regions in K562 cells (reference 1). Held-out set: the HCR-FlowFISH screen, over 325,000 perturbations, released on the ENCODE portal under accession ENCSR455UGU (reference 4). A different laboratory, assay and analysis model, so transfer is tested rather than re-split.

Prediction. For each element–gene pair I compute the distance from element midpoint to annotated transcription start site using GENCODE annotations, then generate predicted effects by scoring reference sequence against sequence with the element ablated. The primary model is Borzoi or Enformer, whose weights are openly released; AlphaGenome, accessed through its free non-commercial research API, is the second model, testing whether the correction holds across architectures. Model version, output head and run date are recorded for every prediction.

Bias characterisation. For the fitting set I compute the predicted-to-measured ratio per pair and regress it on log distance, fitting a monotone function by isotonic regression with a monotone spline as cross-check, so that sparse distance bins cannot produce non-monotone artifacts.

Correction. Inverting the fitted function gives a multiplicative correction depending only on distance. One extended variant additionally uses chromatin activity and contact frequency, to test whether distance alone suffices.

Transfer and scoring. The frozen correction is applied to the held-out screen. Before and after correction I report the slope of measured on predicted effect, mean absolute calibration error, and Spearman rank correlation, overall and within distance deciles.

Controls. A label-shuffle control destroys the distance relationship and should remove any gain. A within-screen random-split fit gives the optimistic upper bound. A single global rescaling is the naive baseline that the distance-aware correction must beat.

Uncertainty. Pairs are bootstrapped to give confidence intervals on every metric; a gain whose interval includes zero is reported as unresolved.

Provenance. Each run emits a signed manifest listing data URLs, file hashes, model version and code commit, so that a third party can reproduce and verify every reported number.

---

## Block 4 · Bibliography

*About 150 words. Six references, all peer-reviewed journals or primary repositories.*

1. Fulco CP, Nasser J, Jones TR, et al. Activity-by-contact model of enhancer–promoter regulation from thousands of CRISPR perturbations. *Nature Genetics*. 2019;51(12):1664–1669. doi:10.1038/s41588-019-0538-0

2. Karollus A, et al. Current sequence-based models capture gene expression determinants in promoters but mostly ignore distal enhancers. *Genome Biology*. 2023. doi:10.1186/s13059-023-02899-9

3. Advancing regulatory variant effect prediction with AlphaGenome. *Nature*. 2025. doi:10.1038/s41586-025-10014-0

4. HCR-FlowFISH characterisation of CRISPR-perturbed cis-regulatory elements. *Nature Genetics*. 2021. doi:10.1038/s41588-021-00900-4. Data: ENCODE accession ENCSR455UGU

5. Interpreting cis-regulatory interactions from large-scale deep neural networks. PubMed Central PMC12065635

6. Benchmarking sequence-to-function models on distal enhancer effects with CRISPR interference screens. *Zenodo*. 2026. Record 24198935

All six satisfy CSEF's requirement that web references come from credible science or engineering sources: four are journal articles, one is a PubMed Central record, and one is a Zenodo deposit with a persistent identifier.

---

## Before pasting

**On plagiarism.** The form warns that any copied text must be cited or it counts as plagiarism. Every sentence in blocks 1 to 3 is original prose — nothing is lifted from a source, and the findings attributed to references 2, 3, 5 and 6 are paraphrased with the reference cited inline. There are no quotation marks anywhere in the plan, which is deliberate: paraphrase with a citation is safer than a quote. If you add anything of your own before pasting, keep to that rule.

**Word count.** Blocks 1 to 4 total roughly 962 words against the 1000-word ceiling. The per-block counts are marked above. If the form's counter disagrees, block 3 is the place to trim — the extended-variant sentence under Correction and the second half of Controls can go without weakening the plan.

**Author lists.** References 3, 4, 5 and 6 are missing their author lists, and reference 2 shows only the first author. Each takes about a minute: open the linked publisher page and copy the author line. Do this before pasting if you have time tonight, and after submitting if you do not — the plan is complete and citable without them, and registration can receive additions later through your returning-user account. Completing all four will add roughly 60 to 80 words, which the headroom covers.

**Two statements a reviewer may question.** First, reference 4's title here is descriptive rather than the paper's exact title, which I was not able to confirm — verify it on the publisher page. Second, blocks 1 and 3 name ENCODE and Zenodo as data sources; both are open and credible, but neither appears on the authorised-source list recorded in your own project context, which names GEO, GDC, cBioPortal, NCBI and IGV. That list is your own constraint rather than a CSEF rule, so it is your call, not the registration chair's.

**What this version is.** v3 is the form-fitted plan. v1 remains the full descriptive plan with the six-section structure, the three-generation prior-art argument and the open-items list — keep it, because the research report in February needs that depth and the form does not.
