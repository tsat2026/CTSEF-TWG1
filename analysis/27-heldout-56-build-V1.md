# 27 — Build of the 56 non-K562 held-out pairs, and their clustering structure

**Written:** 2026-12-20 (later session)
**Status:** factual record. No decisions are made in this file.
**Inputs built to:** `BLIND/inputs_GM12878/`, `BLIND/inputs_HCT116/`, `BLIND/inputs_Jurkat/`,
`BLIND/inputs_WTC11/`

---

## 1. What was run

`MORRIS/make_morris_inputs.py`, unmodified, four times, with all defaults except
`--dataset-label`, `--cell-type` and `--out-dir`:

| Cell type | `--dataset-label` | `--cell-type` |
|---|---|---|
| GM12878 | `Nasser2021` | `GM12878` |
| HCT116 | `HCT116` | `HCT116` |
| Jurkat | `Nasser2021` | `Jurkat` |
| WTC11 | `WTC11_DC_TAP` | `WTC11` |

GM12878 and Jurkat share the `Nasser2021` dataset label and are separated by `--cell-type`.

Benchmark: `DATA/CRISPR_comparison/resources/crispr_data/EPCrisprBenchmark_combined_data.heldout_5_cell_types.GRCh38.tsv.gz`
Gene bounds: `DATA/CRISPR_comparison/resources/genome_annotations/CollapsedGeneBounds.hg38.bed`
Defaults in force: `--regulated-only true`, `--seq-len 524288`, `--min-enh-dist 990`,
`--low-power-col PowerAtEffectSize25`, `--low-power-threshold 0.5`, `--tss-source collapsed`,
`--exon-source ensembl`. Exact flags and SHA-256 hashes are in each `MANIFEST.json`.

The script hardcodes the output filenames `Morris_pairs_hg38.csv`, `Morris_gene_tss_hg38.csv`
and `Morris_gene_exons_hg38.csv` regardless of `--dataset-label`. Each cell type therefore has
its own `--out-dir`. The script was **not** patched, so that the 69 and the 56 remain products
of the same script version.

## 2. Counts from the four MANIFESTs

| Cell type | rows for label+celltype | after `Regulated` | dropped out of window | kept | low-power flagged | exon fetch failures |
|---|---|---|---|---|---|---|
| GM12878 | 68 | 16 | 1 | 15 | 1 | 0 |
| HCT116 | 396 | 34 | 14 | 20 | 0 | 0 |
| Jurkat | 75 | 7 | 0 | 7 | 0 | 0 |
| WTC11 | 1921 | 15 | 1 | 14 | 0 | 0 |
| **Total** | | | | **56** | 1 | 0 |

`max_dist_mismatch_vs_benchmark_bp` is 2 bp in all four, i.e. the recomputed distances agree
with the benchmark's own `distanceToTSS`.

Pairs whose Collapsed and Ensembl TSS differ by more than 1 kb: GM12878 3, HCT116 18,
Jurkat 2, WTC11 3. HCT116 is the outlier here — 18 of its 20 pairs. No model has been run on
either TSS convention for these pairs.

## 3. Clustering structure

| Cell type | pairs | unique genes | unique elements | pairs per gene |
|---|---|---|---|---|
| GM12878 | 15 | 7 | 15 | PPIF 6, ICOSLG 3, ETS1 2, CD83 1, BLK 1, ITGAL 1, PTGER4 1 |
| HCT116 | 20 | 3 | 20 | SSFA2 10, FAM3C 8, CCND1 2 |
| Jurkat | 7 | 5 | 6 | PFKFB3 2, SEPHS2 2, IL6ST 1, ITGAL 1, PPIF 1 |
| WTC11 | 14 | 11 | 13 | SLC2A3 2, PCBP1 2, PRSS8 2, and 8 genes with 1 each |
| **Total** | **56** | **24 distinct** | 54 | |

ITGAL and PPIF each appear in two cell types, so the 56 pairs span 24 distinct genes rather
than the 26 obtained by summing the per-cell-type counts.

**This is the inverse of the Morris structure.** In `MORRIS/inputs/`, 26 elements serve 32
genes, and `MORRIS/README.md` records "Resample by `element_id`". In the 56, there are 54
elements for 56 pairs — an element-level resample is very nearly a pair-level resample — while
the genes are shared: HCT116's 20 pairs measure 3 genes, 18 of them two genes.

Stated plainly as a fact about the data, not as a recommendation: a resampling unit of
`element_id` treats HCT116's 20 pairs as 20 units; a resampling unit of gene treats them as 3.
`analysis-choices.md` section 6 item 5 offers "by pair or by enhancer" as the open options for
the bootstrap unit. Neither option corresponds to the clustering present in these 56 pairs.

## 4. Distances

| Cell type | n | median | min | max | beyond 70 kb |
|---|---|---|---|---|---|
| GM12878 | 15 | 31 kb | 2 kb | 189 kb | 2 |
| HCT116 | 20 | 93 kb | 1 kb | 151 kb | 12 |
| Jurkat | 7 | 27 kb | 13 kb | 154 kb | 2 |
| WTC11 | 14 | 9 kb | 1 kb | 245 kb | 1 |

For the record: a previous session described HCT116 as "40 sig, 29 >70kb, median 142 kb — the
prize". Those figures are from the `Significant` set with no window filter. Under the filters
that built the 69, HCT116 is 20 pairs, 12 beyond 70 kb, median 93 kb, across 3 genes. HCT116
remains the cell type with the most distant pairs of the four.

## 5. What has NOT been done

- No model has been run on any of these 56 pairs. No predictions exist for them.
- The `inputs_alt_ensembl_tss` sensitivity variant was not built for these four cell types.
- `tools/check_morris.py` has not been run against these input directories.

---

## 6. Added 2026-12-24 — PTGER4 is dropped, and the provenance of these 56

### 6.1 PTGER4 — 56 becomes 55, and the blind set 125 becomes 124

The single GM12878 pair on gene PTGER4 is malformed and is dropped. Verified directly from the
committed benchmark on 2026-12-24:

| Field | Value |
|---|---|
| `chrom`, `chromStart`, `chromEnd` | chr5, 40490507, 40490507 |
| Element length | **0 bp** |
| `PowerAtEffectSize25` | **0.0** |
| `distanceToTSS` | 189,421 |
| `Reference` | `Nasser et al., 2021 from Tewhey et al., 2016` |

A zero-length element is a coordinate, not a region: there is nothing for a sequence model to
perturb. Its upstream source is an MPRA study rather than a CRISPRi screen.

The other 14 GM12878 pairs are structurally ordinary — element lengths 500–1649 bp, every one
with `PowerAtEffectSize25 == 1.0`. PTGER4 is also the single low-power flag recorded for GM12878
in section 2, so the drop removes it.

Revised counts: GM12878 **14**, the non-K562 set **55**, the blind set **124 pairs with 22
low-power**. The clustering table in section 3 loses its `PTGER4 1` entry, leaving GM12878 at 6
genes and 14 elements.

### 6.2 Provenance of the four screens

Verified from the committed benchmark on 2026-12-24, over all rows of each cell type:

| Cell type | Rows | `Reference` ending in a bare "from" | Provenance |
|---|---|---|---|
| GM12878 | 68 | **66** | incomplete — upstream study absent |
| HCT116 | — | 0 | `Guckelberger et al., 2024` |
| Jurkat | 75 | **0** | `Nasser et al., 2021` |
| WTC11 | — | 0 | `Ray et al., 2025` |

66 of the 68 GM12878 rows read `Nasser et al., 2021 from` with nothing after "from"; the other
two name Tewhey et al. 2016 and Mumbach et al. 2017. Of the 15 GM12878 pairs built here, 14
carry the incomplete string, so after the PTGER4 drop **all 14 remaining GM12878 pairs are
provenance-incomplete**.

For the record, correcting a handoff note of the same date: **Jurkat does not share this gap.**
All 75 Jurkat rows carry a complete `Nasser et al., 2021` citation. The affected count is 14
pairs in GM12878, not 22 across GM12878 and Jurkat.

Whether those 14 are primary, secondary or a footnote is not decided here. See
`analysis-choices.md` section 8.11.
