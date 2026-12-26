# BLIND — held-out input tables, no model run

Input tables for the held-out screens. **No model has been run on any pairs in this directory.**

## Contents — 124 pairs, all eight screens

| Directory | Cell type | Screen | Pairs | Low-power | >70 kb |
|---|---|---|---|---|---|
| `inputs_Xie/` | K562 | Xie et al. 2019 | 36 | 2 | 9 |
| `inputs_Klann/` | K562 | Klann et al. 2021 | 16 | 11 | 5 |
| `inputs_Reilly/` | K562 | Reilly et al. 2021 | 8 | 8 | 1 |
| `inputs_K562_DC_TAP/` | K562 | Ray et al. 2025 | 9 | 1 | 3 |
| `inputs_GM12878/` | GM12878 | Nasser et al. 2021 | 14 | 0 | 1 |
| `inputs_HCT116/` | HCT116 | Guckelberger et al. 2024 | 20 | 0 | 12 |
| `inputs_Jurkat/` | Jurkat | Nasser et al. 2021 | 7 | 0 | 2 |
| `inputs_WTC11/` | WTC11 | Ray et al. 2025 | 14 | 0 | 1 |
| **Total** | | | **124** | **22** | **34** |

71 distinct genes, 116 distinct elements. Built 2026-12-20 from
`DATA/CRISPR_comparison/resources/crispr_data/EPCrisprBenchmark_combined_data.heldout_5_cell_types.GRCh38.tsv.gz`
by `MORRIS/make_morris_inputs.py`, unmodified, all flags at default except `--dataset-label`,
`--cell-type` and `--out-dir`. Exact flags and SHA-256 hashes are in each `MANIFEST.json`.

Morris (K562, 32 pairs) is **not** here. It lives in `MORRIS/inputs/` and is no longer blind —
AlphaGenome 2 was run on it on 2026-12-18 and H1 on 2026-12-20.

### Changed 2026-12-24 — PTGER4 dropped, 125 becomes 124

The set was built with 125 pairs. One GM12878 pair, on gene PTGER4, is malformed and is dropped:
`chromStart == chromEnd == 40490507`, an element length of **0 bp**, and
`PowerAtEffectSize25 == 0.0`, sourced from `Nasser et al., 2021 from Tewhey et al., 2016` — an
MPRA study, not a CRISPRi screen. A zero-length element is a coordinate, not a region, so there
is nothing for a sequence model to perturb.

PTGER4 was also GM12878's only low-power flag and one of its two pairs beyond 70 kb, so the
GM12878 row above falls to 14 pairs, 0 low-power, 1 beyond 70 kb, 6 genes, 14 elements.

The `Morris_pairs_hg38.csv` in `inputs_GM12878/` has **not** been rewritten: the input tables are
left exactly as the unmodified script produced them, and the exclusion is recorded here and in
`analysis/27-heldout-56-build-V1.md` section 6.1 rather than applied by editing a build product.
Any analysis must apply the exclusion itself.

## Filenames

Every directory contains `Morris_pairs_hg38.csv`, `Morris_gene_tss_hg38.csv`,
`Morris_gene_exons_hg38.csv` and `MANIFEST.json`. The `Morris_` prefix is **not** meaningful —
`MORRIS/make_morris_inputs.py` hardcodes those output names regardless of `--dataset-label`.
The screen is carried by the directory name and recorded in each `MANIFEST.json` under `args`.
The script was deliberately not patched, so all pairs are products of one script version.

## Open, not decided

1. **Inclusion criterion.** Built on `Regulated == TRUE`, giving 124. A criterion of
   `Significant == TRUE` would give about 172 and require a full rebuild.
2. **Low-power pairs.** 22 are flagged. Excluding them leaves 102 and removes the Reilly
   screen in full — which, see item 3, is the registered held-out set.
3. **ENCSR455UGU — resolved 2026-12-24.** It is Reilly et al. 2021 (*Nature Genetics*,
   doi 10.1038/s41588-021-00900-4, PMID 34326544), whose data-availability statement gives that
   accession. The registered held-out set is therefore already here, as `inputs_Reilly/`. What
   remains open is item 2, because all 8 of its pairs are low-power.
4. **Bootstrap unit.** No single resampling unit fits all eight screens. 116 elements against
   71 genes; HCT116 is 20 pairs, 20 elements, 3 genes.
5. **Which models are in scope.** Five families are on disk — AlphaGenome, Borzoi, Cerberus,
   Enformer, NTv3 — not two.
6. **Provenance.** 14 of the 14 remaining GM12878 pairs carry `Nasser et al., 2021 from` with
   the upstream study absent. Jurkat, HCT116 and WTC11 are clean.

See `analysis/26-count-reconciliation-V1.md`, `analysis/27-heldout-56-build-V1.md`,
`analysis/28-blind-69-rebuild-V1.md`, `analysis/29-model-comparison-and-pair-inclusion-V1.md`,
and `analysis/analysis-choices.md` section 8.
