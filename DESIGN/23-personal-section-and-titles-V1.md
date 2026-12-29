# 23 — Personal section draft and title candidates (V1)

Date: 2026-12-27.

## PERSONAL section — DRAFT, for Tarun to rewrite

299 words. THINK's personal section asks for interest as well as qualification.

> I first saw a sequencer in seventh grade, on a field trip from the Academy of Biomedical
> Sciences at Martin Kellogg Middle School to UConn's genomics campus. I did not understand
> most of it. What stayed with me was that the machines produced numbers, and that somebody
> had to decide what those numbers meant.
>
> I began shadowing at a CLIA-certified clinical laboratory that same year and continued
> through high school, learning genotyping assays, genomic analysis and quantification. A bench
> teaches something a dataset does not: a measurement is a thing a person made, and it carries
> error. That is why I do not treat the CRISPRi effect sizes in this project as truth. They are
> the best estimate available, and they have uncertainty of their own.
>
> Computation arrived sideways. At ZK Hack Montreal in 2024 I built a system to prove a patient
> carries a trial-qualifying variant without revealing their genome: a question about how much
> evidence is enough, wearing cryptography's clothes. I went after the mathematics afterwards,
> taking college-level courses at IIT Madras and IIT Bombay in the mathematics of machine
> learning and in proteogenomics, and finishing first in both. MIRcore at the University of
> Michigan gave me Linux clusters and IGV on real sequencing data; a UC Berkeley biotechnology
> course gave me hands-on CRISPR and a day inside the Innovative Genomics Institute.
>
> I started this project in junior year. Four months in, my registered correction failed its
> own blind test. Because I had sealed the answer before I could see it, I could not quietly
> change the question. That is the part I am proudest of.
>
> What I cannot supply myself is adversarial review: a statistician to attack the coverage
> guarantee, a genomicist to judge the biology at specific loci. That is what I want from THINK.

### Notes on the draft
- Deliberately pushed to the portfolio page link: science and math fair awards, ZK Hack
  technical detail, the IBM course and cryptography/quantum reading, the green-to-red bacterial
  edit at Berkeley.
- **Portfolio URL still needed.** A link line costs ~12 words; cut "I did not understand most
  of it" to make room.
- **Keep the CLIA paragraph** whatever else changes. It answers the first objection a reviewer
  will reach for: a computational project about lab measurements by someone who has never made
  one.
- **Rewrite in Tarun's own words.** A reviewer reading 1,042 applications can tell a student's
  voice from a polished one, and the polished one reads worse. The facts are his; the sentences
  should be too.

## Title candidates — full list, preserved

1. Thirty Per Cent of Real Regulatory Effects Are Reported as Negligible: A Calibration Layer
   That Tells a Laboratory How Far to Trust an AI Prediction  *(current title)*
2. Calibrating Magnitude Error in Sequence-to-Function Models: A Pre-Registered Transfer Test
   and Prediction-Powered Inference for Enhancer-Gene Effect Sizes
3. Prediction-Powered Inference for Regulatory Effect Magnitude in Sequence-to-Function Models
4. Magnitude Miscalibration Does Not Transfer Across CRISPRi Screens: A Registered Test and a
   Distribution-Free Alternative
5. Recovering Discarded Regulatory Variants: Distribution-Free Calibration of Magnitude Error
   in Sequence-to-Function Models
6. When Sequence-to-Function Models Call Real Effects Negligible: Prediction-Powered Inference
   for Variant Prioritization
7. Magnitude Miscalibration Discards Real Regulatory Variants: A Registered Transfer Test and a
   Distribution-Free Correction
8. Missing the Variants That Matter: Magnitude Miscalibration in AI Models of Gene Regulation
   and a Distribution-Free Correction
9. Real Regulatory Effects Dismissed as Noise: Calibrating Magnitude in AI Models of Gene
   Regulation
10. Why AI Models of Gene Regulation Cannot Yet Guide Experiments: Magnitude Miscalibration and
    a Distribution-Free Fix
11. The Virtual Cell's Calibration Problem: Magnitude Error in Sequence-to-Function Models and
    How to Correct It

**Shortlisted by Sathya**: 2, 8, 9, 10, 11.

**Recommendation after reading the actual finalist titles (see 22)**: number 2. It matches the
observed winning register — specific mechanism, named method, stated scope. 8 and 9 are the
furthest from it and should be dropped. The impact belongs in the abstract's first sentence.

## Proposal version state

- V1: original, as supplied (no Karollus / Murphy & Koo citations; abstract claimed "Nobody
  measures magnitude").
- V2: added Karollus and Murphy & Koo references; corrected two false abstract claims
  ("ranking is what every published benchmark scores", "Nobody measures magnitude"); added
  prior-art paragraph to Current Work; gaps three -> four.
- V3: softened "no one has tested whether a correction transfers" to "I am not aware of a
  published test of..." (SIREN, see 19).

### Queued for V4, not yet applied
- Abstract opening rewritten on disease stake rather than lab workflow.
- One named-gene example from the flip count.
- Null compressed to two sentences.
- Title switched to number 2.
- AlphaGenome 2 citation added.
- SIREN cited as convergent practice.
- Escaping-cells mechanism as a Risks paragraph, framed as hypothesis with precedent.
- Scarcity argument from 20-data-ceiling in the budget section.
- Per-pair vs population-level method split from 21-method-landscape.
- PERSONAL section (Tarun's own rewrite).
- Mentor name, email, affiliation — blank in two places.
