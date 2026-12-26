# 29 — Five model families on disk, the pair-inclusion dimension, and four corrections

**Written:** 2026-12-24
**Status:** factual record. No decisions are made in this file.
**Scope:** writes into the repository five findings made on 2026-12-20 that were recorded only
in a handoff note, adds one finding new on 2026-12-24, and corrects three statements carried in
earlier notes. Section 9 separates what was verified in this session from what was carried
forward unverified.

---

## 1. New on 2026-12-24 — there are five model families on disk, not two

Earlier notes describe the repository as holding AlphaGenome 2 and Borzoi predictions. It holds
**five model families**, for both Gasperini and Fulco, all under
`DATA/seq2func_crispri_eval/results/` and all git-tracked.

| Model family | Variant files | Gasperini rows | Carries `enh_dist`, `y_delta`, `pred_delta` |
|---|---|---|---|
| AlphaGenome | 3 (`base`, `AlphaGenome2_api`, `AlphaGenome2_api_with_imputed`) | 438 | yes |
| Borzoi (flashzoi) | 10 (`rna` and `rna_tss`, each `base` / `rep1` / `rep2` / `rep3` / `ensemble`) | 417 | yes |
| Cerberus | 4 (`rna`, `rna_allk562`, `tss_rna`, `tss_rna_allk562`) | 427 | yes |
| Enformer | 1 (`base`) | 352 | yes |
| NTv3 | 2 (`650M_post_rna`, `tracks_1mb_rna`) | 438 | yes |

Cerberus, Enformer and NTv3 appear in no previous analysis file or handoff note. The fitting
side of a five-model comparison therefore costs no compute at all; only a held-out run needs a
GPU.

Two further facts about these files, both relevant to choices in `analysis-choices.md` section 6:

- **Borzoi carries three replicates and an ensemble** (`rep1`, `rep2`, `rep3`, `ensemble`).
  This is run-to-run variation of the model itself. It is a different and more defensible
  uncertainty handle than `debug_crispri_std / |pred_crispri_mean|`, which is derived from the
  prediction it is meant to describe. Nothing has been computed from the replicates.
- **Several families ship a TSS-anchored variant** beside the gene-body variant (Borzoi
  `rna_tss`, Cerberus `tss_rna`). Section 6 item 4 asks which TSS source is primary. That choice
  can now be exercised within a single model rather than only between TSS tables.

## 2. The model row sets are strictly nested

Keyed on `gene_id` + `enh_loc`, on Gasperini:

```
Enformer (352)  subset of  Borzoi (417)  subset of  Cerberus (427)  subset of  AlphaGenome (438) = NTv3 (438)
```

Common to all five: **352**. Union of all five: **438**. No model predicts a pair that
AlphaGenome does not.

This matters for the pair-inclusion question in section 3. "The pairs both models predict" is
not one set — it is a different set for each model you intersect with, and the nesting means the
choice is a single ordered knob from 438 down to 352 rather than an arbitrary pairing.

## 3. Pair inclusion moves the tilt, and it was never a declared choice

**Carried forward from the handoff note of 2026-12-24; the script that produced these numbers is
lost (see `analysis-choices.md` 8.5) and they were NOT re-computed in this session.**

AlphaGenome 2 on Gasperini:

| Pair set | n | Slope (tilt) |
|---|---|---|
| its own usable pairs | 386 | −0.699 ± 0.120 |
| the pairs Borzoi also predicts | 344 | −0.297 ± 0.114 |

A factor of 2.3, turning on 42 pairs. Those 42 are reported as further away (median 67 kb against
24 kb, Mann-Whitney p = 0.008) and much worse predicted (median ratio 0.19 against 0.93,
p = 5.25e-13). 31 of the 42 are present in the Borzoi file but fail a positive-both filter.

Also carried forward, for the two-model comparison on the 344:

| Screen, matched set | Model | Intercept | Slope | Median ratio |
|---|---|---|---|---|
| Gasperini, 344 | AlphaGenome 2 | +0.863 | −0.297 ± 0.114 | 0.925 |
| Gasperini, 344 | Borzoi | +1.254 | −0.656 ± 0.125 | 0.232 |
| Fulco, 38 | AlphaGenome 2 | — | −1.358 ± 0.268 | — |
| Fulco, 38 | Borzoi | — | −1.735 ± 0.348 | — |

Tilt difference on Gasperini +0.359 ± 0.169, z = 2.12, p = 0.034; per-pair log-ratio correlation
r = +0.61.

**Verified in this session:** AlphaGenome's 438 rows less the 52 wrong-sign pairs recorded in
`analysis-choices.md` section 2 gives exactly the 386 above. The raw row overlap between
AlphaGenome and Borzoi is **417**, not 344; the difference to 344 is a further filter applied by
the lost script, not absence from the Borzoi file. That is consistent with the note that 31 of
the 42 are present but filtered.

**Neither tilt is privileged.** The matched set is selected on the second model succeeding, and
that success is correlated with the outcome being measured. The point of record here is not which
number is right. It is that pair inclusion is a specification dimension that moves the result
more than any of the four dimensions that were varied, and it was not among them.

Consequence for the rewritten `spec_curve.py`: a `--pairs all|common` switch is too coarse. With
five nested models the inclusion knob has at least five settings.

## 4. ENCSR455UGU is Reilly et al. 2021 — CONFIRMED

`analysis-choices.md` 8.7 recorded this correspondence as unconfirmed and instructed that it must
not be asserted until the record was read directly. It is now confirmed, from the publication
rather than from the ENCODE portal:

- Reilly et al. 2021, *Direct characterization of cis-regulatory elements and functional
  dissection of complex genetic associations using HCR–FlowFISH*, **Nature Genetics**,
  doi 10.1038/s41588-021-00900-4, PMID 34326544.
- That paper's data-availability statement states that all raw CRISPRi screening data, MPRA data
  and processed files were uploaded to the ENCODE portal under accession number **ENCSR455UGU**.
- The work is credited to an ENCODE Functional Characterization Center, award UM1HG009435.
- The curated benchmark's `Reference` string for these rows is `Reilly et al., 2021`.

So the held-out set named in the submitted plan was never missing. It is already inside the blind
set as the 8 curated Reilly pairs in `BLIND/inputs_Reilly/`.

Two things temper that, and both are verified from the committed benchmark:

- The ENCODE accession serves raw sequencing files, not pair-level results. Pair-level effects
  live in the paper's supplement. Obtaining the accession would mean reprocessing the screen,
  which would place this project's own analysis choices inside the held-out set.
- **All 8 Reilly pairs are flagged low-power** (`PowerAtEffectSize25 < 0.5`; 8 of 8). Excluding
  low-power pairs therefore deletes the registered held-out set in full. Section 6 item 3 and the
  ENCSR455UGU question are the same question and must be answered together.

A direct read of `encodeproject.org/experiments/ENCSR455UGU/` was attempted again on 2026-12-24
and again returned a client error, retrieving nothing. The confirmation above rests on the
publication, not on the portal.

**Inference, not verified:** the submitted plan specifies "141 pairs at FDR<0.05: the 109
decreases are modelled, the 32 increases reported separately", and 109 + 32 = 141. On that
arithmetic the 32 wrong-sign pairs the plan promises to report separately are ENCSR455UGU's
increases, not Fulco's — Fulco's wrong-sign count is 14 of 63. This has not been checked against
the paper's supplement.

## 5. PTGER4 must be dropped — 125 becomes 124

Verified in this session directly from
`DATA/CRISPR_comparison/resources/crispr_data/EPCrisprBenchmark_combined_data.heldout_5_cell_types.GRCh38.tsv.gz`:

| Field | Value |
|---|---|
| Cell type / gene | GM12878 / PTGER4 |
| `chrom`, `chromStart`, `chromEnd` | chr5, 40490507, 40490507 |
| Element length | **0 bp** |
| `PowerAtEffectSize25` | **0.0** |
| `distanceToTSS` | 189,421 |
| `Reference` | `Nasser et al., 2021 from Tewhey et al., 2016` |

A zero-length element is a single coordinate, not a region, so there is nothing for a sequence
model to perturb. Its upstream source is an MPRA study, a different assay from the CRISPRi
screens that make up the rest of the set.

The other 14 GM12878 pairs are structurally ordinary: element lengths 500–1649 bp, all with
`PowerAtEffectSize25 == 1.0`. An earlier note recording that 22 GM12878 pairs were contaminated
MPRA is wrong; only this one pair is affected.

PTGER4 is also GM12878's single low-power flag, so dropping it takes the set to **124 pairs with
22 low-power**.

## 6. GM12878 provenance gap — and a correction to how it was stated

Verified in this session:

| Cell type | Rows | `Reference` ending in a bare "from" |
|---|---|---|
| GM12878 | 68 | **66** |
| Jurkat | 75 | **0** |

The 66 GM12878 rows read `Nasser et al., 2021 from` with the upstream study absent; the remaining
two name Tewhey et al. 2016 and Mumbach et al. 2017. Within the blind set itself, **14 of the 15
GM12878 pairs** carry the incomplete string (the fifteenth is PTGER4, which names Tewhey), so
after the PTGER4 drop **all 14 remaining GM12878 pairs are provenance-incomplete**.

**Correction.** A handoff note of 2026-12-24 states that Jurkat shares this gap and that 22
non-K562 pairs are affected. That is wrong. Every Jurkat row reads `Nasser et al., 2021`, a
complete citation. HCT116 (`Guckelberger et al., 2024`) and WTC11 (`Ray et al., 2025`) are clean
single-study provenance, as previously recorded. The affected count is **14 of 124**, all in
GM12878, not 22 of 56.

## 7. Two structural facts about the blind set

Both verified in this session by rebuilding the set from the committed benchmark under the filter
cascade in `26-count-reconciliation-V1.md` section 3.

| Screen | Pairs | Low-power | >70 kb | Genes | Elements |
|---|---|---|---|---|---|
| Xie / K562 | 36 | 2 | 9 | 21 | 31 |
| Klann / K562 | 16 | 11 | 5 | 15 | 15 |
| Reilly / K562 | 8 | 8 | 1 | 6 | 8 |
| K562_DC_TAP / K562 | 9 | 1 | 3 | 8 | 9 |
| GM12878 | 15 | 1 | 2 | 7 | 15 |
| HCT116 | 20 | 0 | 12 | 3 | 20 |
| Jurkat | 7 | 0 | 2 | 5 | 6 |
| WTC11 | 14 | 0 | 1 | 11 | 13 |
| **Total** | **125** | **23** | **35** | **72 distinct** | **117** |

Every figure in `BLIND/README.md` is reproduced exactly.

**A. The screens must not be pooled for estimation.** Design B requires a per-screen height, and
the screens sit at different places on the distance axis — WTC11's median distance is 9 kb,
HCT116's is 93 kb (`27-heldout-56-build-V1.md` section 4). A single pooled fit of log-ratio on
log-distance allows height differences between laboratories to present as slope, which is the
quantity being measured. Stated as a fact about the design, not as a recommendation: the
declaration may be pooled; the estimation may not.

**B. The clustering runs by gene, not by element.** 117 elements against 72 genes. HCT116 is the
extreme case: 20 pairs, 20 distinct elements, **3 genes** (SSFA2 10, FAM3C 8, CCND1 2). Morris is
the inverse — 26 elements serving 32 genes — which is why `MORRIS/README.md` records "Resample by
`element_id`". On the blind set an element-level resample is very nearly a pair-level resample,
and it is least conservative in HCT116, the screen carrying the most distance leverage.
`analysis-choices.md` section 6 item 5 offers "by pair or by enhancer"; neither corresponds to
this structure. The gene-level option noted in 8.3 is not yet implemented anywhere.

## 8. Corrections to statements carried in earlier handoff notes

| Statement as carried | Status |
|---|---|
| Repository is at `…\RESEARCH\CTSEF-TWG1` | Wrong path. It is `…\RESEARCH\CTSEF-TWG\CTSEF-TWG1`. |
| The two curated benchmark `.tsv.gz` may not be git-tracked | **Tracked.** Both appear in `.git/index`; 225 files tracked in total. Not matched by `.gitignore`, and `.gitattributes` carries a deliberate `DATA/** -text` rule. |
| Only AlphaGenome 2 and Borzoi predictions are on disk | Wrong. Five families; see section 1. |
| Jurkat shares GM12878's provenance gap; 22 pairs affected | Wrong. Jurkat is clean; 14 pairs affected, all GM12878. See section 6. |
| 22 GM12878 pairs are contaminated MPRA | Wrong. One pair, PTGER4. See section 5. |
| "82% power" | Stale twice over — computed for the slope, a secondary endpoint, and for a sample size no longer in use. The primary MACE endpoint has never been simulated. Must not be rescaled; it must be recomputed with the cluster structure in section 7B. |

## 9. What was verified in this session, and what was not

**Verified against committed files on 2026-12-24:** the five model families, their variant files,
row counts, column sets and nesting (section 1–2); the arithmetic 438 − 52 = 386 and the
AlphaGenome/Borzoi raw overlap of 417 (section 3); PTGER4's coordinates, length, power and
reference (section 5); the GM12878 and Jurkat provenance counts (section 6); the full per-screen
rebuild of the blind set, 125 / 23 / 35 / 72 / 117 (section 7); git tracking of 225 files
including both benchmark `.tsv.gz` (section 8).

**Confirmed from the publication, not from the ENCODE portal:** the ENCSR455UGU correspondence
(section 4). The portal fetch failed again on 2026-12-24.

**Carried forward from a handoff note and NOT re-computed:** every tilt, intercept, median ratio,
standard error, z and p value in section 3, and the distance and ratio statistics of the 42
dropped pairs. The script that produced them is lost. Any re-run is a new run and carries its own
date.

**Not done:** no model has been run on any blind pair; no five-model comparison has been computed;
nothing has been computed from the Borzoi replicates; the primary endpoint has not been simulated.
