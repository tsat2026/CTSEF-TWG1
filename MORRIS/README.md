# MORRIS: held-out screen inputs for H2 (Morris et al. 2023, STING-seq, K562)

Built 2026-12-07. No model has been run on these pairs. The Borzoi run is gated on Sathya's approval.

## Files
| File | What it is |
|---|---|
| `make_morris_inputs.py` | Builds the input tables from the CRISPR_comparison held-out benchmark. All settings are flags. |
| `morris_dataset.py` | `MorrisDataset(GasperiniDataset)`. Replaces only data loading; windowing, shuffles and seeds are the repo's. |
| `test_morris_borzoi.py` | Generated from the repo's `test_gasperini_borzoi.py` (commit 3628b604). Differences: dataset class, defaults, `--limit`, `--exclude_low_power`. |
| `tools/gen_runner.py` | Regenerates `test_morris_borzoi.py` from the repo script. It fails if any expected line is missing. |
| `tools/check_morris.py` | CPU checks of the loader and inputs. Needs no genome and no GPU. |
| `inputs/` | **Default inputs.** TSS from `CollapsedGeneBounds.hg38.bed` (the benchmark's own TSS). |
| `inputs_alt_ensembl_tss/` | The same pairs, with TSS from Ensembl gene start/end (the Gasperini biomart convention). Use this for a sensitivity check. |

## Selection
These are Morris pairs from `EPCrisprBenchmark_combined_data.heldout_5_cell_types.GRCh38.tsv.gz`, filtered as follows:
- `Dataset == "Morris"`, `CellType == "K562"`: 184 pairs
- `Regulated == TRUE`: 35 pairs
- Enhancer within Borzoi's half-window (262,144 bp): 32 pairs

The three dropped pairs are HSP90AA1, PCBP2 and DENR (465–940 kb from the TSS).

## Conventions
- Effect: `Diff_expression_test_fold_change = 1 + EffectSize`. The runner scores `y_delta = 1 - fold_change`, which is positive for a knockdown.
- Exons: Ensembl REST `/overlap/id?feature=exon`, the same call the repo uses. 10 of the 32 genes pick up a few exons from an overlapping neighbour gene (16 of 1,428 exon rows). Gasperini's table has the same behaviour (84 of 331 genes).

## Flags carried into the analysis
- **Shared elements:** 26 distinct elements serve 32 genes, so the pairs are not independent. Resample by `element_id`.
- **Low power:** 7 pairs have `PowerAtEffectSize25` below 0.5. These are flagged, not dropped. Their measured effects may be inflated (winner's curse).
- **Elements longer than `--enhancer_bp 2000`:** EGFL7 (2,743 bp) and B3GNT2 (2,082 bp). Only the central 2 kb is shuffled.
- **TSS source:** for 11 of the 32 pairs, the Collapsed and Ensembl TSS positions differ by more than 1 kb (largest: PIK3CB, 76 kb; SLC43A3, 30 kb; EXOC6, 22 kb).
- **Gene renamed:** WDR61 is now SKIC8 in Ensembl. The Ensembl ID is unchanged.

## Run (after approval)
```
cd <...>\CTSEFProject\DATA\seq2func_crispri_eval
set PYTHONPATH=%CD%;%CD%\..\..\MORRIS
python ..\..\MORRIS\test_morris_borzoi.py --data_path ..\..\MORRIS\inputs\ --exon_csv ..\..\MORRIS\inputs\Morris_gene_exons_hg38.csv --save_path ..\..\MORRIS\results\test_Morris_borzoi\ --use_flashzoi --N 50 --shuffle_batch_size 2 --device cuda --limit 2
```
Remove `--limit 2` for the full run.
