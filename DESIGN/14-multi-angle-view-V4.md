# CSEF 2027 — Multi-Angle View (V4)

Written 2026-12-01, 03:40 ET · Owner: Sathya (operator) / Tarun Sathya (student)
**Contains all of V1. Supersedes V3.**

> V4 is the January working document. It carries V1's research plan verbatim, the corrected
> four-tier design, the H1 reframing, the real calendar and the fallback structure.
> **V3 holds the full four-lens exposition**; Part 4 here carries the conclusions only.

## The versioned set

| Version | What it is | Where |
|---|---|---|
| **V1** | **The research plan** — the submission artifact | `03-research-plan-v3-FORM-BLOCKS.md` · `3a12PLfn1QHK9WFjEaqyco` |
| V2 | First multi-angle view. Superseded | `12-multi-angle-view-V2.md` |
| V3 | Second. **Full four-lens text lives here** | `13-multi-angle-view-V3.md` · `TQuVZCaHmUBBX8oAhd2SgK` |
| **V4** | **This document. Current** | `14-multi-angle-view-V4.md` |
| Companion | Project case | `09-project-case-V1.md` |
| Companion | Visual narrative, 16 beats | `10-visual-narrative-V1.html` |

Tags: `[read]` opened or fetched · `[domain]` my field knowledge, **not** verified against the source ·
`[inferred]` reasoning on something verified · `[NOT READ]` gap left open.

---

# Part 0 — Corrections on the record

Two things in earlier versions were wrong. They stay visible so nobody re-proposes them.

### ⚠ Correction 1 — MPRA cannot be the fitting set

**V3 proposed:** fit the distance-dependent correction on saturation-mutagenesis MPRA, transfer to
fine-mapped eQTLs.

**Why that is wrong:** `[domain]` in saturation-mutagenesis MPRA the regulatory element is excised and
cloned into a plasmid beside a minimal promoter. **The native element-to-TSS distance does not exist in
the assay.** A distance-dependent correction cannot be fitted on a measurement where distance has no
physical meaning. Regressing MPRA effect against each variant's genomic distance would fit an artifact.

**What replaces it:** eQTLs become the fitting set, and MPRA becomes a **mechanism tier** — see Part 3.
That is a better use of Kircher than the original proposal.

### ⚠ Correction 2 — provenance is a notary, not a magician

**Earlier claim:** provenance is "the component that cannot fail."

**Correct for** a signed SHA-256 manifest. **Wrong for** zero-knowledge. Nothing in this project is
secret, every dataset is public, and `[domain]` a SNARK over floating-point statistics is zkML — an open
research area, not an eight-week add-on. The deliverable is hashes plus a signature. The ZK idea stays
as stated future work, where it is genuinely strong.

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

These models share a documented failure. Karollus and colleagues tested Enformer against observational
studies and perturbation assays and found that it captures promoter determinants but misses the causal
effects of enhancers, particularly at medium and long distances (reference 2). Later work reproduced
the same distance decay independently (reference 5). Public benchmarking of six sequence-to-function
models against CRISPR interference screens found that all six underpredict knockdown magnitude, and
that the shortfall widens as enhancer-to-gene distance grows (reference 6).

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

H2. The correction transfers. A distance-aware correction fitted on one screen and applied unchanged to
a screen from a different laboratory using a different assay will reduce magnitude error, moving the
slope of measured on predicted effects toward 1 and lowering mean absolute calibration error. This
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

Datasets. Fitting set: the Fulco et al. CRISPR interference screen with flow-sorted RNA fluorescence in
situ hybridisation, covering 3,744 candidate element–gene pairs across 28 genes in five genomic regions
in K562 cells (reference 1). Held-out set: the HCR-FlowFISH screen, over 325,000 perturbations,
released on the ENCODE portal under accession ENCSR455UGU (reference 4). A different laboratory, assay
and analysis model, so transfer is tested rather than re-split.

Prediction. For each element–gene pair I compute the distance from element midpoint to annotated
transcription start site using GENCODE annotations, then generate predicted effects by scoring
reference sequence against sequence with the element ablated. The primary model is Borzoi or Enformer,
whose weights are openly released; AlphaGenome, accessed through its free non-commercial research API,
is the second model, testing whether the correction holds across architectures. Model version, output
head and run date are recorded for every prediction.

Bias characterisation. For the fitting set I compute the predicted-to-measured ratio per pair and
regress it on log distance, fitting a monotone function by isotonic regression with a monotone spline
as cross-check, so that sparse distance bins cannot produce non-monotone artifacts.

Correction. Inverting the fitted function gives a multiplicative correction depending only on distance.
One extended variant additionally uses chromatin activity and contact frequency, to test whether
distance alone suffices.

Transfer and scoring. The frozen correction is applied to the held-out screen. Before and after
correction I report the slope of measured on predicted effect, mean absolute calibration error, and
Spearman rank correlation, overall and within distance deciles.

Controls. A label-shuffle control destroys the distance relationship and should remove any gain. A
within-screen random-split fit gives the optimistic upper bound. A single global rescaling is the naive
baseline that the distance-aware correction must beat.

Uncertainty. Pairs are bootstrapped to give confidence intervals on every metric; a gain whose interval
includes zero is reported as unresolved.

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

**Measured total: 934 of 1000 words. Headroom 66.** Completing the four missing author lists adds
roughly 60–80, landing between 994 and 1014 — **so complete them only if you also trim block 3.**

---

# Part 2 — H1, reframed: bias or variance

**This is V4's most important addition.** It is a sharper question than V1 asks, it costs one extra
plot, and it makes H1 a result either way.

## What the literature already establishes

- `[read]` eQTL evaluations stratified by distance to TSS show **Basenji2, Enformer, Borzoi and
  AlphaGenome** all perform much better for gene-proximal variants than distal ones, and struggle with
  distal effects **even inside their receptive fields** (arXiv 2411.11158)
- `[read]` An independent 2026 ancestry-stratified blood-eQTL evaluation found the strongest
  correlations in the proximal 0–3 kb bin, with Borzoi reaching Spearman ρ of only 0.100, 0.052 and
  0.085 (PMC13320881)
- `[read]` Borzoi's own paper classifies fine-mapped eQTLs against **distance-matched negatives** —
  they control for distance because it matters
- `[read]` Distance is **ENCODE-rE2G's top contributing feature**

## The distinction nobody has resolved

All of that is **performance degrading with distance.** That is **not** the same as **magnitude being
systematically shrunk with distance.**

Correlation can fall because the error becomes **increasingly random** rather than **increasingly
biased.** And that difference decides whether this project is possible:

| If the distance-dependent error is… | Then… |
|---|---|
| **Bias** — predictions consistently too small | A multiplicative correction works. H1 holds. The project proceeds as planned |
| **Variance** — predictions scattered, unbiased on average | **No recalibration can help.** H1 fails — and that is a **hard limit on using these models at distance**, which is a stronger finding than a working correction |

**So: likely, in that the distance dependence of error is near-established across four model
generations in eQTLs specifically. Not certain, in that whether that error is bias or noise is
genuinely open — and is the question nobody has answered.**

## V1 already covers the failure

`[read]` V1's H1 reads: *"This fails if no reliable distance dependence survives accounting for
measurement error."* **The failure condition is written into the registered plan.** A documented
bias-versus-variance decomposition showing the error is noise is a result the registered hypothesis
anticipates. **No pivot and no re-registration needed.**

## What to actually do

Make **Week 3 a bias–variance decomposition**, not just a slope curve:

- **Bias** = mean *signed* error per distance bin
- **Variance** = residual spread per distance bin
- Plot both against distance, on one figure, with N per bin

Same numbers already being computed, plotted twice.

**Then one step further, nearly free:** does the split differ between **promoters and enhancers**?
LDLR is a promoter and SORT1 an enhancer in the same trait. `[inferred]` If the models are *biased* on
promoters but *noisy* on enhancers, that implicates how they represent long-range interaction — a
model-interpretability claim that lands on the genomics and AI-safety axes at once.

> **Punchline.** "Is the distance failure a bias or a noise problem?" is a science question with a
> crisp answer either way; "does my correction work?" is an engineering question with one good outcome.

---

# Part 3 — The corrected four-tier design

| Tier | Data | Role | Distance real? | Cost |
|---|---|---|---|---|
| **Fit** | **GTEx fine-mapped eQTLs** (6,712 triplets, PIP ≥ 0.9) | Distance real, large N, tightest match to what the models predict | **Yes** | **Free** — precomputed Enformer scores |
| **Transfer** | Harmonized CRISPRi set (10,356 pairs, 471 positives), or held-out GTEx tissues | Different assay, different perturbation | **Yes** | **Free / low** |
| **Validate** | Fine-mapped GWAS, LDL-C | Never touched by fitting or transfer | **Yes** | **Free** |
| **Mechanism** | **Kircher MPRA — LDLR promoter, SORT1 enhancer** | Separates **intrinsic-activity error** from **distance error**. Not a distance tier | **No, by design** | ~2 elements of inference |

## Why this disease lane

**LDLR promoter + SORT1 enhancer**, one choice serving three purposes:

1. **Clinical lane** — LDL cholesterol and familial hypercholesterolaemia. Matches Mr. Kocherla's
   cardiology pharmacogenetics directly, so the mentor conversation is real
2. **Promoter versus enhancer** inside one trait, one assay, one dataset — the cleanest possible form
   of the field's central contrast
3. **A well-powered third tier** — LDL-C is among the best-powered GWAS traits in existence

`[read]` Kircher's 21 elements: promoters of **TERT, LDLR, HBB, HBG, HNF4A, MSMB, PKLR, F9, FOXE1,
GP1BB**; enhancers of **SORT1, ZRS, BCL11A, IRF4, IRF6, MYC (×2), RET, TCF7L2, ZFAND3**; plus UC88.
`[read]` The satMutMPRA portal lists the **associated phenotype** per element, so disease category is a
column rather than a research project.

Alternative lanes, ranked: **haematology** (HBB, HBG, BCL11A, PKLR — BCL11A is the target of approved
sickle-cell gene therapy, the most clinically translated story on the list); **type 2 diabetes**
(TCF7L2, ZFAND3, HNF4A); **cancer** (TERT, MYC ×2, MSMB, FOXE1); **coagulation** (F9, GP1BB);
**developmental** (IRF6, RET, ZRS).

## Six things that reduce H2 risk

1. **Make it a gradient, not a binary.** Nested transfers: same tissue → different tissue → different
   assay → different trait. Report degradation at each step. **"How far does a calibration correction
   travel?" always has an answer.** H2 can no longer fail; it can only return a shorter curve. *This is
   the single largest risk reducer.*
2. **Fit on the assay closest to what the models predict.** These models predict expression from
   sequence; eQTLs measure expression effects of sequence variants. Tightest match available.
3. **Check distance-range overlap before transferring.** Non-overlapping distributions mean the
   correction is extrapolating — the commonest cause of transfer failure. One histogram, Week 1.
4. **Correct in a scale-free space** — per-bin slope or log-ratio, never raw magnitude, so the
   correction survives assays with different dynamic ranges.
5. **Pre-register the threshold against global rescale.** Without it, "it transferred a bit" is
   unfalsifiable.
6. **Design the negative to be a finding.** If the correction stops at the assay boundary, the
   mechanism tier says why.

---

# Part 4 — Four-lens conclusions

Full exposition is in V3. The actionable fixes:

**Genomics.** Scope the claim to the assay actually used, not to generality. Add element width as a
covariate where elements are perturbed — `[note]` moot in the variant framing, since an SNV has no
width. Fix one canonical-TSS rule and document it. Quartiles not deciles, N printed per bin.
`[domain]` Distance is a proxy for contact — TADs and CTCF insulation mean equal distances differ;
keep distance-only as a stated choice, not a discovered limitation.

**Deep learning.** One model for fitting, not two. Precomputed scores remove output-head selection and
the ablation-method choice — two of the four biggest engineering risks, gone. `[read]` AlphaGenome
locally wants an H100; do not attempt it.

**IGV Genomics.** **IGV ≠ IGVF** — Integrative Genomics Viewer versus the NHGRI consortium, coincidental
overlap, do not build an argument on it. What transfers from the hackathon: hash-before-claim
discipline, predicate thinking, and credibility. What does not: ZK itself, this cycle.

**Data science.** Replace the per-pair ratio with per-bin slope. Inverse-variance weighting.
**Locus-clustered bootstraps, led with.** One pre-registered primary endpoint. A named success
threshold before running.

---

# Part 5 — The calendar, and the constraint nobody had noticed

`[read]` From `01-registration-form-answers-v1.md`: **Forms 2, 4, 5 and 6 require approval before
research begins, so a project must not start until approval arrives.** So **Week 1 starts at SRC
approval, not at submission.**

| Date | What |
|---|---|
| **1 Dec 2026, 23:59** | **Registration closes** |
| mid-to-late Dec | Approval arrives — **timing unknown, and this is the hinge** |
| 20 Dec – 2 Jan | Winter break. Best working time of the whole window |
| **15 Feb 2027** | `[read]` **"High school projects selected by school fairs"** |
| 26 Feb 2027 | Project portal opens; abstract required with submission |
| 1 Mar 2027, 23:59 | Portal closes |
| 11 Mar 2027 | Virtual life-science preliminary judging |
| 17 Mar 2027 | In-person finalist judging, Quinnipiac |

**⚠ The effective deadline is not 1 March.** High-school projects are selected by *school* fairs by
15 February. **If Newington runs its own fair, Tarun needs a presentable project by then — possibly in
January.**

`[inferred]` So the real window is mid-December to mid-February: **eight to nine calendar weeks**, of
which school and SAT prep take most weekdays. The 8-week plan fits **only if approval lands by about
5 January.** Later than that, use the six-week cut order in Part 7.

**Add to tonight's phone call: when is Newington's school fair?** That date may matter more than the
portal.

---

# Part 6 — Fallbacks, and the lucky structure

`[read]` V1's Block 3 names Fulco, HCR-FlowFISH ENCSR455UGU, GENCODE and Borzoi/Enformer. It does
**not** name GTEx eQTLs, MPRA or GWAS.

**So V1 as registered is the pre-approved fallback for the corrected design.**

| If this fails | Fall back to | Re-approval? |
|---|---|---|
| **Variant-identity join** (eQTL arm blocked) | **The registered CRISPRi route** — element ablation on the harmonized 10,356-pair set | **None needed.** It is what the SRC approved |
| **H1 — error is variance, not bias** | Nothing. **Report the decomposition.** V1's H1 names this failure | **None needed** |
| **H2 — correction does not travel** | Report the gradient. Mechanism tier says why | **None needed** |
| Moving *forward* to the eQTL/MPRA design | — | **Ask.** This is the direction that needs disclosure |

## The quick check on the variant join — half a day

`[domain]` Enformer was trained on hg38 and GTEx v8 is hg38, so no liftover in the common case.

1. Pull the variant index from the Enformer HDF5 — chromosome, position, reference, alternate
2. Pull the fine-mapped GTEx eQTL list (IDs parse as `chr_pos_ref_alt_b38`)
3. Inner-join on all four fields. **Report the match rate**
4. Re-join with ref/alt swapped, to separate allele-flip misses from genuine absences

`[inferred]` Above ~80% match, the eQTL arm is live. Below ~50%, something structural is wrong — most
likely build or allele convention — and that is diagnosable in an afternoon.

**Open question:** counting rows in public files is feasibility assessment, not experimentation — but
the pre-approval rule means do not assume. **Ask Mrs. Brown.**

## Five questions for Mrs. Evelyn Brown — `registrationhs@ctsciencefair.org`

1. Did Newington High School register before 31 October, and under exactly what name?
2. Does Form 2B apply to a school-registered computational project with a non-specialist advisor?
3. Does a clinician mentor at an outside institution trigger Form 2C when **no work is performed
   there** and the project is entirely computational?
4. Does checking dataset availability and row counts before approval count as starting research?
5. Does substituting datasets — same hypotheses, same computational method — require re-approval, or
   only disclosure in the research report?

## Mr. Kocherla — two roles, two deadlines

| Role | Required when | Who |
|---|---|---|
| **Teacher/Advisor** (form field) | **Tonight.** Required field; forms get emailed there; e-signatures accepted | **A Newington High teacher** — Ms. Freeze or Mr. Courtemanche. **Not Kocherla** |
| **Form 2B Qualified Scientist** | **Before research begins** — not tonight | **Mr. Mohan Kocherla**, Center for DNA Guided Medicine. Tarun's teacher and mentor |
| **Form 2A Support Disclosure** | All projects; before or after experimentation | Disclose Kocherla here. **Omitting a mentor looks bad later; disclosing early never does** |

## ⚠ AlphaGenome compliance

`[read]` Outputs and Atlas scores are non-commercial research only, **may not be used to train other
machine learning models**, and must not inform clinical decisions. **The Services are not available to
any commercial entity, even for non-commercial work.**

- **Tarun as an individual qualifies. ChainAim does not.**
- This tree sits under `C:\SATHYA\chainaim3003\mcp-servers\`. A key on a ChainAim address, or
  attribution to ChainAim, is a breach
- Register personally, use `tsat2026@gmail.com`, keep authorship and Form 2A the school's
- `[inferred]` Isotonic regression is arguably "another machine learning model". **Fit on Enformer** and
  the question never arises

---

# Part 7 — The plan

## Week 0 — before approval, pending question 4

1. Download the Enformer precomputed index; **run the four-field join and report the match rate**
2. `[inferred]` Time 10 variants through Enformer on Colab free — **replaces every compute estimate**
3. Check whether Enformer's published CAGI5 satMut evaluation includes released predictions
4. Email Mrs. Brown the five questions; ask Kocherla about Form 2B
5. **Find out when Newington's school fair is**

## Month 1 — "Is the error bias or variance, and can it be corrected?" (H1)

**Week 1 · The join.** Reconcile eQTL variants against Enformer scores. Fix the canonical-TSS rule;
compute distance. *Gate:* **row counts reconcile.** Nothing proceeds until they do.

**Week 2 · Calibration picture.** Per distance quartile, regress measured on predicted; take the slope.
*Gate:* reproduce a published predicted-versus-observed correlation as a sanity check.

**Week 3 · Bias–variance decomposition.** Mean signed error and residual spread, both against distance,
N per bin. *Deliverable:* **the figure the project rests on.** *Gate:* H1 answered — bias, variance, or
unresolved.

**Week 4 · Fit and freeze.** Isotonic regression of slope on log distance, inverse-variance weighted,
spline cross-check. Serialise, hash every input, sign manifest v1. *Gate:* **the correction is hashed
and committed before any held-out data is touched.**

> **Month 1 milestone.** H1 answered with a decomposition. Correction frozen and hashed.

## Month 2 — "How far does it travel?" (H2, H3)

**Week 5 · Transfer tiers prepared.** Held-out tissues, then the CRISPRi set, in the Week 1 schema.
Document every modality difference.

**Week 6 · The transfer gradient.** Apply frozen, no refitting, at each rung. *Gate:* **the gradient is
the result, whatever its shape.**

**Week 7 · Controls and uncertainty.** Label-shuffle, within-assay split, global rescale. Clustered and
pair-level bootstraps against the Week 4 threshold. *Gate:* label-shuffle removes the gain; if not, the
gain is an artifact — report that.

**Week 8 · Mechanism, decision layer, write-up.** Kircher LDLR/SORT1 inference. Re-rank ~20 LDL
variants; check ClinVar and GWAS support. Final manifest, figures, abstract, research report.

## Six-week cut order, if approval slips past 5 January

Drop in this order and no earlier: the Kircher mechanism tier → the CRISPRi transfer rung, keeping
cross-tissue only → the decision layer to ten variants → the spline cross-check.
**Never cut the three controls, the clustered bootstrap, or the Week 3 decomposition.**

---

# Part 8 — Complexity, level, axes

## Complexity versus doability

| Dimension | V1 registered | **V4 design** | Moved |
|---|---|---|---|
| Conceptual difficulty | HIGH | **HIGH** | — (wanted here) |
| Compute cost | MEDIUM-HIGH | **LOW** | ▼▼ |
| Data access friction | LOW | **LOW** | ▼ cleaner |
| Dataset size / N | **HIGH RISK** | **STRENGTH** | ▼▼▼ |
| Implementation difficulty | MEDIUM-HIGH ← binding | **MEDIUM** ← still binding | ▼ |
| Novelty risk | MEDIUM | **MEDIUM** | ~ |
| Problem clarity | HIGH | **HIGH** | — |
| Judge legibility | HIGH | **HIGH+** | ▲ |
| Scientific risk (H1/H2) | HIGH | **MEDIUM** | ▼▼ |
| Form / compliance | — | **LOW** | new |
| Mentor dependency | HIGH | **LOW** | ▼▼ |

**The binding constraint has moved.** Not Python, not compute: **variant identity matching** — joining
GTEx IDs, GWAS rsIDs and Enformer HDF5 keys on chromosome, position, reference and alternate across
possibly different builds. `[inferred]` Build mismatch, allele flips, strand conventions and
multi-allelic sites are where days get lost. Good news: it is **deterministic** — standard tools,
verifiable row counts, no research uncertainty.

`[inferred]` Remaining inference: Kircher LDLR + SORT1, ~600 bp each, 3 alternates per position ≈ 3,600
variants ≈ 7,200 passes ≈ 1–2 h on Colab Pro, ~$10.

| Setup | Est. per variant | 7,200 passes | Cost |
|---|---|---|---|
| Colab free T4 | ~2–6 s | 4–12 h, 12 h session cap | $0 |
| **Colab Pro (L4/A100)** | ~0.4–1 s | **1–2 h** | **~$10/mo** |
| Cloud spot A100 | ~0.3–0.6 s | <1 h | <$5 |
| RTX 5060 Ti **16 GB** | ~0.5–1.2 s | 1–2 h | hardware |

`[inferred]` **Estimates from architecture, not benchmarks** — my search for published Enformer
inference figures returned nothing. **VRAM matters more than TFLOPs**; 8 GB is tight, 16 GB comfortable.

## Level

| | V1 registered | **V4 design** |
|---|---|---|
| **CSEF 2027** | Strong, top tier | **Comfortably top tier.** Likely finalist, credible category win |
| **ISEF 2027** | Median finalist | **Upper half of finalists** |
| **ISEF / STS 2028** | — | **The foundation.** Grand-Award-shaped once the wet-lab tier is added |

Not a Grand Award favourite this cycle, for the unchanged reason: **no new data is generated.**

**What moves it strongest, this cycle, at near-zero cost:** the **bias–variance decomposition** of
Part 2, plus the promoter-versus-enhancer split of that decomposition. It converts the project's core
from an engineering question with one good outcome into a science question with two interesting ones.

## The three axes

| | Comp bio / genomics | AI & AI safety | Medicine (BS/MD) |
|---|---|---|---|
| **Strength** | **Strong** | **Strong — now arguably strongest** | **Strong** (was weak) |
| **Why** | Bias versus variance in long-range regulatory prediction is a real genomics question, and the mechanism tier is the only way to separate intrinsic-activity error from distance error. Promoter versus enhancer inside one trait | A deployed model miscalibrated in a predictable regime, **invisible to the headline metric**, in a clinical domain. The transfer gradient is an **out-of-distribution generalisation study** — core safety methodology. Plus verifiable provenance | LDL-C and familial hypercholesterolaemia. ClinVar carries curated noncoding LDLR variants. Statin pharmacology adjacency. A clinician mentor from a CLIA pharmacogenetics lab, continuous with his own CYP2C19/CYP2D6 exposure |
| **Weakness** | The *measurement* is published — in the Borzoi and AlphaGenome papers themselves | **Invisible unless stated.** Two sentences in the abstract are what convert this into a safety project | No patients, no clinical data, no wet lab. A BS/MD reader will notice it is computational |

**The framing warning worth acting on:** the safety contribution goes unread unless the abstract says
(a) the error is hidden behind rank correlation and (b) the gradient measures out-of-distribution
generalisation. The registered title already says *Trustworthy Genomic AI*, so the framing is licensed —
it just has to be spoken.

## What would still break it

1. **The variant join fails to reconcile.** Fallback: the registered CRISPRi route, pre-approved
2. **H1 comes back as variance, not bias.** Not a break — V1's H1 names this failure, and the
   decomposition is the result
3. **The clock.** Unchanged and unfixable by design choices

---

# Part 9 — Not read, and assumptions

**Fetched or read this session:** Zenodo 24198935; IGVF computational-tools page; Enformer and Borzoi
data-availability statements; Kircher 2019 element list and portal description; AlphaGenome terms via
GitHub, Hugging Face and secondary reports; search results on IGVF, ENCODE-rE2G, Kundaje, MPRA
databases and S2F distance stratification; all 13 DESIGN files; both resumes; `Regeneron Context.txt`;
`VERSIONS.md`; `AUDIO-MANIFEST-SPEC.md`.

**Not read:** `data.igvf.org` prediction-set inventory (client error) · `catalog.igvf.org` ·
the **AlphaGenome Terms of Use primary page** · AlphaGenome Atlas inventory · the Enformer HDF5 schema ·
the Kircher MPRA tables · the GTEx fine-mapped eQTL file · the Fulco supplementary and ENCSR455UGU
columns · the ENCODE-rE2G paper in full · the 15 credential certificates (scanned images, no text
layer) · author lists for references 2–6 · the Gasperini citation · the ISEF 2027 rules-book window ·
**CSEF's amendment policy beyond what file 01 records** · **Newington's school-fair date**.

**`[domain]` claims still unverified:** MPRA destroying native distance (high confidence, assay
mechanics) · Enformer/Borzoi inference cost · hg38 alignment between Enformer scores and GTEx v8 ·
common-SNP density per regulatory element · TAD/CTCF constraints on the distance proxy · zkML
impracticality at this scale · locus-level correlation requiring clustered resampling · isotonic
regression counting as "training another ML model" under AlphaGenome's terms.

---

# Part 10 — Next

**AI can do, on your word:**
- The research-plan questionnaire — **still the only missing piece of tonight's submission**
- The email to Mrs. Brown with all five questions
- The note to Mr. Kocherla about Form 2B
- Outreach to Engreitz, with Kundaje's role corrected
- The variant-join check, once question 4 is answered
- The four sentences V1 needs: scoping, classification-versus-calibration, primary endpoint, success
  threshold
- Block 3 rewritten for the four-tier design, for the February research report

**Manual — you, one at a time. Step 1 only:** call Newington High School. Four things: did it register
before 31 October, under what name, **when is the school fair**, and which teacher signs as advisor.

**Do not change the registration tonight on account of this document.** V1 as written is submittable,
and it is also the pre-approved fallback for everything here.

---

*V4. Written 2026-12-01, 03:40 ET. Contains all of V1. Supersedes V3.
Companions: `09-project-case-V1.md`, `10-visual-narrative-V1.html`. Full four-lens text: V3.*
