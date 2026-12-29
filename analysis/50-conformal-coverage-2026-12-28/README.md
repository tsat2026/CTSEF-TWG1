# Conformal coverage analysis — 28 Dec 2026

**STATUS: EXPLORATORY. NOT VERIFIED. DO NOT CITE AS A FINDING.**

Post-hoc analysis of the already-spent blind set (tag `1.4.0`, run 27 Dec 2026).
This is not a new blind test. The seal was already broken and the registered
result already recorded before any of this was run.

## What was run

| Script | What it does |
|---|---|
| `step1.py` | Count reconciliation, admissibility check, split-conformal coverage within the blind set (the control), and transfer coverage calibrated on Gasperini |
| `step3.py` | Covariate-shift diagnostic (distance only), distance-stratified coverage, well-powered-screen subset, the Reilly rows |
| `step4.py` | Coverage stratified by size of the measured effect, the full miss list, Reilly-vs-effect-size separation, globin pairs |

`RESULTS-2026-12-28.txt` is the full console output of all three, in order.

Run with: `python3 -I step1.py <repo-root>` etc. CPU only, no GPU, no API calls,
seconds per script. Requires numpy, pandas, scikit-learn.

## Constants as run

```
ALPHA = 0.10
SEED  = 20261229                      # the single reported split
stability loop seeds = range(200)
conformal level = ceil((n+1)*(1-ALPHA))/n, np.quantile(..., method="higher")
exclusions, in order: gene_name != "PTGER4"
                      then sign(y_delta) == sign(pred_delta)
                      then dropna on y_delta, pred_delta, enh_dist
effect-size bands = [0, .1, .2, .4, .6, 10]   <-- POST-HOC
shift features = ["enh_dist"] only
```

## What came back

- Count reconciliation matches the declaration exactly: 111 on disk -> 110
  registered -> 9 wrong-sign dropped -> 101 scored.
- Control (calibrate on half the blind set, test on the other half):
  coverage 0.9020 (46/51). Over 200 splits: mean 0.9236, 95% [0.8039, 1.0000].
- Transfer (calibrate on 386 Gasperini pairs, test on all 101):
  coverage 0.8515 (86/101).
- Distance does not explain the gap: shift classifier AUC 0.3287, effective
  sample size after weighting 385.9 of 386, reweighted coverage 0.8317.
- Coverage falls with the size of the measured effect:
  0-10% 0.938 (n=16) | 10-20% 0.920 (n=25) | 20-40% 0.951 (n=41) |
  40-60% 0.615 (n=13) | >60% 0.167 (n=6).
- Median predicted/measured ratio 0.557 across all 101.
- Reilly HBG1 and HBG2 (fetal haemoglobin) measured 0.691 and 0.608,
  predicted 0.021 and 0.006. Both outside the interval. HBD in K562 is
  predicted accurately and falls inside.

## Why this is not yet a finding

1. Code written 28 Dec, one clean run, nobody has reviewed it.
2. The effect-size bands were chosen after seeing the result. Exploratory.
3. No confidence interval on any stratified coverage figure. Needs a
   gene-clustered bootstrap (the gene is the declaration's bootstrap unit).
4. 13 pairs in the 40-60% band, 6 above 60%. One mislabelled row moves these
   several points.
5. The shift diagnostic tested `enh_dist` only, so "not covariate shift"
   currently means "not distance-driven".
6. Possible arithmetic artifact: symmetric +/- qhat intervals may misbehave at
   large y_delta. Check on a log or logit scale.
7. `y_delta` assumed measured and `pred_delta` assumed predicted, from column
   naming rather than documentation.
8. Reilly screen design unverified — was the globin locus deliberately targeted?

A deviations-log entry is owed for this analysis and has not yet been written.
