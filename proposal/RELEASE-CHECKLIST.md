# Proposal release checklist

Nothing here is automated. Each step is manual and each one has bitten us at
least once. Work top to bottom; do not skip the verification block.

## A. Build

1. Edit the markdown source: `proposal/v6.NN_short.md`
2. `cd proposal; node build.js v6.NN_short.md V6.NN-short.docx`
3. Convert to PDF (LibreOffice, lossless compression, so the figure stays sharp)

## B. Verify the build before going any further

4. **The title renders on page 1.** V6.12 and V6.13 both shipped without it —
   a `build.js` bug wrote an empty run. Look at page 1 itself; do not assume.
5. **`REFERENCES` begins on page 11**, so the body is within the ten-page limit.
   Locate the page; do not estimate from word count.
6. **The figure is sharp** and its caption sits outside the chart image.
7. **Diff the source against the previous version** and confirm the only changes
   are the ones you intended.

## C. Repo files

8. Add the three new files: `.pdf`, `.docx`, `.md`
9. Untrack the three superseded ones (`git rm --cached`, not `rm`)
10. **Overwrite `tarun-portfolio/docs/THINK-proposal.pdf`** with the new build.
    This is the fixed path the site serves. Miss it and the repo says one version
    while the site hands out another.

## D. Text that names the version

11. `proposal/README.md` — file table, build command, page and budget figures
12. Root `README.md` — the filing-copy link and the step 7 rebuild command.
    This has been wrong before: it once named a file that never existed.

## E. Commit and deploy

13. Commit with named files only. Never `git add <directory>` — a directory-wide
    add once swept four unintended files into a public repo.
14. Push. Vercel rebuilds `tarun-sathya-think.vercel.app` from
    `tarun-portfolio/index.html`, which is generated from `think-2/index.html`
    by `build-root.py`. Never edit `index.html` directly.
15. **Open the live link and confirm it serves the new PDF**, not a cached one.

## Not part of a proposal bump

The short answers are a separate artifact and a separate submission field. They
do not live in this repo, they do not rebuild with the proposal, and nothing
links them. Changing them touches none of the above.
