# CSEF 2027 — Multi-Angle View (V3)

Written 2026-12-01 · Owner: Sathya (operator) / Tarun Sathya (student)
**Contains all of V1. Supersedes V2.**

## The versioned set

| Version | What it is | Where |
|---|---|---|
| **V1** | **The research plan** — the submission artifact. Four form blocks, locked title, six references. Labelled "v3" in the first chat; **V1 is its name from here on** | `03-research-plan-v3-FORM-BLOCKS.md` · artifact `3a12PLfn1QHK9WFjEaqyco` |
| V2 | First multi-angle view | `12-multi-angle-view-V2.md` · artifact `ML5Ywtm79UNvmpx3UonwA3` |
| **V3** | **This document.** All of V1, plus the four lenses, the AlphaGenome terms finding, the variant-level reframe, a 24-row dataset register, the consortium angle and a competitive-level assessment | `13-multi-angle-view-V3.md` |
| Companion | Project case — why it matters, credentials, punchlines | `09-project-case-V1.md` |
| Companion | Visual narrative — 16 beats | `10-visual-narrative-V1.html` |

Tags: `[read]` opened or fetched this session · `[domain]` my field knowledge, **not** verified against
the source · `[inferred]` reasoning on something verified · `[NOT READ]` gap left open.

---

# Part 1 — V1, the research plan, verbatim

## Title — 176 characters of 180, 20 words of 30, both measured

> Trustworthy Genomic AI: Deterministic Correction of Distance-Dependent Error in AI Prediction of
> Disease-Causing Regulatory Variants, with Independent Validation and Provenance

## Block 1 · Problem or question being addressed — 239 words

Most disease-associated genetic variation lies outside genes, in regulatory elements called enhancers
that can sit hundreds of kilobases from the gene they control. Deciding which noncoding variant in a
patient's genome matters therefore requires predicting how much an enhancer contributes to a gene's
expression, not merely whether it does.

Deep learning models now predict this from DNA sequence alone. AlphaGenome reads one megabase of
sequence and predicts functional genomic measurements at single-base resolution, outperforming prior
models on most variant-effect benchmarks (reference 3).

These models share a documented failure. Karollus and colleagues tested Enformer against
observational studies and perturbation assays and found that it captures promoter determinants but
misses the causal effects of enhancers, particularly at medium and long distances (reference 2). Later
work reproduced the same distance decay independently (reference 5). Public benchmarking of six
sequence-to-function models against CRISPR interference screens found that all six underpredict
knockdown magnitude, and that the shortfall widens as enhancer-to-gene distance grows (reference 6).

So the models rank enhancers approximately correctly while systematically shrinking the size of their
effects.

Measuring this bias is established. Correcting it is not: the benchmarks quantify the gap and stop
there. My question is whether the bias can be corrected by a rule that transfers — fitted on one
laboratory's screen, then applied unchanged to a screen produced by a different laboratory using a
different assay — and whether every number produced can be made reproducible and independently
checkable.

## Block 2 · Hypothesis — 162 words

H1. The shortfall is structured, not noise. The ratio of predicted to measured knockdown magnitude
varies systematically with enhancer-to-transcription-start-site distance, and that relationship can be
estimated as a monotone function from a single screen. This fails if no reliable distance dependence
survives accounting for measurement error.

H2. The correction transfers. A distance-aware correction fitted on one screen and applied unchanged
to a screen from a different laboratory using a different assay will reduce magnitude error, moving
the slope of measured on predicted effects toward 1 and lowering mean absolute calibration error. This
fails if the correction improves only the screen it was fitted on. The project lives or dies here, and
the outcome is uncertain: a correction can learn one assay's artifacts rather than a property of the
model.

H3. Correcting magnitudes does not cost ranking. Spearman correlation between predicted and measured
effects will not degrade materially after correction. This fails if it does, which would make the
correction a bad trade.

## Block 3 · Method or procedure — 398 words

No chemicals, drugs, biological materials, human participants or animals are involved, so
concentrations and dosages are not applicable. All work is computational, using published measurements
and public sequence data, performed on a personal computer and free hosted services.

Design. A fit-and-transfer test. The correction is estimated on one screen and applied, without
refitting, to a second screen never examined during fitting.

Datasets. Fitting set: the Fulco et al. CRISPR interference screen with flow-sorted RNA fluorescence
in situ hybridisation, covering 3,744 candidate element–gene pairs across 28 genes in five genomic
regions in K562 cells (reference 1). Held-out set: the HCR-FlowFISH screen, over 325,000
perturbations, released on the ENCODE portal under accession ENCSR455UGU (reference 4). A different
laboratory, assay and analysis model, so transfer is tested rather than re-split.

Prediction. For each element–gene pair I compute the distance from element midpoint to annotated
transcription start site using GENCODE annotations, then generate predicted effects by scoring
reference sequence against sequence with the element ablated. The primary model is Borzoi or Enformer,
whose weights are openly released; AlphaGenome, accessed through its free non-commercial research API,
is the second model, testing whether the correction holds across architectures. Model version, output
head and run date are recorded for every prediction.

Bias characterisation. For the fitting set I compute the predicted-to-measured ratio per pair and
regress it on log distance, fitting a monotone function by isotonic regression with a monotone spline
as cross-check, so that sparse distance bins cannot produce non-monotone artifacts.

Correction. Inverting the fitted function gives a multiplicative correction depending only on
distance. One extended variant additionally uses chromatin activity and contact frequency, to test
whether distance alone suffices.

Transfer and scoring. The frozen correction is applied to the held-out screen. Before and after
correction I report the slope of measured on predicted effect, mean absolute calibration error, and
Spearman rank correlation, overall and within distance deciles.

Controls. A label-shuffle control destroys the distance relationship and should remove any gain. A
within-screen random-split fit gives the optimistic upper bound. A single global rescaling is the naive
baseline that the distance-aware correction must beat.

Uncertainty. Pairs are bootstrapped to give confidence intervals on every metric; a gain whose
interval includes zero is reported as unresolved.

Provenance. Each run emits a signed manifest listing data URLs, file hashes, model version and code
commit, so that a third party can reproduce and verify every reported number.

## Block 4 · Bibliography — 135 words

1. Fulco CP, Nasser J, Jones TR, et al. Activity-by-contact model of enhancer–promoter regulation from
   thousands of CRISPR perturbations. *Nature Genetics*. 2019;51(12):1664–1669.
   doi:10.1038/s41588-019-0538-0
2. Karollus A, et al. Current sequence-based models capture gene expression determinants in promoters
   but mostly ignore distal enhancers. *Genome Biology*. 2023. doi:10.1186/s13059-023-02899-9
3. Advancing regulatory variant effect prediction with AlphaGenome. *Nature*. 2025.
   doi:10.1038/s41586-025-10014-0
4. HCR-FlowFISH characterisation of CRISPR-perturbed cis-regulatory elements. *Nature Genetics*. 2021.
   doi:10.1038/s41588-021-00900-4. Data: ENCODE accession ENCSR455UGU
5. Interpreting cis-regulatory interactions from large-scale deep neural networks. PubMed Central
   PMC12065635
6. Benchmarking sequence-to-function models on distal enhancer effects with CRISPR interference
   screens. *Zenodo*. 2026. Record 24198935

**Measured total: 934 words of 1000. Headroom 66.** The first chat's ~962 was an estimate. Completing
the four missing author lists adds roughly 60–80 words, landing between 994 and 1014 — **so completing
them without trimming risks breaching the ceiling.** Trim block 3 if you complete them.

---

# Part 2 — Everything verified since V1 was written

### 2.1 The benchmark's authors — the handoff's top open question, closed

Zenodo 24198935 is *Benchmarking seq2func models on distal enhancer effects with CRISPRi screens*,
DOI 10.5281/zenodo.24198935, published 25 June 2026, version v6, licence CC BY 4.0. Authors:
**Alan Murphy and Peter K. Koo, Cold Spring Harbor Laboratory.** `[read]`

It is a **zero-shot** benchmark of **six** models — Enformer, Borzoi, Cerberus, NTv3, AlphaGenome and
AlphaGenome 2 — on **two K562 CRISPRi enhancer-knockdown screens.** `[read]`

### 2.2 Both screens are K562 — verified, not assumed

`[read]` So V1's transfer test is **cross-assay and cross-laboratory, not cross-cell-type.** The Block 3
wording is accurate; the inference a judge would draw is not. One sentence fixes it.

### 2.3 No precomputed predictions in the benchmark deposit

`[read]` The record holds **no prediction tables, no model output, no data files, and no code archive.**
The v6 deposit is a 2.0 MB PDF, a 44.1 kB Markdown index and six PNGs; 75.4 MB across all versions.
Analysis code is *named* `seq2func_crispri_eval` but not deposited.

### 2.4 The distance decay is better documented than V1's bibliography shows

`[read]` A review of genomic deep learning for noncoding variant effects reports that eQTL evaluations
stratified by distance to TSS show **Basenji2, Enformer, Borzoi and AlphaGenome** all perform much
better for gene-proximal variants than distal ones, and that these models struggle with distal effects
**even for variants inside their receptive fields** (arXiv 2411.11158).

`[read]` An independent 2026 evaluation on ancestry-stratified blood eQTLs found the strongest
correlations in the proximal 0–3 kb bin, with Borzoi reaching Spearman ρ of only 0.100, 0.052 and
0.085 across three ancestry groups (PMC13320881).

Both are **stronger citations than reference 5**, and the second shows how low these correlations are
in absolute terms.

### 2.5 ENCODE-rE2G changes what counts as novel — and hands over a far better dataset

`[read]` *An encyclopedia of human enhancer–gene regulatory interactions*, Engreitz lab, Nature 2026,
doi:10.1038/s41586-026-10781-4:

- A **gold-standard dataset of 10,356 element–gene pairs** tested with CRISPR in K562, re-analysed and
  harmonized from previous studies — with **471 positives**
- Built from **three** screens: Nasser (mostly CRISPRi-FlowFISH), **Gasperini (Perturb-seq)** and
  **Schraivogel (TAP-seq)**
- **Eight CRISPR perturbation screens across five cell types** collected for held-out benchmarking
- Pairwise CRISPRi at the MYC locus in K562 at ENCODE **ENCSR443VTK**
- A benchmarking pipeline applied to ENCODE-rE2G **and hundreds of alternative models**, against
  CRISPR pairs, fine-mapped eQTLs and fine-mapped GWAS variants
- **Distance is ENCODE-rE2G's top contributing feature**

**471 positives, not 101.** `[read]` The ~101 figure came from a third-party reproduction of a narrower
benchmark slice — 3,852 valid tested pairs, 101 down-regulation calls, 54 genes, average precision
0.602 for ABC versus 0.414 for distance. The harmonized set is **4.7× larger in positives.**

**The positioning sentence V1 needs:** ENCODE-rE2G benchmarks **classification** — is this pair
regulatory? This project addresses **magnitude calibration** — how large is the effect, and does a
correction transfer? Different question, different metric, genuinely open.

### 2.6 AlphaGenome's terms — read, and the clause is real

`[read]` API outputs and Atlas scores are for **non-commercial research only**, **may not be used to
train other machine learning models**, and must not inform clinical decisions — which rules out
distilling predictions into another model.

`[inferred]` **Isotonic regression is a machine learning model.** Fitting the correction on AlphaGenome
outputs is plausibly covered by that prohibition. Not certain; close enough to avoid.

`[read]` Further terms detail:
- **The Services are not available to any commercial entity, even for non-commercial work.** Only
  individuals and non-commercial organizations — universities, non-profits, research institutes
- The **Atlas** exists and **pre-computed Atlas lookups support higher query rates** than live model
  predictions, which suit small-scale rather than genome-wide analyses
- AlphaGenome 1 weights are downloadable under gated non-commercial terms, and **DeepMind recommends at
  least an H100 GPU** to run them
- AlphaGenome 2 was released 11 November 2026; its **weights are not released**
- The paper's method ran the **full set of 19 recommended variant scorers** on 348,126 background
  variants; the model matches or exceeds external models in **25 of 26** variant-effect evaluations

### 2.7 ⚠ The compliance warning that is specific to this household

**Tarun as an individual student qualifies under AlphaGenome's terms. ChainAim does not.**

This project currently lives under `C:\SATHYA\chainaim3003\mcp-servers\`. If an API key is registered
on a ChainAim address, or the work is attributed to ChainAim, that is a **terms breach** — the terms
exclude commercial entities even when the work itself is non-commercial. `[read]`

**Required actions:** register the key personally; use `tsat2026@gmail.com`; keep authorship, affiliation
and ISEF Form 2A disclosure Tarun's and the school's. Consider moving the project tree out of the
ChainAim path before any API use.

### 2.8 Enformer already published its predictions — the feasibility unlock

`[read]` Enformer's repository provides **pre-computed variant effect predictions**: scores for all
frequent variants (**MAF > 0.5%**) in 1000 Genomes, as HDF5 on public Google Cloud Storage at
`dm-enformer/variant-scores/1000-genomes/enformer`. The main score is
`model(alternate) − model(reference)`, and the top 20 principal components ship in a `PC20` folder.

`[read]` This is standard practice, not a workaround — a 2026 saturation-mutagenesis paper states
plainly that for Enformer, "we used the precomputed scores."

`[read]` Borzoi parallels: processed training data at `gs://borzoi-paper/data`, pre-trained weights on
GitHub, and the **positive fine-mapped causal and negative eQTL, sQTL and paQTL sets** from the paper
are available. **Flashzoi** is a transfer-learned Borzoi re-implementation with a more efficient
transformer backbone; **Borzoi-Prime** predicts 5,432 tracks and lives in `calico/baskerville`.

**The caveat that decides everything:** precomputed scores cover **variants**, not element ablations,
and only MAF > 0.5%. They do not serve V1 as written. They serve the reframe in Part 4.

---

# Part 3 — The four-lens critique

## Lens 1 · Genomics expert

**1.1 Cell type.** Both screens are K562 `[read]`. Scope the claim to cross-assay. Weakens generality;
helps feasibility, since the comparison is not confounded by cell-type-specific wiring.
**Upgradeable** via the five-cell-type sets in 2.5.

**1.2 The unnamed confound — the most serious scientific gap.** `[domain]` CRISPRi silences an enhancer
by depositing repressive chromatin across roughly a kilobase; the model's perturbation is an in-silico
ablation. **Different interventions.** The discrepancy therefore mixes model miscalibration with
perturbation mismatch, and a distance-dependent correction absorbs both indistinguishably.
*Fix:* name it, and add **element width** as a covariate — mismatch should scale with width,
miscalibration should not. Two lines of code. **Note:** the Part 4 reframe dissolves this confound
entirely, because a single-nucleotide variant has no width.

**1.3 Distance is a proxy for contact.** `[domain]` TAD boundaries and CTCF insulation mean equal
linear distances can have very different contact. Activity-by-Contact is reference 1 of V1's own
bibliography and exists for this reason.
*Fix:* keep distance-only as primary, framed as the simplest correction that could work.

**1.4 Which TSS?** `[domain]` GENCODE annotates many TSSs per gene; the choice moves distances by
kilobases — and distance is the variable the whole correction rests on.
*Fix:* canonical transcript, documented in the manifest, with one alternative shown for robustness.

**1.5 Power.** `[read]` 471 positives in the harmonized K562 set; `[read]` 101 in the narrower slice.
`[inferred]` Spread across distance bins, the far bins stay thinnest.
*Fix:* **quartiles at most**, print N per bin, lead with locus-clustered intervals. **The Part 4
reframe raises N by one to two orders of magnitude and largely retires this problem.**

> **Punchline.** The project's binding limit was never compute or coding — it was a few hundred data
> points, and the fix is to change which data you count.

## Lens 2 · Deep learning engineer

**2.1 The feasibility claim did not survive the models.** `[read]` V1 promises "a personal computer and
free hosted services." `[domain]` Enformer reads ~196 kb and emits 896 bins across thousands of tracks;
Borzoi is larger. Each pair needs reference **and** ablated passes. `[read]` AlphaGenome locally wants
an H100. V1 made open weights primary to dodge the AlphaGenome terms problem and **took on the compute
problem instead.**

**2.2 Output-head selection was the hidden single point of failure.** `[domain]` Thousands of tracks;
the wrong head gives well-formed meaningless numbers. V1 records the head but never specifies choosing
it. **The reframe removes this: precomputed scores arrive with fixed, documented semantics.**

**2.3 Ablation method was unstated.** `[domain]` N-masking, shuffle, dinucleotide-preserving shuffle and
flank substitution all differ. **The reframe removes this too — there is no ablation.**

**2.4 Two models is scope creep.** `[read]` V1 runs Borzoi/Enformer plus AlphaGenome, doubling the two
hardest steps for a secondary claim. *Fix:* one model for fitting.

**2.5 The precomputed route changes the engineering risk from high to near zero** for common variants.
See Part 4.

## Lens 3 · The IGV Genomics angle

**3.1 What it was.** `[read]` ZK Hack Montreal 2024, Risc-Zero bounty, top project, $200: a
zero-knowledge proof system verifying that a substring of nucleotides is present within a larger
nucleotide sequence.

**3.2 IGV is not IGVF.** **IGV** is the Integrative Genomics Viewer — on Tarun's authorised-source list
and the namesake of his hackathon project. **IGVF** is the Impact of Genomic Variation on Function
Consortium `[read]`. The overlap is **coincidental.** Leaning on it invites one question he cannot
answer. The legitimate link is mundane: IGVF data can be viewed in IGV.

**3.3 What transfers — three real things.**
- Committing to data before claiming results about it. Hash first, compute second.
- **Predicate thinking**: fluency in "what exact sentence am I proving?" — the discipline provenance needs.
- Credibility: it explains why a high-schooler ships signed manifests at all.

**3.4 What does not transfer — a correction to my own earlier claim.** I called provenance "the
component that cannot fail." That is right for a signed hash manifest and **wrong for ZK.** Nothing
here is secret, every dataset is public, and `[domain]` a SNARK over floating-point statistics is zkML:
an open research area, not an eight-week add-on.
*Deliverable:* **SHA-256 over every input plus a signature over the manifest.** One day. Call it
provenance, not zero-knowledge.

**3.5 The one place ZK is the right answer — next cycle, not this one.**

> If the held-out set were **private** — a collaborator's unpublished screen — a proof could establish
> that the frozen correction achieved a stated error reduction on it **without the data ever leaving
> their hands.**

`[inferred]` Directly continuous with IGV Genomics: he proved a claim about a sequence without
revealing the sequence; this proves a claim about a dataset without revealing the dataset. Keep as
**stated future work.** Second act for ISEF/STS next cycle, zero cost now.

> **Punchline.** The project needs a notary, not a magician — and the hackathon taught him to be a notary.

## Lens 4 · Data scientist

**4.1 The core statistic is unstable — the first thing to change.** `[read]` V1's central quantity is
the **per-pair ratio** of predicted to measured magnitude. `[domain]` Ratios explode as the denominator
approaches zero, and most tested pairs have near-zero measured effect, concentrated in the far-distance
bins the argument depends on.
*Fix:* **within each distance bin, regress measured on predicted and take the slope; model slope
against distance.** Stable where ratios are not, uses every point, and states the claim the project
actually wants.

**4.2 Measurement error is available and unused.** `[domain]` Fulco reports per-pair standard errors.
*Fix:* inverse-variance weighting — one argument in the fitting call.

**4.3 The bootstrap is specified wrongly.** `[domain]` Pairs sharing a gene or locus are correlated;
resampling pairs independently **understates uncertainty** — the failure mode that makes a null look
positive. `[read]` Fulco spans five genomic regions.
*Fix:* report pair-level **and** locus-clustered, and **lead with clustered.**

**4.4 No pre-registered primary endpoint.** `[read]` Three metrics, overall and per decile, before and
after — `[inferred]` roughly sixty numbers, among which something will look significant.
*Fix:* pre-register one: **mean absolute calibration error on the held-out set, top two distance bins,
corrected versus global rescale.**

**4.5 Name the success threshold before running.** `[inferred]` Global rescale is a strong baseline,
because much of the bias is distance-independent. Write the minimum improvement that counts as
supporting H2 **into the plan, now.**

---

# Part 4 — The reframe: from elements to variants

**This is the central recommendation of V3.**

Swap **element ablation on CRISPRi screens** for **variant effects on saturation-mutagenesis MPRA and
fine-mapped eQTLs.** The phenomenon is identical — distance-dependent magnitude underestimation.
H1, H2 and H3 survive verbatim; substitute "variant" for "element–gene pair."

## What it fixes

| Problem in V1 | Status after the reframe |
|---|---|
| Model inference needs a GPU (Lens 2.1) | **Gone** for common variants — precomputed Enformer scores |
| Output-head selection could silently invalidate everything (2.2) | **Gone** — precomputed scores have fixed documented semantics |
| Ablation method is an unstated choice (2.3) | **Gone** — there is no ablation |
| ~471 positives, thin far bins (1.5) | **Largely gone** — 242,818 MPRA variants, 6,712 fine-mapped eQTL triplets |
| CRISPRi-vs-ablation perturbation mismatch (1.2) | **Gone** — a single-nucleotide variant has no width |
| Dependent on Murphy and Koo's goodwill | **Gone** — nothing needed from anyone |
| AlphaGenome no-training-on-outputs clause (2.6) | **Avoided** — fit on Enformer, which has no such clause |
| Same competitive lane as CSHL and Stanford | **Different lane** — MPRA-to-eQTL calibration |
| "Disease-causing" in the title is aspirational | **Literal** — Kircher's MPRA set is disease-associated regulatory elements |
| ENCODE and Zenodo off the authorised-source list | **Gone** — GEO accessions throughout |

## The adjusted problem statement

> Do sequence-to-function models systematically underestimate the **magnitude** of regulatory
> **variant** effects as a function of distance to the transcription start site, and can a
> distance-aware correction fitted on one assay transfer, unchanged, to a different assay?

Fit on **saturation-mutagenesis MPRA** (reporter, episomal). Apply frozen to **fine-mapped GTEx
eQTLs** (endogenous, population-scale). `[inferred]` That is a genuinely different measurement
modality — a **stronger** generalisation claim than CRISPRi-to-CRISPRi in one cell line.

**The registered title covers this unchanged.** It says "AI Prediction of Disease-Causing Regulatory
**Variants**" — the variant framing fits the title Tarun already registered **better** than the element
framing does.

## What it costs — stated honestly

- `[read]` Precomputed Enformer scores cover **MAF > 0.5%**. Saturation-mutagenesis libraries contain
  every possible SNV, mostly rare or never-observed, so **most will not be in that file.** The truly
  zero-inference arm is the **eQTL** arm; the MPRA arm either restricts to common variants or needs
  some inference.
- `[read]` Borzoi's own paper compares Spearman's R between predicted and observed GTEx eQTL effect
  sizes and classifies fine-mapped eQTLs against **distance-matched negatives**. So distance is already
  controlled for in their benchmark. **The novelty is unchanged: the correction and its transfer, never
  the measurement.**
- Block 3 of V1 would need rewriting for the February research report. **Nothing about tonight's
  submission changes.**

> **Punchline.** Same hypothesis, same title, one-tenth the engineering, ten times the data, and a
> competitive lane nobody else is standing in.

---

# Part 5 — Dataset register: open, restricted, unknown

## Ground truth — measured effects

| # | Dataset | Access | Scale | Status |
|---|---|---|---|---|
| 1 | **Kircher 2019 saturation-mutagenesis MPRA** | **GEO GSE126550** + kircherlab satMutMPRA portal | Every SNV across disease-associated regulatory elements | `[read]` **The reframe's fitting set** |
| 2 | **CAGI5 MPRA saturation mutagenesis** | Public benchmark | — | `[read]` Enformer already evaluated on it — a calibration anchor |
| 3 | **MPRAVarDB** | Web, queryable | **242,818 variants**, 18 experiments, >30 cell lines, **30 diseases/traits** | `[read]` **Also the decision layer, pre-built** |
| 4 | **MPRAbase** | Web | 17,718,677 sequences, 35 cell types, 4 organisms | `[read]` Breadth if needed |
| 5 | **GTEx v8 fine-mapped eQTLs** | Public | **6,712 variant–gene–tissue triplets at PIP ≥ 0.9** | `[read]` **The reframe's held-out set** |
| 6 | **Borzoi eQTL/sQTL/paQTL sets** | Published with the paper | Positive fine-mapped causal + negatives | `[read]` Ready-made |
| 7 | **Fulco CRISPRi-FlowFISH** | Journal supplementary | 3,744 pairs, 28 genes, 5 loci, K562 | `[read]` cited; **file not opened** |
| 8 | **HCR-FlowFISH ENCSR455UGU** | ENCODE portal | >325,000 perturbations, K562 | `[read]` cited; **not opened** |
| 9 | **ENCODE-rE2G harmonized K562** | Published, Nature 2026 | **10,356 pairs, 471 positives** | `[read]` Best CRISPRi option |
| 10 | **Gasperini Perturb-seq** | **GEO GSE120861** | 5,920 elements; 207,324 cells × 13,135 genes; 664 pairs FDR<0.1, 470 high-confidence; effects 1.4%–97.5% | `[read]` **GEO — authorised** |
| 11 | **Morris STING-seq v2** | **GEO GSE171452** | 60,505 K562 cells | `[read]` **GEO — authorised** |
| 12 | Schraivogel TAP-seq | Published | Third screen in the combined set | `[read]` via ENCODE-rE2G |
| 13 | **8 screens / 5 cell types** | Published | K562, WTC11, HCT116, GM12878, Jurkat | `[read]` Cross-cell-type upgrade |
| 14 | MYC pairwise CRISPRi | **ENCSR443VTK** | Pairwise enhancer perturbation | `[read]` Niche, interesting |

## Predictions — the model side

| # | Resource | Access | Status |
|---|---|---|---|
| 15 | **Enformer precomputed variant scores** | **Public GCS, HDF5**, `dm-enformer/variant-scores/1000-genomes/enformer`, MAF>0.5%, plus `PC20` | `[read]` **The unlock. No GPU** |
| 16 | **Borzoi weights + training data** | GitHub; `gs://borzoi-paper/data` | `[read]` Open |
| 17 | **Flashzoi** | Published | `[read]` Efficient Borzoi re-implementation |
| 18 | **Borzoi-Prime** | `calico/baskerville` | `[read]` 5,432 tracks |
| 19 | Enformer weights | TF Hub / open, Apache 2.0 core code | `[domain]` Open |
| 20 | **AlphaGenome API** | Free **non-commercial**, key required; 19 recommended scorers | `[read]` **No-training-on-outputs clause; no commercial entities** |
| 21 | **AlphaGenome Atlas** | Precomputed; **higher query rates** than live | `[read]` Exists; same terms apply |
| 22 | AlphaGenome 1 weights | Gated, non-commercial, HF/Kaggle | `[read]` **H100 recommended** |
| 23 | AlphaGenome 2 weights | **Not released** | `[read]` API only |
| 24 | **Murphy & Koo prediction tables** | **NOT PUBLISHED** | `[read]` Absent from the deposit — ask, don't plan on it |

## Annotation and infrastructure

- **GENCODE** — TSS annotations. Open `[domain]`
- **GWAS Catalog / ClinVar** — disease variants. Open `[domain]`
- **IGVF Data Portal + Catalog** — 657 datasets; scE2G, SEMVAR, cV2F, TLAND, BlueSTARR predictions,
  unified with GENCODE, FAVOR and dbSNP variants, TopLD linkage disequilibrium, GWAS, QTLs and protein
  interactions. NHGRI-funded, open `[read]`. **Resolves the authorised-source concern.** Prediction sets
  are **E2G-family, not sequence-to-function**
- **IGVF prediction-set inventory** — `data.igvf.org/multireport/?type=PredictionSet` returned a client
  error. **Unresolved, not absent** `[NOT READ]`

**Recorded conflict:** the IGVF computational-tools page read two ways — the fetch reported no
Predictions category and no Enformer/Borzoi/AlphaGenome/ChromBPNet, while an earlier search snippet of
the same page showed a Predictions category with scE2G and ABC. Likely dynamic rendering.

---

# Part 6 — The consortium angle and the risk ledger

| Person | IGVF role | Why they matter |
|---|---|---|
| **Jesse Engreitz**, Stanford | Member lab; deposits prediction sets | **The lab behind reference 1.** ABC, ENCODE-rE2G, scE2G, CRISPRi tiling and FlowFISH, the E2G browser. **Put him above Kundaje for this project** |
| **Anshul Kundaje**, Stanford | Co-lead, **Standards and Pipelines**; Predictive Modeling award **HG012069** | Already on Tarun's list. His document says "steering committee co-chair" — sources say Standards and Pipelines. **Fix before any email** |
| **Peter K. Koo** + Alan Murphy, CSHL | Not IGVF | The competitive risk — and the holders of the unpublished prediction tables |

## Risk ledger

| Risk | In V1 | Now | Why |
|---|---|---|---|
| Parsing raw supplementary tables | Medium | **Low** | Harmonized data published |
| Single cell type | High | **Low** | Five-cell-type sets available |
| ENCODE/Zenodo off authorised list | Medium | **Gone** | GEO accessions + IGVF |
| Decision-layer plumbing | Medium | **Low** | MPRAVarDB and the IGVF Catalog ship it joined |
| Thin N in far bins | High | **Low** | Reframe raises N by 1–2 orders of magnitude |
| No mentor in subfield | High | **Low** | Engreitz, Kundaje — both IGVF, both Stanford |
| Unknown competitor | High | **Low** | Named: Murphy and Koo, CSHL |
| GPU / inference cost | Unknown | **Low** | Precomputed Enformer scores |
| AlphaGenome terms | Unknown | **Managed** | Fit on Enformer; register personally, not via ChainAim |
| **Being scooped** | Unknown | **Medium — the live risk** | Reframe moves lanes, but the clock still runs |

**Ten risks. Eight low or gone, one managed, one still live.**

---

# Part 7 — Competitive level

**Assessment: clearly above typical CSEF. At or slightly above the median ISEF finalist in
computational biology. Below ISEF Grand Award or STS top-ten as currently scoped.**

**Above CSEF.** Most state-fair entries are not working with published 10,000-pair screens, frozen-model
transfer designs, pre-registered endpoints, locus-clustered bootstraps and signed provenance. The
hypotheses carry written failure conditions — the single thing judges probe hardest and most entrants
cannot answer.

**Around ISEF finalist.** Current 2026 models, a documented open gap, a falsifiable core. Comparable in
shape to the 2026 ISEF Grand Award project in Tarun's own notes on predicting CRISPR-Cas9 off-targets
via deep learning.

**Not Grand Award yet.** The contribution is a calibration correction — a methodological refinement
rather than a new capability or a biological discovery. No new data generated, no wet-lab validation.
If H2 fails, the result is an honest negative, which is good science and a harder sell in a judging room.

**What moves it up, in order of leverage:**
1. **The decision layer landing.** Named disease variants changing rank, with independent support. This
   is the sentence a judge repeats. MPRAVarDB's 30 diseases make it tractable.
2. **Cross-assay generalisation as the headline** — MPRA to eQTL, two different measurement modalities.
3. **Provenance as a stated second contribution**, with ZK-on-private-data as future work. Nobody else
   in the room is doing verifiable reproducibility.

**The real risk is the clock, not the bar.** `[inferred]` Murphy and Koo at CSHL and Engreitz's group
at Stanford have far more capacity. **A finished narrow project outscores an unfinished broad one every
time** — which is the whole argument for the reframe.

---

# Part 8 — The revised 8-week scope

## Week 0 — before the eight weeks

1. Download the Enformer precomputed score file and confirm its schema and variant coverage
2. Pull Kircher MPRA (GEO GSE126550) and the GTEx fine-mapped eQTL set; measure the overlap with
   MAF>0.5% — **this single number decides how much of the project is inference-free**
3. Register the AlphaGenome key **personally, not via ChainAim**, if used at all
4. Email Murphy and Koo for the prediction tables. Low cost, real chance, **not a dependency**
5. Retry the IGVF prediction-set inventory

## Month 1 — "Can we see the bias, and freeze a correction?" (H1)

**Week 1 · Data.** Join MPRA variants and eQTL triplets to Enformer precomputed scores. Fix the
canonical-TSS rule; compute distance.
*Gate:* overlap counts match expectation; **report how many variants have precomputed scores.**

**Week 2 · Calibration picture.** Per distance quartile, regress measured on predicted; take the slope.
*Gate:* reproduce a published predicted-versus-observed correlation as a sanity check.

**Week 3 · The bias curve.** Slope against distance, with N and intervals per bin.
*Deliverable:* **the one figure the project rests on.**
*Gate:* monotone trend visible, or H1 declared unresolved and recorded as such.

**Week 4 · Fit and freeze.** Isotonic regression of slope on log distance, inverse-variance weighted,
monotone spline cross-check. Serialise, hash every input, sign manifest v1.
*Gate:* **the correction is hashed and committed before any held-out data is touched.**

> **Month 1 milestone.** H1 answered. Correction frozen and hashed. One explanatory figure.

## Month 2 — "Does it transfer, and survive the controls?" (H2, H3)

**Week 5 · Held-out assay.** Prepare the eQTL arm in the Week 1 schema. Document every difference
between reporter and endogenous measurement.

**Week 6 · The transfer test.** Apply the frozen correction. No refitting. Compute the pre-registered
primary endpoint.
*Gate:* **H2 answered either way.** A clean negative is a result.

**Week 7 · Controls and uncertainty.** Label-shuffle, within-assay split, global rescale. Clustered and
pair-level bootstraps, against the Week 4 threshold.
*Gate:* label-shuffle removes the gain. **If not, the gain is an artifact — report that.**

**Week 8 · Decision layer and write-up.** Re-rank ~20 disease variants via MPRAVarDB before and after;
show which move and whether promoted variants have independent support. Final manifest, figures,
abstract, research report.

> **Month 2 milestone.** H2 and H3 answered with controls and honest intervals, every number traceable
> to a hashed input.

## If a week slips

Cut in this order and no earlier: decision layer to ten variants; then the spline cross-check; then
the MPRA arm, leaving eQTL-only. **Never cut the three controls or the clustered bootstrap.**

---

# Part 9 — Not read, and assumptions

**Fetched or read this session:** Zenodo 24198935; IGVF computational-tools page; Enformer and Borzoi
data-availability statements; search results on IGVF, ENCODE-rE2G, Kundaje, AlphaGenome terms, MPRA
databases and S2F distance stratification; all 11 DESIGN files; both resumes; `Regeneron Context.txt`;
`VERSIONS.md`; `AUDIO-MANIFEST-SPEC.md`.

**Not read:** `data.igvf.org` prediction-set inventory (client error) · `catalog.igvf.org` ·
the AlphaGenome Terms of Use **primary page** (read via secondary reports and the GitHub/HF terms
summaries) · AlphaGenome Atlas inventory detail · the Fulco supplementary table and ENCSR455UGU column
structures · the ENCODE-rE2G paper in full · the Kircher MPRA tables · the Enformer HDF5 schema ·
the 15 credential certificates · author lists for references 2–6 · the Gasperini citation · the
ISEF 2027 rules-book research window.

**`[domain]` claims still unverified:** CRISPRi-versus-ablation perturbation mismatch · Fulco per-pair
standard errors · Enformer/Borzoi CPU inference cost · output-head ambiguity ·
dinucleotide-shuffle convention · zkML impracticality at this scale · locus-level correlation requiring
clustered resampling · TAD/CTCF constraints on the distance proxy · isotonic regression counting as
"training another ML model" under AlphaGenome's terms.

**That last one is a legal reading, not a legal opinion.** If the project depends on it, ask DeepMind
or avoid the dependency. The reframe avoids it.

---

# Part 10 — Next actions

**AI can do, on your word:**
- Draft the research-plan questionnaire — **still the only missing piece of tonight's submission**
- Draft the email to Murphy and Koo
- Draft outreach to Engreitz, with Kundaje's role corrected
- Download and inspect the Enformer precomputed HDF5 schema; measure MAF>0.5% overlap with the MPRA
  and eQTL sets
- Draft the four sentences V1 needs: cell-type scoping, classification-versus-calibration, primary
  endpoint, success threshold
- Rewrite Block 3 for the variant framing, for the February research report

**Manual — you, one at a time. Step 1 only:** call Newington High School and confirm whether it
registered with CSEF before 31 October 2026, and under exactly what name. Expected result: a yes or no
plus the registered name.

**Do not change the registration tonight on account of this document.** V1 as written is submittable.
Everything here is method and scope refinement for the February research report.

---

*V3. Written 2026-12-01. Contains all of V1. Supersedes V2.
Companions: `09-project-case-V1.md`, `10-visual-narrative-V1.html`.*
