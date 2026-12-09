# CSEF 2027 — Multi-Angle View (V2)

Written 2026-12-01 · Owner: Sathya (operator) / Tarun Sathya (student)
**Contains all of V1.** Supersedes the standalone critique document.

## The versioned set

| Version | What it is | Where |
|---|---|---|
| **V1** | **The research plan** — the submission artifact. Four form blocks, the locked title, six references. Labelled "v3" in the previous chat; **V1 is its name from here on** | `03-research-plan-v3-FORM-BLOCKS.md` · artifact `3a12PLfn1QHK9WFjEaqyco` |
| **V2** | **This document.** All of V1, plus the four-lens critique, the IGV Genomics angle, the consortium angle, the dataset availability register, and the 8-week scope | `12-multi-angle-view-V2.md` |
| Companion | Project case — why it matters, credential mapping, punchlines | `09-project-case-V1.md` |
| Companion | Visual narrative — 16 beats, infographics, narration | `10-visual-narrative-V1.html` |

Trust tags: `[read]` opened this session · `[domain]` my field knowledge, **not** verified against the
source · `[inferred]` reasoning on something verified · `[NOT READ]` gap left open.

---

# Part 1 — V1, the research plan, verbatim

## Title (176 characters of 180; 20 words of 30 — both measured)

> Trustworthy Genomic AI: Deterministic Correction of Distance-Dependent Error in AI Prediction of
> Disease-Causing Regulatory Variants, with Independent Validation and Provenance

## Block 1 · Problem or question being addressed — 239 words measured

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

## Block 2 · Hypothesis — 162 words measured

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

## Block 3 · Method or procedure — 398 words measured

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

## Block 4 · Bibliography — 135 words measured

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

**Measured total: 934 words of 1000. Headroom 66.** The previous chat's figure of ~962 was an
estimate; 934 is counted. Completing the four missing author lists adds roughly 60–80 words, which
would land between 994 and 1014 — **so completing them without trimming risks breaching the ceiling.**

---

# Part 2 — What changed since V1 was written

Five findings from this session, all verified, in order of how much they move the project.

### 2.1 The benchmark's authors are identified — the handoff's top open question is closed

Zenodo 24198935 is *Benchmarking seq2func models on distal enhancer effects with CRISPRi screens*,
DOI 10.5281/zenodo.24198935, published 25 June 2026, now at version v6. Authors: **Alan Murphy and
Peter K. Koo, Cold Spring Harbor Laboratory.** Licence CC BY 4.0. `[read]`

The benchmark is **zero-shot** across **six** models — Enformer, Borzoi, Cerberus, NTv3, AlphaGenome
and AlphaGenome 2 — on **two K562 CRISPRi enhancer-knockdown screens.** `[read]`

Why this matters: the competitive risk is now a named group with a known output, not an unknown.

### 2.2 Both screens are K562 — this is now verified, not assumed

`[read]` The benchmark description says two **K562** screens. The transfer test in V1 is therefore
**cross-assay and cross-laboratory, not cross-cell-type.** V1's Block 3 wording is accurate; the
inference a judge would draw from it is not. Fix with one sentence.

### 2.3 No precomputed predictions exist in the benchmark deposit — the bad news

`[read]` The Zenodo record contains **no prediction tables, no model output, no data files.** The v6
deposit is a 2.0 MB PDF, a 44.1 kB Markdown index, and six PNG figures, 75.4 MB across all versions.
Analysis code is named `seq2func_crispri_eval` but **no code archive is among the files.**

This was the single question that decided 8 weeks versus 16. **It resolved the wrong way.** See Part 6
for what to do about it.

### 2.4 The distance decay is confirmed more broadly than V1 claims

`[read]` A review of genomic deep learning for noncoding variant effects reports that eQTL evaluations
stratified by distance to TSS show **Basenji2, Enformer, Borzoi and AlphaGenome** all perform much
better for gene-proximal variants than distal ones, and that these models struggle with distal effects
**even for variants inside their receptive fields** (arXiv 2411.11158).

`[read]` An independent 2026 evaluation on ancestry-stratified blood eQTLs found the strongest
correlations in the proximal 0–3 kb bin, with Borzoi reaching Spearman ρ of only 0.100, 0.052 and
0.085 across three ancestry groups (PMC13320881).

**Both strengthen V1's premise and both are better citations than reference 5.** The second also shows
how low these correlations are in absolute terms — useful for setting expectations honestly.

### 2.5 ENCODE-rE2G changes what counts as novel

`[read]` The Engreitz lab's ENCODE-rE2G — *An encyclopedia of human enhancer–gene regulatory
interactions*, Nature 2026, doi:10.1038/s41586-026-10781-4 — trained supervised models on
**re-analysed and harmonized** K562 CRISPR data, and built a pipeline to benchmark ENCODE-rE2G
**and hundreds of alternative models** against CRISPR pairs, fine-mapped eQTLs and fine-mapped GWAS
variants. Distance is ENCODE-rE2G's **top contributing feature.**

`[read]` They tested generalization on additional CRISPR datasets from **K562, WTC11, HCT116, GM12878
and Jurkat — 4,405 tested pairs.**

Two consequences, one threatening and one helpful:

- **Threat.** "Nobody has examined distance here" would be false. V1 does not claim that, but a careless
  presentation would imply it.
- **Help.** Those five cell types are the route to a genuine **cross-cell-type** transfer test, which is
  strictly stronger than what V1 proposes.

**The positioning sentence V1 needs:** ENCODE-rE2G benchmarks **classification** — is this pair
regulatory? This project addresses **magnitude calibration** — how large is the effect, and does a
correction transfer? Different question, different metric, genuinely open.

---

# Part 3 — The four-lens critique

## Lens 1 · Genomics expert

**1.1 Cell type.** Both screens are K562 `[read]`. Scope the claim to cross-assay. Weakens generality,
helps feasibility: the comparison is not confounded by cell-type-specific regulatory wiring.
**Now upgradeable** via the five-cell-type CRISPR sets in 2.5.

**1.2 The unnamed confound — the most serious scientific gap.** `[domain]` CRISPRi silences an enhancer
by depositing repressive chromatin across roughly a kilobase. The model's perturbation is an in-silico
ablation. **These are different interventions.** The predicted-to-measured discrepancy therefore mixes
(a) model miscalibration with (b) perturbation mismatch, and a distance-dependent correction absorbs
both indistinguishably.
*Fix:* name it, and add **element width** as a covariate — mismatch should scale with width,
miscalibration should not. Two lines of code.

**1.3 Distance is a proxy for contact.** `[domain]` TAD boundaries and CTCF insulation mean equal
linear distances can have very different contact. The Activity-by-Contact model is reference 1 of
V1's own bibliography and exists for exactly this reason.
*Fix:* keep distance-only as primary, framed as the simplest correction that could work. Not a
limitation discovered late.

**1.4 Which TSS?** `[domain]` GENCODE annotates many TSSs per gene; the choice moves distances by
kilobases.
*Fix:* canonical transcript, documented in the manifest, with one alternative shown for robustness.

**1.5 Power in the far bins — sharpened, and worse than feared.** `[read]` A reproducible third-party
run of the Engreitz CRISPR benchmark reports **3,852 valid tested pairs with only 101 down-regulation
calls across 54 genes** (average precision 0.602 ABC versus 0.414 distance).
`[inferred]` Roughly a hundred strong-signal pairs, spread across distance bins, with the far bins
thinnest. **This is now the project's hardest constraint — ahead of Python and ahead of compute.**
*Fix:* pool the cross-cell-type pairs to raise N; **quartiles at most**, never deciles; print N in
every bin; lead with locus-clustered intervals.

> **Punchline.** The project's binding limit is not compute or coding, it is about a hundred data
> points — and knowing that in week one is worth more than any optimisation.

## Lens 2 · Deep learning engineer

**2.1 The feasibility claim does not survive the models.** `[read]` V1 says "performed on a personal
computer and free hosted services". `[domain]` Enformer takes ~196 kb of input and emits 896 bins
across thousands of tracks; Borzoi is larger. Each pair needs reference **and** ablated passes, so 2×
forward passes per pair. On CPU this is a project risk in itself.
V1 made open weights primary to dodge the AlphaGenome terms problem and thereby **took on the compute
problem instead.**

**2.2 Output-head selection is the hidden single point of failure.** `[domain]` Thousands of tracks;
comparing against K562 RNA needs the right CAGE or RNA head. Wrong head gives well-formed, meaningless
numbers. V1 records the head but does not specify choosing it.
*Fix:* Week 2 gate with a pass criterion — reproduce a published predicted-versus-measured correlation.
**Fail means stop and fix the head.**

**2.3 Ablation method unstated.** `[domain]` N-masking, shuffle, dinucleotide-preserving shuffle and
flank substitution all give different answers; dinucleotide-preserving shuffle is the conventional
choice.
*Fix:* fix one, name it, record it.

**2.4 Two models is scope creep.** `[read]` V1 runs Borzoi/Enformer plus AlphaGenome. That doubles
inference and head selection for a secondary claim.
*Fix:* **cut to one model.** The title survives — "independent validation" refers to the independent
*screen*.

**2.5 The AlphaGenome route is more tractable than V1 treats it.** `[read]` AlphaGenome ships a defined
scorer interface — the full set of **19 recommended variant scorers** was run on 348,126 background
variants in the paper — and the authors provide tools for making track and variant-effect predictions
from sequence. `[read]` It matches or exceeds external models in 25 of 26 variant-effect evaluations.
`[inferred]` For a student with introductory Python and no GPU, **an API with a documented scorer list
is a far gentler path than local Borzoi inference.** The blocker is terms of use, not capability —
and the terms are still `[NOT READ]`.

## Lens 3 · The IGV Genomics angle

**3.1 What IGV Genomics actually was.** `[read]` ZK Hack Montreal 2024, Risc-Zero bounty, top project,
$200: a zero-knowledge proof system verifying that a substring of nucleotides is present within a
larger nucleotide sequence.

**3.2 IGV is not IGVF, and the distinction matters.** **IGV** is the Integrative Genomics Viewer, the
browser on Tarun's authorised-source list and the namesake of his hackathon project. **IGVF** is the
Impact of Genomic Variation on Function Consortium `[read]`. The letter overlap is **coincidental.**
Leaning on it would invite one question Tarun could not answer. There is a legitimate but mundane
link: IGVF data can be viewed in IGV.

**3.3 What transfers from the hackathon — three real things.**
- Committing to data before claiming results about it. Hash first, compute second.
- **Predicate thinking**: fluency in "what exact sentence am I proving?" — the discipline provenance needs.
- Credibility: it explains why a high-schooler ships signed manifests at all.

**3.4 What does not transfer — a correction to my own earlier claim.** I called provenance "the
component that cannot fail." That is right for a signed hash manifest and **wrong for ZK.** Nothing
here is secret, every dataset is public, and `[domain]` a SNARK over floating-point statistics is zkML:
an open research area, not an eight-week add-on.
*Deliverable:* **SHA-256 over every input plus a signature over the manifest.** A day of work. Call it
provenance, not zero-knowledge.

**3.5 The one place ZK is the right answer — and it belongs in the next cycle.**

> If the held-out screen were **private** — a collaborator's unpublished data — a proof could establish
> that the frozen correction achieved a stated error reduction on it **without the data ever leaving
> their hands.**

`[inferred]` Directly continuous with IGV Genomics: he proved a claim about a sequence without
revealing the sequence; this proves a claim about a screen without revealing the screen. Keep as
**stated future work.** It gives ISEF/STS next cycle a second act and costs nothing now.

> **Punchline.** The project needs a notary, not a magician — and the hackathon taught him how to be
> a notary.

## Lens 4 · Data scientist

**4.1 The core statistic is unstable — the first thing I would change.** `[read]` V1's central quantity
is the **per-pair ratio** of predicted to measured magnitude. `[domain]` Ratios explode as the
denominator approaches zero, and in a CRISPRi screen most tested pairs have near-zero measured effect —
concentrated in the far-distance bins the argument depends on. Isotonic regression there chases outliers.
*Fix:* **within each distance bin, regress measured on predicted and take the slope; then model slope
against distance.** Stable where ratios are not, uses every point, and states the claim the project
actually wants.

**4.2 Measurement error is available and unused.** `[domain]` Fulco reports per-pair standard errors.
*Fix:* inverse-variance weighting. One argument in the fitting call.

**4.3 The bootstrap is specified wrongly.** `[domain]` Pairs sharing a gene or locus are correlated;
resampling pairs independently **understates uncertainty** — the failure mode that makes a null look
positive. `[read]` Fulco spans five genomic regions.
*Fix:* report pair-level **and** locus-clustered, and **lead with clustered.** With five clusters the
honest conclusion is that intervals are wide.

**4.4 No pre-registered primary endpoint.** `[read]` V1 reports three metrics, overall and per decile,
before and after — `[inferred]` roughly sixty numbers, among which something will look significant.
*Fix:* pre-register one. Recommended: **mean absolute calibration error on the held-out screen, top two
distance bins, corrected versus global rescale.**

**4.5 Name the success threshold before running.** `[inferred]` Global rescale is a strong baseline
because much of the bias is distance-independent.
*Fix:* write the minimum improvement that counts as supporting H2 **into the plan, now.**

---

# Part 4 — The consortium angle, and how it reduces risk

## What IGVF is

`[read]` The Impact of Genomic Variation on Function Consortium, launched by NHGRI in 2021, combining
single-cell mapping, genomic perturbations and predictive modeling. Its data portal
(`data.igvf.org`) is the repository for research data from raw sequence through analysed effects,
including software and predictive models. The IGVF Catalog knowledge graph integrates **657 IGVF
datasets** spanning MPRA, STARR-seq and Perturb-seq screens, coding-variant assays, and predictive
models (scE2G, SEMVAR, cV2F, TLAND, BlueSTARR), unified with **GENCODE annotations, FAVOR and dbSNP
variants, TopLD linkage disequilibrium, GWAS, QTLs and protein interactions** (bioRxiv 2026.11.20.768224).

## Who in it is relevant

| Person | IGVF role | Why they matter here |
|---|---|---|
| **Jesse Engreitz**, Stanford | IGVF member lab; deposits prediction sets | **The lab behind reference 1.** ABC, ENCODE-rE2G, scE2G, CRISPRi tiling and FlowFISH, the E2G browser. Tarun's data is his data |
| **Anshul Kundaje**, Stanford | Co-lead, **Standards and Pipelines**; Predictive Modeling award **HG012069** | Already on Tarun's target list. *Note:* his document calls Kundaje "steering committee co-chair" — the sources name Standards and Pipelines. **Fix before any email** |
| **Peter K. Koo** + Alan Murphy, CSHL | Not IGVF — authors of the Zenodo benchmark | The competitive risk, **and** the people who hold the prediction tables |

## How the consortium reduces risk — item by item

| Risk in V1 | Before | After | Mechanism |
|---|---|---|---|
| Parsing the raw Fulco supplementary | Medium | **Low** | ENCODE-rE2G publishes re-analysed, harmonized CRISPR data |
| Claim limited to one cell type | High | **Low** | Five-cell-type CRISPR sets, 4,405 pairs, already published |
| ENCODE/Zenodo off the authorised-source list | Medium | **Low** | `data.igvf.org` is an NHGRI primary repository |
| Decision layer needs variant annotation plumbing | Medium | **Low** | Catalog ships GWAS, dbSNP, FAVOR, TopLD already joined |
| Thin N in far distance bins | High | **Medium** | Pooling cross-cell-type pairs raises N |
| No mentor in the exact subfield | High | **Low** | Engreitz and Kundaje, both IGVF, both Stanford |
| Unknown competitor | High | **Low** | Named: Murphy and Koo, CSHL, output is figures-only |
| **No precomputed S2F predictions** | Unknown | **High — unchanged** | Not in the Zenodo deposit; not in IGVF's tool list |

**Eight risks. Six fall, one improves, one gets worse by becoming known.** That is a good night's work,
and the one that got worse is the one now at the top of the plan.

> **Punchline.** The consortium does not do the project for him, but it removes most of the ways the
> project could quietly fail on logistics rather than on science.

---

# Part 5 — Dataset register: what is open, what is not

| # | Dataset / resource | What it gives | Open? | Status |
|---|---|---|---|---|
| 1 | **Fulco CRISPRi-FlowFISH** (Nat Genet 2019) | 3,744 pairs, 28 genes, 5 loci, K562 — the fitting set | **Open** — journal supplementary | `[read]` cited; **file not opened** |
| 2 | **HCR-FlowFISH, ENCODE ENCSR455UGU** | >325,000 perturbations, K562 — the held-out set | **Open** — ENCODE portal | `[read]` accession cited; **not opened** |
| 3 | **ENCODE-rE2G harmonized CRISPR data** | Re-analysed, combined K562 CRISPR set | **Open** — Nature 2026 | `[read]` from the paper |
| 4 | **Cross-cell-type CRISPR sets** | K562, WTC11, HCT116, GM12878, Jurkat — 4,405 pairs | **Open** — published | `[read]` from the paper |
| 5 | **IGVF Data Portal + Catalog** | 657 datasets; GENCODE, dbSNP, FAVOR, TopLD, GWAS, QTLs joined | **Open** — NHGRI | `[read]` from abstracts; **portal not browsed** |
| 6 | **IGVF prediction sets** (e.g. IGVFDS2032HBUP) | Element–gene links, bedpe, scE2G v1.2, with DOIs | **Open** | `[read]` one example. **E2G family — NOT sequence-to-function** |
| 7 | **GENCODE** | TSS annotations | **Open** | `[domain]` |
| 8 | **GWAS Catalog / ClinVar** | Disease-associated noncoding variants — decision layer | **Open** | `[domain]` |
| 9 | **Enformer weights** | Model | **Open** | `[domain]` — needs GPU |
| 10 | **Borzoi weights** | Model | **Open** | `[domain]` — needs GPU, larger than Enformer |
| 11 | **AlphaGenome API** | Predictions, 19 recommended variant scorers | **Free, non-commercial; key required** | `[read]` scorers and tooling. **Terms of Use `[NOT READ]`** |
| 12 | **Zenodo 24198935** — the benchmark | PDF + 6 PNGs + index. 75.4 MB all versions | **Open** — CC BY 4.0 | `[read]` fetched. **No prediction tables, no data files, no code archive** |
| 13 | **Murphy & Koo prediction tables** | The exact S2F predictions on these two screens | **NOT PUBLISHED** | `[read]` absent from the deposit |
| 14 | **`seq2func_crispri_eval` code** | Their analysis pipeline | **Named, not deposited** | `[read]` no archive among files |
| 15 | **AlphaGenome Atlas precomputed scores** | Possible precomputed variant effects | **Unknown** | `[NOT READ]` — worth one check |
| 16 | **IGVF prediction sets, full inventory** | Whether any S2F outputs are deposited | **Unknown** | `data.igvf.org/multireport/?type=PredictionSet` returned a client error; **could not be read** |

**Honest conflict to record:** the IGVF computational-tools page, when fetched, reported **no
Predictions category and no Enformer, Borzoi, AlphaGenome or ChromBPNet**, while an earlier search
snippet of the *same* page showed a Predictions category listing scE2G and ABC. One of the two readings
is incomplete — most likely the page renders dynamically. **Treat the S2F inventory as unresolved,
not as absent.**

## Scoping consequence — items 13 to 16 decide the timeline

Four routes, in order of preference:

1. **Ask Murphy and Koo for the prediction tables.** The work is CC BY 4.0, the authors are named, the
   code has a name. A polite, specific request from a student is normal practice and costs one email.
   **If they share: 8 weeks is live.**
2. **AlphaGenome API with its 19 documented scorers.** Gentlest technical path, no GPU. Gated on
   reading the Terms of Use. **If clear: 8–10 weeks.**
3. **Check items 15 and 16** — the Atlas and the IGVF prediction-set inventory. One hour of work each.
4. **Run Enformer locally on a reduced subset.** Scope down to the ~101 strong-signal pairs rather than
   all 3,744, which makes local inference tractable. **12–16 weeks, and the fallback, not the plan.**

> **Punchline.** Every dataset this project needs is open except the one that would have saved the most
> time, and the cheapest way to get it is to send an email.

---

# Part 6 — The revised 8-week scope

## What gets cut, changed, added

| Component | In V1 | V2 decision |
|---|---|---|
| Fitting + held-out screens | Yes | **Keep** — this is the project |
| Harmonized ENCODE-rE2G data | No | **ADD** as the preferred source over raw supplementary |
| Cross-cell-type pairs | No | **ADD** — upgrades transfer and raises N |
| AlphaGenome as *second* model | Yes | **CUT as second; consider as the only model** (Lens 2.5) |
| Activity + contact variant | Yes | **CUT to stretch** |
| Per-pair ratio | Yes | **REPLACE** with per-bin slope |
| Deciles | Yes | **REPLACE** with quartiles, N shown |
| Three controls | Yes | **Keep all three** |
| Bootstrap | Pair-level | **Keep + locus-clustered, lead with clustered** |
| Decision layer | Non-optional | **Keep, shrink** to ~20 fixed variants via the Catalog |
| Provenance | Signed manifest | **Keep — SHA-256 + signature, explicitly not ZK** |
| ZK on private held-out data | No | **ADD as stated future work** |
| Element width covariate | No | **ADD** |
| Cell-type scoping sentence | No | **ADD** |
| Classification-vs-calibration sentence | No | **ADD** — this is the novelty statement |
| Pre-registered primary endpoint | No | **ADD** |
| Success threshold vs global rescale | No | **ADD** |

## Week 0 — before the eight weeks start

Not research. Two emails and two checks, all of which change the plan if they land.
1. Email Murphy and Koo requesting the prediction tables
2. Read the AlphaGenome Terms of Use
3. Check the AlphaGenome Atlas for precomputed scores
4. Browse `data.igvf.org` prediction sets for any S2F outputs

## Month 1 — "Can we see the bias ourselves, and freeze a correction?" (H1)

**Week 1 · Data in hand.** Pull the harmonized CRISPR data in preference to the raw supplementary.
Fix the canonical-TSS rule. Compute distance and element width.
*Deliverable:* one table — pair id, distance, width, measured effect, standard error, significance.
*Gate:* row and significant-hit counts match the published figures. **Confirm the ~101 number.**

**Week 2 · Predictions, and the riskiest gate in the project.** Whichever route Week 0 opened. Choose
and justify the output head and the ablation method.
*Deliverable:* predicted effect per pair, with model version, head and ablation recorded.
*Gate:* **reproduce a published predicted-versus-measured correlation. If it fails, stop and fix the
head.** Everything downstream is meaningless until it passes.

**Week 3 · The bias curve.** Per distance quartile, regress measured on predicted, take the slope.
Plot slope against distance with N and intervals per bin. Add element width as a covariate and check
the distance trend survives.
*Deliverable:* **the one figure the project rests on.**
*Gate:* monotone trend visible, or H1 declared unresolved and recorded as such.

**Week 4 · Fit and freeze.** Isotonic regression of slope on log distance, inverse-variance weighted,
monotone spline cross-check. Serialise the function. Hash every input, write and sign manifest v1.
*Gate:* **the correction is hashed and committed before any held-out data is downloaded.** Do it in
this order and the transfer test means something.

> **Month 1 milestone.** H1 answered. Correction frozen and hashed. One figure that explains the
> problem to anyone.

## Month 2 — "Does it transfer, and does it survive the controls?" (H2, H3)

**Week 5 · Held-out data.** Parse the held-out screen into the Week 1 schema. If the cross-cell-type
sets are usable, add them as a second, stronger held-out tier.
*Gate:* schema parity, plus a written list of assay differences between screens.

**Week 6 · The transfer test.** Apply the frozen correction. No refitting, no tuning. Compute the
pre-registered primary endpoint.
*Gate:* **H2 answered either way.** A clean negative is a result.

**Week 7 · Controls and uncertainty.** Label-shuffle, within-screen split, global rescale. Clustered
and pair-level bootstraps. Compare against the Week 4 threshold.
*Gate:* label-shuffle removes the gain. **If not, the gain is an artifact — report that.**

**Week 8 · Decision layer and write-up.** Re-rank ~20 variants before and after via the Catalog. Final
manifest, figures, abstract, research report.

> **Month 2 milestone.** H2 and H3 answered with controls and honest intervals, every number traceable
> to a hashed input.

## If a week slips

Cut in this order and no earlier: decision layer to ten variants; then the spline cross-check; then the
width covariate. **Never cut the three controls or the clustered bootstrap** — they are what make the
result believable, and they are the cheapest things on the list.

---

# Part 7 — Not read, and assumptions

**Fetched and read this session:** Zenodo 24198935 record; IGVF computational-tools page; search results
for IGVF, ENCODE-rE2G, Kundaje, and S2F distance stratification; all 11 DESIGN files; both resumes;
`Regeneron Context.txt`; `VERSIONS.md`; `AUDIO-MANIFEST-SPEC.md`.

**Not read:**
- `data.igvf.org/multireport/?type=PredictionSet` — **client error, nothing retrieved**
- `catalog.igvf.org` — not browsed directly
- AlphaGenome Terms of Use
- AlphaGenome Atlas precomputed-score inventory
- The Fulco supplementary table and ENCSR455UGU column structures
- The ENCODE-rE2G paper in full — read through abstract, figures and search snippets only
- The 15 credential certificates (scanned images, no text layer)
- Author lists for references 2–6; the Gasperini citation; the ISEF 2027 rules-book window

**`[domain]` claims still unverified:** CRISPRi-versus-ablation perturbation mismatch; Fulco reporting
per-pair standard errors; Enformer/Borzoi CPU inference cost; output-head ambiguity; dinucleotide-shuffle
convention; zkML impracticality at this scale; locus-level correlation requiring clustered resampling;
TAD/CTCF constraints on the distance proxy.

**Open conflict:** the IGVF computational-tools page read two different ways on whether a Predictions
category exists.

---

# Part 8 — Next actions

**AI can do, on your word:**
- Draft the email to Murphy and Koo requesting the prediction tables
- Fetch and read the AlphaGenome Terms of Use
- Retry the IGVF prediction-set inventory by another route
- Draft the four sentences V1 needs: cell-type scoping, classification-versus-calibration, primary
  endpoint, success threshold
- Draft the research-plan questionnaire, still the only missing piece of tonight's submission
- Draft outreach to Engreitz, with the Kundaje role corrected

**Manual — you, one at a time. Step 1 only:** call Newington High School and confirm whether it
registered with CSEF before 31 October 2026, and under exactly what name. Expected result: a yes or
no plus the registered name.

**Do not change the registration tonight on account of this document.** V1 as written is submittable,
and everything here is method and scope refinement that belongs in the February research report.

---

*V2. Written 2026-12-01. Contains all of V1. Supersedes the standalone critique.
Companions: `09-project-case-V1.md`, `10-visual-narrative-V1.html`.*
