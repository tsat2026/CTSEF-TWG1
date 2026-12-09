# Outside Support, Dependencies and Disclosure (V1)

Written **2026-12-01, 04:05 ET** · Owner: Sathya (operator) / Tarun Sathya (student)
Companions: `14-multi-angle-view-V4.md` · `05-isef-form-2a-support-disclosure-v1.md` ·
`15-visual-track-V1.html`

**The question:** if Tarun gets support from the project's dependencies, from university researchers, or
from industry (AlphaFold / Isomorphic Labs / Google DeepMind / Anthropic), does the registered problem
statement still hold?

**The short answer:** yes. Two specific sentences in the registered plan would need amending, and
**one category of support would actively damage the project's second contribution.**

Tags: `[read]` opened this session · `[inferred]` reasoning on something verified ·
`[NOT READ]` gap left open.

---

## 1. The governing document already has the slots

`[read]` `05-isef-form-2a-support-disclosure-v1.md` — Form 2A, the Student Support Disclosure — is
**required for all projects** and completable before or after experimentation. It already carries a row
for every kind of support in question: where the research is conducted, whether the project began as
part of a class or camp, prior programmes attended, whether camp data or results are used, mentor or
qualified scientist, help from parents or others, use of AI tools, and what is the student's own work.

`[read]` It also already draws the line that decides this question:

> help finding and reading literature, and help drafting planning documents, on one side; the research
> question, the code, the analysis and the conclusions on the other.

**Support is safe exactly insofar as it stays on the first side of that line.**

`[read]` And what must be Tarun's own is already enumerated on 2A: the research question, the choice of
fitting and held-out datasets, the correction method, the code, the analysis, the interpretation, and
the conclusions.

---

## 2. The two sentences that would need amending

`[read]` **V1 Block 3:** *"All work is computational, using published measurements and public sequence
data, performed on a personal computer and free hosted services."*

`[read]` **Form 2A draft answer, "where conducted":** *"At home, on a personal computer. Not at a school
laboratory, research institution or industrial site."*

- **Compute credits** (Colab Pro, cloud GPU, donated credits) break the first.
- **Anything run on a university cluster** breaks both, and pulls in **Form 2C** —
  `[read]` needed for work at an institution or industrial site rather than home, school or field.
- **Unpublished or pre-release data** breaks "published measurements and public sequence data."

Everything else in the four registered blocks is silent on who helps. The plan is written in the first
person throughout — *"I compute the distance…"*, *"I report the slope…"* — which asserts Tarun does the
work. Outside support does not contradict that unless somebody else does the work.

---

## 3. Support, by type

| Support | Plan holds? | Form | Amend |
|---|---|---|---|
| Mentor reviews methods, catches errors — Kocherla, Engreitz, Kundaje | **Yes** | 2A mentor row; **2B** if supervising | Nothing |
| Literature pointers · a terms-of-use answer · code review | **Yes** | 2A | Nothing |
| Murphy & Koo share prediction tables from **published** work | **Yes** | 2A + data sources | Nothing |
| Compute credits — Colab Pro, cloud GPU | **Yes, with amendment** | 2A "where conducted" | Block 3 compute sentence |
| Analysis run on a university cluster | Yes, but | **2C likely applies** | Block 3 **and** 2A |
| Unpublished or pre-release data | **Conditionally** | 2A, possibly 2B/2C | Block 3 data sentence — **and see §4** |
| **Proprietary model access with non-disclosable outputs** | **Damages the project** | 2A | **See §4** |
| Someone else designs the correction, or runs the analysis | **No** | — | That is authorship, not disclosure |

---

## 4. The counterintuitive part — gated access would hurt, not help

The project's **second contribution** is that *a third party can reproduce and verify every reported
number.* `[read]` V1 Block 3: *"Each run emits a signed manifest listing data URLs, file hashes, model
version and code commit, so that a third party can reproduce and verify every reported number."*

**Access that nobody else has kills that claim.** An NDA'd dataset, a private model endpoint,
pre-release weights — each would strengthen the analysis and simultaneously destroy the thing that
makes the analysis trustworthy.

`[inferred]` So for this project specifically, **the public tier is not a limitation, it is the thesis.**
That is an unusual position, and it is worth saying out loud to any mentor who offers special access.

### Where it flips — and the ZK idea stops being future work

One case inverts it. If a collaborator offers **private held-out data**, the zero-knowledge extension
stops being next-cycle speculation and becomes the actual solution:

> Prove the frozen correction achieved a stated error reduction on their data **without the data ever
> leaving their hands.**

Verifiability preserved, privacy preserved. `[inferred]` This is the one scenario where private support
makes the project **stronger**, and it is directly continuous with **IGV Genomics** — he proved a claim
about a nucleotide sequence without revealing the sequence; this proves a claim about a dataset without
revealing the dataset.

**If an Engreitz or a Koo says "I have unpublished screens," that is the answer to give them.**

---

## 5. The named companies

**Google DeepMind.** `[read]` The relationship already exists: AlphaGenome is a public API, free for
non-commercial use, with the Atlas supporting higher query rates than live prediction. `[read]` The
terms bar commercial entities entirely and forbid using outputs to train other machine learning
models. `[inferred]` Special access would arrive with terms more likely to conflict, not less.
**Use the public tier and stay clean.**

**Isomorphic Labs.** `[inferred]` Commercial, and focused on drug discovery rather than regulatory
calibration. Any association also reactivates the "not available to any commercial entity" problem for
AlphaGenome. Low value here, non-trivial cost.

**Anthropic or other AI labs.** `[inferred]` The science needs no LLM. `[read]` AI assistance in
*preparation* is already a 2A disclosure, and file 05 argues for disclosing it plainly: *"A project
about the calibration of AI models, presented by a student who concealed AI use in preparing it, fails
on its own terms in front of a judge who asks."* Nothing to gain scientifically; something to lose in
authorship clarity.

**University researchers — Engreitz, Kundaje, Koo.** `[inferred]` Highest value, lowest risk. Methods
feedback and literature pointers are pure upside, 2A-disclosable, and need no plan amendment.

---

## 6. What to seek, ranked

1. **Methods feedback** from Engreitz, Kundaje or Koo — high value, zero amendment, zero risk
2. **Compute credits** — real value, one Block 3 amendment
3. **Published prediction tables** — real value, no amendment
4. Everything else — value falls, risk rises

---

## 7. Process notes

**Mentored research is the ISEF norm, not an exception.** `[inferred]` Most Grand Award projects have
institutional mentors. **Support does not lower the ceiling; it raises the burden of showing what was
his.** That burden is met by the §1 list staying Tarun's.

**This is the open question from July 2026.** `[read]` File 05: *"can this project extend work from a
camp or group setting, or must it be independent? That question has been unanswered since July 2026.
Form 2A is where the answer becomes binding, so it should be settled with the registration chair rather
than guessed at."* **It is already in the email draft to Mrs. Brown — make it the one you most want
answered.**

**Timing catch.** `[read]` Forms 2, 4, 5 and 6 require approval **before research begins**. So support
arranged mid-project means **re-approval**, not just disclosure. `[inferred]` If compute credits or an
external mentor are plausible, declare the possibility on 2A **now** rather than amending in February.

**Nothing tonight changes.** V1 as registered is accurate: the compute sentence is true today, and the
first-person method claims are correct.

---

## Appendix A — draft amendment to Block 3 · OFFERED, NOT ADOPTED

**V1 as registered stands.** This is a pre-written replacement for the two affected sentences, so that a
yes from anyone does not trigger a scramble. It has not been reviewed or submitted.

> All work is computational, using published measurements and public sequence data. Analysis is
> performed on a personal computer and on free or low-cost hosted computing services; where any
> computing resource is donated or provided by a third party, that provider is named in the Student
> Support Disclosure. No work is performed at a research institution or industrial site. Any scientific
> feedback received from external researchers is limited to methods review and literature guidance; the
> research question, the correction method, the code, the analysis and the conclusions are my own.

`[inferred]` Word delta: roughly **+34**, against V1's measured headroom of 66 — so it fits without
trimming, but **not** if the four missing author lists are also completed. Pick one.

---

*V1. Written 2026-12-01, 04:05 ET. Grounded in `05-isef-form-2a-support-disclosure-v1.md` and V1's
registered Block 3, both read this session.*
