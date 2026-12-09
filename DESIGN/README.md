# CTSEFProject\DESIGN

Offline copies of the claude.ai artifacts for Tarun's CSEF 2027 project, saved 7 Dec 2026.

## Start here
1. Open `INDEX.html` in a browser. It lists every saved artifact, grouped, with a link to the
   saved copy and a chip linking to the live version on claude.ai.
2. `artifacts\00-MAIN-Tarun-Research-V10-is-the-data-enough.html` is the one-stop page. It holds
   every version V1-V10, the contents panel, and the 35-step narrated player.

## What is here
| Prefix | Group |
|---|---|
| 00 | Main page (all versions V1-V10) |
| 10-12, 34 | Visual narratives and the visual track |
| 20-25 | Understanding from first principles |
| 30-34 | The registered project |
| 40-45 | Project design (Comp-4 versions) |
| 50-58 | Research plan versions, including the plan as submitted (50) |
| 60-68 | Forms, letters and the session log |

All 38 artifacts plus the main page were saved; nothing failed.

Ten of them (50-ish research plan versions 57 and 58, and the letters and ISEF forms 60-67) are
Claude Docs rather than web pages. Those were exported as HTML, which produces a bare document
fragment, so a small wrapper (DOCTYPE, head, a plain stylesheet) was added to each so the file
opens in a browser. Each wrapper carries an HTML comment saying so. The document text itself is
unchanged. One inline image in the Letter to Principal V4 is referenced but not embedded, so it
will not render from the local copy.

## How faithful are these copies? Read this.
These files were produced by reading each artifact through a tool and writing the text out again.
That is a transcription, not a byte-for-byte download, so small differences are possible in the
largest files. For anything where exactness matters - the plan as submitted, the ISEF forms -
treat the live artifact on claude.ai as authoritative, or use the artifact's own Download option.

Each file was checked two ways: its line count against the count the artifact server reported, and
its last bytes against the document's closing tags. Files that failed either check were refetched
until they passed. Three files (43, 44, 45) were refetched a second time because the first attempt
assembled them from fragments instead of copying them; the versions here came from a clean fetch.

## Caveats
- A saved copy is a snapshot. The live artifact may be newer; the `live` chip in INDEX.html opens it.
- The narrated player uses the browser's built-in speech. No audio files are embedded, and the
  user's cloned voice (voice C) is not wired in.
- Pages load fonts from Google Fonts, so text may fall back to a system font when offline.

## Sibling folders
- `..\DATA\` - three cloned repos. Processed per-pair tables only; no raw counts or reads.
- `..\MORRIS\` - Morris held-out inputs, loader, GPU runner, manifests, power script.
