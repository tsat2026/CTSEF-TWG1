# 24 — H1 on the Morris held-out screen (V1)

**Date run:** 2026-12-20
**Script:** `analysis/scripts/h1_morris.py`
**Output:** `analysis/runs/h1_morris.txt`
**Model:** AlphaGenome 2 only (Borzoi has no held-out run yet — needs a GPU)

## What was done

The same logic as `analysis/scripts/h1.py`, applied to the 32 Morris pairs produced by the
18 December AlphaGenome 2 API run, with Gasperini and Fulco recomputed alongside for comparison.

For each screen: drop rows missing distance, measured or predicted effect; count predictions
that point the wrong way; keep only rows where both measured and predicted are positive so a
ratio is defined; regress `log(predicted/measured)` on `log10(distance)`.

## Result

| Screen | Role | n (ratio defined) | Slope per decade | p | Spearman | Median ratio |
|---|---|---|---|---|---|---|
| Gasperini | fit set | 386 | −0.699 ± 0.120 | 1.2e-08 | −0.169 | 0.854 |
| Fulco | first test | 49 | −1.237 ± 0.235 | 3.4e-06 | −0.606 | 0.515 |
| **Morris** | **held out** | **26** | **−1.024 ± 0.473** | **0.041** | **−0.404** | **0.610** |

95% CI on the Morris slope: [−1.95, −0.10]. Excludes zero.

**H1 replicates on a screen that took no part in building the correction.**

## Slope comparisons

| Comparison | Difference | z | p | |
|---|---|---|---|---|
| Fulco vs Gasperini | −0.538 ± 0.264 | −2.04 | 0.042 | different |
| Morris vs Gasperini | −0.325 ± 0.488 | −0.67 | 0.51 | not distinguishable |
| Morris vs Fulco | +0.213 ± 0.528 | +0.40 | 0.69 | not distinguishable |

The V8 conclusion was "level transfers, steepness does not", based on Fulco. **Morris does not
reproduce that.** Its slope is statistically indistinguishable from the fit set's. This weakens
the shape-transfer failure, which may be specific to Fulco (3 far pairs, the weakest of the three
screens). Caveat: n = 26 and the standard error is wide — this is "not detected", not "shown equal".

Note: the −0.786 slope difference quoted in earlier versions is a different model. These numbers
are AlphaGenome 2 throughout and should not be compared directly with it.

## New observation — the ratio crosses 1 on Morris

| Quartile | Median kb | Median ratio |
|---|---|---|
| Q1 | 5.8 | 1.403 |
| Q2 | 31.2 | 2.062 |
| Q3 | 58.8 | 0.474 |
| Q4 | 118.1 | 0.442 |

On Gasperini and Fulco every quartile sits at or below 1 — the model always under-predicts, so a
multiply-up correction can only help. **On Morris the near pairs are over-predicted by 1.4–2×.**
A frozen corrector that only multiplies up would make those worse. The corrector must be able to
shrink as well as inflate. This is not in any previous version.

## Wrong-sign pairs

6 of 32 Morris pairs (19%) have the model pointing the wrong way, against 14 of 63 on Fulco (22%)
and 52 of 438 on Gasperini (12%). They drop out of the ratio analysis, 32 → 26. The submitted plan
promises these are "reported separately"; that promise is still unmet (direction D3).

## Cost to blindness — recorded deliberately

Running this used Morris's measured and predicted effects, the same quantities the H2 test will use.
**Morris is no longer a blind set.** Any H2 threshold written after 2026-12-20 is informed by data
already seen — the same flaw that made Fulco "a first test, not a blind one".

Recommendation: demote Morris to a second first-test and designate the remaining 69 K562 pairs
(Xie, Klann, Reilly, DC-TAP) as the blind set. Decision pending.

## Not checked

- Whether the Q1/Q2 over-prediction is a TSS artifact — the alternative Ensembl TSS table in
  `MORRIS/inputs_alt_ensembl_tss/` has not been run through this script.
- Borzoi on Morris. Half the claim remains untested.
- Whether the slope difference survives resampling by enhancer rather than by pair
  (26 distinct enhancers across 32 pairs).
