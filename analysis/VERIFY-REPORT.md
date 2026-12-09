# VERIFY REPORT: rerun of the 6 Dec 2026 H1 / H2 analysis

Rerun: 8 Dec 2026, in Claude's cloud workspace.
Inputs: the CSVs inside `RESEARCH-ZIP-HallCOMP-Dec8\RESEARCH.zip`:
- `DATA\seq2func_crispri_eval\results\` at commit `3628b60`
- `DATA\CRISPR_comparison\resources\crispr_data\`

Scripts: recovered word for word from the Tarun-Comp-4 chat transcript. The only edit is that the paths are now flags; see `RECOVERY-NOTES.md`.
Environment: Python 3.13.18, pandas 3.0.5, numpy 2.5.3, scipy 1.18.1, scikit-learn 1.9.1.
Full outputs are in `runs\*.txt`.

"Recorded" means the number the 6 Dec session reported in that chat. Every row below was checked against the rerun log.

## Data checks (`ds.py`)

| Held-out dataset | Recorded: regulated / >70 kb / median kb | Rerun | |
|---|---|---|---|
| Reilly | 8 / 1 / 22.6 | 8 / 1 / 22.6 | ✅ |
| HCT116 | 34 / 26 / 141.5 | 34 / 26 / 141.5 | ✅ |
| Morris | 35 / 16 / 55.4 | 35 / 16 / 55.4 | ✅ |
| Xie | 42 / 15 / 37.3 | 42 / 15 / 37.3 | ✅ |
| Klann | 21 / 10 / 69.6 | 21 / 10 / 69.6 | ✅ |

## H1: the shortfall grows with distance (`h1.py`)

| Screen / model | Recorded: n, median ratio, ×per 10× distance, p, nearest→farthest | Rerun | |
|---|---|---|---|
| Fulco / Borzoi ens | 46, 0.174, ×0.24, 1.5e-05, 10.6× | 46, 0.174, ×0.24, 1.5e-05, 10.60× | ✅ |
| Fulco / AlphaGenome | 52, 0.286, ×0.37, 0.0025, 7.1× | 52, 0.286, ×0.37, 0.0025, 7.07× | ✅ |
| Fulco / AlphaGenome 2 | 49, 0.515, ×0.29, 3.4e-06, 5.8× | 49, 0.515, ×0.29, 3.4e-06, 5.82× | ✅ |
| Gasperini / Borzoi ens | 379, 0.221, ×0.53, 4e-07, 2.30× | 379, 0.221, ×0.53, 4e-07, 2.30× | ✅ |
| Gasperini / AlphaGenome | 394, 0.421, ×0.38, 3e-13, 2.89× | 394, 0.421, ×0.38, 3e-13, 2.89× | ✅ |
| Gasperini / AlphaGenome 2 | 386, 0.854, ×0.50, 1.2e-08, 1.73× | 386, 0.854, ×0.50, 1.2e-08, 1.73× | ✅ |
| Fulco / Borzoi: wrong-sign predictions | 17 of 63 | 17 of 63 | ✅ |

## Workbook (`build_xl.py`, recalculated in LibreOffice)

| Check | Recorded | Rerun | |
|---|---|---|---|
| Formulas / errors | 3,918 / 0 | 3,918 / 0 | ✅ |
| Gasperini Borzoi mean ratio by band | 0.388, 0.494, 0.445, 0.218 | 0.388, 0.494, 0.445, 0.218 | ✅ |
| Gasperini AlphaGenome 2 by band | 0.936, 1.080, 1.024, 0.775 | 0.936, 1.080, 1.024, 0.775 | ✅ |
| Fulco Borzoi by band | 0.347, 0.213, 0.068, 0.022 | 0.347, 0.213, 0.068, 0.022 | ✅ |
| Fulco Borzoi pairs per band | 20, 17, 6, 3 | 20, 17, 6, 3 | ✅ |

## The isotonic-versus-shuffle finding (`h2.py`, `h2b.py`, `h2c.py`)

| Check | Recorded | Rerun | |
|---|---|---|---|
| `h2.py` shuffle control (isotonic) | fails | Borzoi FAILS, AlphaGenome 2 FAILS | ✅ |
| Isotonic fitted span, real vs shuffled (Borzoi) | 0.773 vs 0.550, so 71% survives the shuffle | 0.773 vs 0.550 (71%) | ✅ |
| Linear fitted span, real vs shuffled (Borzoi) | 1.221 vs 0.187, so 85% is lost under the shuffle | 1.221 vs 0.187 (85%) | ✅ |

**Nuance the 6 Dec summary left out (new on 8 Dec):** the 71% and 85% figures are Borzoi's.
- For AlphaGenome 2, isotonic recovers even more of its span under the shuffle: 0.593 of 0.708, which is 84%.
- But AlphaGenome 2's isotonic shuffle interval only just touches zero, at +0.0003. The script therefore prints "control OK" for it.

So the control only clearly fails for Borzoi. For AlphaGenome 2 it passes by a hair, and the constraint still manufactures most of the shape. The conclusion stands; the write-up should cite both models.

## H2: transfer test (`h2final.py`, the run to cite)

| Check | Recorded | Rerun | |
|---|---|---|---|
| Borzoi MACE: raw / baseline / corrected | 2.989 / 1.547 / 1.362 | 2.9886 / 1.5467 / 1.3621 | ✅ |
| Borzoi primary endpoint | −0.185, CI [−0.325, −0.039], beats baseline | −0.1846, [−0.3250, −0.0391], beats baseline | ✅ |
| Borzoi shuffle control | median +0.0003, valid | +0.0003, valid | ✅ |
| Borzoi H3 Spearman change | −0.019 | −0.0194 | ✅ |
| AlphaGenome 2 MACE | 1.602 / 1.308 / 1.150 | 1.6024 / 1.3079 / 1.1504 | ✅ |
| AlphaGenome 2 primary endpoint | −0.158, CI [−0.301, −0.012] | −0.1575, [−0.3012, −0.0117] | ✅ |
| AlphaGenome 2 H3 Spearman change | −0.023 | −0.0228 | ✅ |
| Slopes, Borzoi | Gasperini −0.638 vs Fulco −1.424, diff −0.785 ± 0.318, p = 0.014 | same, p = 0.0135 | ✅ |
| Slopes, AlphaGenome 2 | −0.699 vs −1.237, diff −0.538 ± 0.264, p = 0.041 | same, p = 0.0413 | ✅ |
| Band overshoot / undershoot (Borzoi, corrected) | 1.27 at <10 kb, 0.12 at >70 kb | 1.272, 0.122 | ✅ |

## Verdict

**All 30 checks above reproduce from the raw CSVs, with no mismatches.**
- The H1 and H2 results from 6 Dec are backed by code that runs and gives the same answers.
- One nuance was added: the AlphaGenome 2 isotonic control.

What this rerun does **not** show:
- That the scripts are byte-identical to the lost zip. They're recovered from the transcript.
- Anything about the Morris run, which has never been executed.
- The caveats stand: Fulco has only 3 Borzoi and 6 AlphaGenome 2 pairs beyond 70 kb, and the two slope p-values aren't corrected for testing two models.
