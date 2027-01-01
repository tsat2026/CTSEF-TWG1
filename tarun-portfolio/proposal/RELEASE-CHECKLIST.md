# Proposal release checklist

Nothing here is automated. Each step is manual and each one has bitten us at
least once. Work top to bottom; do not skip the verification block.

## A. Build

1. Edit the markdown source: `tarun-portfolio/proposal/v6.NN_short.md`
2. `cd tarun-portfolio/proposal; node build.js v6.NN_short.md V6.NN-short.docx`
3. Convert to PDF. LibreOffice downsamples images on export unless told not to, so pass
   BOTH flags or the figure silently drops from 564 ppi to 300:
   `UseLosslessCompression: true` **and** `ReduceImageResolution: false`.
   V6.17 shipped at 300 ppi because only the first flag was passed.

## B. Verify the build before going any further

4. **Fonts and spacing.** Prose must be 12-pt Times New Roman, double spaced, with
   1-inch margins: THINK says failure to follow the format may result in disqualification.
   Markdown backticks render as Courier New 10-pt, so no code spans in body prose —
   V6.18 shipped with one. Table cells at 10-pt single spacing are conventional and fine.
5. **The title renders on page 1.** V6.12 and V6.13 both shipped without it —
   a `build.js` bug wrote an empty run. Look at page 1 itself; do not assume.
6. **The body really ends on page 10.** Finding `REFERENCES` on page 11 is NOT enough:
   check that *nothing else* sits above it on that page. V6.17 through V6.19 each put the
   AI statement on page 11, which the guidelines reserve for references alone ("Additional
   pages can only contain references") — and the weaker check passed every time. Anything
   that is not a reference belongs before page 11, or after the reference list.
7. **The abstract is 250 words or fewer.** Count it between the `## ABSTRACT` heading and
   the next heading — not by a line range, which is how V6.18 to V6.22 shipped at 251 and
   passed a faulty check. Any word added to the abstract needs one taken out.

8. **The figure is sharp** and its caption sits outside the chart image.
9. **Diff the source against the previous version** and confirm the only changes
   are the ones you intended.

10. **The table is 12-point and double-spaced, like everything else.** The guidelines' own
    example proposal (THINK_Program_Guidelines_2026.pdf, pp. 10-22, budget table p19) is
    12-point throughout with double-spaced cells — measured, every character. A 10-point or
    single-spaced table is a deviation, not a convention. V6.17 to V6.23 all shipped with a
    10-point single-spaced budget table. If 12-point pushes the table past page 10, shorten
    the CELL TEXT and rebalance COLS before cutting body prose, and check no cell wraps:
    a wrapped cell costs a whole row.

## C. Repo files

8. Add the three new files: `.pdf`, `.docx`, `.md`
9. Untrack the three superseded ones (`git rm --cached`, not `rm`)
10. Nothing to copy. `proposal/` sits inside the Vercel deploy root, so the site serves
    the build itself. There is no second copy to keep in step — which is what this step
    used to be for, and what it once got wrong.

## D. Text that names the version

11. `tarun-portfolio/proposal/README.md` — file table, build command, page and budget figures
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
