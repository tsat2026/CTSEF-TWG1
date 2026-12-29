# 22 — MIT THINK competitive analysis (V1)

Date: 2026-12-27. All facts verified against sources read this session.

## Program facts

- Run by MIT undergraduates as part of MIT TechX. Funds proposals, not finished projects.
- Up to six finalists. Up to $1,000 in reimbursements, weekly mentorship, all-expenses trip.
- **Page limit 10. "References will not count against the 10 page limit."** Also excludes
  cover pages and figures.
- 12-point Times New Roman or Arial, double spaced, 1 inch margins. Format enforced strictly.
- Deadline for this cycle: **1 January 2027.** Applications opened 1 November 2026. Finalists
  announced February 2027.
- Self-description: THINK "caters to students who have done extensive research on the
  background of a potential research project, but lack the resources to complete the project
  themselves and are looking for additional guidance in the early stages of their project."

## 2025-26 cycle outcome

1,042 applications — the most in program history. 29 semifinalists (2.8%). 5 finalists (0.5%).
75 Commended (top 10% not advancing).

## The five finalists

| Project | Student / School | Type |
|---|---|---|
| Moondust Magnet: A Bipolar Electrostatic System for Capturing Airborne Sub-micron Lunar Regolith in Habitat Airlocks | Jiaen Jiang, Thomas E. Randle HS, TX | device |
| Hybrid Lock: A Dynamically Stabilized Partial EMT State Underlying Aggressive ER-Low Breast Cancer and Population-Level Disparities | Audrey Guo, Torrey Pines HS, CA | computational bio |
| Non-Invasive Structural Health Monitoring of a Hydraulic Prosthetic Knee Using Two-Channel Vibro-Acoustic Transmissibility | Hari Tadpatri, William Mason HS, OH | device |
| Enzymatically Crosslinked Lignin-Tyramine Bioadhesive Hydrogel for Real-Time Heavy Metal Sensing | Kireeti Kompella & Pranav Kokati, Interlake Senior HS, WA | materials |
| Hybrid SiC-SiOC/Carbon Aerogels with ZrB2 Skins for Advanced Spacecraft Thermal Protection | Amogh Vinaykumar, Flower Mound HS, TX | materials |

Semifinalists are published by name and state only — no titles, so no larger title sample.

## What the titles teach

Not one of the five reaches for impact or carries a number. All are dense, technical, and name
the specific object and what it does. THINK's own published example proposal is "From Pixel to
Paragraph: A Deep Artwork Paragraph Generator" — short, plain, descriptive.

**Conclusion: a journalistic, impact-first title works against the observed pattern.** The
human stake belongs in the abstract's first sentence, not the title.

## The one directly comparable finalist

Audrey Guo's "Hybrid Lock" abstract structure, in order:
1. Human stake, sentence one — Black women with ER+ breast cancer have disproportionately
   aggressive disease not explained by subtype or access to care.
2. Scientific gap — EMT is a continuum, not a binary.
3. Completed work, past tense — "I have constructed a Hybrid Lock index", defined by named
   genes: low ZEB1, high EPCAM and CLDN3.
4. Completed findings — ER-low tumours cluster; state enriched in Black patients within strata.
5. Then the proposal — "This project proposes an integrated computational-experimental
   validation framework".
6. Method — parametric ODE modelling for dynamic stability, then TCGA proteomic validation.
7. Why the method matters — ensures predicted stable states reflect biological function, not
   merely transient RNA patterns.

~270 words. Ours is ~300.

### Three things this settles

- **Compute-only budget is fine.** Her proposal needs no reagents or equipment either. The one
  comp-bio finalist spent nothing physical.
- **Title register confirmed.** Dense and technical; human stake in the abstract's opening.
- **Our methodology is stronger than hers.** She has no pre-registration, no power analysis, no
  sealed test, no specification curve. Her shape is explore-then-validate; ours is
  register-then-test.

### Two places we are behind

- **Our abstract opens on the wrong stake** — a lab's scheduling problem, where hers opens on
  women dying. Fix sentence one: non-coding variants cause disease, the models used to
  prioritise them are ~4x wrong on magnitude, a third of real effects get discarded.
- **Our abstract names no biology.** Hers names ZEB1, EPCAM, CLDN3. Ours is entirely
  statistical (MACE, intervals, power). Fix: one concrete example from the flip count — a named
  gene, its enhancer's distance, what the lab measured, what the model said.

### The structural asymmetry to handle

She proposes validating a positive finding. We propose explaining why something failed. The
answer: our positive finding IS the 30%. The null attaches only to the correction. The abstract
should spend its weight on the 30% as the discovery and treat the failed transfer in two
sentences as the reason the method changes.

## Two tensions to answer explicitly in the proposal

1. **The project is largely done.** THINK is for early stages. Must be explicit that the blind
   run is groundwork and the funded work is the expansion plus the method change.
2. **$691 is compute, not materials.** Defence: 110 pairs provably cannot resolve the question,
   so the money buys statistical power. Put that sentence in the budget section verbatim.
   See 20-data-ceiling for the stronger scarcity argument.
