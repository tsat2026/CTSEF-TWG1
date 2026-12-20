# 28 — Rebuild of the 69 K562 held-out pairs, and the complete 125-pair blind set

**Written:** 2026-12-20 (later session)
**Status:** factual record. No decisions are made in this file.
**Inputs built to:** `BLIND/inputs_Xie/`, `BLIND/inputs_Klann/`, `BLIND/inputs_Reilly/`,
`BLIND/inputs_K562_DC_TAP/`

---

## 1. Why a rebuild

The 69 K562 pairs were built in an earlier session on 2026-12-20 and were never committed.
That session's working directory no longer exists. The input tables were lost.

They were rebuilt here from the committed benchmark file using the same unmodified script,
so the full blind set now exists in the repository and a clean clone can reproduce it.

## 2. What was run

`MORRIS/make_morris_inputs.py`, unmodified, four times, `--cell-type K562` throughout, all
other flags at default — the same invocation pattern as `analysis/27-heldout-56-build-V1.md`.

| `--dataset-label` | rows | after `Regulated` | dropped out of window | kept | expected | match |
|---|---|---|---|---|---|---|
| `Xie` | 441 | 42 | 6 | 36 | 36 | yes |
| `Klann` | 33 | 21 | 5 | 16 | 16 | yes |
| `Reilly` | 8 | 8 | 0 | 8 | 8 | yes |
| `K562_DC_TAP` | 1252 | 12 | 3 | 9 | 9 | yes |

36 + 16 + 8 + 9 = 69. Every count reproduces the lost build and the independent prediction in
`analysis/26-count-reconciliation-V1.md`. Zero exon-fetch failures; zero missing gene bounds;
`max_dist_mismatch_vs_benchmark_bp` is 2 bp in all four.

## 3. The complete blind set as it now stands

| Set | Half | Pairs | Genes | Elements | Low-power flagged | Beyond 70 kb |
|---|---|---|---|---|---|---|
| Xie | K562 | 36 | 21 | 31 | 2 | 9 |
| Klann | K562 | 16 | 15 | 15 | 11 | 5 |
| Reilly | K562 | 8 | 6 | 8 | 8 | 1 |
| K562_DC_TAP | K562 | 9 | 8 | 9 | 1 | 3 |
| GM12878 | non-K562 | 15 | 7 | 15 | 1 | 2 |
| HCT116 | non-K562 | 20 | 3 | 20 | 0 | 12 |
| Jurkat | non-K562 | 7 | 5 | 6 | 0 | 2 |
| WTC11 | non-K562 | 14 | 11 | 13 | 0 | 1 |
| **Total** | | **125** | **72 distinct** | **117 distinct** | **23** | **35** |

Low-power is `PowerAtEffectSize25 < 0.5`, flagged and not dropped by the script.

The K562 half has 22 low-power pairs and 47 without them, reproducing the figures recorded in
the earlier handoff note exactly.

## 4. Low-power concentration

The 23 low-power pairs are not spread evenly:

- **Reilly: 8 of 8.** Every pair in this screen is low-power.
- **Klann: 11 of 16.**
- Xie 2 of 36, K562_DC_TAP 1 of 9, GM12878 1 of 15, and none in HCT116, Jurkat or WTC11.

`analysis-choices.md` section 6 item 3 lists "low-power pairs — included or excluded" as an
open choice. Recorded here as a fact, with no choice made: **excluding low-power pairs removes
the Reilly screen entirely** and leaves 102 pairs (47 K562, 55 non-K562) with 28 beyond 70 kb.

This interacts with the ENCSR455UGU question in `analysis-choices.md` section 8.7. If the
registered held-out set corresponds to the Reilly rows, then excluding low-power pairs would
remove it from the analysis altogether. That correspondence is **not verified** — see that
section.

## 5. Clustering across the whole set

117 distinct elements and 72 distinct genes across 125 pairs. The two halves cluster
differently and in opposite directions:

- Morris (not in this set, seen already): 26 elements serving 32 genes — element-clustered.
- Xie: 36 pairs, 31 elements, 21 genes — mildly gene-clustered.
- HCT116: 20 pairs, 20 elements, 3 genes — strongly gene-clustered.
- Klann, Reilly, K562_DC_TAP, WTC11: elements and genes near one-to-one.

No single resampling unit matches all eight screens.

## 6. What has NOT been done

- No model has been run on any of the 125 pairs. No predictions exist.
- `inputs_alt_ensembl_tss` variants were not built for any of the eight.
- `tools/check_morris.py` has not been run against any of these directories.
