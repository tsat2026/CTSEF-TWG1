# Session notes — 29 December 2026 (chat "Tarun-Comp-16")

**Status: working material. Disposable — may be deleted at any time.**
Nothing in `analysis/` or any proposal cites this file or anything else in this folder.
This is a written record of the session, not a verbatim transcript; the raw chat
transcript could not be exported.

---

## What was done

**V6.1 short and long of the MIT THINK proposal** were produced and verified by building
the real .docx, converting to PDF and counting pages. The short version was held to ten
body pages across about eight cutting rounds; the abstract was held to 250 words.

**A line-by-line check of the proposal against the repository** produced eight
clarifications and nine statements aligned with H2's registered status. These are recorded
in `analysis/DEVIATIONS.md` as entry D9. The entry cites only durable material.

**The portfolio pages** were written to `tarun-portfolio/` — `think-1/` (the earlier
approved version), `think-2/` (adds CSEF), a generated root `index.html`, `build-root.py`,
the blind-results image, a two-minute script and notes. Served on port 8787; `/ctsef`
resolves to the pre-existing ctsef page.

## Decisions taken this session

- Duration is stated as roughly six weeks: preliminary research from November 2026,
  version control from 9 December, declaration tagged 26 December. Earlier conversation
  had put the start at Thanksgiving; six weeks was settled on.
- Written material on this project uses a neutral-to-positive register — clarifications
  and what now stands, not claims that failed. Facts and figures stay; framing changes.
- Brainstorming and documentation are different registers. Drafted as Rule 7 for
  `CLAUDE.md`, pending.
- The deviations log cites only material that persists. Session handoff notes, design
  notes and superseded drafts are not cited by it.

## Corrections made to the proposal

- Per-screen rank correlations now carry the full range, -0.26 to 0.74, pooled 0.435.
- Model error described as two-sided: median pred/measured 0.557, 38% over-predicted.
- The EPCrisprBenchmark figure is attributed and its composition stated: 471 positives in
  K562 training, 190 across five held-out cell types.
- The scarcity comparison uses the encyclopedia's own published figure, 92,176,227
  interactions across 1,458 biosamples, against 309 validated non-coding variants. The
  earlier per-biosample figure was a division, not a published number.
- The Gschwind reference is complete: Nature 657(8130), 179-190, DOI
  10.1038/s41586-026-10781-4.

## Open at the end of the session

- **The short version is 11 body pages** after the corrections, against a ten-page limit.
  Measured both ways: 10 pages without the corrections, 11 with them. A cut is needed and
  the choice of what to cut was left open.
- Rule 7 drafted but not added to `CLAUDE.md`.
- Whether V6.1 is written into the repository at all.
- Nothing has been committed to git this session.
- The 28 December conformal run is unverified; the next session verifies it before
  building anything on it.
- Title not chosen. ChainAim theme for the portfolio needs a hex code or the logo file.
