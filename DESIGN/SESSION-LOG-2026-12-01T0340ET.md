# Session log — Tarun-COMP-CTSEF-2

**Captured 2026-12-01, 03:40 ET.** Session ran 2026-11-30 23:40 ET → 2026-12-01 03:40 ET (~4 hours).
Operator: Sathya. Student: Tarun Sathya. Machine: `desktop-clqrarm`.

> **What this file is, and is not.** This is a structured record of the session written at its end:
> the turn-by-turn timeline, the decisions, the verified findings, the corrections and the artifacts.
> **It is not a verbatim transcript.** No tool in this session exports the raw conversation, and
> reconstructing dialogue from memory would risk putting words in anyone's mouth. For the literal
> transcript, export the chat from claude.ai directly.

---

## 1. Turn timeline

| Local time | Request | Outcome |
|---|---|---|
| 23:40 | Handoff pasted; read the files; use prelim-research / deep-dive / research-synthesis; explain the project from all angles; text + visual narrative artifacts in Tarun's voice; call the set V1 | Grounded against disk. Found the handoff stale on three counts |
| 23:49 | Gave the voice-sample path; "Tarun's original voice"; DNA center = Center for DNA Guided Medicine, in the resume | Voice folder located; folder access granted; resumes and certificates staged |
| 23:53 | "go with what resume says" | Taken as confirm. Built the V1 companion set |
| 00:20 | Bring up the research plan for submission | Re-read file 03; measured the word counts; found the author-list ceiling risk |
| 00:24 | Four-lens critique; refine, simplify, scope to 6–8 weeks with weekly/monthly goals | Built the critique + scope document |
| 00:31 | What about the consortium and any IGV-related work | Researched IGVF; separated IGV from IGVF; found ENCODE-rE2G |
| 01:19 | Name the research plan V1, the multi-angle view V2 including all of V1; call out IGV Genomics, datasets, risk; do the IGVF fetch | Built V2; fetched Zenodo and IGVF |
| 01:31 | Deep research on Week 0; alternate datasets; support likelihood; break or bend; level versus CSEF/ISEF | AlphaGenome terms read; alternate datasets found; level assessed |
| 02:26 | Would the three "move it up" items reduce dependency, scope, ISEF framing? Is there a different problem with the data we have? | Found Enformer precomputed scores; proposed the variant reframe |
| 02:33 | Build V3 | Built and published V3 |
| 02:43 | "We said move up already — did it change things for better?" | Separated floor from ceiling; owned an internal contradiction |
| 02:51 | Kircher/GTEx overlap; compute ballpark; dig into all four ceiling items; evaluate on three axes | Kircher characterised; overlap found to be small; compute table estimated |
| 03:00 | How do the four fit V1; can they combine; impact, feasibility, level | Found items 1 and 4 are the same choice; proposed the LDL lane |
| 03:10 | Can Kocherla be added after tonight? What reduces H2 risk? | **Retracted MPRA-as-fitting-set.** Six risk reducers |
| 03:15 | Re-run complexity and axes checks | Scorecard re-run; binding constraint identified as the variant join |
| 03:21 | What moves ISEF stronger; when does Week 1 start; can we pivot | **H1 reframed as bias versus variance.** School-fair constraint found |
| 03:34 | Build V4; save artifacts and the session | V4 + this log |

---

## 2. Decisions made

1. **Naming settled.** V1 = the research plan (was "v3"). V2, V3, V4 = successive multi-angle views,
   each containing all of V1. Files 09 and 10 are companions, not submission artifacts.
2. **Resume is authoritative** over the handoff and the memory notes, on the operator's instruction.
3. **Voice A** (Tarun's real reading) is the target for narration; the clone is interim only.
   `RECORD-ME-V1.md` written; no audio generated.
4. **`/design:research-synthesis` not run** — it is a UX skill for interview and survey data. Flagged;
   the operator did not insist.
5. **The reframe adopted**: element ablation → variant effects, fit on eQTLs.
6. **Disease lane**: LDLR promoter + SORT1 enhancer (LDL cholesterol / familial hypercholesterolaemia).
7. **Two-cycle structure**: CSEF 2027 computational; ISEF/STS 2028 adds the wet-lab tier and the ZK
   extension.
8. **Nothing in tonight's registration changes.** V1 as written is submittable and is also the
   pre-approved fallback.

---

## 3. Verified findings

**Disk (filesystem MCP, root `C:\SATHYA\chainaim3003\mcp-servers`)**
- Handoff was stale: resumes **are** on disk; the credentials folder **is** on disk; DESIGN held **11**
  files, not 7 — files 07 and 08 appeared after the handoff was written
- Voice pipeline exists under `TARUN-ASUS\` — `tts_b.py`, `tarun-ref18.wav`, three prior narratives,
  `VERSIONS.md`, `audio\manifest.json`, and five on-disk `tarun-*` skills (none enabled in claude.ai)

**Credentials (from the resumes)**
- **IIT Bombay** (NPTEL) Proteogenomics, **top 2%** — not IIT Madras, not top 10%
- **Indian Institute of Science** (NPTEL) Mathematical Foundations for ML
- **ZK Hack Montreal 2024**, Risc-Zero top project, $200, "IGV Genomics" — ZK proof verifying a
  nucleotide substring inside a larger sequence
- **Center for DNA Guided Medicine**, Hartford — 2 years, CLIA high-complexity; **Mr. Mohan Kocherla**,
  head, Tarun's teacher and mentor
- Still to fix in source documents: both resumes say "sophomore" (he is grade 11); **"CYP2DG" should be
  CYP2D6**; volunteer hours conflict 55 versus 120
- All 15 credential PDFs are **scanned images with no text layer** — award wording unverified

**Literature and data**
- **Zenodo 24198935** = *Benchmarking seq2func models on distal enhancer effects with CRISPRi screens*,
  **Alan Murphy and Peter K. Koo, CSHL**, 25 Jun 2026, v6, CC BY 4.0. Six models (Enformer, Borzoi,
  Cerberus, NTv3, AlphaGenome, AlphaGenome 2), **two K562 screens**. **No prediction tables, no data
  files, no code archive** — one PDF, one index, six PNGs
- **ENCODE-rE2G** (Engreitz lab, Nature 2026, doi:10.1038/s41586-026-10781-4): harmonized **10,356**
  K562 element–gene pairs, **471 positives**, from Nasser + Gasperini + Schraivogel; **eight screens
  across five cell types** held out; MYC pairwise at ENCSR443VTK; **distance is the top feature**
- A third-party reproduction reports **101 down-regulation calls** across 3,852 pairs (AP 0.602 ABC
  versus 0.414 distance)
- **Enformer precomputed variant scores** exist: HDF5 on public GCS,
  `dm-enformer/variant-scores/1000-genomes/enformer`, **MAF > 0.5%**, score = model(alt) − model(ref),
  plus a `PC20` folder. A 2026 paper states plainly it used them
- **Borzoi**: weights on GitHub, training data at `gs://borzoi-paper/data`, eQTL/sQTL/paQTL sets
  published. **Flashzoi** is a more efficient re-implementation; **Borzoi-Prime** in `calico/baskerville`
- **Kircher 2019** (Nat Commun 10:3583): **>30,000** SNVs across **21** elements — promoters of TERT,
  LDLR, HBB, HBG, HNF4A, MSMB, PKLR, F9, FOXE1, GP1BB; enhancers of SORT1, ZRS, BCL11A, IRF4, IRF6,
  MYC ×2, RET, TCF7L2, ZFAND3; plus UC88. **GEO GSE126550.** Portal lists associated phenotype per element
- **MPRAVarDB**: 242,818 variants, 18 experiments, >30 cell lines, 30 diseases. **MPRAbase**: 17.7M
  sequences, 35 cell types
- **GTEx v8 fine-mapped eQTLs**: 6,712 variant–gene–tissue triplets at PIP ≥ 0.9
- **Gasperini** GEO **GSE120861**; **Morris STING-seq v2** GEO **GSE171452**
- **AlphaGenome terms**: non-commercial only; **not available to any commercial entity even for
  non-commercial work**; outputs **may not train other ML models**; Atlas lookups allow higher query
  rates; v1 weights gated with **H100 recommended**; v2 weights not released
- Distance decay independently confirmed: arXiv 2411.11158 (Basenji2, Enformer, Borzoi, AlphaGenome
  weaker distally, even within receptive fields); PMC13320881 (Borzoi ρ 0.100/0.052/0.085, strongest in
  the 0–3 kb bin)
- **IGVF**: NHGRI 2021; Catalog integrates 657 datasets with GENCODE, FAVOR, dbSNP, TopLD, GWAS, QTLs.
  Prediction sets are **E2G-family, not sequence-to-function**. **Kundaje** = co-lead, Standards and
  Pipelines, plus Predictive Modeling award HG012069 — **not** "steering committee co-chair"
- **IGV ≠ IGVF.** Coincidental overlap

**Unresolved**
- `data.igvf.org/multireport/?type=PredictionSet` → client error. S2F inventory **unresolved, not absent**
- The IGVF computational-tools page read two ways on whether a Predictions category exists
- **Newington's school-fair date** — now the most schedule-critical unknown

---

## 4. Corrections made during the session

1. **MPRA cannot be the fitting set.** Saturation-mutagenesis MPRA destroys native element-to-TSS
   distance, so a distance-dependent correction cannot be fitted on it. Proposed in V3, retracted at
   03:10. MPRA becomes a **mechanism tier** instead.
2. **Provenance is a notary, not a magician.** "Cannot fail" is true of a signed SHA-256 manifest and
   false of ZK. ZK stays as future work.
3. **My own "move it up" list contradicted my own clock advice** — cross-cell-type generalisation
   expands scope. Reordered: decision layer first.
4. **471 positives, not 101.** The lower figure came from a narrower benchmark slice.
5. **Word count is 934, not ~962.** Measured, not estimated. Completing author lists risks breaching
   1000.
6. **My `**/VOICE-SAMPLE` search missed the folder.** The operator supplied the path; I was wrong.
7. **H1 reframed**: the literature establishes performance degrading with distance, which is **not** the
   same as magnitude being systematically shrunk. Bias versus variance is the open question.

---

## 5. Artifacts produced

| File | Artifact | What |
|---|---|---|
| `09-project-case-V1.md` / `.html` | `AigpAn5MERgeNtJoZVb6D9` | Project case — all angles, credentials, 7 punchlines |
| `10-visual-narrative-V1.html` | `KCx5iqH92mHPWueujg9HH1` | 16 beats, SVG infographics, narration engine |
| `narration-V1.json` | — | The 16 `data-narr` scripts |
| `..\TARUN-ASUS\VOICE-SAMPLE\RECORD-ME-V1.md` | — | Per-beat recording script for voice A |
| `11-critique-and-scope-V1.md` / `.html` | `5zsmxuj6iDcFo34uVKE8bC` | Four lenses + first 8-week scope |
| `12-multi-angle-view-V2.md` / `.html` | `ML5Ywtm79UNvmpx3UonwA3` | V2 |
| `13-multi-angle-view-V3.md` / `.html` | `TQuVZCaHmUBBX8oAhd2SgK` | V3 — full four-lens text |
| `14-multi-angle-view-V4.md` / `.html` | see README | **V4 — current** |
| `SESSION-LOG-2026-12-01T0340ET.md` | — | This file |
| `README.md` | — | Updated throughout |

Pre-existing, from the first chat: 01 `D2zs8yswifvdepGgbR2HNR` · 02 `L5kNXL5WJNChcTpiCrZ1jZ` ·
**03 `3a12PLfn1QHK9WFjEaqyco` (V1)** · 04 `2g9G4pdhSHFPLFTN4RnU2o` · 05 `1bPzYbgNVTZHHSwxZE2wLx` ·
06 `UkxoSuxMeLEPmE7bJnmRdi`.

---

## 6. Open at session end

**Blocking tonight (registration closes 1 Dec, 23:59):**
1. Did Newington High School register before 31 October 2026, and under exactly what name?
2. Which teacher signs as advisor? (Candidates: Ms. Jennifer Freeze, Mr. Kyle Courtemanche)
3. **The research-plan questionnaire has no draft** — the third required component of a complete
   registration

**Schedule-critical:**
4. **When is Newington's school fair?** High-school projects are selected by school fairs by 15 Feb,
   so the effective deadline may be January, not 1 March
5. When does SRC approval arrive? Week 1 cannot start before it

**Five questions for Mrs. Evelyn Brown** (`registrationhs@ctsciencefair.org`; the site's own mailto
reads `registratiionhs@` — one is a typo): Form 2B applicability · Form 2C with an outside mentor and no
work performed there · whether pre-approval row-counting counts as starting research · whether dataset
substitution needs re-approval · school registration status.

**Technical, Week 0:** the Enformer × GTEx four-field join match rate · one timed Enformer run to replace
the compute estimates · whether Enformer's CAGI5 satMut predictions were released.

**Not started:** the questionnaire · the Murphy/Koo email · the Kocherla Form 2B note · the Engreitz
outreach · the corrected resume · Block 3 rewritten for the four-tier design.

---

*Session log written 2026-12-01 03:40 ET. A structured record, not a verbatim transcript.*
