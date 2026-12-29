# tarun-portfolio

A self-contained portfolio page for Tarun Sathya. No build step, no dependencies.
Open `index.html` in a browser, or serve the folder:

    python -m http.server 8000     # then open http://localhost:8000

Intended deployment target: https://tarun-sathya.vercel.app
(the URL already referenced in `DESIGN/03-research-plan-v5-SUBMITTED.txt`).

## Layout

    index.html                 the whole page: markup, styles and the theme switcher
    assets/blind-results.png   blind-test figure, all 101 scored pairs
    media/                     drop walkthrough.mp4 or walkthrough.m4a here

## Themes

Four light, print-toned themes chosen from the swatches at the top: Paper (default),
Linen, Slate, Archive. The choice persists in localStorage. There is deliberately no
dark theme and no stark white.

## The video placeholder

The "Two minutes, in my own words" block is a placeholder. To activate it, add
`media/walkthrough.mp4` (or `.m4a` for audio only) and replace the `.media` block in
`index.html` with a `<video controls>` or `<audio controls>` element pointing at it.

## Provenance

Every factual claim on the page comes from material already in this repository:

- Narrative and biography: `DESIGN/23-personal-section-and-titles-V1.md`
- Project framing: `DESIGN/03-research-plan-v5-SUBMITTED.txt` (CSEF submission)
- Blind-test figures: `BLIND/RESULTS/*/Morris_AlphaGenome2_api_rna_seq_results.csv`
- Registered result and slopes: `analysis/31-declaration-blind-run-V1.md`,
  `analysis/40-blind-result-AlphaGenome2-V1.md`

Nothing on the page is invented. Two deliberate omissions are noted in
`NOTES.md` alongside this file.
