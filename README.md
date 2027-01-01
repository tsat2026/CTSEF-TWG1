## CTSEF-TWG1: Trustworthy Genomic AI

**Project:** distance-dependent correction of the shrinkage in AI predictions of enhancer effects.
- H1: the shrinkage exists.
- H2: the correction transfers to another screen.
- H3: the correction keeps the ranking.

This folder is the single, de-duplicated home for the project's design documents, analysis code, data and results.

It began as the Connecticut Science & Engineering Fair 2027 entry and now also carries the MIT THINK Scholars proposal, which builds directly on the blind run recorded here.

| | |
|---|---|
| CSEF 2027 — project page | https://tarun-sathya.vercel.app |
| MIT THINK — project page | https://tarun-sathya-think.vercel.app |

## MIT THINK Scholars proposal (2027)

**Per-Pair Conformal Intervals for Enhancer–Gene Effect Magnitude Under Covariate Shift: A Pre-Registered Test Across CRISPRi Screens for Triaging Disease-Linked Regulatory Variants**

Tarun Sathya, Newington High School, Newington, Connecticut

Machine learning proposes far more biological claims than labs can test, and in regulatory
genomics each test is scarce. Sequence-to-function models stand in for that test, but their
magnitudes are compressed. On 101 blind AlphaGenome 2 pairs, of 85 effects above ten per
cent, 30 were reported below it. The proposal is for per-pair intervals with finite-sample
coverage via weighted conformal prediction, with prediction-powered inference for
screen-level claims, scored across five model families.

The proposal as filed is
[`tarun-portfolio/proposal/THINK-Proposal-TarunSathya.pdf`](tarun-portfolio/proposal/THINK-Proposal-TarunSathya.pdf) — a 10-page
body with references from page 11. It is byte-identical to the versioned build
`V6.24-short.pdf` beside it; both are the same document under two names. Its source and build
script are in [`tarun-portfolio/proposal/`](tarun-portfolio/proposal/).

## What the runs established

**The seal.** The correction, the inclusion rules and the endpoint were fixed in
`analysis/31-declaration-blind-run-V1.md`, hashed with SHA-256 and tagged `1.4.0` on
26 December 2026 — before the blind set was opened. Power was computed in advance:
0.221 at full transfer on 110 pairs, recorded in `analysis/32-spec-curve-and-power-V1.md` before the run, not after it.

**The blind run, 27 December 2026.** Seven sealed screens scored against AlphaGenome 2
through the hosted API, 51 calls per pair, about 100 minutes. 111 rows returned, matching
the input pairs exactly on all seven screens: 110 analysed, plus PTGER4. Nine of those were
wrong-sign, dropped at scoring because the log ratio is undefined, leaving **101 scored pairs
across 59 genes and 94 elements**.

**The registered result.** Design B against level-only: dMACE +0.0217, 95% interval
[−0.1307, +0.1645] — **inconclusive**, as the pre-run power calculation predicted. The
secondary comparison put the slope here at −0.3376 against a frozen −0.6992.

**What each hypothesis now rests on.** H1 stands on Gasperini (slope −0.699) and Morris;
it was not tested in this arm. H2 is inconclusive at 0.221 power — the sample measures the
transfer effect with an interval rather than settling it. That is what the THINK proposal is
built to resolve: five model families by June, at a size powered to detect a
decision-relevant change.

Full detail in `analysis/40-blind-result-AlphaGenome2-V1.md`, with every departure from the
declaration logged in `analysis/DEVIATIONS.md`.

**Exploratory work, 28 December 2026.** `analysis/50-conformal-coverage-2026-12-28/`
holds a post-hoc coverage analysis of the already-spent blind set. Its own README marks it
**EXPLORATORY, NOT VERIFIED, DO NOT CITE AS A FINDING**, and that label governs: the seal
was already broken and the registered result already recorded before any of it was run.

## Layout

```
CTSEF-TWG1\
├── README.md  CLAUDE.md  requirements.txt  LEGALLY_BINDING_TERMS_OF_USE.txt
├── DATA\        only the input files the code reads, byte-identical to upstream (see DATA\SOURCE.md)
├── analysis\    H1 / H2 scripts, committed run logs, the declaration, the blind result,
│                DEVIATIONS.md, VERIFY-REPORT.md, RECOVERY-NOTES.md
├── BLIND\       sealed blind-set inputs and the AlphaGenome 2 results
├── MORRIS\      held-out Morris 2023 inputs, their AlphaGenome 2 results,
│                and the Borzoi GPU code (not yet run; needs a GPU)
├── proposal\    MIT THINK proposal, its markdown source and the build script
├── figure\      figure sources
├── tarun-portfolio\  the two project pages (see below)
└── DESIGN\      working notes, drafts and session logs — kept locally, not published (git-ignored)
```

`tarun-portfolio\` holds both published pages. `think-2\index.html` is the source of truth for
the THINK page; `build-root.py` generates `index.html` from it, so never edit that file directly.
`ctsef\index.html` is the CSEF page.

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
7. Rebuild the proposal:
   `cd tarun-portfolio/proposal; node build.js v6.24_short.md V6.24-short.docx`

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

- All model predictions for H1 and the first H2 test are Alan Murphy's published outputs (MIT). The blind arm scored AlphaGenome 2 through its hosted API using that same open-source harness, pinned at a recorded commit.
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
