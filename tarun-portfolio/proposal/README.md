# proposal

The MIT THINK filing copy and the sources it is built from. Durable: not working
material, and not subject to the `DESIGN/` cleanup.

- `V6.24-short.docx` / `.pdf` — the filing copy. 10 body pages, references p11-14,
  abstract 250 words, budget total $953.90.
- `THINK-Proposal-TarunSathya.docx` / `.pdf` — the same two documents under the names
  submitted to MIT. Byte-identical copies, not rebuilds. Note the capital `P`: GitHub and
  Vercel are case-sensitive, so any link must match the filename exactly.
- `v6.24_short.md` — the markdown master the documents are built from.
- `build.js` — the builder: `node build.js v6.24_short.md V6.24-short.docx`.
  Then convert to PDF to check page counts.
- `figure1.png` — the predicted-vs-measured figure, rendered from `figure/figure1.svg`.

Page limit is 10 body pages, references excluded. Verify by building the .docx,
converting to PDF, and locating the REFERENCES page — not by estimating. Check the
title renders on page 1 at the same time: two earlier builds shipped without it.

This folder sits inside the Vercel deploy root, so the site links these files directly —
there is no second copy to keep in step. The page links
`proposal/THINK-Proposal-TarunSathya.pdf`. The full checklist is in `RELEASE-CHECKLIST.md`.
