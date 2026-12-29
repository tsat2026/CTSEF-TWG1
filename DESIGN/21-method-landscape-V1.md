# 21 — Method landscape for the calibration problem (V1)

Date: 2026-12-27. Question: beyond shape fitting and prediction-powered inference, what else
solves this? Asked so the proposal is not blindsided by a better-known approach.

## Problem definition

**Informal.** A model predicts how much silencing an enhancer changes a gene's expression. The
number is systematically too small — about 56% of measured, typically off by 3.7x. A lab with
20 bench slots and 300 candidates needs to know how far to trust each number.

**Formal.** Given predictions f(X) for N enhancer-gene pairs and measured effects Y for a
subset n, n << N, produce either:
- **per-pair** intervals containing the true effect at a stated coverage rate (what
  prioritisation needs), or
- **population-level** valid confidence intervals for a quantity over the set — mean effect,
  or fraction exceeding 10% (what characterising a screen needs).

Complications: the bias is not constant (varies with distance, possibly cell type), and the
measurements themselves carry error.

## The seven families

| # | Family | Mechanism | Status here |
|---|---|---|---|
| 1 | Shape fitting | model bias as f(distance), freeze, apply elsewhere | TESTED, FAILED |
| 2 | Inference on Predicted Data | measure bias on labelled pairs, correct population estimate | proposed |
| 3 | Conformal prediction | distribution-free per-pair intervals from calibration residuals | per-pair answer |
| 4 | Direct recalibration | isotonic regression, quantile mapping, Platt scaling | no guarantee |
| 5 | Retrain the model | train on measured effect sizes directly | live competitor |
| 6 | Correct the measurement | ground truth is itself attenuated | newest angle |
| 7 | Errors-in-variables | regression calibration, SIMEX, multiple imputation | classical |

Rows 1, 2, 3, 5, 6 verified against sources read 2026-12-27. Rows 4 and 7 named from general
statistics knowledge, NOT verified — check before they go in the proposal.

## Family 1 — what was done, and its result

Regress log(pred/measured) on log10(distance), freeze intercept and slope, apply to held-out
screens. Registered result: slope came back -0.3376 vs frozen -0.6992; dMACE +0.0217,
95% CI [-0.1307, +0.1645], INCONCLUSIVE. A flat offset beat the distance model.

The bet shape fitting makes is that the bias *travels*. The blind test says it does not
demonstrably travel, at this sample size.

## Family 2 — Inference on Predicted Data (IPD)

Prediction-powered inference is one member of a crowded, named field. Members:

| Method | Year | Note |
|---|---|---|
| PostPI (Wang et al.) | 2020 | assumes prediction error uncorrelated with covariates |
| PPI (Angelopoulos et al.) | 2023 | "rectifier" correction, valid for black-box models |
| PPI++ | 2023 | one scalar weight |
| PSPA (Miao et al.) | 2023 | assumption-lean, data-adaptive |
| Chen & Chen (Gronsbell et al.) | 2024 | alternative correction |
| Prediction-powered bootstrap, POP-TOOLS, PSPS | 2023-24 | extensions |
| Moment-based PostPI | 2025 | fixes PostPI's covariate assumption |

**Two findings that matter for the proposal:**

- **PostPI is excluded, and we can say why.** "PostPI assumes the prediction error, eta, is
  uncorrelated with the covariates, X." Our H1 finding is precisely that the error IS
  correlated with distance. A one-sentence, evidence-backed rejection of a competing method.
- **PSPA dominates PPI++.** "PPI++ can be reviewed as a special case of PSPA... PPI++ is less
  efficient than PSPA by Proposition 1. Moreover, PPI++ fails to guarantee element-wise
  variance reduction since it only incorporates one scalar for variance reduction."
  A proposal naming PPI with no mention of PSPA invites the question "why not PSPA?"

**Ready-made comparison harness**: the R package `ipd` runs Naive, Classic, Chen and Chen,
PostPI (Bootstrap), PostPI (Analytic), PPI, PPI All, PPI++ and PSPA on the same data.
Docs: https://ipd-tools.github.io/ipd/ . Also on CRAN.
A Python package `ppi-py` exists from the Angelopoulos group — URL NOT verified this session.

### How prediction-powered inference works, plainly
estimate = (average of all N predictions) + (average of [measured - predicted] over the n labelled)

The second term is the rectifier: the bias, measured rather than assumed. Uncertainty comes
from how much that *gap* varies across the n, not from how much the effects themselves vary.
Since effect sizes vary hugely (5.5%-76% in our blind set) but the error may vary less,
estimating the gap on n points can be far more precise than estimating the mean on n points.

If the model is erratic the interval simply widens toward the classical width. It never gives a
narrow interval around a wrong number. That is the guarantee, and it needs no assumption about
how the model works.

**Why the null argues FOR it**: shape fitting assumed the bias travels, and it did not. IPD
measures the bias on labelled pairs from the target screen itself — there is no transfer step
to fail.

**Costs**: needs some labelled pairs in the target screen (a lab with zero measurements gets
nothing); and it yields intervals for POPULATION quantities, not individual enhancers.

## Family 3 — Conformal prediction

Answers a different question: an interval for ONE enhancer, not for the screen.
"the goal of conformal prediction is to construct a distribution-free prediction interval C(x)".

The relevant variant for this problem is **weighted conformal under covariate shift**
(Tibshirani, Barber, Candes, Ramdas): "a weighted version of conformal prediction can be used
to compute distribution-free prediction intervals", by reweighting calibration scores by the
likelihood ratio. This is built for precisely the fitting-screen-to-target-screen problem that
defeated the frozen correction.

Related: conformalized quantile regression; PAC prediction sets under covariate shift; adaptive
conformal inference under distribution shift.

**SIREN already uses split-conformal on CRISPRi enhancer-gene prediction.** The neighbouring
work went conformal, not IPD.

## Family 5 — retrain rather than correct

Already happening. One group "used the Gasperini et al. (2019) at-scale CRISPRi enhancer screen
(GEO GSE120861)... Beta values from the CRISPRi screen serve as regression targets." Training
on magnitudes instead of correcting them post hoc is a live competing approach and deserves a
sentence in the proposal.

## THE DESIGN ISSUE TO SETTLE BEFORE SUBMISSION

The proposal's motivating scenario is a lab choosing 20 of 300 candidates. **That is a per-pair
decision — conformal's question, not IPD's.** Prediction-powered inference would give the mean
bias across the screen with a guarantee; it would not say "this enhancer's true effect is
probably between 8% and 40%".

Likely correct answer: **both**. Weighted conformal under covariate shift for the per-pair
intervals that drive prioritisation; an IPD estimator for screen-level claims such as what
fraction of candidates are real.

The strong version of the proposal paragraph: the per-pair decision needs weighted conformal
under covariate shift; the screen-level claim needs an IPD estimator; PostPI is excluded
because our own data violates its central assumption; PSPA vs PPI++ is an empirical question
to settle with the `ipd` package.

## Naming hazard
In computational biology "PPI" overwhelmingly reads as **protein-protein interaction**. Write
"prediction-powered inference" in full throughout, or use "inference on predicted data".
Never the bare acronym.

## Still open
Whether anyone has applied weighted conformal specifically to CRISPRi effect magnitude. This
is the nearest remaining scoop risk and was not resolved.
