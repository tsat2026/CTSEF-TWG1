# Research Plan — Four-Lens Critique and 8-Week Scope (V1)

Written 2026-12-01 · Owner: Sathya (operator) / Tarun Sathya (student)
Critiques `03-research-plan-v3-FORM-BLOCKS.md` · Set version: **V1**

## Read this first — what is verified and what is not

| Tag | Meaning |
|---|---|
| `[read]` | Opened this session: the DESIGN files, both resumes, `Regeneron Context.txt`, `VERSIONS.md` |
| `[domain]` | **My own knowledge of this field, NOT verified against the primary source this session.** Every one is a hypothesis about their data that needs one verification step |
| `[inferred]` | Reasoning on top of something verified |

**I have not opened:** the Fulco supplementary table, ENCODE ENCSR455UGU, the Enformer or Borzoi
output specifications, or the HCR-FlowFISH paper. The critique below is therefore a set of *questions
to go check*, not findings. That is deliberate — Week 1 of the plan exists to settle them.

---

## Lens 1 · The genomics expert

### 1.1 Both screens are probably the same cell type, and that changes the claim

`[domain]` Fulco CRISPRi-FlowFISH is **K562**. HCR-FlowFISH as deposited on ENCODE is `[domain]`
largely **K562** as well. If so, the registered plan's phrase "a different laboratory, assay and
analysis model" is accurate — and the thing a judge will hear, "it generalises", is not.

This is **cross-assay transfer, not cross-cell-type transfer.** Say so explicitly in the plan. Two
consequences, one bad and one good:

- Weakens the generality claim. A correction that transfers across assays in one cell type may not
  transfer to a cell type with different regulatory wiring.
- **Helps feasibility.** Same cell type means the comparison is not confounded by cell-type-specific
  enhancer activity. For an 8-week project this is the right trade.

**Fix:** one sentence in Block 3 naming the cell type of both screens and scoping the claim to
cross-assay. **Verify in Week 1.**

> **Punchline.** Transfer across two assays in one cell type is a real result; calling it generality
> is the overclaim that loses the room.

### 1.2 The biggest scientific confound is not named anywhere

`[domain]` CRISPRi silences an enhancer by depositing repressive chromatin over roughly a kilobase
with KRAB-dCas9. The model's perturbation is an *in-silico ablation* — replacing or shuffling the
sequence. **These are not the same perturbation.**

So the predicted-to-measured discrepancy conflates two different things:

1. The model is miscalibrated (what the project claims to correct)
2. The perturbation does not match (an artifact of comparing two different interventions)

A distance-dependent correction would absorb both, and the project could not tell them apart.

**Fix:** state the confound in Block 3 and add one cheap discriminating analysis — if the shortfall
is perturbation mismatch, it should depend on the *size of the element*, not only on distance.
Including element width as a covariate separates them. That is two extra lines of code.

> **Punchline.** The project measures the gap between two different experiments and calls it model
> error; naming that out loud is what makes it science rather than curve-fitting.

### 1.3 Distance is a proxy for contact, and the proxy is known to be imperfect

`[domain]` Enhancer-promoter communication is constrained by TAD boundaries and CTCF insulation. Two
elements at identical linear distance can have very different contact frequency. The irony: the
**Activity-by-Contact model is Fulco's own paper** — reference 1 of this bibliography — and it exists
precisely because distance alone is insufficient.

A distance-only correction is therefore *deliberately* simpler than the state of the art in the
project's own first citation. That is defensible for an 8-week project, but only if stated as a
choice rather than discovered as a limitation.

**Fix:** keep distance-only as the primary. Frame it as "the simplest correction that could work,
chosen so the result is interpretable". Keep the activity-and-contact variant as the stretch goal it
already is.

### 1.4 Which transcription start site?

`[domain]` GENCODE annotates many TSSs per gene. Distance from element midpoint to "the" TSS is
undefined until a rule is chosen: canonical transcript, most 5-prime, or the TSS of the highest-expressed
isoform in K562. Different rules move distances by kilobases, which directly perturbs the very
variable the correction is built on.

**Fix:** fix one rule — canonical transcript per GENCODE — document it in the manifest, and show the
bias curve is stable under one alternative. Cheap, and it is exactly the kind of robustness a judge
rewards.

### 1.5 The far-distance bin, which matters most, will have the fewest points

`[read]` 3,744 candidate pairs. `[domain]` Only a minority are significant regulatory hits — plausibly
low hundreds. `[inferred]` Split those across ten distance deciles and the far deciles, the ones
carrying the entire argument, may hold tens of points.

**Fix:** use **quartiles or quintiles, not deciles**, and report the N in every bin on the figure.
Pre-commit to the binning before looking at results.

---

## Lens 2 · The deep learning engineer

### 2.1 The feasibility claim does not survive contact with the models

`[read]` The plan states "no GPU needed for the API" and `[read]` the project case says compute is
LOW. Both are true **only for the AlphaGenome API route.**

`[domain]` Enformer takes ~196 kb of sequence and emits 896 bins across thousands of tracks; Borzoi
is larger still. Running thousands of ablation pairs — each needing reference *and* ablated passes,
so 2× the forward passes — on CPU is slow enough to be a project risk in itself.

**This contradicts making Borzoi/Enformer primary.** The plan chose open weights as primary to dodge
the AlphaGenome terms problem, and in doing so took on the compute problem instead.

**Fix, and it is the single highest-leverage change in this document:** check for **precomputed
predictions** first. `[domain]` Published enhancer-ablation or variant-effect scores for these very
screens may already exist — the 2026 Zenodo benchmark almost certainly shipped its own model outputs,
since that is what a benchmark *is*. If so, inference drops out of the project entirely and 8 weeks
becomes comfortable.

> **Punchline.** The benchmark that defined the problem probably published the predictions too, and
> downloading them turns the project's biggest engineering risk into a morning's work.

### 2.2 Output-head selection is the hidden single point of failure

`[domain]` Enformer predicts thousands of tracks: CAGE, DNase, ChIP, across hundreds of cell types.
Comparing against K562 RNA requires picking the right track or aggregate. Pick wrong and every
downstream number is meaningless while looking perfectly well-formed.

`[read]` The plan gives this one clause: "Model version, output head and run date are recorded for
every prediction." Recording the head is not the same as choosing it correctly.

**Fix:** make head selection an explicit Week 2 gate with a pass criterion — reproduce a published
predicted-versus-measured correlation for this screen to within a reasonable margin. **If that gate
fails, stop and fix the head. Do not proceed to the correction.**

### 2.3 Ablation method is an unstated choice with several defensible answers

`[domain]` "Scoring reference against sequence with the element ablated" could mean replacing with
N's, random shuffle, dinucleotide-preserving shuffle, or substituting flanking sequence. Results
differ, and dinucleotide-preserving shuffle is `[domain]` the usual choice because it holds base
composition fixed.

**Fix:** fix one method, name it in the plan, record it in the manifest, and show one alternative in
an appendix.

### 2.4 Two models is scope creep wearing a scientific hat

`[read]` The plan runs Borzoi/Enformer as primary *and* AlphaGenome as second, to earn the title's
model-independence claim. That doubles the two hardest steps — inference and head selection — for a
secondary claim.

**Fix:** **cut the second model from the 8-week core.** Keep it as the stated stretch goal. The title
survives: independent validation refers to the independent *screen*, which is the real test.

---

## Lens 3 · The ZK Hack / IGV Genomics relation

This is the lens where I will disagree with my own earlier enthusiasm.

### 3.1 What genuinely transfers

`[read]` ZK Hack Montreal 2024, Risc-Zero top project, "IGV Genomics": a zero-knowledge proof system
verifying a nucleotide substring is present inside a larger sequence.

Three things carry over, and they are not small:

- **The habit of committing to data before claiming results about it.** Hash first, compute second.
- **Predicate thinking** — being fluent in the question "what exact sentence am I proving?" That is
  the discipline the provenance layer needs.
- **Credibility.** It explains why a high-schooler is shipping signed manifests at all.

### 3.2 What does not transfer, and I was too quick about this earlier

**A ZK proof is the wrong tool for this project's provenance layer.** Nothing here is secret. Every
dataset is public. A SNARK proving "I ran isotonic regression on this table" is `[domain]` zkML — an
open research area, not an 8-week add-on, and the circuit cost of proving floating-point statistics
is severe.

I previously wrote that provenance is "the component that cannot fail." That is right about a signed
hash manifest. It would have been wrong about ZK.

**Fix:** the deliverable is **SHA-256 hashes of every input plus a signature over the manifest.** A
day of work, fully verifiable, no cryptographic research. Call it provenance, not zero-knowledge.

> **Punchline.** The project needs a notary, not a magician — and conflating the two is how a strong
> credential turns into an overclaim.

### 3.3 The genuinely novel ZK angle — and it belongs in V2, not now

There is one place where ZK is the *right* answer rather than a flourish:

> If the held-out screen were **private** — a collaborator's unpublished data — a proof could
> establish that the frozen correction achieved a stated error reduction on it **without the data
> ever leaving that collaborator's hands.**

`[inferred]` That is a real idea. It is "benchmark on data you are not allowed to see", and it is
directly continuous with what he already built: he proved a claim about a nucleotide sequence without
revealing the sequence; this proves a claim about a screen without revealing the screen.

Keep it as **stated future work.** It gives the project a second act for ISEF/STS next cycle, and
naming it now costs nothing while protecting this cycle from scope creep.

### 3.4 One through-line worth using in the write-up

`[read]` His authorised-source list names IGV; his ZK project was called **IGV Genomics**. The arc
reads cleanly: *verified claims about raw sequence → verified claims about regulatory annotation.*
Same instinct, bigger object.

---

## Lens 4 · The data scientist

### 4.1 The core statistic is unstable, and this is the most serious critique here

`[read]` The plan's central quantity is **the ratio of predicted to measured knockdown magnitude**,
regressed on log distance.

`[domain]` Ratios blow up when the denominator approaches zero, and in a CRISPRi screen a large
fraction of candidate pairs have measured effects near zero. The far-distance bins — again, the ones
the argument depends on — are exactly where measured effects are smallest and the ratio is wildest.
Isotonic regression on that will chase outliers.

**Fix, and this is the change I would make first:** stop using the per-pair ratio. Instead, **within
each distance bin, regress measured on predicted and take the slope.** Then model slope against
distance. Slopes are stable where ratios are not, they use every point including near-zero ones, and
the resulting statement is the one the project actually wants: *the slope of measured on predicted
declines with distance, and the correction restores it toward 1.*

> **Punchline.** Same hypothesis, same figure, but built on a statistic that does not explode when
> the biology is quiet.

### 4.2 Measurement error is available and unused

`[domain]` Fulco reports standard errors per pair. The plan treats every pair as equally
informative. Weighting the fit by inverse variance is `[domain]` standard practice, costs one
argument in the fitting call, and defends directly against 4.1.

### 4.3 The bootstrap is specified wrongly

`[read]` "Pairs are bootstrapped to give confidence intervals on every metric."

`[domain]` Pairs sharing a gene or a locus are correlated — same chromatin neighbourhood, same
measurement batch. Resampling individual pairs treats correlated observations as independent and
**understates the uncertainty**, which is the failure mode that makes a null result look positive.

`[read]` Fulco covers **five genomic regions**. Clustered resampling at the locus level is correct,
and with five clusters the honest conclusion is that locus-level intervals will be wide.

**Fix:** report **both** — pair-level and locus-clustered — and lead with the clustered one. A
reviewer who finds you quietly used the narrower interval is finished with you; one who sees both
reported concludes you know what you are doing.

### 4.4 No pre-registered primary endpoint

`[read]` The plan reports slope, mean absolute calibration error, and Spearman, overall and per
decile, before and after. `[inferred]` That is roughly sixty numbers. With sixty numbers, something
will look significant.

**Fix:** **pre-register one primary endpoint.** Recommended: *mean absolute calibration error on the
held-out screen, in the top two distance bins, after correction versus after global rescale.*
Everything else is secondary and labelled so.

### 4.5 Name the number that counts as success, before running

`[read]` The naive baseline is a single global rescaling — and `[inferred]` global rescale is a
strong baseline, because the bias has a large distance-independent component.

**Fix:** write down now, in the plan, the minimum improvement over global rescale that counts as
supporting H2. Without that, any improvement gets called success after the fact.

---

## The refined scope — what to cut

| Component | In the registered plan | 8-week decision |
|---|---|---|
| Fitting screen (Fulco) | Yes | **Keep** — core |
| Held-out screen (HCR-FlowFISH) | Yes | **Keep** — this *is* the project |
| Borzoi/Enformer predictions | Primary, run locally | **Keep, but use precomputed scores if they exist** |
| AlphaGenome second model | Yes | **CUT to stretch** — doubles the hardest step for a secondary claim |
| Per-pair ratio statistic | Yes | **REPLACE** with per-bin slope (4.1) |
| Isotonic regression | Yes | **Keep**, inverse-variance weighted |
| Monotone spline cross-check | Yes | **Keep** — cheap |
| Distance-only correction | Primary | **Keep** as primary, framed as a choice |
| Activity + contact variant | Extended variant | **CUT to stretch** |
| Ten distance deciles | Yes | **REPLACE** with quartiles, N shown per bin (1.5) |
| Three controls | Yes | **Keep all three** — they are the cheapest credibility in the project |
| Bootstrap | Pair-level | **Keep, add locus-clustered and lead with it** (4.3) |
| Decision layer (variant re-ranking) | Yes, non-optional | **Keep but shrink** — a fixed list of ~20 variants, not a pipeline |
| Signed provenance manifest | Yes | **Keep** — SHA-256 + signature, explicitly not ZK (3.2) |
| ZK on private held-out data | Not present | **Add as stated future work** (3.3) |
| Element width covariate | Not present | **ADD** — separates miscalibration from perturbation mismatch (1.2) |
| Cell-type scoping sentence | Not present | **ADD** — cross-assay, not cross-cell-type (1.1) |
| Pre-registered primary endpoint | Not present | **ADD** (4.4) |
| Success threshold vs global rescale | Not present | **ADD** (4.5) |

Four cuts, five additions. The additions are all sentences or two-line code changes; the cuts remove
the two genuinely expensive components.

---

## 8-week plan, with gates

Two months, two questions. **Month 1 answers H1. Month 2 answers H2 and H3.**

### Month 1 — "Can we see the bias ourselves, and freeze a correction?"

**Week 1 · Data in hand**
Download the Fulco supplementary table. Confirm columns, units and sign convention. Pull GENCODE,
fix the canonical-TSS rule, compute element-midpoint-to-TSS distance and element width.
*Deliverable:* one table — pair id, distance, width, measured effect, standard error, significance.
*Gate:* row count and significant-hit count match the paper. **Also settle 1.1: what cell type is
each screen?**

**Week 2 · Predictions, and the project's riskiest gate**
Search for precomputed predictions, starting with the Zenodo benchmark's own deposits. If found,
download and align. If not, run Enformer on a 200-pair subset to test the pipeline before committing.
Choose and justify the output head and the ablation method.
*Deliverable:* predicted effect per pair, with model version, head and ablation recorded.
*Gate:* **reproduce a published predicted-versus-measured correlation for this screen. If this fails,
stop and fix the head. Everything downstream is meaningless until it passes.**

**Week 3 · The bias curve**
Per distance quartile, regress measured on predicted; take the slope. Plot slope against distance
with N and confidence intervals per bin. Add element width as a covariate and check whether the
distance trend survives.
*Deliverable:* **the one figure the whole project rests on.**
*Gate:* a monotone trend is visible, or H1 is declared unresolved and recorded as such.

**Week 4 · Fit and freeze**
Isotonic regression of slope on log distance, inverse-variance weighted, monotone spline as
cross-check. Serialise the fitted function. Hash every input, write manifest v1, sign it.
*Deliverable:* a frozen correction artefact and a signed manifest.
*Gate:* **the correction file is hashed and committed before any held-out data is downloaded.** This
is the integrity move of the entire project — do it in this order and the transfer test means
something.

> **Month 1 milestone.** H1 answered. Correction frozen and hashed. One figure that explains the
> problem to anyone.

### Month 2 — "Does it transfer, and does it survive the controls?"

**Week 5 · Held-out data**
Download ENCSR455UGU. Parse into the Week 1 schema. Confirm the effect measure is comparable and
document every difference.
*Deliverable:* held-out table in identical schema.
*Gate:* schema parity, and a written list of the assay differences between the two screens.

**Week 6 · The transfer test**
Apply the frozen correction. No refitting, no peeking, no tuning. Compute the pre-registered primary
endpoint plus secondaries.
*Deliverable:* the before-and-after table and the headline figure.
*Gate:* **H2 answered either way.** A clean negative is a result; record it as one.

**Week 7 · Controls and uncertainty**
Label-shuffle, within-screen split, global rescale baseline. Locus-clustered and pair-level
bootstraps. Check the result against the Week 4 success threshold.
*Deliverable:* a controls table with intervals.
*Gate:* label-shuffle removes the gain. **If it does not, the gain is an artifact — report that.**

**Week 8 · Decision layer and write-up**
Re-rank the fixed ~20-variant list before and after; show which move and whether promoted variants
have independent support. Final manifest, figures, abstract, research report.
*Deliverable:* the CSEF research report, the board, and a reproducible repository.

> **Month 2 milestone.** H2 and H3 answered with controls and honest intervals, every number traceable
> to a hashed input.

### If a week slips

Cut in this order, and nothing earlier: the decision layer shrinks to ten variants; then the monotone
spline cross-check goes; then the width covariate. **Never cut the three controls or the clustered
bootstrap** — those are what make the result believable, and they are also the cheapest things on the list.

---

## What this does not change

The registered title, the three hypotheses and the fit-and-transfer design all survive intact. `[read]`
Nothing here requires re-registering: these are refinements to method and scope, and the February
research report is where the detail belongs.

**Do not change the registration tonight on account of this document.** `[read]` Registration closes
1 Dec 2026, 11:59 pm, and the plan as written is submittable.

---

## Needs verifying before Week 2 — the `[domain]` list

Every one of these is a claim I made from field knowledge and did **not** check against a source
this session:

1. Both screens are K562
2. CRISPRi effect magnitude and in-silico ablation are not the same perturbation
3. Fulco reports per-pair standard errors
4. Significant hits number in the low hundreds, not thousands
5. Enformer/Borzoi CPU inference is slow enough to be a project risk
6. Precomputed predictions exist, probably in the Zenodo benchmark deposit
7. Enformer output-head selection is non-obvious for K562 RNA
8. Dinucleotide-preserving shuffle is the conventional ablation
9. zkML on floating-point statistics is impractical at this scale
10. Pairs within a locus are correlated enough to require clustered resampling

Items **1, 3, 4 and 6** are Week 1 work and change the plan most if wrong. **Item 6 is the one to
check first** — it decides whether this is an 8-week project or a 16-week one.

---

*V1. Written 2026-12-01. Critiques `03-research-plan-v3-FORM-BLOCKS.md`.
Companions: `09-project-case-V1.md`, `10-visual-narrative-V1.html`.*
