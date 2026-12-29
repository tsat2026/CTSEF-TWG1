# 32 — spec_curve.py, the gene-level bootstrap, and MACE power (V1)

Closes the two preconditions from §8.12 that tag `1.4.0` was issued without
(`analysis/DEVIATIONS.md`, D1): a gene-level bootstrap with a pair-inclusion switch, and a
MACE power simulation on the real gene-cluster structure.

**Headline: the blind run as declared has roughly 25% power.** Read section 3 before
interpreting any result it produces.

---

## 1 · What the script is

`analysis/scripts/spec_curve.py`. Every behavioural choice is a flag whose default is the
frozen primary specification, so a departure has to be asked for explicitly and appears in
the command line. Three modes:

| Mode | What it does | Needs blind predictions? |
| --- | --- | --- |
| `--selftest` | Reproduces the frozen fit from the fitting-set predictions and checks it against `frozen_fit.json` | No |
| `--power` | MACE power simulation on the real gene-cluster structure | No |
| `--score` | Full blind scoring | Yes — **implemented and validated 26 Dec** |

### The scoring path, and the guard on it

`--score` is implemented. It will **refuse** to touch blind predictions unless
`--i-have-validated` is passed, and that flag is only honest after the validation below has
been run and passed. The guard exists because an untested scoring path is exactly the fault
D1 records — code assumed to work because a document said so.

**Validation, 26 Dec 2026: PASS.** Run against the spent Fulco screen with the isotonic
shape, where `h2b.py` has published figures:

| Quantity | Computed | Published (`h2b.py`) |
| --- | --- | --- |
| raw MACE | 1.6024 | 1.6024 |
| global-mean (fitting set) | 1.3079 | 1.3079 |
| level-only (target screen) | 1.3898 | 1.3898 |
| Design B (tilt only + target level) | 1.2335 | 1.2335 |
| dMACE, B vs level-only | −0.1563 | −0.1563 |

Design A in isotonic mode also reproduces `h2b.py`'s "distance correction" at 1.2921. The
bootstrap interval [−0.2695, −0.0387] differs from the published [−0.2749, −0.0197] only by
RNG seed, with the same verdict.

```
python analysis/scripts/spec_curve.py --score --validate --pairs-from none \
    --shape-model isotonic --bootstrap-unit pair --n-boot 4000 \
    --predictions DATA/seq2func_crispri_eval/results/test_Fulco_alphagenome/Fulco_AlphaGenome2_api_rna_seq_results.csv
```

### Two observations from the spent screen — NOT blind results

Fulco informed earlier analysis and is spent. Neither of the following is evidence about
H2; both are previews of patterns the blind run may show.

**The frozen linear shape beats the isotonic refit.** Under the primary specification on
Fulco, Design B reaches MACE 1.0754 against the isotonic 1.2335, and dMACE −0.3144
(95% [−0.4563, −0.1867], 18 gene clusters over 49 pairs) against −0.1563. The simpler frozen
correction outperforms the flexible one refit on the fitting set.

**The two endpoints can disagree.** On Fulco the slope test reports SHAPES DIFFER — −1.2370
against the frozen −0.6992, difference −0.5379 ± 0.2636, z = −2.04, p = 0.041 — while MACE
improves substantially. The frozen tilt can reduce magnitude error on a screen even where it
is not that screen's own tilt. If the blind run shows the same pattern, the primary endpoint
and the secondary will point in different directions, and the declaration's section 6 treats
the primary as the test.

**The gene-level bootstrap now exists.** §8.12 stated it did not exist anywhere in the
repository, and that was true until now. With measured effects on the ratio scale, MACE is
a mean of per-row absolute log ratios, so a cluster resample reduces to summing per-cluster
totals — which makes the bootstrap a vector operation rather than a loop, and fast enough
to sit inside a power simulation.

**PTGER4 is excluded by key**, per D3: `--exclude-key GM12878:PTGER4:chr5:40490507`, applied
at scoring time, input files untouched, excluded count reported as 1.

### Reproducing the checks

```
python analysis/scripts/spec_curve.py --selftest
python analysis/scripts/spec_curve.py --power --n-sim 3000 --n-boot 400 \
    --out analysis/power_primary.csv
```

Self-test result, 26 Dec 2026: **PASS.** All five frozen constants reproduced to within
1e-9 from 386 fitting pairs, and the centring constant confirmed identical to `level_mean`.

---

## 2 · Variance components, and a correction

The power simulation needs a noise model. It takes one from the fitting set: the residual
log ratio after the frozen linear fit, decomposed into between-gene and within-gene parts.

**A first attempt was wrong and is recorded here rather than discarded.** Estimating the
between-gene term as the variance of group means gave a between-gene sd of 1.492 against a
total residual sd of 1.476, and an intraclass correlation of 0.889. That is an artifact: the
fitting set has 291 genes over 386 pairs with **226 singletons**, and a singleton's group
mean *is* its residual, so the naive estimator absorbs within-gene noise into the
between-gene term. It also injected more total noise than the data contains, which
understated power.

Replaced with the standard unequal-size one-way ANOVA estimator:

```
sigma2_within  = MSW
sigma2_between = max(0, (MSB - MSW) / n0),   n0 = (N - sum(n_i^2)/N) / (k - 1)
```

| Quantity | Naive (wrong) | ANOVA (used) |
| --- | --- | --- |
| between-gene sd | 1.4920 | **1.0245** |
| within-gene sd | 0.5286 | **1.0642** |
| intraclass correlation | 0.889 | **0.481** |
| design effect | 1.663 | **1.359** |
| effective n of 124 | 74.6 | **91.2** |

MSB 2.5229, MSW 1.1324, n0 1.325. Residual sd total 1.4764 either way.

The blind set's own structure, which the simulation uses directly: **71 genes over 124
pairs, largest cluster 10, median cluster size 1.**

---

## 3 · Power — read this before interpreting any blind result

3,000 simulations, 400 bootstrap resamples each, gene-level bootstrap, alpha 0.05 two-sided
applied as the declared rule (reject when the upper bound falls below zero, so a one-sided
2.5% test). Design B against the level-only-on-target comparator — the primary comparison.

| Transfer fidelity | True dMACE | Rejection rate |
| --- | --- | --- |
| 0.00 (no tilt in target) | +0.0706 | 0.001 |
| 0.25 | +0.0346 | 0.009 |
| **0.50 (true dMACE ≈ 0)** | **+0.0012** | **0.032** |
| 0.75 | −0.0357 | 0.106 |
| **1.00 (frozen tilt transfers in full)** | **−0.0685** | **0.250** |

**The size of the test is correct.** True dMACE crosses zero at fidelity 0.5, where the
rejection rate is 0.032 against a nominal 0.025. The procedure is not broken.

**The power is not.** If the frozen tilt transfers completely, this design detects it one
time in four. Three times in four it returns an interval containing zero.

Pair-level bootstrap for comparison: 0.303 at fidelity 1.0. The gene unit costs about five
percentage points of power, which is the price of the clustering being handled honestly —
exactly the trade §8.12 accepted in advance.

### What this means for section 6 of the declaration

The declaration's rule — H2 not supported if the gene-clustered interval contains zero —
stands, and is not being changed. But its meaning is now known in advance, which is the
whole reason §8.12 required this simulation before the tag:

- **A null result is uninformative.** At 25% power, failing to reject is the expected
  outcome whether H2 is true or false. It must not be reported as evidence against transfer.
- **The result to report is the interval, not the verdict.** The effect estimate with its
  gene-clustered confidence interval carries the information; the reject/not-reject
  dichotomy discards most of it at this sample size.
- **"Underpowered" is now quantified** rather than a permitted hand-wave. Section 6 already
  allows that conclusion; this section gives it a number.

### What would raise it

Not available within this project, but worth stating so the limit is understood as a
property of the design rather than a mystery: more pairs, more *genes* rather than more
pairs per gene (the design effect is driven by clustering), or a lower-variance endpoint.
The fitting-set residual sd of 1.48 on the natural-log ratio scale is large, and it is what
the power is fighting.

---

## 4 · Specification axes

Available now as flags, each defaulting to the primary:

| Axis | Primary | Alternatives |
| --- | --- | --- |
| Design | B (tilt only, target level) | A (height and tilt, fully frozen) |
| Shape model | linear (the frozen constants) | isotonic (refit on the fitting set only) |
| Comparator | level-only on target | global mean from the fitting set |
| Low-power pairs | included | excluded at `PowerAtEffectSize25 < 0.5` |
| Distance cap | none | `--max-distance 70000` |
| Bootstrap unit | gene | element, pair |
| Screens | all eight | any subset |

**A discrepancy worth recording.** `h2b.py` implements the shape as an **isotonic**
regression; `h2final.py` and the frozen constants use a **linear** fit. The declaration
froze the linear version, so the primary is linear. The isotonic variant is a legitimate
specification axis, not the same correction under another name, and it cannot be expressed
as two frozen constants — it has to be refit on the fitting set each run.

---

## 5 · Honest limits of the power simulation

- Measured effects are set to 1 and the noise is applied to the log ratio. This is without
  loss of generality for MACE, which depends only on the ratio, but it means the absolute
  dMACE figures are scale-free rather than predictions of what the run will report.
- The noise model is the fitting set's residual structure transplanted onto the blind set's
  cluster sizes. If the blind screens are noisier than Gasperini — eight assays across eight
  cell types, so quite possibly — power is lower still than stated here.
- "Transfer fidelity" is a single scalar multiplying the frozen tilt. Real failure modes
  could be shaped differently, for instance transferring near the TSS and failing distally.
- Only the primary comparison was simulated. Design A against the global mean was not.

---

## Addendum, 2026-12-27 — power recomputed for the actual AlphaGenome arm

Everything above was computed on the registered 124 pairs across eight screens. D7
established that AlphaGenome 2 has no WTC11 condition, so that family's arm is 110 pairs
across seven screens. `spec_curve.py` gained `--exclude-screen`, which for
`--model AlphaGenome2` defaults to WTC11 by reading `cell_type_conditions` from
`frozen_fit.json`. The figures below replace the 124-pair ones for this arm; the 124-pair
figures remain correct for any family that supports all eight screens.

| Quantity | 124 pairs, 8 screens | **110 pairs, 7 screens (AlphaGenome arm)** |
|---|---|---|
| Gene clusters | 71 | **61** |
| Largest cluster | 10 | 10 |
| Median cluster | 1 | 1 |
| Intraclass correlation | 0.4810 | 0.4810 |
| Design effect | 1.359 | **1.386** |
| Effective n | 91.2 of 124 | **79.3 of 110** |

Power at alpha = 0.05, 2,000 simulations, gene-level cluster bootstrap:

| Transfer fidelity | true dMACE | power (124) | **power (110)** |
|---|---|---|---|
| 0.00 (null) | +0.0611 | 0.001 | **0.002** |
| 0.25 | +0.0317 | 0.009 | **0.011** |
| 0.50 | −0.0009 | 0.032 | **0.033** |
| 0.75 | −0.0320 | 0.104 | **0.103** |
| 1.00 (full transfer) | −0.0620 | 0.238 | **0.221** |

Fidelity 0 is the null, so its column is the false-positive rate: 0.002, comfortably under
alpha. Fidelity 0.5 is the size check at a true dMACE of essentially zero: 0.033 against a
nominal one-sided 0.025.

**What this means, plainly.** Even if the frozen correction transfers perfectly to these
seven screens, there is roughly a 22% chance the test returns a significant result. An
interval that crosses zero is therefore the expected outcome of a correct correction, not
evidence against one. The study measures the size of the transfer effect with a confidence
interval; it is not powered to reject a null. This was established before any blind pair was
scored, and the earlier figures of 0.238 and 0.250 (D4) were computed on a larger set than
this arm actually has.

**Per-family caveat.** For Borzoi, Cerberus, Enformer and NTv3, whether each screen is
supported is declaration section 7 item 9 and is unresolved. `spec_curve.py` assumes nothing
on their behalf: running `--power --model Borzoi` prints a warning and analyses all eight
screens, which overstates the arm if that family cannot in fact run them all. Each arm must
resolve its own screen support and pass `--exclude-screen` before its power figure is quoted.
