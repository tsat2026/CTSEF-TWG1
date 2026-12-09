# CSEF 2027 — The Project Case (V1)

**Trustworthy Genomic AI: Deterministic Correction of Distance-Dependent Error in AI Prediction of Disease-Causing Regulatory Variants, with Independent Validation and Provenance**

Written 2026-11-30 · Owner: Sathya (operator) / Tarun Sathya (student)
Companion: `10-visual-narrative-V1.html` · Set version: **V1**

Trust tags, same convention as the rest of `DESIGN\`:
`[read]` opened this session · `[past chat]` carried forward, unverified · `[inferred]` reasoning on a verified fact · `[NOT READ]` gap left open.

---

## Correction box — four facts now resolved to the resume

The handoff and the memory notes disagreed with the primary documents. Per instruction, **the resume wins.**

| Claim | Earlier version | Corrected, from the resume |
|---|---|---|
| Proteogenomics institution | IIT Madras Online `[past chat]` | **IIT Bombay**, NPTEL platform `[read]` |
| Math-of-ML institution | IIT Madras Online `[past chat]` | **Indian Institute of Science**, NPTEL `[read]` |
| Class standing | top 10% `[past chat]` | **top 2%** `[read]` |
| Volunteer hours | — | **120 hrs** Midstate Medical Center `[read]`, though an earlier cut of the resume says 55 `[read]` — one conflict left open |

Two more items that need fixing in the source documents, not here: both resumes describe Tarun as a **sophomore** when he is in grade 11, and the pharmacogenetics line reads **"CYP2DG"**, which `[inferred]` is a typo for **CYP2D6**.

---

## 1. The crux

Deep-learning models read raw DNA and predict how much a distant regulatory switch contributes to a gene's activity. They get the **order** roughly right and the **size** systematically wrong, and the error grows the further the switch sits from the gene. The error has been measured for three years and never corrected. This project fits the correction on one laboratory's data, then applies it **unchanged** to a different laboratory's data to find out whether the fix is a real property of the model or just an artifact of one experiment.

> **Punchline.** Everyone has been reporting the thermometer is wrong. This project recalibrates it, then checks the recalibration on a thermometer it has never seen.

---

## 2. Why it matters

Most disease-associated genetic variation does not sit inside genes. It sits in enhancers, regulatory switches that can act from hundreds of thousands of base pairs away `[read]` (research plan Block 1).

That turns a clinical question into a quantitative one. Asking *whether* an enhancer touches a gene is not enough. To decide which noncoding variant in a patient's genome is worth acting on, you need to know **how much** that enhancer contributes. Ranking alone cannot tell you whether a variant crosses a threshold worth a clinician's attention.

Now layer the known bias on top. If predicted effect sizes shrink with distance, then the variants that get most under-weighted are precisely the **far-away** ones. The failure is not random noise, it is a systematic bias against a specific and clinically interesting class of variant.

> **What this forecloses.** A ranked list that looks sensible while quietly demoting an entire category of causal variant. Ranking metrics alone would never reveal it, because the ranking is approximately fine. Only calibration shows it.

> **Punchline.** A model can be right about which switches matter and still be wrong about every switch that matters most.

---

## 3. The prior-art ladder — three generations

This is the part that must not drift. **Measuring this bias is published prior art.** Claiming first measurement would be false and a judge in this field would know it immediately.

| Generation | What was established | Source |
|---|---|---|
| 2019 | CRISPR interference at scale makes enhancer-to-gene effects measurable: 3,744 element–gene pairs | Fulco et al., *Nature Genetics* 51(12):1664–1669 `[read]` as cited |
| 2023 | Enformer captures promoter determinants but largely misses distal enhancer causal effects, worsening with distance | Karollus et al., *Genome Biology*, doi:10.1186/s13059-023-02899-9 `[read]` as cited |
| 2026 | Six sequence-to-function model generations benchmarked; **all six** underpredict knockdown magnitude, shortfall widens with distance | Zenodo 24198935, v2 mid-Nov 2026 `[read]` as cited · author group `[NOT READ]` |

Every one of those stops at quantifying the gap.

> **Punchline.** Three generations of papers agree on the diagnosis and none of them wrote a prescription.

---

## 4. The gap, stated precisely

The benchmarks report that models shrink effect magnitudes. None publishes a correction, and none tests whether a correction would **transfer** between laboratories and assays. That second half is the real contribution, because a correction that only works on the screen it was fitted to is worthless — it has learned one experiment's quirks, not a property of the model.

> **What this forecloses.** The most common way to be honestly wrong here: fitting a fix, reporting the improvement on the same data, and calling it a method.

> **Punchline.** A correction that only works where it was fitted is not a correction, it is a memory.

---

## 5. The question, as three falsifiable hypotheses

Verbatim structure from the registered plan `[read]` (`03-research-plan-v3-FORM-BLOCKS.md`, Block 2):

- **H1 — the shortfall is structured, not noise.** The predicted-to-measured ratio varies systematically with enhancer-to-TSS distance and can be estimated as a monotone function from one screen. *Fails if* no reliable distance dependence survives measurement error.
- **H2 — the correction transfers.** Fitted on one screen, applied unchanged to a different laboratory's different assay, it reduces magnitude error: slope moves toward 1, mean absolute calibration error drops. *Fails if* it only improves the screen it was fitted on. **The project lives or dies here, and the outcome is genuinely uncertain.**
- **H3 — correcting magnitude does not cost ranking.** Spearman correlation does not materially degrade. *Fails if* it does, which makes the correction a bad trade.

Each one has a stated failure condition. That is what separates a hypothesis from a hope, and it is the single thing CSEF judges probe hardest.

> **Punchline.** Three hypotheses, three ways to be proven wrong, written down before any data was touched.

---

## 6. Where the data is

| Role | Dataset | Scale | Access |
|---|---|---|---|
| **Fitting set** | Fulco et al. CRISPRi-FlowFISH, K562 | 3,744 element–gene pairs, 28 genes, 5 loci | Journal supplementary table |
| **Held-out set** | HCR-FlowFISH | >325,000 perturbations | ENCODE accession **ENCSR455UGU** |
| TSS coordinates | GENCODE annotations | — | Open |
| Decision layer | GWAS Catalog / ClinVar, or AlphaGenome Atlas precomputed scores | — | Open |
| Primary model | **Borzoi or Enformer** | open weights | Direct download |
| Second model | **AlphaGenome** | free non-commercial research API | API key |
| Benchmarks | Zenodo 21383205 and 24198935 | — | Persistent DOI |

All of it open. `[read]` No controlled-access data anywhere, so **no dbGaP application, no data use agreement, no approval delay** — which for a project on a four-month fair calendar is a structural advantage, not a detail.

**The held-out set is the design, not a convenience.** HCR-FlowFISH is a different laboratory, a different assay and a different analysis model from Fulco. That is why H2 is a real test rather than a re-split of one dataset.

**One open tension, and it is Tarun's call.** `[read]` His own project context authorises TCGA/GDC, GEO, cBioPortal, NCBI/GenBank and IGV. **ENCODE and Zenodo are not on that list.** Both are open and credible and both satisfy CSEF's "credible science source" requirement, so this is a self-imposed constraint rather than a fair rule.

> **Punchline.** Every number in this project comes from a public URL anyone can re-download, which is also why the whole thing costs nothing.

---

## 7. The approach

A **fit-and-transfer** design, in six moves:

1. **Predict.** For each element–gene pair, compute element-midpoint-to-TSS distance from GENCODE, then score reference sequence against sequence with the element ablated. Record model version, output head and run date for every prediction.
2. **Characterise the bias.** On the fitting set only, compute predicted-to-measured ratio per pair and regress it on log distance.
3. **Fit the correction.** **Isotonic regression**, cross-checked with a monotone spline so that sparse distance bins cannot manufacture a non-monotone artifact. Inverting the fitted function gives a multiplicative correction that depends only on distance. One extended variant adds chromatin activity and contact frequency, to test whether distance alone is sufficient.
4. **Freeze, then transfer.** Apply the frozen correction to the held-out screen. No refitting. Report slope of measured on predicted, mean absolute calibration error, and Spearman — overall and **within distance deciles**, because a fix that works only in the middle of the range would otherwise hide inside an average.
5. **Controls.** Label-shuffle destroys the distance relationship and must remove the gain. Within-screen random split gives the optimistic ceiling. A single global rescale is the naive baseline the distance-aware correction has to beat.
6. **Uncertainty.** Bootstrap every metric. A gain whose confidence interval includes zero is **reported as unresolved**, not as a win.

> **What this forecloses.** Three specific cheats: a gain that is really a fluke of binning (move 3), a gain that is really overfitting (move 4), and a gain that is really just rescaling everything by a constant (move 5).

> **Punchline.** Freeze the correction before it ever sees the second dataset, and the second dataset becomes an experiment instead of a victory lap.

---

## 8. The decision layer — why the title can say "disease-causing"

`[read]` Non-optional, because the registered title claims it. Re-rank disease-associated noncoding variants before and after correction, show which variants change position, and show that promoted variants have independent support.

This is what converts a calibration exercise into a clinical claim. Without it, the project proves a statistical point. With it, the project demonstrates that the statistical point **changes a decision someone would act on.**

> **Punchline.** A better-calibrated number is interesting; a different answer at the top of the list is the result.

---

## 9. The provenance layer — and the credential nobody connected

Every run emits a signed manifest: data URLs, file hashes, model version, code commit. A third party can reproduce and verify every reported number.

In the registered plan this reads as good practice. **It is actually the part Tarun is most qualified to build**, and the connection was sitting unnoticed in his resume:

> `[read]` **ZK Hack Montreal 2024 — Top Project Award, Risc-Zero bounty, $200 cash prize.** Project "IGV Genomics": a zero-knowledge proof system that cryptographically verifies a substring of nucleotides is present within a larger nucleotide sequence.

He has already designed and won a prize for cryptographic verification of claims about genomic sequence. That is this layer, one year earlier, in a harder setting.

`[inferred]` **Recommendation: promote provenance from hygiene to a stated second contribution of the project.** The field has a reproducibility problem and nobody entering a high-school fair is shipping signed manifests. It is also the most defensible component, because it does not depend on H2 succeeding — the manifests are verifiable whether or not the correction transfers.

`[inferred]` Adjacency worth naming honestly: Sathya's own **ZK-PRET** proof engine (ChainAim capability, repo `zk-pret-test-v3.x`) is conceptually the same move — proving a predicate about data without exposing the data. It is **not** the same codebase and nothing here maps to ChainAim code. The prelim-research Stage 2 "map to our code" step is **N/A for this domain**, stated explicitly, exactly as `VERSIONS.md` records for the genome-editing run.

> **Punchline.** The one component that cannot fail is the one he has already won an award for.

---

## 10. Complexity versus doability

This is the question the project has to survive: hard enough to be worth a judge's attention, small enough to actually finish.

| Dimension | Rating | Why |
|---|---|---|
| Conceptual difficulty | **HIGH** | Calibration vs ranking, monotone regression, cross-assay transfer. Most entrants never distinguish calibration from correlation. |
| Compute cost | **LOW** | `[read]` $0, up to ~$50 for Colab Pro. No GPU needed for the API route. |
| Data access friction | **LOW** | All open. No dbGaP, no DUA, no delay. |
| Dataset size | **LOW** | 3,744 pairs fits in memory. `[read]` AlphaGenome's free tier suits "thousands of predictions rather than millions"; this needs thousands. |
| Implementation difficulty | **MEDIUM-HIGH** | ← **the binding constraint.** See below. |
| Novelty risk | **MEDIUM** | `[read]` Zenodo v2 appeared mid-Nov 2026. If that group is building the correction, the window is narrow. `[NOT READ]` who they are. |
| Problem definition clarity | **HIGH** | Prior art is unusually crisp; the gap is a sentence long. |
| Judge legibility | **HIGH** | One chart carries it: slope moving toward 1, held-out, with error bars. |

**The honest binding constraint is Python, not science.** `[read]` His own words in the project context: comfort with Python is *"introductory and I am still a developing programmer."* The resume lists Python as *"developing for bioinformatics"* while Java is the advanced language (AP CS A).

`[inferred]` Why this is survivable, specifically:

- The statistical core is **library calls, not implementations**. Isotonic regression is `sklearn.isotonic.IsotonicRegression` — fit, predict, done. Bootstrap is a loop with `numpy.random.choice`. Spearman is one `scipy.stats` call.
- **No model is trained.** Borzoi/Enformer weights are downloaded; AlphaGenome is an HTTP API. There is no architecture to design and no training loop to debug.
- The real work is **data wrangling** — joining a supplementary table to an ENCODE matrix on genomic coordinates. That is tedious and learnable, and it is where the hours will actually go.
- `[inferred]` Whole pipeline is on the order of **300 lines of pandas, scikit-learn and scipy.** That is a realistic winter for someone finishing AP CS A, provided the coordinate joins are the thing he practises first.

> **Punchline.** The hard part of this project is thinking, and the thinking is already done; what is left is careful bookkeeping on public files.

---

## 11. Why Tarun can do this

Requirement-by-requirement, from documents read this session. Nothing here is inferred credit.

| What the project demands | What he already has | Source |
|---|---|---|
| Know what a CRISPRi screen physically **is** | 2 years research shadowing, **Center for DNA Guided Medicine**, Hartford — CLIA-certified high-complexity lab. Nucleic acid extraction, PCR/qPCR/RT-PCR, gel electrophoresis, parallel genotyping, SNP assays, liquid robotics, BD Max | `[read]` resume |
| Variant-to-function biology | **Introduction to Proteogenomics**, IIT Bombay (NPTEL), 3rd-year BTech level, **top 2%**: GWAS and genotype-phenotype correlation, RNA-seq, epigenomics (ChIP-seq, methylation), pathway enrichment, GSEA | `[read]` resume |
| Isotonic regression, calibration error, bootstrap CIs | **Mathematical Foundations for ML**, Indian Institute of Science (NPTEL): eigenvalues, PCA, SVD, least squares, Bayes, covariance matrices, CLT, gradients, gradient descent, Taylor approximation, linear and logistic regression. Plus **AP Calculus BC** | `[read]` resume |
| Why a noncoding variant matters clinically | Pharmacogenetics case studies in psychiatry and cardiology — **CYP2C19** and CYP2D6 variants altering drug metabolism and dosing | `[read]` resume |
| The provenance layer | **ZK Hack Montreal 2024 top project**, Risc-Zero: ZK verification of nucleotide substring presence | `[read]` resume |
| GEO handling + statistical testing | miRcore Computational Biology camp | `[read]` `Regeneron Context.txt` |
| Variant calling from sequencing data | miRcore Biotechnology Sequencing camp | `[read]` `Regeneron Context.txt` |
| CRISPR-Cas mechanism | Lawrence Hall of Science, Biotech Engineering & Innovations in Genetics | `[read]` `Regeneron Context.txt` |
| Code structure and discipline | **AP Computer Science A** (Java, advanced): class design, selection and iteration algorithms, arrays, recursion | `[read]` resume |
| Sustained science judgment | **Physical Sciences Honors Award**, Newington High School · **Robert Rosen Memorial Science Award**, Academy of Biomedical Sciences 2023, Martin Kellogg Middle School · 4 years in the Academy of Biomedical Sciences since grade 7 | `[read]` resume. **Certificates are scanned images with no text layer, so exact wording and dates are `[NOT READ]`** |

**The non-obvious strength.** Most entrants in this space are pure-computational: they treat a CRISPRi screen as a CSV. Tarun has run PCR, genotyping and SNP assays with his own hands in a CLIA lab. When a judge asks *why* HCR-FlowFISH and CRISPRi-FlowFISH disagree in ways a global rescale cannot fix, the answer is about assay mechanics — and that is the question this project's entire H2 rests on.

**The aligned mentor, already on his own list.** `[read]` His target professors include **Dr. Anshul Kundaje, Stanford**, named in his own document as steering committee co-chair of the **Impact of Genomic Variation on Function (IGVF)** consortium. `[inferred]` IGVF sits directly under sequence-to-function variant-effect prediction, which is this project's exact subject. The outreach is a field match, not a cold ask.

**Stated honestly: the gap.** Python fluency. Everything in section 10 exists to make that gap crossable rather than to pretend it is absent.

> **Punchline.** He has held the pipette that generated this kind of data, topped a third-year university course on the biology, learned the mathematics, and already won a prize for cryptographically proving claims about DNA — the project asks him to connect four things he has, not to acquire a fifth.

---

## 12. What could actually kill it

Named up front, because a reviewer will find them anyway.

1. **H2 fails.** The correction does not transfer. `[read]` Acknowledged in the plan itself: a correction can learn one assay's artifacts. **This is still a publishable negative result** provided the controls are clean — "distance-aware correction does not transfer across assays, and here is the evidence" is a real finding.
2. **Someone else publishes first.** `[read]` Zenodo v2 landed mid-Nov 2026. `[NOT READ]` Who the authors are and whether a correction is in progress. **Highest-value unknown in the project.**
3. **AlphaGenome terms.** `[past chat]` Reported terms forbid using outputs to train other ML models, and fitting isotonic regression on its outputs may be covered. `[NOT READ]` The actual Terms of Use. Mitigated by making Borzoi/Enformer primary, which also earns the title's model-independence claim.
4. **The Python wall.** Coordinate joins between a supplementary table and an ENCODE matrix defeat plenty of graduate students.
5. **Registration.** `[read]` Everything above is moot until two things resolve: did Newington High School register with CSEF before 31 Oct 2026, and which teacher has agreed to advise. Deadline **Tue 1 Dec 2026, 11:59 pm.**

---

## 13. The punchlines, collected

For the board, the abstract and the 90-second judge pitch.

1. Everyone reported the thermometer was wrong; this recalibrates it and checks the recalibration on a thermometer it has never seen.
2. A model can be right about which switches matter and still be wrong about every switch that matters most.
3. Three generations of papers agree on the diagnosis and none wrote a prescription.
4. A correction that only works where it was fitted is not a correction, it is a memory.
5. Freeze the correction before it sees the second dataset, and the second dataset becomes an experiment instead of a victory lap.
6. A better-calibrated number is interesting; a different answer at the top of the list is the result.
7. The hard part is thinking, and the thinking is done; what remains is careful bookkeeping on public files.

---

## 14. Not read, and assumptions

- `[NOT READ]` Author group behind Zenodo 24198935 v2 — the live competitive risk
- `[NOT READ]` AlphaGenome Terms of Use, read directly
- `[NOT READ]` Exact wording and dates on all 15 credential certificates (scanned images, no text layer)
- `[NOT READ]` Fulco supplementary table columns and ENCSR455UGU columns, confirmed open
- `[NOT READ]` Complete author lists for references 2–6
- `[NOT READ]` Gasperini screen citation
- `[NOT READ]` ISEF 2027 rules book research window
- **Open conflict:** volunteer hours, 55 vs 120, between two cuts of the resume
- **Undecided:** CSEF category, life science (judged 11 Mar) vs physical science (12 Mar)
- **Undecided:** college track — this document is written for the **AI / computational-biomedical** framing, per the trajectory his own cover letter argues

---

## 15. Next — AI versus manual

**Already done (AI).** Read 11 design files, both resumes, the NPTEL relevance note, the Regeneron and camp context, the voice pipeline spec and version log. Extracted credentials from source documents. Built this case and the companion visual narrative.

**Available next (AI), on your word:**
- Read the 15 certificate scans visually to confirm award wording and dates
- Identify the Zenodo 24198935 author group — the highest-value open question
- Fetch AlphaGenome Terms of Use directly
- Complete author lists for references 2–6
- Produce the corrected resume (grade 11, CYP2D6, single hours figure)

**Manual — you do this, one step at a time.** Step 1 only: **call Newington High School and ask whether it registered with CSEF before 31 October 2026, and under exactly what name.** Expected result: a yes or no, plus the registered school name. Report back and the next step follows.

---

*V1. Written 2026-11-30. Claims tagged to source. Companion: `10-visual-narrative-V1.html`.*
