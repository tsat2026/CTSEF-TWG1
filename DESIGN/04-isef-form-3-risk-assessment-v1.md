# CSEF 2027 — ISEF Form 3 Risk Assessment (v1)

As of 2026-11-30 · Owner: Sathya (operator) / Tarun Sathya (student)
Live doc: https://claude.ai/artifact/2g9G4pdhSHFPLFTN4RnU2o

Draft answers for the Risk Assessment form, which CSEF requires with the initial registration. Project: deterministic correction of distance-dependent error in AI prediction of regulatory variants — computational, public data, no laboratory.

---

## Why this project still needs a Form 3

CSEF requires ISEF Form 3, the Risk Assessment, **with the initial registration** (https://ctsciencefair.org/registration/project-registration/). It is not conditional on the project being hazardous. A purely computational project files one that says so, in specific terms, rather than leaving it blank.

Writing "N/A" across the form is the common mistake. A reviewer reading "N/A" cannot tell whether the student assessed the risks and found none, or never assessed them. The answers below state what was considered and why each hazard class does not apply — which takes the same five minutes and reads completely differently.

One caution: I have not read the ISEF 2027 Form 3 itself, so the exact field labels on this year's version may differ from the headings below. Open the form, then match these answers to its actual questions. The 2027 ISEF rules book (https://sspcdn.blob.core.windows.net/files/Documents/SEP/ISEF/2027/Rules/Book.pdf) and the ISEF Forms Wizard (https://ruleswizard.societyforscience.org) are the authorities.

---

## The answers to paste

**Hazardous chemicals, activities or devices used**

None. The project uses no chemicals, reagents, compressed gases, lasers, electrical apparatus built by the student, power tools, or any device beyond a personal computer. No substance is handled at any point.

**Microorganisms, recombinant DNA, or human or animal tissue**

None. No biological material of any kind is obtained, cultured, stored or handled. The project analyses numerical measurements that other laboratories previously published from experiments on established, commercially available immortalised cell lines, principally K562. The student performs no cell culture and has no contact with biological material.

**Human subjects**

None. No human participants are recruited, observed, surveyed or interviewed, and no identifiable human data are used. The datasets are measurements of gene expression in cell lines, not records about people.

**Vertebrate animals**

None.

**Controlled substances**

None. No DEA-controlled substance, prescription drug or dose of any kind is involved, so dose information does not apply.

**Hazard identification and risk assessment**

The hazards present are those of ordinary computer work: extended screen time and seated posture. These are mitigated by normal breaks and standard workstation setup. No hazard requiring engineering controls, personal protective equipment or special disposal is present.

The substantive risks in this project are to the validity of the result rather than to anyone's safety, and are addressed in the research plan: fitting a correction to one assay's artefacts, a model version changing mid-project, and overstating a statistically unresolved improvement. Each has a stated control — a held-out screen never inspected during fitting, pinned and recorded model versions, and bootstrap confidence intervals on every reported metric.

**Safety precautions and procedures**

Work is performed on a personal computer at home. Data are downloaded from public repositories over standard web access. Every download is recorded in a provenance file with its URL and access date. Analysis code is kept under version control so that any result can be reproduced or corrected.

**Waste disposal**

None required. No physical materials are consumed or generated. Intermediate data files are retained for reproducibility rather than destroyed.

**Supervising adult**

The teacher advisor named on the registration form supervises the project. No qualified scientist or designated supervisor is required for computational work with no hazardous procedures — though whether CSEF classes this project as independent, which would trigger Form 2B, is an open question for the registration chair.

---

## Signatures and what to check before uploading

Forms requiring advisor approval are emailed to the advisor, and **electronic signatures are accepted** (https://ctsciencefair.org/registration/project-registration/). Forms are uploaded during the online registration, as PDFs.

Four checks before it goes in:

- [ ] Download the ISEF **2027** Form 3, not a prior year's — the fields change between cycles.
- [ ] Match each answer above to the form's actual question wording, since the headings here are a reconstruction.
- [ ] Email it to the advisor early enough for the signature to come back before 11:59 pm on 1 December. This is the step most likely to run out of clock.
- [ ] Run the ISEF Forms Wizard once as an independent check on which forms this project needs — it may flag something the registration page's summary does not.

One point worth not getting wrong: Forms 2, 4, 5 and 6 require approval **before research begins**, so if the wizard says 2B applies, research waits for approval. Form 3 itself does not gate the start of work; it simply has to be filed with the registration.
