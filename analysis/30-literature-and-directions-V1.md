# CTSEF-TWG1 — literature and sources, December 2026

Dec 25, 2026 · compiled by @Sathya Krishnasamy

The 25 December literature synthesis and every source behind it, in one place, with trust marked.

**Nobody has read these papers directly yet.** They come from a research agent’s search and are relayed here. Where a summary turns out to be wrong, the primary source wins. Treat this as a reading list with annotations, not as findings.

Three trust levels are used below, and the distinction matters more than usual because this list mixes all three freely:

- **Peer-reviewed** — a journal or conference venue.
- **Preprint** — bioRxiv or arXiv. Real work, not refereed.
- **Unpublished or secondary** — GitHub repositories, project blogs, news sites. These establish context and, in one case, competitive risk. They cannot be cited as settled science.

The most consequential item in the whole list is the first row of the next section.

## Read these first

These four decide how much of the project’s current framing survives. Everything else is secondary to them.

| Source | What it decides | Trust |
| --- | --- | --- |
| Karollus, Mauermeier & Gagneur, *Current sequence-based models capture gene expression determinants in promoters but mostly ignore distal enhancers*, **Genome Biology 2023**, doi 10.1186/s13059-023-02899-9 — [PMC10045630](https://pmc.ncbi.nlm.nih.gov/articles/PMC10045630/) · [Springer](https://link.springer.com/article/10.1186/s13059-023-02899-9) | **Read this first.** Reported to show that models underestimate enhancer effects, worsening with distance, discounting “proportionally to the inverse of distance”. If that holds, **H1 is a replication and refinement, not a discovery**, and the line “nobody scores magnitude calibration” must be retired. | Peer-reviewed |
| *Genomic foundation models do not yet boost common variant discovery beyond standard functional annotations*, 2026 — [ResearchGate](https://www.researchgate.net/publication/416400595_Genomic_foundation_models_do_not_yet_boost_common_variant_discovery_beyond_standard_functional_annotations) | Reported to find AlphaGenome, Borzoi and GPN-Star add no power over baseline annotations for common-variant GWAS. Supports the “does the AI beat a dumb baseline” question. | Venue unconfirmed — check |
| Bajwa, Rastogi, Kathail, Shuai & Ioannidis, *Characterizing uncertainty in predictions of genomic sequence-to-activity models*, **PMLR v240, 2024** — [PDF](https://proceedings.mlr.press/v240/bajwa24a/bajwa24a.pdf) | Nearest prior work on uncertainty here. Used within-architecture replicate disagreement; reported that replicates disagree on the **sign** of the predicted effect in 67% of genes. Names conformal prediction as a direction they did **not** take. | Peer-reviewed |
| **SIREN** — [github.com/Gabriele-Bambini/siren](https://github.com/Gabriele-Bambini/siren) | The nearest competitor, working on adjacent ground right now: split-conformal intervals on the same CRISPRi benchmark, a cross-screen transfer finding, and a pre-registered negative on Enformer counterfactuals. **Look at the actual repo rather than a summary of it.** | **Unpublished — priority risk** |

## What the literature already establishes

Six findings, each one narrowing what this project can claim.

**1. Distance-dependent underprediction is a named, published result.** Karollus 2023 reported that Enformer strongly underestimates the effect of known enhancers, particularly distal ones, and that the discounting scales roughly as the inverse of distance. That is qualitatively the same phenomenon as H1 (slope ≈ −0.7 of log(predicted/measured) on log distance). H1 is best framed as a quantitative, multi-architecture refinement of that result.

**2. The AlphaGenome papers acknowledge the distal weakness themselves.** The Nature paper evaluates enhancer–gene linking on ENCODE-rE2G CRISPRi with AUPRC stratified by enhancer–TSS distance, against an explicit TSS-distance baseline. Reporting on AlphaGenome 2 flags the 100–2,500 kb range as the hardest regime, AUPRC around 0.62 — a vendor-reported figure, not independently replicated. “Models underperform distally and the state of the art knows it” is established, not novel.

**3. “Nobody scores magnitude, only ranking” is the most over-claimed line in the current framing.** Headline benchmarks do report ranking (AUPRC, top-k). But Karollus compared measured against predicted magnitudes directly; the benchmark these predictions came from states plainly that all six models systematically underpredict knockdown magnitude and that the gap widens with distance; and magnitude calibration is already a mature subfield in protein variant-effect prediction. The defensible replacement: *ranking is the headline metric; a transferable magnitude correction and distribution-free effect-size intervals are what is missing.*

**4. The models barely beat simple baselines — and sometimes lose.** The GWAS-baselines critique found AlphaGenome, Borzoi and GPN-Star added no power over a standard functional-annotation set for common-variant discovery. For enhancer–gene linking, AlphaGenome’s own distance baseline is a serious competitor, and SIREN reports a pre-registered negative on Enformer in-silico-deletion deltas against a distance-plus-ATAC gradient-boosting baseline. “Does the AI beat a dumb baseline” is live and under-answered **for magnitude**, not just for ranking.

**5. Uncertainty quantification in regulatory genomics exists but is narrow.** Bajwa 2024 used within-architecture replicate disagreement and found replicates differ on the sign of the predicted effect in 67% of genes; they name conformal prediction as a direction they did not pursue. DEGU applied conformal prediction to track-level DNN uncertainty with coverage guarantees. Neither produces distance-conditional, coverage-guaranteed **effect-size** intervals for enhancer–gene CRISPRi. That specific object is open.

**6. The nearest competitor is unpublished — a warning and an opening at once.** SIREN is a single-author repository, preprint pending, doing strikingly adjacent work: a distance-plus-ATAC gradient-boosting baseline with split-conformal intervals on the same EPCrispr K562 benchmark, a cross-screen transfer-collapse result, local recalibration, and the Enformer negative above. It overlaps naive versions of directions 1 and 7 and of the H2 transfer test. It reports **marginal**, not distance-conditional, coverage and uses one simple baseline rather than five model families — so there is differentiated ground left, but it has to be taken deliberately.

## Novelty check, direction by direction

| # | Direction | Status | What settles it |
| --- | --- | --- | --- |
| 1 | Distance-conditional conformal effect-size intervals | **Open** (marginal-coverage near-miss) | DEGU is track UQ only; Bajwa is disagreement only; SIREN is marginal coverage on a simple baseline |
| 2 | Prediction-powered inference for CRISPRi enhancer effects | **Open** | PPI applied to GWAS (Miao 2024), promoters, and Perturb-seq DE genes (dbDiffusion) — never to enhancer effect sizes via seq2func |
| 3 | Active design: which enhancers to test next | **Partly done / adjacent** | IterPert, GeneDisco, DiscoBAX — all gene-knockout hit discovery, not effect-size calibration |
| 4 | Cross-architecture disagreement as calibrated uncertainty | **Open** | Bajwa is within-architecture only; five-family spread not benchmarked |
| 5 | Mechanistic localization of distance discounting | **Open but hard** | Karollus is behavioural only; SAE and attribution work exists, not for this circuit |
| 6 | Clinical call-change (BCL11A, ACMG propagation) | **Open for noncoding** | ClinGen PS3/BS3 OddsPath calibration is coding-centric |
| 7 | Specification curve / multiverse of seq2func benchmarks | **Open** | Specification-curve analysis appears unapplied to genomic seq2func benchmarks |
| 8 | Leakage / chromosome-split contamination audit | **Partly open** | Leakage audits underdone here; AlphaGenome training data is not public |
| — | Causal representation learning of perturbations | **Crowded — trap** | Sparse Mechanism Shift and the 2025–26 cluster (CSTATE, CITE-VAE) |

## The eight directions

### 1 — Distance-conditional conformal intervals

Wrap each model family in a group-conditional conformalized-quantile-regression layer that outputs 90% intervals for the **measured** effect, with coverage held per distance stratum, using the never-touched held-out pairs as calibration and test. Report marginal and distance-conditional coverage side by side. CPU-only, minutes, roughly 5% of budget. The deliverable is a calibration report showing that global intervals under-cover distal enhancers, that conditional conformal restores coverage, and which model is honestly most informative where. **Risk:** the held-out set may be too small for tight conditional guarantees; strata may have to be pooled, and that has to be said at the outset rather than discovered late.

### 2 — Prediction-powered inference *(the flagship)*

Reframe the project from prediction to inference. Use PPI and PPI++ to form provably valid confidence intervals on actual scientific estimands — the distance-decay slope itself, the mean effect in a distance bin, the fraction of enhancers above some effect threshold — by combining abundant model predictions with the small set of CRISPRi labels. Then quantify the label saving: how many fewer measured pairs reach a target interval width. CPU-only, roughly 5% of budget.

This is the cleanest open application in the whole list, and it **subsumes H2**: cross-screen transfer becomes a coverage question. Its risk is also its best finding — PPI’s efficiency gain scales with prediction–outcome correlation, so if correlation collapses with distance, which it does, the gain shrinks exactly where the problem is. “AI helps inference near the TSS and not far from it” is a result, not a failure.

### 3 — Active experimental design

Run a retrospective active-learning loop on the existing screens: simulate choosing the next batch of enhancers to maximise information about the calibration curve per dollar, against random selection. CPU-only. Deliverable: a curve for the percentage of CRISPRi tests saved to reach fixed calibration precision — the most tangible economic payoff available. Only novel if scoped tightly to effect-size calibration rather than hit discovery.

### 4 — Cross-architecture disagreement as a free uncertainty signal

Five independent architectures already sit on disk, plus Borzoi’s replicates and Cerberus’s eight. Decompose uncertainty into cross-architecture, within-architecture and screen noise, and test which predicts absolute error, and whether any is calibrated against a conformal benchmark. Cheap. Plan for a negative — disagreement usually is not calibrated — and present it as one.

### 5 — Mechanistic localization of the distance discounting

Measure attribution decay with distance, then use activation patching on open-weight Enformer or Borzoi to move a distal enhancer’s internal representation into a proximal context and see whether the predicted effect recovers — separating an explicit distance representation from an attention-decay artifact. **This is the trap.** AlphaGenome 2 is API-only, so it cannot be patched at all; the tooling on 100 kb–1 Mb models is heavy; inconclusive results are likely; and it is 25–30% of the budget. Only worth attempting with interpretability experience already in hand.

### 6 — Does miscalibration change a clinical call?

Build a worked example on the BCL11A +58 kb erythroid enhancer — the target of exa-cel, a distal element with a licensed therapy and life-or-death stakes. Propagate each model’s predicted effect **and its calibration error** into a concrete decision: a prioritization ranking, or an ACMG PS3/BS3-style OddsPath, and test whether a roughly fourfold magnitude error flips the call. CPU-only. The most direct line to a patient; the risk is drifting into qualitative illustration, so the estimand has to stay crisp.

### 7 — Specification curve / multiverse *(the safe win)*

The headline slope already swings from −0.699 to −0.297 on undeclared inclusion choices. Formalize that: enumerate every defensible analysis choice — distance cutoff, which pairs, significance filtering, which prediction head, scoring method, which cell lines — and plot the whole distribution of defensible results across all five models and all screens. Deliverable: a specification curve, a recommended pre-registered default, and a fragility index for published enhancer–gene benchmark numbers. This is evaluation science, and it tells the field how much to trust the numbers that drive model adoption — a bigger contribution than any single slope. Low risk.

### 8 — Leakage and chromosome-split contamination audit

Check whether held-out CRISPRi pairs overlap Enformer or Borzoi training windows and re-evaluate on genuinely held-out chromosomes. Only the open-weight models can be audited. Finding little leakage is still a useful negative.

## Ranking, and the recommended semester

**Feasible and novel — do these.** Direction 2 first, as the reframing with the most leverage. Direction 1 beside it, since conformal supplies the calibrated predictor that PPI then does inference with. Direction 7 as the backbone, because it converts the instability finding from a liability into a result. Direction 4 as a cheap bonus.

**The traps.** Direction 5 is the most intellectually ambitious and the likeliest to end inconclusive. Causal representation learning — “Pearl, done rigorously” — is crowded, needs generative models trained, and its identifiability assumptions are violated by CRISPRi enhancer data. Use Pearl’s hierarchy as framing inside directions 2 and 6, not as a modelling programme.

**One integrated project:** *distribution-free, prediction-powered inference for enhancer–gene effect sizes*, with the specification curve as the rigor layer. Almost entirely CPU-bound, leaving budget for API calls and a few GPU hours. One story that a judge and a biologist both follow: how to make a miscalibrated genomic model safe to act on, and cheaper to validate.

## What this means for the current framing

- **Retire “nobody scores magnitude calibration.”** It is false as stated.
- **H1 is a replication and refinement, not a discovery.** Frame the −0.7 slope as a precise multi-architecture quantification of a known effect.
- **The instability finding is the most original asset already in hand** — and a liability while it sits unaddressed, because it shows the headline is fragile. Direction 7 is what converts it.
- **“Not obviously useful to a patient” is accurate, and is the real gap.** Directions 1, 2 and 6 are what close it.
- **Differentiate from SIREN deliberately:** five model families and their replicate structure rather than one gradient-boosting baseline; distance-conditional rather than marginal coverage; and the PPI reframing, which SIREN does not do.

## Hard limits on any claim

- The AlphaGenome 2 figures (0.78 held-out CRISPRi AUPRC, roughly 0.62 distal) are the vendor’s own internal evaluation and have not been independently replicated.
- The strongest competitor and the benchmark this project depends on are both unpublished. They establish priority risk and context, not settled science.
- The held-out pairs are a hard statistical ceiling. Distance-conditional coverage guarantees and PPI efficiency both degrade with small labelled n, so effective sample size per stratum has to be reported honestly.
- AlphaGenome 2’s API-only release forecloses any direction needing internal activations.

## The reading list, by area

### Methods for the proposed directions

| Source | Used for | Trust |
| --- | --- | --- |
| Angelopoulos, Bates, Fannjiang, Jordan & Zrnic, *Prediction-powered inference*, **Science** 382(6671):669–674, 2023, doi 10.1126/science.adi6000 — [arXiv 2301.09633](https://arxiv.org/pdf/2301.09633) · code [ppi\_py](https://github.com/aangelopoulos/ppi_py) | The flagship reframing: combine many model predictions with a few real labels to get valid confidence intervals more cheaply | Peer-reviewed |
| Angelopoulos, Duchi & Zrnic — PPI++ ; Zrnic & Candès — active statistical inference | Successors to the above | Named, **no link returned** |
| Zhou, Rizzo, Tang & Koo — **DEGU**, uncertainty-aware genomic deep learning with knowledge distillation, doi 10.1038/s44387-025-00053-3 | Conformal prediction applied to genomic DNN **track** prediction — the nearest thing to the conformal direction, but a different object | Peer-reviewed |
| Simonsohn et al. — specification-curve analysis | The multiverse method that turns the −0.699 / −0.297 instability into a contribution | Named, **no link returned** |
| Miao et al. 2024 (PPI for GWAS); dbDiffusion, bioRxiv 2025 (PPI on Perturb-seq) | Prior applications of PPI in genomics — these are what the novelty claim rests against | Mixed |
| IterPert (RECOMB 2024); GeneDisco (ICLR 2022); DiscoBAX | Active experimental design for perturbation screens — the crowded neighbour of the active-design direction | Peer-reviewed |
| Lopez et al. 2022/2023 Sparse Mechanism Shift; CSTATE; CITE-VAE | The causal-representation-learning cluster. Flagged as **crowded — a trap**, not an opening | Mixed |

### Models and benchmarks

| Source | Note |
| --- | --- |
| AlphaGenome — Avsec, Latysheva, Cheng et al., **Nature** 649:1206–1218, doi 10.1038/s41586-025-10014-0 | The primary paper. Evaluates enhancer–gene linking stratified by distance, against a TSS-distance baseline |
| [genomicsxai.github.io/blogs/2026-007](https://genomicsxai.github.io/blogs/2026-007/) · [Zenodo 23951566](https://zenodo.org/records/23951566) · [Zenodo 20840270](https://zenodo.org/records/20840270) · [Al-Murphy/seq2func\_crispri\_eval](https://github.com/Al-Murphy/seq2func_crispri_eval) | **Where every prediction on disk came from.** MIT licence. Also the source of the 51-passes-per-pair protocol. **Unpublished** |
| Flashzoi — bioRxiv 2024.12.18.629121 · [johahi/flashzoi-replicate-0](https://huggingface.co/johahi/flashzoi-replicate-0) · johahi/borzoi-pytorch | Borzoi variant; FlashAttention-2 needs Ampere or newer |
| Cerberus — bioRxiv 2026.10.02.756377 · [calico/baskerville](https://github.com/calico/baskerville) | 8 replicates, 786 kb context; 57% of the blind-run compute |
| [InstaDeepAI/NTv3\_tracks\_1mb](https://huggingface.co/InstaDeepAI/NTv3_tracks_1mb) | **Access-gated** — request not yet submitted |
| google/alphagenome-all-folds | AlphaGenome **1** local weights. AlphaGenome **2** is API-only, which forecloses any interpretability work on it |
| [AlphaGenome FAQ](https://www.alphagenomedocs.com/faqs.html) | Non-commercial research use, citation required. **The binding terms page is JavaScript-gated and still unread** |

### Clinical

| Source | Note |
| --- | --- |
| Frangoul et al., *Exagamglogene Autotemcel for Severe Sickle Cell Disease*, **NEJM** 390(18):1649–1662, 2024, doi 10.1056/NEJMoa2309676 | The BCL11A +58 kb erythroid enhancer — a **distal** enhancer with a licensed therapy attached. The strongest available bridge from this project to a patient |
| CLIMB SCD-121 final results, **Nature Medicine** 2026, doi 10.1038/s41591-026-04802-y | Follow-up outcomes for the same therapy |
| Brnich, Abou Tayoun, Couch et al., ClinGen functional-evidence calibration, **Genome Medicine** 12:3, 2020, doi 10.1186/s13073-019-0690-2 — [PMC6938631](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6938631/) | The ACMG PS3/BS3 OddsPath framework. Coding-centric, which is what leaves the noncoding version open |

## Low trust and unpublished — flagged deliberately

These are in the list because they were used, not because they can be trusted. Do not build a claim on any of them.

| Source | Why it is here | Why it cannot be relied on |
| --- | --- | --- |
| [datastudios.org](https://www.datastudios.org/post/google-deepmind-alphagenome-2-cell-type-dna-model-api-non-commercial-research) · [aicentralresources.com](https://www.aicentralresources.com/news/google-deepmind-alphagenome-2-single-cell-variant-conditioning) | The AlphaGenome 2 performance figures quoted in the synthesis | **News and aggregator sites, not primary.** The AUPRC numbers are DeepMind’s own internal evaluation, not independently replicated |
| [github.com/Gabriele-Bambini/siren](https://github.com/Gabriele-Bambini/siren) | The nearest competing work | Single-author GitHub repository, “preprint pending”. Establishes **priority risk**, not science |
| [genomicsxai.github.io](https://genomicsxai.github.io/blogs/2026-007/) | The benchmark the whole project depends on | A project blog. Not peer-reviewed — and this one is load-bearing, which is worth saying out loud |
| ResearchGate entry for the GWAS-baselines paper | A key critique | Venue and peer-review status unconfirmed from the entry alone |

## Pulled directly in this session

Distinct from the research agent’s list: these were opened directly on 24–25 December, so their contents were actually seen rather than relayed.

| Source | What it established |
| --- | --- |
| [Logan Nye, *Why More Data Won’t Make Virtual Cells Causal*](https://www.youtube.com/watch?v=EtIcWOyjD-w) — Frontier Research Club, 25:35 | Transcript read in full; video never played. Pearl’s causal hierarchy applied to virtual cells; the two-gene thought experiment; physics constraints as a deterministic layer |
| Reilly et al. 2021, *Direct characterization of cis-regulatory elements… using HCR-FlowFISH*, **Nature Genetics**, doi 10.1038/s41588-021-00900-4, PMID 34326544 — [Nature](https://www.nature.com/articles/s41588-021-00900-4) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/34326544/) | **Settled ENCSR455UGU.** The paper’s own data-availability statement gives that accession, which confirmed the registered held-out set is the Reilly screen. Preprint bioRxiv 2020.05.11.078675; [ReddyLab/ENCODE\_FCC\_Paper](https://github.com/ReddyLab/ENCODE_FCC_Paper); [Reilly Lab resources](https://www.reilly-lab.com/reillylab/resources) |
| encodeproject.org/experiments/ENCSR455UGU | **Attempted twice, failed twice** (client error both times). The confirmation above rests on the publication, not the portal |
| [think.mit.edu](https://think.mit.edu/) | Official timeline, FAQ and team bios, read in-browser. Deadline 1 Jan 2027, semifinalist interviews 30 Jan, ten-page limit; judged by the MIT undergraduate team, mentored at finalist stage by professors in the field |

### Repo files read (local, not literature)

`README.md` · `DATA/SOURCE.md` · `analysis/analysis-choices.md` · `analysis/26-count-reconciliation-V1.md` · `analysis/27-heldout-56-build-V1.md` · `BLIND/README.md` · `.gitignore` · `.gitattributes` · `.git/index` (parsed directly to settle git tracking) · the committed benchmark `.tsv.gz` · five model prediction CSVs.

Repo state at the time of reading: branch `main`, HEAD `8f1ac59`, last tag `1.3.2`, 225 files tracked.

## What to settle while you read

Questions the reading should answer. Each one changes what the project claims.

- [ ] **Does Karollus 2023 say what the summary says it says?** If yes, H1 becomes a multi-architecture replication and the “nobody scores magnitude” framing is retired. This is the single highest-stakes check.
- [ ] **What exactly does SIREN already do?** Read the repository, not a description. It bears on whether conformal intervals and the cross-screen transfer test are still open ground.
- [ ] **Has prediction-powered inference really never been applied to enhancer–gene CRISPRi?** The novelty of the strongest proposed direction rests entirely on this.
- [ ] **Is the GWAS-baselines critique peer-reviewed, and what exactly did it test?** It is being used to support a strong claim about foundation models.
- [ ] **What does the AlphaGenome paper itself report on distal performance?** Go to the Nature paper rather than the news coverage of AlphaGenome 2.
- [ ] **Read the binding AlphaGenome output terms**, not the FAQ. The submitted plan conditioned use on them and they remain unread.

A note on what this list does not contain: no source here has been checked against the project’s own numbers. The −0.699 slope, the 2.3× instability and the five-model nesting are measurements from this repository, not literature, and they stand or fall independently of everything above.

## Hypotheses, direction by direction

The directions above describe what each one does. These are the testable statements inside them — numbered per direction so they can be cited separately from the original H1–H4, each with what it predicts and what would refute it. A direction with no falsifiable statement in it is not a project.

### Where the original hypotheses go

| Original | Fate |
| --- | --- |
| **H1** — error grows with distance | Becomes an input to every direction rather than a finding of its own. Published already as Karollus 2023; what remains is the precise multi-architecture quantification. |
| **H2** — correction transfers across screens | **Replaced by D2-H3.** It was never blind-tested and “transfers” was never defined sharply enough to fail. The PPI form has a right answer either way. |
| **H3** — ranking preserved | Absorbed into **D7-H3**, and it also constrains **D6-H1** before that one is run. |
| **H4** — folding beats distance | Already retired. |

### D1 — Conformal intervals

- **D1-H1.** A globally calibrated 90% interval under-covers distal enhancers and over-covers proximal ones. *Predicts:* coverage falls monotonically with distance band, the most distal band dropping materially below 90%. *Falsified if:* coverage is flat across bands — the distance problem would then live only in the point estimate, not the uncertainty, which is itself worth reporting.
- **D1-H2.** Distance-conditional calibration restores per-band coverage and pays for it in width. *Predicts:* per-band coverage returns to nominal within sampling error; median width grows monotonically with distance. *Falsified if:* the distal band stays below nominal even after pooling — a sample-size ceiling result rather than a method result.
- **D1-H3.** No single model is most informative everywhere. *Predicts:* the ranking of the five families by interval width changes between proximal and distal bands. *Falsified if:* one model has the narrowest honest intervals at every distance — a cleaner and simpler answer.

### D2 — Prediction-powered inference

- **D2-H1.** PPI gives a valid confidence interval on the decay slope using materially fewer labels than classical inference. *Predicts:* at fixed interval width, a meaningfully smaller labelled subset suffices, and the PPI interval contains the full-label estimate. *Falsified if:* PPI is no narrower at equal labels — which happens exactly when predictions carry no information about the outcome, and is a damning finding about the models.
- **D2-H2.** The efficiency gain is distance-dependent and collapses where the models are worst. *Predicts:* large effective-sample-size gain proximally, approaching zero distally, tracking the prediction–outcome correlation. *Falsified if:* gain is uniform across distance — bias would be distance-dependent while informativeness is not, a subtler result.
- **D2-H3** *(replaces H2).* A PPI estimator built on one screen retains nominal coverage on a screen it has never seen. *Predicts:* coverage on the blind screen stays at or above nominal. *Falsified if:* coverage falls below nominal — the transfer failure, stated as a number for the first time rather than left open.

### D3 — Active design

- **D3-H1.** Uncertainty-guided selection reaches a fixed calibration precision with fewer tested pairs than random. *Predicts:* the savings curve sits above random at every budget, widest at small budgets. *Falsified if:* guided selection matches random — model uncertainty would carry no design-relevant information, which also undercuts D4.
- **D3-H2.** The best acquisition concentrates on the extremes of the distance range, not the middle. *Predicts:* selected pairs cluster in the top and bottom distance deciles, since a line is pinned down by its ends. *Falsified if:* selection spreads evenly or favours the middle — the binding constraint would be noise, not leverage.

### D4 — Model disagreement

- **D4-H1.** Cross-architecture spread predicts absolute error better than within-architecture replicate spread. *Predicts:* higher rank correlation with absolute error for the five-family spread than for Borzoi’s or Cerberus’s internal replicates. *Falsified if:* replicate spread wins — seed noise rather than architectural choice would carry the signal, contradicting the intuition.
- **D4-H2.** Disagreement still predicts error after conditioning on distance. *Predicts:* the spread–error correlation survives within distance bands. *Falsified if:* it vanishes once distance is held fixed — disagreement is then a distance proxy and nothing more. **This is the hypothesis most likely to fail, and it must be tested first; the rest of D4 depends on it.**
- **D4-H3.** Disagreement is informative but not calibrated. *Predicts:* intervals sized directly from spread under-cover, while conformal rescaling of the same signal reaches nominal. *Falsified if:* raw spread is already calibrated — free uncertainty, and the best outcome available here.

### D5 — Mechanism

- **D5-H1.** Attribution mass assigned to an element decays with distance faster than the measured effect does. *Predicts:* a steeper attribution-vs-distance slope than measured-effect-vs-distance on the same pairs. *Falsified if:* the two decay at the same rate — the underprediction would have to originate somewhere other than distance weighting.
- **D5-H2.** The discounting is positional, not representational. *Predicts:* patching a distal element’s activations into a proximal context recovers most of the predicted effect. *Falsified if:* the effect does not recover — the representation itself is degraded, pointing at the encoder rather than the attention span.
- **D5-H3.** There is no explicit, localisable distance feature. *Predicts:* no small set of units or heads, when ablated, removes the distance dependence while leaving proximal prediction intact. *Falsified if:* such a set exists — the strongest possible result here, and the only one that would justify the budget.

### D6 — Clinical call

- **D6-H1.** At the observed calibration error, the model’s prioritization of candidate regulatory targets differs from the corrected prioritization. *Predicts:* correcting for distance-dependent shrinkage moves at least one clinically relevant distal element materially up the ranking. *Falsified if:* rankings are unchanged. **Note: this may already be dead.** A monotone correction cannot reorder, and H3 found ranking is preserved — so D6-H1 is probably answered before it is run, leaving only D6-H2 live.
- **D6-H2.** There is a threshold calibration error below which no call changes, and it can be located. *Predicts:* a step in the sensitivity curve where the OddsPath crosses a PS3 (>18.7) or BS3 (<0.053) threshold. *Falsified if:* no threshold exists within any plausible error range — magnitude would never matter for the call, a clean and important negative for the whole magnitude framing.

### D7 — Specification curve

- **D7-H1.** The headline number is fragile: the space of defensible specifications spans qualitatively different conclusions. *Predicts:* the curve covers a range wide enough that different defensible pipelines support different stories about how fast the error grows. *Falsified if:* all defensible specifications cluster tightly — the result is robust, the −0.699 / −0.297 gap was two unlucky choices, and that is a strong positive for the original project.
- **D7-H2.** The variance is concentrated in a few choices, not spread evenly. *Predicts:* pair inclusion and significance filtering account for most of the spread; distance cutoff and cell line for little. *Falsified if:* variance is diffuse across all choices — no fixable default exists, a harder and more pessimistic finding.
- **D7-H3** *(absorbs H3).* Model ordering is more robust than magnitude. *Predicts:* the rank order of the five families is stable across most specifications even where slope magnitude is not. *Falsified if:* ordering flips with specification too — published model comparisons in this field would not be reliable at all, a much larger claim needing much more care.

### D8 — Leakage audit

- **D8-H1.** A non-trivial fraction of the held-out pairs fall inside the open-weight models’ training windows. *Predicts:* measurable coordinate overlap, concentrated in well-studied loci. *Falsified if:* no meaningful overlap — the split is clean and the audit becomes a one-paragraph reassurance.
- **D8-H2.** Performance on genuinely unseen regions is lower than the reported figure. *Predicts:* metrics recomputed on non-overlapping pairs fall relative to the full held-out set. *Falsified if:* performance is unchanged — either there is no leakage, or the models do not benefit from having seen a region, which would be surprising.
- **Scope limit:** only Enformer and Borzoi can be audited. AlphaGenome’s training data is not public, so any claim here is about those two models, never about the model set as a whole.

### Two dependencies between directions

- **D6 depends on H3.** Because ranking is preserved under a monotone correction, the clinical direction’s first hypothesis is likely settled already. Check this before spending time there.
- **D4 depends on D4-H2.** Disagreement and error both grow with distance, so any raw correlation between them may be distance acting on both. Run the within-band control first; if it fails, the direction closes in an afternoon rather than a month.
