# proposal

The MIT THINK filing copy and the sources it is built from. Durable: not working
material, and not subject to the `DESIGN/` cleanup (see Rule 7 in `CLAUDE.md`).

- `V6.24-short.docx` / `.pdf` — the filing copy. 10 body pages, references p11-14,
  abstract 250 words, budget total $953.90.
- `v6.24_short.md` — the markdown master the documents are built from.
- `build.js` — the builder: `node build.js v6.24_short.md V6.24-short.docx`.
  Then convert to PDF to check page counts.
- `figure1.png` — the predicted-vs-measured figure, rendered from `figure/figure1.svg`.

Page limit is 10 body pages, references excluded. Verify by building the .docx,
converting to PDF, and locating the REFERENCES page — not by estimating. Check the
title renders on page 1 at the same time: two earlier builds shipped without it.

`tarun-portfolio/docs/THINK-proposal.pdf` is the copy the site serves, at a fixed
path. Bumping a version means overwriting that file too; nothing does it for you.
The full checklist is in `RELEASE-CHECKLIST.md`.
