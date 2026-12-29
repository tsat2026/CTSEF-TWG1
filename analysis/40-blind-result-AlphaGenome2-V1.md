# Blind result — AlphaGenome 2 arm

**Run date:** 2026-12-27. **Scored:** 2026-12-27, after the run, on the registered set.
**Declaration:** `analysis/31-declaration-blind-run-V1.md`, frozen at tag `1.4.0`.
**Constants:** `analysis/frozen_fit.json`, `per_model.AlphaGenome2`, unchanged since the tag.
**Scoring code:** `analysis/scripts/spec_curve.py --score --model AlphaGenome2`.

This file records the registered outcome first, then verification, then exploratory work that
was **not** pre-specified and is labelled as such throughout.

---

## 1. What was run

Seven blind screens on AlphaGenome 2 through the hosted API, one run per screen with that
screen's own `--api_condition` from `frozen_fit.json` (D7). WTC11 excluded: AlphaGenome 2 has
no condition for it. 111 rows scored, ~100 minutes, 51 API calls per pair.

| Screen | Condition | Pairs | Wall time |
|---|---|---|---|
| Xie | EFO:0002067 | 36 | 30m57s |
| HCT116 | EFO:0002824 | 20 | 19m20s |
| Klann | EFO:0002067 | 16 | 13m03s |
| GM12878 | EFO:0002784 | 15 | 13m57s |
| K562_DC_TAP | EFO:0002067 | 9 | 8m29s |
| Reilly | EFO:0002067 | 8 | 8m11s |
| Jurkat | CLO:0007045 | 7 | 6m01s |
| **Total** | | **111** | **~100 min** |

Run parameters: `--num_workers 1 --prefetch_factor 1` (Colab shared-memory limit; each
DataLoader item is 51 x 1,048,576 bp one-hot, about 857 MB, and the defaults put up to 16 in
flight against 5.7 GB of shm). The hg38 genome was pre-downloaded once in the main process
and verified complete (3.27 GB, 455 contigs) before the run — an earlier truncated cache,
left by an OOM-killed worker, had silently produced `KeyError: 'chr7'`.

---

## 2. Verification, before scoring

| Check | Result |
|---|---|
| Per-screen rows vs input pairs | 7/7 exact match |
| Total rows | 111 = 110 analysed + PTGER4 |
| NaN predictions / measurements | 0 / 0 |
| Duplicate (gene, enh_loc) | 0 |
| `pred_delta == (pred_wt - pred_crispri_mean)/pred_wt` | max abs error 5.41e-07 |
| `pred_wt <= 0` | 0 |
| enh_dist range | 1,198 .. 231,287 bp |
| y_delta range | 0.055 .. 0.761 |
| Wrong-sign (pred <= 0 while measured > 0) | 9 of 111 (8%) |

Gasperini's wrong-sign rate was 52 of 438 (12%), so 8% here is in family. The 9 wrong-sign
pairs are dropped at scoring because the log ratio is undefined, leaving **101 scored pairs
across 59 genes and 94 elements**.

---

## 3. REGISTERED RESULT — H2

Verbatim from `spec_curve.py`:

```
seed=20261226  design=B  shape=linear  comparator=level-only  low_power=in  bootstrap=gene
  screens excluded: ['WTC11'] (frozen_fit.json cell_type_conditions (D7)) -- 14 pairs dropped
  key exclusion GM12878:PTGER4:chr5:40490507: 1 row(s)
  {'prediction_rows': 111, 'screens_excluded': ['WTC11'], 'registered': 110,
   'analysed': 110, 'joined': 110, 'dropped_undefined_ratio': 9, 'scored': 101}

  level estimated on the target data: -0.8586   (fitting-set level_mean -0.6613)

                    variant   MACE  median_ratio
                        raw 1.8951         0.557
  global-mean (fitting set) 1.7740         1.079
 level-only (target screen) 1.8056         1.315
    A: height+tilt (frozen) 1.7960         1.177
B: tilt only + target level 1.8273         1.434

  bootstrap unit: gene (59 clusters over 101 pairs, largest 8)
  PRIMARY  Design B vs level-only: dMACE +0.0217  95% [-0.1307,+0.1645]  -> INCONCLUSIVE
  SECONDARY  slope here -0.3376  vs frozen -0.6992   diff +0.3616 +/- 0.3021
             z=+1.20  p=0.231  -> no detected difference
```

**The registered outcome is INCONCLUSIVE.** The point estimate is +0.0217, meaning the frozen
shape left MACE marginally worse than re-levelling alone, but the 95% interval runs from
-0.1307 to +0.1645 and comfortably spans zero.

**This was the predicted outcome.** D4 and the addendum to `analysis/32` recorded power of
0.221 at full transfer on 110 pairs, computed before the run. At that power an inconclusive
interval is the most likely result whether or not the tilt transfers. The interval is the
result; it is not evidence that the correction fails.

### Three things worth stating plainly

**The blind tilt is about half the frozen tilt.** -0.3376 here against -0.6992 on Gasperini.
Not statistically distinguishable (p=0.231), but the point estimate suggests these screens
shrink with distance less steeply than the fitting set does. That is the pre-registered
alternative — tilt partly lab-specific rather than purely architectural — not a failure.

**The best-scoring variant has no distance term at all.** The flat global-mean offset gives
MACE 1.7740, better than both distance corrections, and pulls the median ratio to 1.079, near
perfect centring. Design B over-corrects to a median ratio of 1.434: corrected predictions
now 43% too large. On this evidence most of the recoverable error is a constant undershoot,
not a distance-dependent one.

**Every correction beats raw.** Raw MACE 1.8951 with a median ratio of 0.557 — predictions
roughly 56% of measured. The magnitude error is real and large; what is in doubt is whether
its distance dependence transfers.

---

## 4. EXPLORATORY — flip count

**Not pre-specified.** Run after seeing the registered result, at the user's request, to ask
what the magnitude error costs in practice. It is a discovery, not a test, and must be
reported as one. No p-values are attached and none should be.

A pair is "missed" when the model reports an effect below a decision threshold while the lab
measured one at or above it.

### The underlying error, before any correction

| Threshold | Missed | Of 101 |
|---|---|---|
| 5% | 30 | 30% |
| 10% | 30 | 30% |
| 25% | 24 | 24% |

**About 30% of genuine regulatory effects are reported as negligible by the raw model.**

### What each correction recovers, at the 10% threshold

| Correction | Promoted | Genuinely real | Spurious | Wrongly demoted |
|---|---|---|---|---|
| Flat offset (global-mean) | 11 | **11** | **0** | 0 |
| B: tilt + target level | 15 | 13 | 2 | 0 |
| A: height + tilt (frozen) | 11 | 9 | 2 | 1 |

The flat offset is clean at this threshold: eleven recoveries, no false promotions. At a 25%
threshold all three degrade badly (7 to 10 spurious each), so 10% is the defensible operating
point. Note that even the best correction recovers 11 of 30 — the majority of missed pairs
stay missed.

### The misses are NOT concentrated at distance

| Range | Pairs | Missed at 10% | Rate |
|---|---|---|---|
| Beyond 70 kb | 29 | 8 | 28% |
| Within 70 kb | 72 | 22 | 31% |

Essentially identical. This is consistent with the shallower blind tilt and with the flat
offset outperforming both distance corrections.

**This corrects a claim made repeatedly in discussion but never in the declaration** — that
the model is systematically wrong about *distal* regulatory variants and that this is where
the error matters most. That framing was extrapolated from the Gasperini fit, where the
distance dependence is strong and measured. It is not supported by this blind set. The
defensible statement is that the model undershoots magnitude pervasively, at roughly 30% of
real effects, across the distance range tested.

The declaration never asserted distal concentration, so nothing registered is affected. The
correction is recorded here because the claim was made aloud and in drafts, and because any
external material that repeats it would not survive a reader who checks.

---

## 5. Status of the hypotheses after this arm

| | Status |
|---|---|
| **H1** — shrinkage grows with distance | Stands on Gasperini (slope -0.699) and Morris. Not tested here; this arm is H2. |
| **H2** — the correction transfers | **Inconclusive.** dMACE +0.0217, 95% [-0.1307,+0.1645], at 0.221 power. |
| **H3** — ranking preserved | Supported. Per-screen Pearson 0.57 to 0.63, Spearman up to 0.77. |
| **H4** | Retired before the run. |

---

## 6. What this arm does not establish

It is one model family of five. Borzoi, Cerberus, Enformer and NTv3 are unrun, and whether
the flat-offset pattern holds across architectures is open — that is the question the
remaining arms now exist to answer.

At 101 scored pairs and 59 gene clusters the study measures the transfer effect with an
interval; it is not powered to reject a null. Any further framing of this work as hypothesis
testing at this sample size overstates what the design can do.

All four cell lines are cancer-derived or immortalised. WTC11, the only stem-cell line, is
absent for lack of model support. The claim is bounded to transformed human cell lines.
