# BLIND — held-out input tables, no model run

Input tables for the held-out screens. **No model has been run on any pairs in this directory.**

## Contents — 125 pairs, all eight screens

| Directory | Cell type | Screen | Pairs | Low-power | >70 kb |
|---|---|---|---|---|---|
| `inputs_Xie/` | K562 | Xie et al. 2019 | 36 | 2 | 9 |
| `inputs_Klann/` | K562 | Klann et al. 2021 | 16 | 11 | 5 |
| `inputs_Reilly/` | K562 | Reilly et al. 2021 | 8 | 8 | 1 |
| `inputs_K562_DC_TAP/` | K562 | Ray et al. 2025 | 9 | 1 | 3 |
| `inputs_GM12878/` | GM12878 | Nasser et al. 2021 | 15 | 1 | 2 |
| `inputs_HCT116/` | HCT116 | Guckelberger et al. 2024 | 20 | 0 | 12 |
| `inputs_Jurkat/` | Jurkat | Nasser et al. 2021 | 7 | 0 | 2 |
| `inputs_WTC11/` | WTC11 | Ray et al. 2025 | 14 | 0 | 1 |
| **Total** | | | **125** | **23** | **35** |

72 distinct genes, 117 distinct elements. Built 2026-12-20 from
`DATA/CRISPR_comparison/resources/crispr_data/EPCrisprBenchmark_combined_data.heldout_5_cell_types.GRCh38.tsv.gz`
by `MORRIS/make_morris_inputs.py`, unmodified, all flags at default except `--dataset-label`,
`--cell-type` and `--out-dir`. Exact flags and SHA-256 hashes are in each `MANIFEST.json`.

Morris (K562, 32 pairs) is **not** here. It lives in `MORRIS/inputs/` and is no longer blind —
AlphaGenome 2 was run on it on 2026-12-18 and H1 on 2026-12-20.

## Filenames

Every directory contains `Morris_pairs_hg38.csv`, `Morris_gene_tss_hg38.csv`,
`Morris_gene_exons_hg38.csv` and `MANIFEST.json`. The `Morris_` prefix is **not** meaningful —
`MORRIS/make_morris_inputs.py` hardcodes those output names regardless of `--dataset-label`.
The screen is carried by the directory name and recorded in each `MANIFEST.json` under `args`.
The script was deliberately not patched, so all 125 pairs are products of one script version.

## Open, not decided

1. **Inclusion criterion.** Built on `Regulated == TRUE`, giving 125. A criterion of
   `Significant == TRUE` would give about 172 and require a full rebuild.
2. **Low-power pairs.** 23 are flagged. Excluding them leaves 102 and removes the Reilly
   screen in full.
3. **ENCSR455UGU.** The registered held-out set from the submitted plan. Possibly the Reilly 8;
   unconfirmed.
4. **Bootstrap unit.** No single resampling unit fits all eight screens.
5. **Whether Borzoi is in scope** alongside AlphaGenome 2.

See `analysis/26-count-reconciliation-V1.md`, `analysis/27-heldout-56-build-V1.md`,
`analysis/28-blind-69-rebuild-V1.md`, and `analysis/analysis-choices.md` section 8.
