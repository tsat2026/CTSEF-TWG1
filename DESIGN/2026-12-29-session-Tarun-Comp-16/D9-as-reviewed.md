## D9 — clarifications and additional detail in the external documents

**Date:** 2026-12-28. **Severity:** none to the registered result. Eight clarifications to external
documents, and nine statements aligned with the status the declaration gives them. Nothing
registered changed; the declaration made none of the claims involved. No analysis code, no frozen
constants and no registered endpoint changed.

A line-by-line read of the external documents against this repository produced the items below.
Each states the position the documents now take.

**1. Per-screen rank correlations — full range now given.** Recomputed from the blind CSVs: GM12878 0.68 (n=13), HCT116 0.35 (n=17), Jurkat -0.03 (n=6), K562_DC_TAP 0.30
(n=9), Klann 0.74 (n=15), Reilly -0.26 (n=6), Xie 0.57 (n=35). The documents carry the full range, -0.26 to 0.74, with 0.35 to 0.74
among the four screens of ten or more pairs and a pooled 0.435.

**2. Direction of model error — clarified as two-sided.** The median pred/measured ratio is 0.557 and 38% of pairs
are over-predicted, so the documents describe error in both directions. One gene carries both: an ARID5B enhancer at 119,074 bp measured 0.497 against a
0.056 prediction, and a second at 135,640 bp measured 0.463 against 0.839. The two-sided version is
the stronger claim, because it is the one the data supports.

**3. Project duration — conceptualization, git origination and commit history.** Preliminary
research began before the repository was created. The repository originated on 9 December 2026,
with eleven commits to the declaration tag of 26 December. Taking the preliminary research together
with the repository history, the documents give the duration as roughly six weeks. The
personal-statement draft is to be brought into line with the same figure.

**4. Catalogue size — taken from the catalogue.** The catalogue's published count is 270 candidate
findings, and the documents give that figure
(Anthropic, Claude Conjectures catalogue).

**5. The 661 figure — attribution and composition added.** The figure is a sum over the two
EPCrisprBenchmark tables published with the ENCODE encyclopedia (Gschwind et al., 2026, Fig. 1):
about 10,000 K562 pairs with 471 positives used for training, and about 4,400 pairs with 190
positives across five held-out cell types. 471 + 190 = 661, and 10,356 + 4,378 = 14,734 tested
pairs. The documents now attribute the figure and state its composition, rather than describing all
661 positives as coming from five cell types — 471 of them are K562 training data.

**6. Benchmark claim — clarified against the literature.** Murphy and Koo (2026) is a magnitude
benchmark, and this repository runs its harness. The supported point, now made, is that model
releases report linking and ranking metrics and that AlphaGenome's own release ran no
magnitude-prediction benchmark — which is the gap this project addresses.

**7. Scarcity comparison — re-based on in-field evidence.** Of Anthropic's Claude Conjectures (270
candidates, four with laboratory support), none concerns enhancers, regulatory elements, GWAS or
cis-regulation, so the catalogue illustrates the general point and the in-field comparison is
carried by the encyclopedia's 92,176,227 predicted enhancer-gene interactions across 1,458
biosamples (Gschwind et al., 2026) against the 309 validated non-coding variants of Alsheikh et al.
(2022) — a like-for-like comparison, and a sharper one.

**8. Figure label — made precise.** A figure was generated with its identity line captioned
"perfect calibration". The caption now reads "predicted = measured"; "perfect calibration" is
reserved for interval coverage.

**H2 — aligned with its registered status.** The external documents justified weighted conformal
prediction on the grounds that "a new screen samples a different range of distances than the calibration set, and
the weighting corrects exactly that", and in eight further places treated enhancer-to-gene distance
as the covariate carrying the shift. The declaration is explicit about where that stands: H2 is "the
hypothesis that has never been tested", and distance-based correction is something the blind run was
registered to probe the limits of. All nine statements now match the declaration. The method is
unchanged, and which covariate the weights should use is stated as the open registered question —
which is both what the declaration always said and the more interesting question to put to a funder.
The risks section already framed it this way and was not touched.

**The 28 December conformal run — verification is the next step.** That run bears on the same
question. It has not yet been verified, so it is not cited as the reason for anything above and its
figures are deliberately not recorded in this entry, so that nothing here can later be mistaken for
a result. Nothing above depends on it: the nine statements rest on the declaration alone. The run
suggests interval coverage may vary with effect size rather than distance, and that is the first
thing the next session verifies, per the standing rule in `HANDOFF-Tarun-Comp-15.md`. A claim the
declaration never supported can be withdrawn on the declaration alone; a claim an unverified run
merely suggests waits for verification. Both halves of that rule were applied here.

**Provenance.** Every recomputed figure in this entry comes from
`BLIND/RESULTS/*/Morris_AlphaGenome2_api_rna_seq_results.csv`, derived in a fresh script. The
repository's own analysis scripts were not re-run; where this entry and an existing result file
disagree, the scripts are authoritative until re-run.

**References for the external figures above.**

- Anthropic. Claude Conjectures catalogue. https://api.anthropic.com/v1/conjectures — the 270
  candidate findings of item 4, and the subject-matter check of item 7.
- Gschwind, A. R., Mualim, K. S., Karbalayghareh, A., et al. (2026). An encyclopedia of human
  enhancer-gene regulatory interactions. *Nature*, 657(8130), 179-190.
  https://doi.org/10.1038/s41586-026-10781-4 — the EPCrisprBenchmark composition of item 5 and the
  92,176,227 interactions across 1,458 biosamples of item 7.
- EngreitzLab/CRISPR_comparison, release v1.0.0, `resources/crispr_data/` —
  `EPCrisprBenchmark_combined_data.training_K562.GRCh38.tsv.gz` and
  `..._combined_data.heldout_5_cell_types.GRCh38.tsv.gz`, the two tables summed in item 5.
  https://github.com/EngreitzLab/CRISPR_comparison
- Alsheikh, A. J., Wollenhaupt, S., King, E. A., et al. (2022). The landscape of GWAS validation.
  *BMC Medical Genomics*, 15(1), 74. https://doi.org/10.1186/s12920-022-01216-w — the 309 validated
  non-coding variants of item 7.
- Murphy, A., & Koo, P. K. (2026). Benchmarking seq2func models on distal enhancer effects with
  CRISPRi screens (v6). *Genomics x AI Blog*. https://doi.org/10.5281/zenodo.24198935 — the
  magnitude benchmark of item 6, and its statement that AlphaGenome's own release does not run the
  magnitude-prediction benchmark.
- This repository: `BLIND/RESULTS/*/Morris_AlphaGenome2_api_rna_seq_results.csv` for items 1 and 2;
  the git history for item 3; `analysis/31-declaration-blind-run-V1.md` for the H2 status;
  `analysis/50-conformal-coverage-2026-12-28/` for the run awaiting verification.
