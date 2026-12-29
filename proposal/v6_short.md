# How Far to Trust a Predicted Enhancer Effect: Per-Pair Calibrated Intervals Under Covariate Shift, with a Pre-Registered Transfer Test

Tarun Sathya, Newington High School, Newington, Connecticut

## ABSTRACT

Computational biology proposes claims faster than laboratories can check them; Anthropic's Claude Conjectures, released December 2026, is one example: 270 candidates, four laboratory-supported.

In regulatory genomics that gap is measurable, and decides which disease leads are followed: most disease-associated GWAS variants are non-coding (Alsheikh et al., 2022), in regulatory DNA (Maurano et al., 2012), far from the genes they control. The 2026 ENCODE encyclopedia predicts 92,176,227 enhancer–gene interactions across 1,458 biosamples (Gschwind et al., 2026); the literature holds 309 validated non-coding variants.

Sequence-to-function models are proposed for that choice, but their magnitudes are compressed: all six benchmarked models underpredict knockdown, worse with distance (Murphy and Koo, 2026). Practice answers with one cutoff, tuned to catch a target fraction of true pairs on a single CRISPR benchmark (ENCODE-rE2G; scE2G): a population setting silent on individual predictions.

On 101 blind AlphaGenome 2 pairs I measured what that silence misses: 30 of 85 genuine effects were reported below ten per cent, including a 50 per cent effect at an ARID5B enhancer — childhood leukaemia's strongest inherited risk locus — read as 6 per cent; the median prediction is half the measured effect, erring both ways.

This project proposes per-pair intervals with finite-sample coverage via weighted conformal prediction, with prediction-powered inference for screen-level claims. My registered distance-based correction did not transfer between screens, so which covariate carries the shift remains open; resolving that across five model families, at a size that detects a 0.05 change in mean absolute calibration error, is what THINK funds.
## IDEA

### Problem

Ninety per cent of disease-associated GWAS variants are non-coding (Alsheikh et al., 2022), concentrated in regulatory DNA (Maurano et al., 2012). Enhancers switch genes on from hundreds of thousands of base pairs away. A review screening 36,676 articles found 309 experimentally validated non-coding variants across 130 traits — the field's entire validation record (Alsheikh et al., 2022). Models now predict from sequence alone how far a gene's expression moves when an enhancer is altered (Linder et al., 2025), and are increasingly applied to prioritise candidate regulatory variants for follow-up (Drusinsky and Pollard, 2026).

Those predictions can be checked, because CRISPR interference screens measure the true effect of switching an enhancer off (Gasperini et al., 2019; Fulco et al., 2019). On my 101 scored blind pairs the median prediction is a little over half the measured effect (ratio 0.56), but the error is two-sided: 38 per cent of pairs are over-predicted. A single offset cannot repair an error running both ways, which is the first reason this proposal returns intervals rather than a corrected number.

That is a decision error, not a statistical curiosity. A laboratory triaging on raw magnitudes would discard candidates the model called negligible. One definition of that rate throughout: of the 85 blind pairs whose measured effect was ten per cent or larger, the model placed 30 below ten per cent — a 35 per cent miss rate among genuine effects. Magnitude alone separates a two per cent shift, which rarely explains a phenotype, from a fifty per cent shift, which can.

Two pairs make the cost concrete. At an enhancer 119 kb from ARID5B — whose intron-3 variants carry the strongest common inherited risk for childhood acute lymphoblastic leukaemia (rs10821936, P = 1.4 × 10⁻¹⁵, odds ratio 1.91; Treviño et al., 2009) — a measured 50 per cent knockdown was predicted at 6 per cent, and a laboratory reading that number would not have spent a slot on it. At an enhancer 7 kb from CCDC26, where variants carry glioma risk (rs4295627, P = 2.34 × 10⁻¹⁸; Shete et al., 2009), a comparable 54 per cent effect was predicted at 45 per cent and would have been tested. The two errors do not even point the same way: a second ARID5B enhancer, 136 kb out in the same screen, had a measured effect of 46 per cent predicted at 84 per cent. Same gene, same screen, wrong in both directions. No global correction repairs that; an interval attached to each pair is what separates the two cases before a bench slot is committed. The limit is worth stating plainly: these are cell-line measurements in blood and immune lineages, so they speak to haematological and immune disease, not to disease in general.

![Figure 1. My own blind-test results: all 101 scored enhancer–gene pairs, AlphaGenome 2 prediction against CRISPRi-measured knockdown, across seven screens sealed and hashed before any scoring was done. The dashed diagonal is the identity line, where predicted equals measured; points above it are over-predictions and points below are under-predictions. Points in the shaded band are genuine effects of ten per cent or more that the model reported below ten per cent. Plotted from the blind-test result files in the project repository.](/home/claude/v6/figure1.png)

A second constraint shapes the method. The EPCrisprBenchmark tables hold 14,734 tested pairs and 661 positives, 471 of them K562 training data (Gschwind et al., 2026); my fitting set and blind arm consumed 334, leaving 327, while eighty per cent power on my registered endpoint would need about 600. Measured pairs also arrive in separate collections, and nobody has tested whether a correction fitted in one survives the move to the next. Any method needing fresh laboratory measurement is, for me, unbuildable.

### Current Work

The state of the art is benchmarking: the Activity-by-Contact model predicts enhancer–gene links from chromatin activity and contact (Fulco et al., 2019), and ENCODE-rE2G extends it with supervised learning over 10,356 CRISPR-measured pairs (Gschwind et al., 2026).

Karollus et al. (2023) found Enformer and Basenji2 undershoot measured effects, and Murphy and Koo (2026) extended that benchmark to six current models, all of which underpredict knockdown magnitude. My work builds on theirs: the harness I ran is their open-source implementation, pinned at a recorded commit.

Four efforts come closer. SIREN applies split conformal intervals to CRISPRi enhancer–gene prediction and finds intervals calibrated on one cell type undercover on new panels — precisely the gap a weighted method closes. CaliPPer adjusts predictions after the fact from a learned distance–performance relationship, the nearest published relative of the correction I registered. DEGU (Zhou et al., 2026) applies conformal prediction to distilled ensembles, but calibrates predicted activity rather than measured perturbation magnitude. Fannjiang et al. (2022) establish the shift-corrected approach in biology, for protein design, on a far larger calibration set.

Three gaps follow. Model releases report linking and ranking metrics, and AlphaGenome's own ran no magnitude benchmark (Murphy and Koo, 2026): a model can rank every enhancer correctly while being wrong about every effect size. My blind set shows that — a pooled rank correlation of 0.44, and 0.35 to 0.74 across the four screens with ten or more pairs. The magnitude benchmarks document the bias but do not correct it, and I am not aware of a published test of whether a correction fitted on one screen transfers to another. And each reports one headline number without declaring which pairs were included; my work shows that number is unstable to that choice, as does The-Tjoean et al. (2026), who find scoring-protocol parameters can affect performance as much as the choice of model.

The gap this proposal targets, stated narrowly: conformal prediction has been applied to genomic deep learning and to enhancer–gene prediction in plain split form, and the shift-corrected form is established in biomolecular design. What I could not find published is that form applied to enhancer–gene effect magnitude, or any diagnosis of why a magnitude correction fails to transfer between screens. Bajwa et al. (2024) conclude that rigorous calibrated uncertainty estimates for sequence-to-activity models are needed, naming conformal prediction as promising.

### Solution

I built a correction that models the bias as a function of distance, then tested whether it transfers to screens it was never fitted on. It did not detectably transfer, a constant offset did better, and the study was too small to distinguish them. So the right tool measures the bias rather than assuming a form for it — a conclusion from a failed attempt at the alternative, not a preference stated in advance. The tool has two parts.

The first answers what a triaging laboratory asks: how far to trust this prediction. That is conformal prediction, which returns an interval per pair with a coverage guarantee holding in finite samples without distributional assumptions. The form I need is the weighted extension for covariate shift (Tibshirani et al., 2019), the one form that admits a shift correction at all. Which covariate the weights should use is the registered open question, not an assumption: the correction I froze did not transfer, so comparing weighting schemes against no weighting is the research, not a preliminary. I will use conformalized quantile regression (Romano et al., 2019) as the score, since my data shows the error spread widening with distance.

The decisive property is cost: every covariate it needs from a target screen is read from a genome annotation before any experiment runs. Given the ground-truth ceiling above, this is the only family whose input I can obtain.

The second part answers the screen-level question: across this screen, how wrong is the model, and how many bench measurements does a given confidence cost? That is the prediction-powered inference family (Angelopoulos, Bates, et al., 2023), which measures bias on whatever labelled data exists and returns an interval on the unlabelled remainder, valid whether or not the model is good. Because Miao et al. (2025) and Gronsbell et al. (2024) reach opposite conclusions about which estimator wins, I will run the family side by side through the `ipd` package (Salerno et al., 2025). I exclude PostPI in its original form on evidence: it assumes prediction error is uncorrelated with the covariates (Wang et al., 2020), and my first result is that the error is structured by distance.

One feasibility check is pre-registered rather than assumed. Mani et al. (2025) show the method beats gold-standard data alone only when the correlation between predicted and measured values exceeds roughly one over the square root of n minus two. On my 101 pairs that threshold is 0.1005, which my correlation of 0.359 clears — but I compute it before relying on the method, not after.

## PLAN

### Approach

Six stages. Stages 1, 3, 5 and 6 run on my laptop. Stage 2 is the GPU work funding covers. Stage 4 is complete for one model family and the comparator for the other four.


1. **Inputs.** Published CRISPR screens on disk, blind sets held separately and hashed.
2. **Scoring.** Each family predicts the expression change for every blind pair. AlphaGenome 2 is done and needed no GPU, served through a hosted API; Borzoi, Enformer, NTv3 and Cerberus run locally and do. This is the funded step.
3. **Specification curve.** Re-estimate every reported quantity under each defensible inclusion rule and plot the distribution rather than one number (Simonsohn et al., 2020). CPU only.
4. **Blind test.** Apply the registered correction unchanged to pairs never examined. Done for AlphaGenome 2; verdict and interval committed to the repository.
5. **Per-pair intervals.** Weighted conformal prediction under covariate shift over held-out pairs, scored by conformalized quantile regression, with the calibration and evaluation split declared and hashed before any interval is computed. Coverage is validated on pairs excluded from calibration. *Deliverable: a coverage table by distance band, and the command-line tool itself.*
6. **Screen-level layer.** Prediction-powered inference over predictions plus n real measurements, feasibility threshold computed first. *Deliverable: a label-savings curve giving, for a target confidence, the bench measurements a screen must spend.*

Each stage ends in a dated commit carrying a pre-specified pass condition, so the semester cannot end without a reportable answer. The plan for stages 5 and 6 is tagged before either runs, as it was for the blind test.

Feasibility rests on a measured number. The AlphaGenome arm took 51 forward passes per pair — one reference and fifty dinucleotide shuffles — about fifty seconds per pair, 5,661 calls, zero retries. The four local families need the same 51 passes on hardware I do not own. I do not quote a per-pass GPU time, having not measured one.

### Resources

I have the laptop, the published screens, the model weights, and a Git repository holding the analysis code, the pre-analysis declaration, a deviations log, and the blind result. What is expensive is not running the method but validating it at a size where the answer means something.

I can write the code — I have coursework in proteogenomics and in mathematical foundations for machine learning — but from THINK I need three things money cannot buy, and for the remaining four arms they must come before the seals are broken. A statistician to attack the coverage guarantee: both layers rest on coverage claims; the per-pair layer's assumption — that the enhancer–gene relationship is stable across screens even when the distance distribution is not — is exactly what my own slope instability puts in question, and nobody with an interest in finding that hole has read my design. A genomicist to judge whether the candidates my intervals promote are plausible at their loci. And access to people who run screens, because I am building a tool for laboratories without one to test against.

### Goals

The project is complete when five artefacts exist publicly: blind results for all five model families, each scored with its own frozen constants; a specification curve over at least twenty inclusion rules; per-pair intervals with validated coverage, near and distal reported separately; a calibration tool runnable from one command on a laboratory's own data; and a label-savings curve. Success is defined in advance: intervals must achieve stated coverage on held-out pairs, with width compared against classical intervals. A failure is a result and will be reported as one.

### Risks

**First, and most seriously,** the per-pair layer assumes covariate shift: that the distance distribution differs between screens but the relationship between distance and error does not. My own data gives grounds for doubt — the fitted slope moved from −0.699 to −0.338 between the fitting set and the blind arm, and the registered test cannot distinguish a shift in the distances sampled from a shift in the relationship itself. *Mitigation:* this is the proposal's central research question, not a hidden assumption, separating the two is testable without new laboratory data: compare coverage under weights estimated from the target distance distribution against no weighting. If the relationship itself differs, weighting will not restore coverage — a publishable negative result about post-hoc corrections generally.

**Second,** prediction-powered inference may deliver little saving, since its benefit shrinks as predictions decorrelate from truth. *Mitigation:* report it, with the label-savings curve showing it.

**Third,** Cerberus may prove infeasible: it needs an isolated environment with a conflicting torch version and by earlier estimate accounts for over half the total compute. *Mitigation:* sequence it last, so the study is four complete arms rather than five partial ones — also the budget's main containment lever.

**Fourth,** identifiers and coordinate systems differ between screens and can silently misalign pairs. *Mitigation:* reconciliation checks run as repository tests with dropped-pair counts reported. A truncated reference genome already caught me once, so a pre-run integrity check is now standard.

### Timeline

February: throughput calibrated; additional screens identified. March: Borzoi, Enformer and NTv3 scored across the expanded set. April: Cerberus attempted; the per-pair layer implemented and its coverage validated. May: the covariate-shift versus conditional-shift comparison run; screen-level layer and label-savings curve produced. June: final report and public repository. Each milestone is a dated commit, which is also how I supply THINK's weekly progress reports.

### Current Progress and Need for Funding

The unfunded work is done and the central test has been run once. The project runs to roughly six weeks: preliminary research from November 2026, version control from 9 December, and a pre-analysis declaration frozen and tagged on 26 December, before the blind set was opened. On the fitting set I replicated the growth of prediction error with distance (slope −0.699), retired the hypothesis that three-dimensional contact predicts the error better than linear distance, and found the headline slope moves from −0.70 to −0.30 on pair inclusion alone — a choice no published paper declares.

Then I did the part that matters. I wrote a pre-analysis declaration, froze the correction's constants with a SHA-256 hash, computed the study's power in advance at 0.221, tagged the commit, and only then scored 110 blind pairs across seven screens, of which 101 were scorable. The registered result is inconclusive: mean absolute calibration error changed by +0.022, 95 per cent interval −0.131 to +0.165. The blind slope returned −0.338 against the frozen −0.699.

What makes that result worth funding is what it shows about the practice it tested. Five defensible variants existed once the predictions did, and two beat the registered comparator while the one I had registered did not. Had I chosen after seeing the numbers, as benchmarks in this field effectively do, I would have reported a success indistinguishable in print from a real one. The hash and the tag are the only reason I did not.

What remains needs money and people. I power the study on a decision-relevant minimum rather than an effect estimate whose interval contains zero: a change in mean absolute calibration error of 0.05, the smallest that would alter a triage decision. At the current size it cannot distinguish a correction that works from one that does not.

### Project Budget

Costs are cloud compute, API quota and storage: the Community GPU covers Borzoi, Enformer and NTv3 at 51 passes per pair, the Secure instance Cerberus. The total requested is $691.40, within the $1,000 limit. One line is an estimate — AlphaGenome's paid tier is not published at a rate I could verify — and confirming it is February's first task. If costs run over, the $120.00 contingency absorbs it first; then Cerberus, sequenced last, surrenders its $167.20.

| Item | Amount | Unit cost | Cost | Supplier |
|---|---|---|---|---|
| A100 80 GB Community GPU | 180 h | $1.19/h | $214.20 | runpod.io |
| A100 80 GB Secure GPU (Cerberus) | 80 h | $2.09/h | $167.20 | runpod.io |
| AlphaGenome API, paid tier (est.) | 35,000 calls | est. | $80.00 | deepmind.google.com |
| Network storage | 200 GB × 5 mo | $0.11/GB-mo | $110.00 | vast.ai |
| Contingency | — | — | $120.00 | — |
| **TOTAL REQUESTED** | | | **$691.40** | |

## REFERENCES

Alsheikh, A. J., Wollenhaupt, S., King, E. A., Reeb, J., Ghosh, S., Stolzenburg, L. R., Tamim, S., Lazar, J., Davis, J. W., & Jacob, H. J. (2022). The landscape of GWAS validation; systematic review identifying 309 validated non-coding variants across 130 human diseases. *BMC Medical Genomics*, 15(1), 74. https://doi.org/10.1186/s12920-022-01216-w

Angelopoulos, A. N., Bates, S., Fannjiang, C., Jordan, M. I., & Zrnic, T. (2023). Prediction-powered inference. *Science*, 382(6671), 669–674. https://doi.org/10.1126/science.adi6000

Angelopoulos, A. N., Duchi, J. C., & Zrnic, T. (2023). PPI++: Efficient prediction-powered inference. *arXiv*. https://doi.org/10.48550/arXiv.2311.01453

Bajwa, A., Rastogi, R., Kathail, P., Shuai, R. W., & Ioannidis, N. M. (2024). Characterizing uncertainty in predictions of genomic sequence-to-activity models. *Proceedings of the 18th Machine Learning in Computational Biology Meeting*, PMLR 240, 279–297. https://proceedings.mlr.press/v240/bajwa24a.html

Drusinsky, S., & Pollard, K. S. (2026). Causal variant underestimation is a major overlooked driver of sequence-to-function model underperformance. *bioRxiv*. https://doi.org/10.64898/2026.09.08.750172

Fannjiang, C., Bates, S., Angelopoulos, A. N., Listgarten, J., & Jordan, M. I. (2022). Conformal prediction under feedback covariate shift for biomolecular design. *Proceedings of the National Academy of Sciences*, 119(43), e2204569119. https://doi.org/10.1073/pnas.2204569119

Fulco, C. P., Nasser, J., Jones, T. R., Munson, G., Bergman, D. T., Subramanian, V., Grossman, S. R., Anyoha, R., Doughty, B. R., Patwardhan, T. A., Lander, E. S., & Engreitz, J. M. (2019). Activity-by-contact model of enhancer–promoter regulation from thousands of CRISPR perturbations. *Nature Genetics*, 51(12), 1664–1669. https://doi.org/10.1038/s41588-019-0538-0

Gasperini, M., Hill, A. J., McFaline-Figueroa, J. L., Trapnell, C., Ahituv, N., & Shendure, J. (2019). A genome-wide framework for mapping gene regulation via cellular genetic screens. *Cell*, 176(1–2), 377–390. https://doi.org/10.1016/j.cell.2018.11.029

Gronsbell, J., Gao, J., Shi, Y., McCaw, Z. R., & Cheng, D. (2024). Another look at inference after prediction. *arXiv*. https://doi.org/10.48550/arXiv.2411.19908

Gschwind, A. R., Mualim, K. S., Karbalayghareh, A., Sheth, M. U., Dey, K. K., Jagoda, E., Nurtdinov, R. N., … Kundaje, A., & Engreitz, J. M. (2026). An encyclopedia of human enhancer–gene regulatory interactions. *Nature*, 657(8130), 179–190. https://doi.org/10.1038/s41586-026-10781-4

Huang, Z., Huang, R., & Han, J. (2026). AlphaGenome deletion responses complement supervised enhancer–gene relation prediction in primary human astrocytes. *bioRxiv*. https://doi.org/10.64898/2026.08.14.744988

Karollus, A., Mauermeier, T., & Gagneur, J. (2023). Current sequence-based models capture gene expression determinants in promoters but mostly ignore distal enhancers. *Genome Biology*, 24(1), 56. https://doi.org/10.1186/s13059-023-02899-9

Linder, J., Srivastava, D., Yuan, H., Agarwal, V., & Kelley, D. R. (2025). Predicting RNA-seq coverage from DNA sequence as a unifying model of gene regulation. *Nature Genetics*, 57(4), 949–961. https://doi.org/10.1038/s41588-024-02053-6

Mani, P., Xu, P., Lipton, Z. C., & Oberst, M. (2025). No free lunch: Non-asymptotic analysis of prediction-powered inference. *arXiv*. https://doi.org/10.48550/arXiv.2505.20178

Miao, J., Miao, X., Wu, Y., Zhao, J., & Lu, Q. (2025). Assumption-lean and data-adaptive post-prediction inference. *Journal of Machine Learning Research*, 26(179), 1–31.

Maurano, M. T., Humbert, R., Rynes, E., Thurman, R. E., Haugen, E., Wang, H., Reynolds, A. P., Sandstrom, R., Qu, H., Brody, J., Shafer, A., Neri, F., Lee, K., Kutyavin, T., Stehling-Sun, S., et al. (2012). Systematic localization of common disease-associated variation in regulatory DNA. *Science*, 337(6099), 1190–1195. https://doi.org/10.1126/science.1222794

Murphy, A., & Koo, P. K. (2026). Benchmarking seq2func models on distal enhancer effects with CRISPRi screens (Version v6). *Genomics × AI Blog*. Zenodo. https://doi.org/10.5281/zenodo.24198935

Romano, Y., Patterson, E., & Candès, E. J. (2019). Conformalized quantile regression. *Advances in Neural Information Processing Systems*, 32. https://doi.org/10.48550/arXiv.1905.03222

Salerno, S., Miao, J., Afiaz, A., Hoffman, K., Gronsbell, J., Gao, J., Cheng, D., Neufeld, A., Lu, Q., McCormick, T. H., & Leek, J. T. (2025). ipd: An R package for conducting inference on predicted data. *Bioinformatics*. https://doi.org/10.1093/bioinformatics/btaf055

Shete, S., Hosking, F. J., Robertson, L. B., Dobbins, S. E., Sanson, M., Malmer, B., … Houlston, R. S. (2009). Genome-wide association study identifies five susceptibility loci for glioma. *Nature Genetics*, 41(8), 899–904. https://doi.org/10.1038/ng.407

Simonsohn, U., Simmons, J. P., & Nelson, L. D. (2020). Specification curve analysis. *Nature Human Behaviour*, 4(11), 1208–1214. https://doi.org/10.1038/s41562-020-0912-z

The-Tjoean, C., Alinejad-Rokny, H., & Voineagu, I. (2026). Benchmarking the protocol, not just the model: Failure modes in zero-shot enhancer–gene linking. *Advances in Neural Information Processing Systems*, 39.

Tibshirani, R. J., Barber, R. F., Candès, E. J., & Ramdas, A. (2019). Conformal prediction under covariate shift. *Advances in Neural Information Processing Systems*, 32. https://doi.org/10.48550/arXiv.1904.06019

Treviño, L. R., Yang, W., French, D., Hunger, S. P., Carroll, W. L., Devidas, M., … Relling, M. V. (2009). Germline genomic variants associated with childhood acute lymphoblastic leukemia. *Nature Genetics*, 41(9), 1001–1005. https://doi.org/10.1038/ng.432

Wang, S., McCormick, T. H., & Leek, J. T. (2020). Methods for correcting inference based on outcomes predicted by machine learning. *Proceedings of the National Academy of Sciences*, 117(48), 30266–30275. https://doi.org/10.1073/pnas.2001238117

Zhou, J., Rizzo, K., Christensen, T., Tang, Z., & Koo, P. K. (2026). Uncertainty-aware genomic deep learning with knowledge distillation. *npj Artificial Intelligence*, 2(1), 3. https://doi.org/10.1038/s44387-025-00053-3
