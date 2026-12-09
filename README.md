# CTSEF-TWG1: Trustworthy Genomic AI (CSEF 2027)

**Project:** distance-dependent correction of the shrinkage in AI predictions of enhancer effects.
- H1: the shrinkage exists.
- H2: the correction transfers to another screen.
- H3: the correction keeps the ranking.

This folder is the single, de-duplicated home for the project's design documents, analysis code, data and results.

## Layout

```
CTSEF-TWG1\
├── README.md  requirements.txt  .gitignore  .gitattributes
├── DATA\        only the input files the code reads, byte-identical to upstream (see DATA\SOURCE.md)
├── analysis\    H1 / H2 scripts, committed run logs, VERIFY-REPORT.md, RECOVERY-NOTES.md
├── MORRIS\      held-out Morris 2023 inputs + GPU run code (NOT yet run; needs approval + GPU)
└── DESIGN\      plan, forms, letters (source .md/.txt), submitted\ PDFs, artifacts\ (open DESIGN\INDEX.html)
```

## Run it (Windows PowerShell)

**Run every command from this folder** (the one that holds `DATA\`). Don't add `-I`, because it hides packages installed for your user.

1. Install once:
   `python -m pip install -r requirements.txt`
2. H2, the result to cite. Compare it with `analysis\runs\h2final.txt`:
   `python analysis\scripts\h2final.py`
3. H1. Compare it with `analysis\runs\h1.txt`:
   `python analysis\scripts\h1.py`
4. Everything at once, with each output saved next to its log:
   `foreach ($s in 'ds','h1','h2','h2b','h2c','h2final') { python analysis\scripts\$s.py > "rerun-$s.txt" }`
   Each `rerun-*.txt` should match `analysis\runs\*.txt`, apart from the first line of each log. `rerun-*` files are git-ignored.
5. Rebuild the teaching workbook:
   `python analysis\scripts\build_xl.py --out .\22-CRISPRi-RERUN-local.xlsx`
   Open it in Excel so the formulas calculate.
6. Morris power check (CPU):
   `python MORRIS\analysis\power_h2_slope.py --pred DATA\seq2func_crispri_eval\results\test_Gasperini_borzoi\Gasperini_Borzoi_base_flashzoi_rna_results.csv --bench DATA\CRISPR_comparison\resources\crispr_data\EPCrisprBenchmark_combined_data.heldout_5_cell_types.GRCh38.tsv.gz`

Script order and what each one is for:

| Script | What it does |
|---|---|
| `ds.py` | Lists the held-out datasets |
| `h1.py` | Shows the shrinkage gets worse with distance |
| `build_xl.py` | Builds the teaching workbook |
| `h2.py` | First H2 attempt with isotonic regression. Its shuffle control fails; kept on purpose. |
| `h2b.py` | Second attempt; also kept on purpose |
| `h2c.py` | Diagnosis: why isotonic can't be used with a shuffle control |
| `h2final.py` | The H2 run to cite |

## Provenance and disclosure

- All model predictions are Alan Murphy's published outputs (MIT). No model was run for H1 or the first H2 test.
- The scripts were written with an AI assistant (Claude) on 6 Dec 2026, recovered and rerun on 8 Dec 2026, and every recorded number reproduced. See `analysis\VERIFY-REPORT.md` and `analysis\RECOVERY-NOTES.md`.
- Personal and admin files (credentials, resumes, school registration, voice recordings, portfolio) are **not** in this repo. They stay in `TARUN\RESEARCH\CTSEFProject`.

## Merged on 8 Dec 2026, from two places

- `TARUN\RESEARCH\CTSEFProject`
- `TARUN\RESEARCH-ZIP-HallCOMP-Dec8` (`RESEARCH.zip` + `CTSEF-session-RECOVERED`)

Duplicates removed, one copy kept of each:
- **16 HTML pages** byte-identical in both. Kept in `DESIGN\artifacts\`.
- **Session log 1 Dec:** differed only by a final newline. Kept as artifact 68.
- **Artifact 45:** differed from 44 only in the title. Dropped, along with its INDEX link.
- **`research-plan-v4.md`:** identical to `DESIGN\03-research-plan-v4-FORM-BLOCKS.md`. Dropped.
- **`_failed_agent5.txt`:** a stale note. Dropped.

**Not a duplicate:** the two Form 3 PDFs have the same size but different text. v2 adds the electrical and ergonomic risks. Both are kept in `DESIGN\submitted\`.
