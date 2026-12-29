# 20 — Data ceiling and pair inventory (V1)

Date: 2026-12-27. Question asked: "where do we go for more pairs?"
Answer: the standard benchmark is nearly exhausted. This changes the expansion plan.

## The bank

| Source | Tested pairs | Positives | Cell types |
|---|---|---|---|
| EPCrisprBenchmark, K562 training | 10,356 | 471 | K562 |
| EPCrisprBenchmark, held-out | 4,378 | 190 | K562, GM12878, HCT116, WTC11, Jurkat |
| **Total** | **14,734** | **661** | 5 |

Sources, all verified this session:
- ENCODE-rE2G (Gschwind et al., "An encyclopedia of human enhancer-gene regulatory
  interactions", Nature 2026): trained on "a combined CRISPR dataset in K562 containing 10,356
  tested element-gene pairs, including 471 positives".
- Positives defined as "471 'positive' unique element-gene pairs where CRISPR perturbation of
  the element (462 CRISPRi, 9 CRISPR deletions) led to a significant decrease in gene
  expression (-1 to -93% effects)". This is exactly the quantity this project needs.
- Held-out: "additional CRISPR datasets from K562, WTC11, HCT116, GM12878 and Jurkat cells
  (4,405 total tested E-G pairs)", 190 positives.
- Independent total: "10,356 K562 pairs and 4,378 pairs from five held-out cell types,
  totalling 14,734 valid pairs with 661 positives."
- Cross-check: scE2G (Nature Genetics 2026) reports 466 positives / 9,876 negatives on a
  near-identical K562 set, and 4,175 pairs with 189 positives held out. Consistent.

## Why this matters

- 80% power needs ~608 pairs (extrapolated from the validated 0.221 at 110).
- Fitting set: 386 usable pairs (Gasperini). Blind arm: 110 pairs. ~500 of 661 already spent.
- Remaining headroom inside the benchmark: order of 150 pairs.
- Reusing the fitting set would destroy the blind design.

**Conclusion: the expansion to 80% power CANNOT come from the existing benchmark.** This was
not a mistake in how the sets were spent — a fitting set must be fitted on and a blind set must
be spent. The ceiling was there before the project started.

## Where new pairs come from

1. **AstroREG — primary human astrocytes.** CRISPRi screen of 979 PsychENCODE distal candidate
   enhancers, identifying 158 regulatory interactions. Hit rate 14.8%, which "aligns with prior
   CRISPRi screens in K562 (~10%)". Nature Neuroscience. Alzheimer's-relevant target genes.
   NOT in EPCrisprBenchmark. 158 new positives, sixth cell type. [V]
   - **Unchecked**: whether AlphaGenome supports primary astrocytes as a condition. Same
     failure mode as WTC11 (see analysis/frozen_fit.json cell_type_conditions, D7).
2. **T cells and iPSC-derived neurons.** The same paper notes large-scale screens have been run
   "primarily in K562 cells, while smaller-scale experiments have been conducted in T cells,
   induced pluripotent stem cells (iPSC)-derived neurons". [V]
3. Gasperini 2019 itself identified 664 enhancer-gene pairs (470 high-confidence), effect sizes
   10%-81% — largely already inside the benchmark. [V]

## The governing constraint

Hit rate ~10-15%. Any new screen needs roughly 1,000 tested elements to yield ~150 usable
pairs. Getting from 661 to 1,200 means ingesting several screens, each needing gene
coordinates, an exon cache, a resolved cell-type condition, and model support for that cell type.

**A high school student cannot run CRISPRi screens.** Wet lab, cell culture, sequencing,
months, and a supervising institution. This is an access gap, not a funding gap. The project
depends entirely on screens other people publish.

## What this does to the THINK scope

The proposal should NOT promise 80% power. It cannot be delivered.

Reframe: the field's entire magnitude evidence base is 661 positive pairs. Documenting that
ceiling, and building a method that produces valid answers within it, is the contribution.
Acquisition of out-of-benchmark screens becomes part of the funded work rather than an
assumption behind it.
