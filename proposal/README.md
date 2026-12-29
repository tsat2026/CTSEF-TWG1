# proposal

The MIT THINK filing copy and the sources it is built from. Durable: not working
material, and not subject to the `DESIGN/` cleanup (see Rule 7 in `CLAUDE.md`).

- `V6.1-short.docx` / `.pdf` — the filing copy. 10 body pages, references p11-15,
  abstract 250 words, budget total $691.40.
- `V6.1-long.docx` / `.pdf` — the working copy, 16 body pages. Carries the fuller
  wording of passages tightened in the short version.
- `v6_short.md` / `v6_long.md` — the markdown masters the documents are built from.
- `build.js` — the builder: `node build.js v6_short.md V6.1-short.docx`.
  Then strip ZIP folder entries and convert to PDF to check page counts.
- `figure1.png` — the predicted-vs-measured figure.

Page limit is 10 body pages, references excluded. Verify by building the .docx,
converting to PDF, and locating the REFERENCES page — not by estimating.
