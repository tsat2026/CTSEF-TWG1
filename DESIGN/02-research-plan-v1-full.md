# CSEF 2027 Research Plan — v1 (full descriptive plan)

As of 2026-11-30 · Owner: Sathya (operator) / Tarun Sathya (student)
Live doc: https://claude.ai/artifact/L5kNXL5WJNChcTpiCrZ1jZ

> This is the deep version, for the February research report and for defending the
> project to a judge. **For the registration form, paste v3 instead**
> (`03-research-plan-v3-FORM-BLOCKS.md`).

No wet lab, no human subjects, no animals — public data and a laptop.

Trust tagging used throughout: `[read]` = source opened 2026-11-30 · `[past chat]` = carried
from an earlier session, unverified · `[inferred]` = reasoning.

---

## 1 · Project title

**Trustworthy Genomic AI: Deterministic Correction of Distance-Dependent Error in AI Prediction of Disease-Causing Regulatory Variants, with Independent Validation and Provenance**

**Locked 30 November 2026.** This is the registered title, at 176 characters. The registration form states a 30-word limit and a 180-character limit; the character limit is the binding one, and 176 leaves four characters of margin. Two longer forms exist for other purposes:

- **Descriptive form, 28 words**, for the research report and abstract where no limit applies: *Trustworthy Genomic AI: Measuring, Deterministically Correcting and Independently Validating Systematic Distance-Dependent Error in AI Systems That Predict Disease-Causing Regulatory Variants, With Verifiable Provenance and Attestation for Every Result*
- **Board and conversation form, 10 words**: *Trustworthy Genomic AI: Correcting Distance-Dependent Underestimation in Regulatory Variant Prediction*

The short form matters more than it looks. CSEF states that the title is seen apart from the project itself — in judging assignments, the category list and publicity (https://ctsciencefair.org/student-guide/project-title/) — so it gets read cold, in a list, by whoever assigns judges. That page sets no length limit and warns only against playful or cute titles.

Each clause of the title is a claim a judge can audit, so each one has to be built: *deterministic correction* means a fixed function, a pinned model version and byte-identical reruns; *independent validation* means the held-out screen is never inspected during fitting; *provenance* means a signed manifest a third party can check. The phrase *disease-causing* obliges the decision layer — the title is the reason that section is not optional.

---

## 2 · Problem and question

**The question: can the known shrinkage in how genome AI models score far-away DNA switches be corrected by a rule that transfers to an experiment the correction was never fitted on?**

Most disease-associated genetic variation does not sit inside genes. It sits in enhancers — regulatory switches that can be hundreds of kilobases from the gene they control. Deciding which variant in a patient's genome matters therefore depends on predicting how much a given enhancer contributes to a gene's expression, not merely whether it does.

Deep learning models now do this from DNA sequence alone. AlphaGenome takes a 1-megabase sequence and predicts functional genomic tracks at single-base resolution, reaching state-of-the-art performance on 22 of 24 track-prediction tasks and 25 of 26 variant-effect tasks. `[read: Nature, s41586-025-10014-0]`

But these models have a specific, documented failure. Confronting Enformer against two observational studies and five perturbation assays, Karollus and colleagues found that it largely captures what determines promoter activity, yet fails to capture the causal effects of enhancers, notably in medium to long distances and particularly for highly expressed promoters. `[read: Genome Biology, s13059-023-02899-9]` Their conclusion is blunt: the model strongly underestimates the effect of known enhancers, especially distal ones. A later interpretability study reproduced the same distance decay independently. `[read: PMC12065635]`

So the models get the *ordering* of enhancers roughly right while systematically shrinking the *size* of their effects, and the shrinkage grows with distance.

### What is already done — and what this leaves

This has to be said plainly, because it decides what the project can claim. **Measuring the shrinkage is no longer novel.** A public benchmark has already scored four sequence-to-function models against two CRISPRi screens and found that all of them systematically underpredict knockdown magnitude, with the gap widening as enhancer-to-TSS distance grows; AlphaGenome led at Pearson r = 0.67 on the Fulco screen and 0.45 on the Gasperini screen. `[read: Zenodo 21383205]` A newer run extended this to six models and reported that AlphaGenome 2's predictions reach over 90% of measured knockdowns on average out to 100 kb. `[read: Zenodo 24198935]`

What no one has published is a **correction**. The benchmarks quantify the gap and stop there. That is the opening: not re-measuring a known bias, but building a distance-aware correction and testing whether it generalizes to a screen generated by a different laboratory with a different assay. A correction that only works on the data it was fitted to is worthless; one that transfers is a usable tool.

### The three-generation progression — the answer to "isn't this solved?"

| Generation | Question | Status |
| --- | --- | --- |
| 1 · Can models predict regulatory and editing effects from sequence? | Enformer, Borzoi, AlphaGenome. Shiven Jha's 2026 ISEF Grand Award CRISPR off-target model sits here. | **Answered.** Yes, well enough to be useful. |
| 2 · How wrong are they, and in what structured way? | Karollus 2023; the Zenodo benchmarks. | **Answered.** Measured. |
| 3 · Can the error be corrected, does the correction transfer, and can the pipeline be proved? | This project. | **Open.** |

The sentence to say to a judge: *"Jha's project and mine are not competing answers to one question. His builds a predictor that supports a safety decision. Mine asks whether predictors of that family report magnitudes you can act on — and when they don't, corrects it and proves what produced the correction."*

The lineage is direct. Jha brought in 3D genome architecture *because spatial proximity governs regulatory effect*. This project's central finding is that the error in these models is **distance-dependent**. Same underlying variable, attacked from opposite ends — he used distance and contact as input features; this treats distance as the axis along which the model systematically fails. If adding contact data *does* fix the compression (section 4.3, step 2), that shows his architectural intuition was right for a reason nobody had quantified.

Why "already solved" is the weakest objection: the underestimation was published in 2023 and is still being reproduced in 2026; the newest models still have it; and nobody has published a correction. Three years, six model generations, same bias, no fix. A problem every new model generation re-measures and none has fixed is not solved — it is standing.

### Why it matters

A clinician or researcher ranking candidate causal variants in a patient's genome needs effect sizes, not just an ordering. If every distal enhancer's predicted contribution is shrunk — and shrunk more the further out it sits — then genuinely important long-range regulatory variants are pushed below the threshold at which anyone investigates them. Correcting a known, measurable, distance-dependent bias makes those variants visible again. The correction is also cheap to apply: it post-processes predictions the model already makes, so it costs nothing to adopt.

Note for all write-ups: DeepMind states that AlphaGenome predictions are for theoretical modelling and research purposes only and must not be used clinically. Nothing here should read as a clinical tool.

---

## 3 · Hypotheses

Three hypotheses, each stated so that a result can contradict it.

**H1 · The shrinkage is structured, not noise.** The ratio of predicted to measured knockdown magnitude for an enhancer–gene pair varies systematically with the distance between the enhancer and the transcription start site, and that relationship can be estimated as a smooth function from a single CRISPRi screen.

*Fails if* the predicted-to-measured ratio shows no reliable dependence on distance once pair-level noise and measurement error are accounted for.

**H2 · The correction transfers.** A distance-aware correction fitted on one screen, applied unchanged to a screen produced by a different laboratory using a different assay, will reduce magnitude error compared with the uncorrected predictions — bringing the slope of measured on predicted effects closer to 1 and lowering mean absolute calibration error.

*Fails if* the correction improves the fitted screen but leaves the held-out screen no better, or worse. This is the hypothesis the project lives or dies on, and it is genuinely uncertain: a correction can easily learn one screen's assay quirks rather than a property of the model.

**H3 · Correcting magnitudes does not cost ranking.** Applying the correction will not meaningfully degrade the rank correlation between predicted and measured effects.

*Fails if* Spearman correlation on the held-out screen drops materially after correction — which would mean the correction trades a usable ordering for a better-looking scale, a bad trade.

**H4 · The correction changes a decision.** *(The decision layer — added because the title says "disease-causing," and because the two comp-bio projects that reached STS top-3 both paired computation with a biological validation or decision layer `[past chat]`.)* Re-ranking noncoding variants associated with one disease, before and after correction, materially changes which variants a researcher would prioritise, and the variants the correction promotes have independent support — tissue-matched eQTL evidence, conservation, or known disease biology.

*Fails if* the ranking barely moves, or if the promoted variants have no more independent support than the ones they displace.

H3 matters because the models' ranking ability is their current practical value. A correction that improves calibration while wrecking ranking would be a negative result worth reporting, not a success.

---

## 4 · Procedures and methodologies

Entirely computational. No laboratory work, no human participants, no animals, no chemicals or biological agents. All data are already-published, publicly released measurements on immortalised cell lines.

### 4.1 Experimental design

The design is a fit-and-transfer test. A correction is estimated on one published CRISPRi screen and then applied, without any refitting, to a second screen produced by a different laboratory using a different assay. The second screen is never examined while the correction is being built.

| Role | Dataset | Why this one |
| --- | --- | --- |
| Fitting set | Fulco et al. CRISPRi-FlowFISH — 3,744 candidate element–gene pairs, 28 genes across 5 genomic regions spanning 1.1–4.0 Mb in K562 cells, targeting DNase-hypersensitive elements within 450 kb of each gene (Nat Genet 2019, doi:10.1038/s41588-019-0538-0) | One enhancer at a time with a bulk readout, so per-pair effect sizes are comparatively precise |
| Held-out set | HCR–FlowFISH, over 325,000 perturbations, released on the ENCODE portal under accession ENCSR455UGU (Nat Genet 2021, doi:10.1038/s41588-021-00900-4) | Different laboratory, different assay chemistry, different analysis model — a real transfer test, not a re-split |
| Second held-out set, if time allows | Gasperini et al. screen, as used in the public benchmark (Zenodo 21383205) | Larger and noisier; shows whether the correction survives a harder setting |

**Models — two, not one.** The primary model is **Borzoi or Enformer**, whose weights are openly released, so the correction can be fitted without licence ambiguity. **AlphaGenome**, via its free non-commercial research API, is the second model. Running two does three things at once: it earns the "AI Systems" plural and model-independence implied by the title, it removes the AlphaGenome terms-of-use question from the critical path (section 4.5), and a correction that holds across two architectures is evidence about the predictions rather than about one model.

**The decision layer.** After the transfer test, take noncoding variants associated with one specific disease from GWAS Catalog or ClinVar, rank them by predicted regulatory effect before and after correction, and report both whether the ranking changes materially and whether the variants the correction promotes have independent support. The AlphaGenome Atlas — pre-computed effect scores across 9 billion human variants, at higher query rates than live prediction — is the practical way to do this without quota pressure.

### 4.2 Data collection

1. Download measured enhancer–gene effect sizes from each study's supplementary tables and from the ENCODE portal. No new data are generated.
2. For every element–gene pair, compute the genomic distance from the element midpoint to the gene's annotated transcription start site using GENCODE annotations.
3. Generate predicted effects for each pair, scoring the reference sequence against the sequence with the element ablated or repressed, in the matching cell type.
4. For AlphaGenome, use the RNA-seq output head with GENCODE-exon aggregation rather than the CAGE head — the public benchmark found the choice of output track changes results, and that this head performed better on the larger screen. `[read: Zenodo 21383205]`
5. Record the model version, output head and date for every prediction run, so results stay reproducible when the model is updated.

### 4.3 Data analysis

1. **Characterise the bias.** For the fitting set, compute the ratio of predicted to measured effect per pair and regress it against log distance to TSS. Fit a monotone function — isotonic regression, with a monotone spline as a cross-check — so the correction cannot invent non-monotone wiggles from sparse distance bins.
2. **Build the correction.** Invert the fitted function to give a per-pair multiplicative correction depending only on distance. Then test one extended version that also uses chromatin activity and contact frequency, the two quantities the Activity-by-Contact model combines, to see whether distance alone is sufficient.
3. **Transfer.** Apply the frozen correction to the held-out screen's predictions. No parameter is re-estimated.
4. **Score.** On the held-out screen, before and after correction: slope of measured on predicted effect (target 1.0), mean absolute calibration error, and Spearman rank correlation. Report all three in overall terms and within distance deciles, since the whole claim is distance-dependent.
5. **Controls.** Three, each able to expose a spurious result: a label-shuffle control that destroys the distance–ratio relationship and should remove any gain; a within-screen random-split fit, giving the optimistic upper bound that a transferred correction should fall short of; and an intercept-only global rescaling, the naive baseline the distance-aware correction must beat to justify itself.
6. **Uncertainty.** Bootstrap pairs to put confidence intervals on every reported metric. A gain whose interval includes zero is reported as unresolved, not as an improvement.

### 4.4 Software, provenance and the determinism claim

Python with pandas, NumPy, SciPy and scikit-learn; the AlphaGenome API client for predictions; Borzoi or Enformer run locally or on a free Colab GPU session.

**The provenance record.** Each run emits a signed manifest listing every data source URL with a file hash, the model version string, the output head, the code commit and a timestamp, such that a third party can re-run the pipeline and verify they obtained the same numbers. Code and notebooks live in a version-controlled repository with a data-provenance file recording every download URL and access date.

**Scope discipline on this layer:** the science is the correction and whether it transfers. The provenance record is the integrity layer around it. Keep that proportion — it must not become a cryptography subproject wearing a genomics title. A signed manifest is days of work, not months.

**What "deterministic" means here, and what it does not.** The claim a judge will test is this: the *correction and the record* are deterministic, even though the predictor is not. Specifically — the correction is a fixed function of distance, so the same prediction always yields the same corrected value; the model version is pinned and recorded; inputs are hashed; a third party re-running the pipeline obtains byte-identical results. What must **not** be claimed: that the AI has been made deterministic, or that the correction removes uncertainty. It does not. It removes a *systematic* error and leaves the noise, with bootstrap intervals reported.

### 4.5 Risks and safety precautions

There are no physical, chemical or biological hazards. Work is performed on a personal computer using published data; nothing is cultured, handled or administered. No chemicals or drugs are used, so dose information is not applicable.

The risks that do exist are to the integrity of the result, and each has a precaution:

- **Fitting to one assay's quirks.** Precaution: the held-out screen is never inspected during fitting, and the label-shuffle control is run before any result is believed.
- **A moving model.** AlphaGenome is actively updated and a newer version already behaves differently on these screens. Precaution: pin and record the model version for every run; re-run the whole analysis if the version changes.
- **API terms — RESOLVED WITH MITIGATION 2026-11-30.** The AlphaGenome API is offered free of charge for non-commercial use, and its documentation states that live predictions suit analyses of thousands of predictions rather than millions — which is exactly this project's scale (3,744 pairs plus a held-out subset). `[read: alphagenomedocs.com; github.com/google-deepmind/alphagenome]` However, reported terms forbid using outputs to train other machine learning models, and fitting an isotonic regression on AlphaGenome outputs is arguably covered by that clause. `[read: secondary reports; the Terms of Use themselves NOT read]` Mitigation, already folded into section 4.1: make an open-weights model (Borzoi or Enformer) the primary, and use AlphaGenome as the second model. This removes the question from the critical path. Still to do: read the actual Terms of Use.
- **Overstating a small effect.** Precaution: bootstrap intervals on everything; a null or negative result is written up as such.
- **Programming level.** The project needs API calls, dataframe joins, isotonic regression and a bootstrap — solid intermediate Python, against a recorded starting point of introductory. `[read: 10_PROJECT_FEASIBILITY_AND_APPROACH.md]` This is the real binding constraint, not compute. Budget learning time; if it bites, do AlphaGenome-primary first and add the second model later.

### 4.6 Feasibility, confirmed 2026-11-30

| Dimension | Finding |
| --- | --- |
| Money | $0, up to ~$50 if Colab Pro is wanted for convenience |
| Compute | No GPU required for the hosted API; a free Colab GPU session suffices for Borzoi inference on a few thousand sequences. The correction fits on a laptop in seconds |
| Data delay | **None.** Every dataset is open download — no application, no data-use agreement, no controlled access |
| Scale fit | Exact. The API documentation describes the free tier as suiting analyses of thousands of predictions; this project needs thousands |

The important negative: **no controlled-access data anywhere.** This project uses cell-line perturbation measurements, not individual human genotypes, so there is no dbGaP application, no institutional sponsor and no months of waiting — the thing that would actually have killed a three-month timeline.

Caveat on sources: ENCODE and Zenodo are outside the authorised-source list recorded in the project context (GEO, GDC, cBioPortal, NCBI, IGV). That list is a self-imposed constraint, not an ISEF rule — ISEF cares about human subjects and tissue, not which open repository supplied the file.

### 4.7 Timeline

December 2026: assemble datasets, compute distances, read the ISEF rules and the API terms. January 2027: generate predictions, characterise the bias, build the correction. February 2027: transfer test, controls, bootstrap, decision layer, write-up. All research occurs after January 2026 and so falls inside the ISEF research-window rules, which must be confirmed against the 2027 rules book.

---

## 5 · Bibliography

Six references, which covers the plan whether CSEF wants three or five. Every one was located on its own publisher or repository page on 2026-11-30. **One is complete; five need their full author lists copied from the paper itself before submission** — do not fill author names from memory, because a fabricated citation in a research plan is the one error an SRC reviewer will certainly catch.

| # | Reference | Status |
| --- | --- | --- |
| 1 | Fulco CP, Nasser J, Jones TR, Munson G, Bergman DT, Subramanian V, Grossman SR, Anyoha R, Doughty BR, Patwardhan TA, Nguyen TH, Kane M, Perez EM, Durand NC, Lareau CA, Stamenova EK, Lieberman Aiden E, Lander ES, Engreitz JM. "Activity-by-contact model of enhancer–promoter regulation from thousands of CRISPR perturbations." *Nature Genetics* 51(12):1664–1669, 2019. doi:10.1038/s41588-019-0538-0 | **Complete** |
| 2 | Karollus A, et al. "Current sequence-based models capture gene expression determinants in promoters but mostly ignore distal enhancers." *Genome Biology*, 2023. doi:10.1186/s13059-023-02899-9 · PubMed 36973806 | Author list and volume/pages to add |
| 3 | "Advancing regulatory variant effect prediction with AlphaGenome." *Nature*, 2025. doi:10.1038/s41586-025-10014-0 · PMC12851941 | Author list, volume and pages to add |
| 4 | HCR–FlowFISH study establishing CRISPR-perturbation readout of cis-regulatory elements with the CASA analysis model, over 325,000 perturbations; data at ENCODE accession ENCSR455UGU. *Nature Genetics*, 2021. doi:10.1038/s41588-021-00900-4 | Title and author list to add — this is the held-out dataset, so get it exactly right |
| 5 | "Interpreting cis-regulatory interactions from large-scale deep neural networks." PMC12065635 | Journal, year and author list to add |
| 6 | "Benchmarking seq2func models on distal enhancer effects with CRISPRi screens." Zenodo, 2026. Records 21383205 and 24198935 | Author and version to add. Cite it — it is the closest prior art and the plan is honest about that |

---

## 6 · What is still unverified

None of these block registration. All of them block starting the research.

- [ ] **Five author lists** for references 2 to 6. One minute each.
- [ ] **AlphaGenome's Terms of Use, read directly.** Free non-commercial use and the thousands-scale fit are confirmed; the no-training-other-models clause is from secondary reports only. Mitigated by making Borzoi/Enformer primary, but read the terms.
- [ ] **That the API can score element ablation as described.** The public benchmark evidently did this, so it is likely possible, but the exact scoring call has not been confirmed against the API documentation.
- [ ] **The ISEF 2027 research window.** A prior session worked out that research from January 2026 onward should qualify under the 12-month and 18-month rules, but that was reasoning from the 2026 rules, not read from the 2027 rules book (https://sspcdn.blob.core.windows.net/files/Documents/SEP/ISEF/2027/Rules/Book.pdf). Confirm it.
- [ ] **Which CSEF category this project enters.** Life-science projects are judged 11 March 2027, physical-science 12 March, so the choice has a practical consequence. This title leans computational, so the category probably should too. A prior session noted that across 2024–2026 no genomics or protein-folding computational project won a top ISEF award while AI interpretability won first place in computer science `[past chat]` — worth asking the registration chair which way a project like this travels better.
- [ ] **The Fulco supplementary table's exact effect-size column**, and what is actually inside ENCODE accession ENCSR455UGU. Neither file has been opened.
- [ ] **The Gasperini screen's citation**, which was not located — only referenced through the benchmark.
- [ ] **Who wrote the benchmark on Zenodo.** Its second version appeared mid-November 2026. If the same group is working toward the correction, the window on this project is narrower than it looks, and that is worth knowing in week one rather than week eight.

The last item is the one with real strategic weight. Everything else is paperwork.
