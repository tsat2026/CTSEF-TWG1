# 26 — Curated vs built pair counts: reconciliation, and the overlap check

**Written:** 2026-12-20 (later session)
**Status:** factual record. No decisions are made in this file.
**Scope:** closes two items that were previously logged as open — "curated vs built counts
UNRECONCILED" and "check overlap so no pair is double-counted".

---

## 1. The question

A previous session recorded a discrepancy between the pair counts in the curated
ENCODE-rE2G benchmark and the counts in the blind set built by
`MORRIS/make_morris_inputs.py`:

> curated Klann=33 vs built 16, and curated Xie=48 vs built 36. UNRECONCILED.

## 2. Source read

`DATA/CRISPR_comparison/resources/crispr_data/EPCrisprBenchmark_combined_data.heldout_5_cell_types.GRCh38.tsv.gz`
(4,378 rows; 1,918 of them `CellType == "K562"`), as committed in this repo.

Note for the record: a previous session listed these two `.tsv.gz` files as downloaded to a
container directory and NOT committed. They are in fact present in the repo under
`DATA/CRISPR_comparison/resources/crispr_data/` and are not matched by `.gitignore`.

## 3. The filter cascade in `make_morris_inputs.py`

Three filters sit between a row in the benchmark and a row in a built input table:

1. `Dataset == <--dataset-label>` and `CellType == <--cell-type>`
2. `Regulated == True` (flag `--regulated-only`, default TRUE)
3. `enh_dist <= --seq-len // 2` (262,144 bp) and `enh_dist > --min-enh-dist` (990 bp)

## 4. Result — every built count is reproduced exactly

K562 rows only:

| Dataset | rows | Significant | Regulated | + in window | built | match |
|---|---|---|---|---|---|---|
| Xie | 441 | 48 | 42 | 36 | 36 | yes |
| Klann | 33 | 33 | 21 | 16 | 16 | yes |
| Reilly | 8 | 8 | 8 | 8 | 8 | yes |
| K562_DC_TAP | 1252 | 31 | 12 | 9 | 9 | yes |
| Morris | 184 | 51 | 35 | 32 | 32 | yes |

36 + 16 + 8 + 9 = 69, the blind set as built.
The Morris row reproduces `MORRIS/README.md` (184 -> 35 -> 32) independently.

## 5. Where the apparent discrepancy came from

- **"curated Klann = 33" is Klann's total row count, not its significant count.** All 33 Klann
  rows happen to be `Significant`, so the two numbers coincide and the row count was read as a
  significance count.
- The comparison was `Significant` against a set built on `Regulated`. Across K562, 53 pairs are
  `Significant == TRUE` and `Regulated == FALSE`. No pair is `Regulated` without being
  `Significant` — `Regulated` is a strict subset.
- The remaining gap in each row is the window filter.

**There is no discrepancy between the curated benchmark and the built set.** The two counts
answer different questions. This item is closed.

## 6. Overlap check

Pairs keyed as `chrom:chromStart-chromEnd|measuredGeneEnsemblId`:

| Comparison | shared pairs |
|---|---|
| blind 69 (K562: Xie, Klann, Reilly, DC_TAP) vs new 56 (non-K562) | 0 |
| blind 69 vs Morris 32 | 0 |
| new 56 vs Morris 32 | 0 |

Duplicate keys within the 56: 0. No pair is double-counted across sources. This item is closed.

## 7. Consequence for the merged declared test

A previous session recorded the intention to merge the 69 K562 pairs with 103 non-K562 pairs
into one declared test of about 172 pairs.

The 103 is a count of `Significant` rows. The 69 was built on `Regulated` plus the window.
Applying the filters that built the 69 to the non-K562 rows gives:

| Cell type | pairs |
|---|---|
| GM12878 | 15 |
| HCT116 | 20 |
| Jurkat | 7 |
| WTC11 | 14 |
| **Total** | **56** |

So under consistent filters the merged set is **69 + 56 = 125 pairs, not 172**.

Reaching 172 would require relaxing the criterion to `Significant` for both halves, which means
rebuilding the 69. Both options remain open; see `analysis-choices.md` section 8.

## 8. Verification of the non-K562 figures previously recorded

All reproduced exactly from the file: 2,460 non-K562 rows; 103 `Significant`; 95 with
`PowerAtEffectSize25 >= 0.5`; 53 beyond 70 kb; `ValidConnection` TRUE for all; per-cell-type
significant counts 21 / 40 / 7 / 35 and median distances 45 / 142 / 27 / 59 kb for
GM12878 / HCT116 / Jurkat / WTC11.

Not previously recorded: of those 2,460 rows, **72 are `Regulated`**, against 103 `Significant`.

---

## 9. Added 2026-12-24 — the Reilly row, and git tracking

**The 8 Reilly rows in section 4 are ENCSR455UGU**, the held-out set named in the submitted
plan. Confirmed from Reilly et al. 2021, *Nature Genetics*, doi 10.1038/s41588-021-00900-4,
PMID 34326544, whose data-availability statement gives ENCODE accession ENCSR455UGU for that
screen. See `analysis/29-model-comparison-and-pair-inclusion-V1.md` section 4.

The submitted plan describes that set as 141 pairs. The curated benchmark carries 8 of them,
after the benchmark's own curation and this repository's filter cascade. The reduction from 141
to 8 is the benchmark's curation, not a loss in this project. All 8 are flagged low-power.

**Git tracking, now settled.** Section 2 recorded that the two `.tsv.gz` are present in the repo
and not matched by `.gitignore`, but did not confirm they are tracked. Both are tracked:
`.git/index` was parsed directly on 2026-12-24 and holds 225 entries including

```
DATA/CRISPR_comparison/resources/crispr_data/EPCrisprBenchmark_combined_data.heldout_5_cell_types.GRCh38.tsv.gz
DATA/CRISPR_comparison/resources/crispr_data/EPCrisprBenchmark_combined_data.training_K562.GRCh38.tsv.gz
```

`.gitattributes` also carries a deliberate `DATA/** -text` rule to keep upstream data
byte-for-byte. The benchmark is reproducible from a clean clone. This item is closed.
