# CTSEF-TWG1 — working rules

Project: measuring and correcting distance-dependent magnitude error ("shrinkage")
in AI predictions of enhancer–gene regulatory effects.
Student: Tarun Sathya, Newington High School, CT. Operator: Sathya.

---

## Rule 1 — Evidence before assertion (standing, no need to ask)

Every factual claim made in this project must be backed by a source that has
actually been read in that session. This is not something to be requested each
time; it is the default.

**Before stating anything as fact:**

1. **Look it up.** Do the research without being asked. A claim repeated from
   memory, from a handoff note, or from an earlier chat is not verified — it is
   recalled, and recall has been wrong in this project more than once.
2. **Go to the primary source.** A scholarly paper, the official documentation,
   or the repository's own files. News coverage, blog summaries and secondary
   write-ups are a pointer to the source, never a substitute for it.
3. **Cite it in full.** Authors, title, venue, year, DOI or URL. A claim without
   a citation does not go into a proposal, a design note or a report.
4. **Prefer the repo over the literature for anything about this project's own
   data.** Counts, overlaps, distances, power figures and result numbers are
   computed from the files in this repository, not quoted from notes.

**When a source cannot be reached:** stop and say so. Name the specific source
that could not be read and ask for it. Do not fill the gap with training
knowledge, do not estimate, and do not present a secondary source as if it were
the primary one.

**Mark the provenance of every claim**, explicitly:

- *Read directly* — the source was opened in this session.
- *From the repo* — computed from files here, with the file named.
- *Secondary* — reported by coverage, with the primary source still unread.
- *Unverified* — believed but not checked. Must be flagged, never stated flat.

Never blend a verified and an unverified claim into one confident sentence.

## Rule 2 — Numbers are recomputed, not quoted

Any number that reaches a proposal, an abstract or a figure is recomputed from
the repository before it goes in, even if it appears in an earlier note. Where
a number is a ratio, state its numerator and denominator once and use that
definition everywhere.

Errors already caught this way, as a reminder of why:

- "roughly 500 benchmark positives spent" — the true figure is 334; the note
  had conflated *pairs used* with *benchmark positives consumed*.
- "30% of genuine effects" — 30/101 is the rate among all scored pairs; the
  rate among genuine effects is 30/85 = 35%.
- "nine deviations entries" — there are ten.
- "5,610 API calls" — 111 rows at 51 calls each is 5,661.

## Rule 3 — Novelty claims are stated at the width the evidence supports

A novelty claim must survive one hostile search. State what has already been
done, by whom, then state the narrow remainder. Never write "nobody has done
X" where "I could not find a published application of X to Y" is what the
search supports.

## Rule 4 — Pre-registration discipline is not negotiable

The seal is git tag `1.4.0`, 26 December 2026, with per-screen SHA-256 input
hashes in each `BLIND/inputs_<Screen>/MANIFEST.json`. Blind predictions are
spent. Nothing registered is re-derived, re-fitted or quietly revised; every
departure goes in `analysis/DEVIATIONS.md` with a date.

## Rule 5 — Terminology

Write **prediction-powered inference** in full. Never the bare acronym "PPI":
in computational biology it reads as protein–protein interaction.

## Rule 6 — Report, then wait

Report the result of a step, say what is planned next, and make no edits until
the operator says "okay" or "confirm".

## Rule 7 — Brainstorming and documentation are different registers

Conversation in this project is brainstorming: fast, colloquial, full of shorthand
and half-settled figures. Documentation is a formal record that outlives the
conversation — `analysis/DEVIATIONS.md`, the declaration, proposals, reports.
Nothing crosses from the first into the second verbatim.

**Shorthand is a way of talking, not text.** A holiday used as a date marker
("around Thanksgiving"), a rounded guess thought aloud, a working nickname: none
of these belong in a document. State the settled fact in its proper form — a date
as a date, a duration as a duration — or leave it out until it is settled. If a
figure was arrived at in conversation and has not been pinned down, it is not
ready for a document.

**Brainstorming notes and design files are disposable.** Anything under `DESIGN/`,
and any working draft or superseded version, may be deleted at any time; that is
what those files are for. A formal document must therefore never cite one, or a
later deletion leaves a dangling reference in the record. Deviations entries,
proposals and reports cite only what persists: the data files under `BLIND/`, the
scripts, the declaration, the committed analysis notes, and the git history.

**The deviations log is held to this strictly.** It is the document a reviewer
reads to judge whether the work was done honestly, so every reference in it must
still resolve months later, and every figure in it must be traceable to a source
that is not going to be cleaned up.
