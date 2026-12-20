# BLIND — held-out input tables, no model run

Input tables for the held-out screens. **No model has been run on any pairs in this directory.**

## Contents

| Directory | Cell type | Pairs | Built |
|---|---|---|---|
| `inputs_GM12878/` | GM12878 | 15 | 2026-12-20 |
| `inputs_HCT116/` | HCT116 | 20 | 2026-12-20 |
| `inputs_Jurkat/` | Jurkat | 7 | 2026-12-20 |
| `inputs_WTC11/` | WTC11 | 14 | 2026-12-20 |

Total 56 pairs, 24 distinct genes, 54 distinct elements.

The 69 K562 pairs (Xie 36, Klann 16, Reilly 8, K562_DC_TAP 9) are **not yet in this
directory**; they were built in an earlier session whose working files were not committed and
have since been lost. They are rebuildable from the same script and benchmark file.

## Filenames

Every directory contains `Morris_pairs_hg38.csv`, `Morris_gene_tss_hg38.csv`,
`Morris_gene_exons_hg38.csv` and `MANIFEST.json`. The `Morris_` prefix is **not** meaningful
here — `MORRIS/make_morris_inputs.py` hardcodes those output names regardless of
`--dataset-label`. The cell type is carried by the directory name and recorded in each
`MANIFEST.json` under `args`.

## Open, not decided

1. **Inclusion criterion.** These 56 were built on `Regulated == TRUE`, matching how the 69
   were built. Merged that way the declared test is 125 pairs. A criterion of
   `Significant == TRUE` would give about 172 but requires rebuilding the 69.
2. **Bootstrap unit.** See `analysis/27-heldout-56-build-V1.md` section 3.
3. **Whether Borzoi is in scope** alongside AlphaGenome 2.

See `analysis/26-count-reconciliation-V1.md` and `analysis/27-heldout-56-build-V1.md`.
