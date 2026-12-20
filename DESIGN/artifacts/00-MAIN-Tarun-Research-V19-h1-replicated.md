**Jump to steps:** [☰ What was submitted](https://claude.ai/artifact/961E4XdtFWS1WkpLV5P3XF)

## Big picture

Where we are, what decides what, and what to do next. Updated 20 Dec 2026.

**What was submitted on 1 December 2026** — the baseline every change is measured against.\
[Open the submitted research plan →](https://claude.ai/artifact/961E4XdtFWS1WkpLV5P3XF)

Also in the repo: `DESIGN/03-research-plan-v5-SUBMITTED.txt` and `DESIGN/submitted/03-research-plan-v5-FINAL.pdf`

**Its four load-bearing promises:** fit on Fulco · hold out ENCSR455UGU · isotonic regression cross-checked with a monotone spline · the 32 increases “reported separately”. **All four have changed or gone unmet.**

H1 — error has structure

REPLICATED ×3

H2 — correction transfers

UNRESOLVED

H3 — ranking safe

HOLDS

H4 — folding beats distance

RETIRED

Blind tests completed

0

Pairs still blind

69

Days to MIT THINK

12

Days to the fair

57

### Where we started → where we are

| Dataset | Role as submitted | Role now | Pairs | Far >70kb | State |
| --- | --- | --- | --- | --- | --- |
| Fulco (CRISPRi-FlowFISH) | **THE FIT SET** | first test | 49 | 3 | seen before choosing — not blind |
| Gasperini | not named | **THE FIT SET** | 386 | 87 | fit |
| Morris 2023 (STING-seq) | not named | was held-out | 32 (26 usable) | 13 | **blindness spent 20 Dec** |
| HCR-FlowFISH ENCSR455UGU | **THE HELD-OUT SET** | abandoned | 8 in benchmark | 1 | **never obtained** |
| Xie + Klann + Reilly + DC-TAP | not named | **proposed blind set** | 69 | 18 | **not built yet** |
| ENCSR545YBD (Hi-C) | not named | H4 only | — | — | only a screenshot in DATA/ |

### What happens next, and what each outcome means

**GATE 1 — analysis-choices.md, 15 lines (free, 20 min)**

Seven choices decide whether H2 passes: low-power pairs in or out · which TSS source · bootstrap by pair or by enhancer · primary metric · baseline from the mean or the median · wrong-sign pairs · distance bands. That is 128 analysis paths, and on 69 pairs several will “win” by chance. **Fix them in a file and commit it — git timestamps it for free.** This is not paperwork: `h2.py` and `h2b.py` already disagree on the baseline choice, which is that degree of freedom made concrete. No forms, no signatures.

**GATE 2 — build the 69 blind pairs (free)**

Generalise make_morris_inputs.py with --dataset. Morris is spent, so these 69 are the only untouched data left.

**GATE 3 — run H2 blind**

Apply the frozen corrector unchanged. Compare MACE against the single-multiplier baseline. The shuffle control must kill the gain.

**IF H2 PASSES →**

CI excludes zero and the shuffle control dies. Claim: **a distance correction fitted in one lab transfers to others.** The headline the project was built for.

**IF H2 IS INCONCLUSIVE →**

CI spans zero. Do not stretch it. Lead on **H1 replicating across three independent screens** and on the isotonic control finding, and report H2 as underpowered with the power numbers shown.

**IF H2 FAILS →**

Corrected is worse than baseline. **The submitted plan already says a clean failure with controls intact is a result.** Pivot the headline to “when does calibration transfer, and when does it not” — which the Fulco-vs-Morris slope split already hints at.

**IF BORZOI AGREES WITH ALPHAGENOME →**

The both-model claim stands as written in the plan.

**IF BORZOI DISAGREES →**

That is a **finding, not a setback**: the miscalibration is model-specific rather than a property of the task. Report both.

### To do, grouped by what it costs

FREE — today, 20 minutes

- Write `analysis-choices.md`: the seven choices and the pass threshold, committed
- Read AlphaGenome Terms of Use — the plan made it a condition

FREE — this week

- Build inputs for the 69 blind pairs
- D3: reinstate and report the 32 wrong-sign Fulco pairs
- Explain the Morris ratio crossing 1 on near pairs
- Re-run H1 on Morris with the Ensembl TSS table as a check

COSTS MONEY (\~$10–30)

- Borzoi on Morris (needs a GPU)
- Borzoi and AlphaGenome on the 69 blind pairs

PAPERWORK — not blocking the science

- Deviation log (10 rows, dated)
- Advisor reads and dates the plan
- Sign ISEF Form 3
- Submit MIT THINK by 1 Jan
- Email CT HSSHS about the national route
- Answer: is Tarun 16 by 1 July 2027?

### Pivots waiting on a decision

| Decision | Why it is open | Recommendation |
| --- | --- | --- |
| Which set is the blind test? | Morris was spent running H1 on 20 Dec | **Move to the 69. Record Morris as a second first-test.** |
| Restore ENCSR455UGU? | It is the registered held-out set and was never obtained | **No.** 8 pairs against 69. Log the swap with the far-pair counts as the reason. |
| Is H4 dead? | The submitted H1 explicitly names contact frequency | **Stays retired**, but the decline must be written down, not decided in chat. |
| The 32 wrong-sign pairs | The plan promises they are “reported separately”; they are dropped | **Required, not optional.** It is a written commitment. |
| AlphaGenome Terms of Use | Plan says “where its terms permit”; 1,633 calls already made | **Verify before any poster or submission.** |

### Narration

Where we are

Here is the project in one breath. Hypothesis one, that the prediction error grows with distance, has now replicated on three independent screens, including one the correction never touched. Hypothesis three, that fixing the sizes does not wreck the ranking, holds. Hypothesis two, the one the whole project was built to answer, is still unresolved, because no completed blind test exists yet. And hypothesis four, about three dimensional folding, has been retired on evidence.

Zero blind tests

That number, zero, is the one to sit with. Gasperini is the set the correction is fitted on, so it cannot test anything. Fulco was looked at before we chose to fit on Gasperini, so it is not blind. And Morris, which was the blind set, had its blindness spent on the twentieth of December when we ran hypothesis one on it. What remains genuinely untouched is sixty nine pairs across four other screens.

How the plan drifted

Compare what was submitted with what is being done. Fulco was registered as the fitting set and is now a first test. The held out set was registered as an ENCODE accession that was never actually obtained. The estimator changed because isotonic regression failed its own shuffle control. And thirty two pairs the plan promised to report separately are currently dropped. Ten deviations in total, and not one of them is written down.

The three gates

The way forward is three gates in order, and the first two cost nothing. Gate one, write the rules: the deviation log, and the pre analysis plan with thresholds fixed before any result exists. Gate two, build the sixty nine blind pairs. Gate three, run the transfer test. Nothing downstream is claimable until gate one is dated.

If it passes

If the transfer test passes, meaning the corrected error beats a single global multiplier, the confidence interval excludes zero, and the gain dies when the distance labels are shuffled, then the claim is that a correction fitted in one laboratory transfers to others. That is the headline the project was built for.

If it is inconclusive

If the interval spans zero, do not stretch it. Lead instead on hypothesis one replicating across three independent screens, and on the finding that isotonic regression manufactures a downward trend out of pure noise. Report the transfer test as underpowered, and show the power numbers rather than hiding them.

If it fails

And if the correction turns out worse than the baseline, that is still a result, and the submitted plan says so in writing. The headline pivots to a sharper question: when does calibration transfer between laboratories, and when does it not. The split we already see between Fulco and Morris hints that this may be the more interesting question anyway.

The Borzoi branch

One branch sits alongside all of that. Borzoi still has no held out run, because it needs a graphics card. If Borzoi agrees with AlphaGenome, the two model claim stands as written. If it disagrees, that is a finding rather than a setback: it would mean the miscalibration belongs to the model rather than to the task.

What to do next

Finally, what to do. Almost everything blocking this project is free. Writing the deviation log, writing the pre analysis plan, reading the AlphaGenome terms, building the sixty nine pairs, and reinstating the wrong sign pairs all cost nothing but attention. Only the Borzoi runs cost money, and that is ten to thirty dollars. The rest is manual: the advisor signature, form three, and the MIT THINK deadline on the first of January.

V4 · 6 Dec 2026 · 20 narrated steps · all of V3, V2 and V1 kept below · **now 52 steps: 27–29 added in V8, 30–32 in V9, 33–35 in V10, 36–40 in V11, 41–52 in V12**

# Play the project: 20 steps from "what is an enhancer?" to a candidate list a researcher could use

**New in V4:** steps 15 to 20 cover [Block 4](#block4) — the calibrated variant screen, the fetal-haemoglobin biology, and the one honest weak point. Each step has one picture, one idea at AP Biology level, and a spoken narration. Steps 5 to 12 are the work Tarun still has to do, in order. Each one ends at H1, H2, H3, or the final goal named in the submitted title.

**Milestones:** **A** Foundations (1–5) | **B** The registered plan (6–14) | **C** Block 4: the disease (15–20) | **D** Hypotheses sharpened (21–23) | **E** H1 result on real data (24–26) | **F** H2 first run (27–29) | **G** Morris test set (30–32) | **H** Is the data enough? (33–35) | **I** Advisor meeting (36–40) | **J** Correction, distance, folding (41–47) | **K** Next steps (48–52) | **L** Plan vs reality (53–57) | **M** First held-out result (58–63) | **N** The competition calendar (64–70) | **O** H1 replicated (71–74)

**Pick a step number.** The picture (left) and the narration (right) below it change to that step. Press ▶ Play narration (right under the numbers) to hear it.

A | B | C | D | E | F | G | H | I | J | K | L | M | N | O

Voice [x] auto-advance

**Step 1 of 74** **Milestone A · Foundations** · Start · the destination

### Where this story ends

Here is where we are going. The project asks one big question: when an AI model reads DNA and says how much a piece of DNA changes a gene, can we trust that number? To answer it, Tarun has to show three things in order. First, that the AI's mistake has a pattern. Second, that a fix for that pattern works on data from a different lab. Third, that the fix doesn't scramble what the AI already got right. Each step in this story moves toward one of those.

AP Bio link: gene regulation (Unit 6) and what a scientific hypothesis is: a prediction that can fail.

Go deeper: [Research Plan — FINAL](https://claude.ai/artifact/7gJmqYKtKaPMAUCfuBASSK)

The narration uses your browser's built-in voices. Your cloned voice C and Tarun's own voice A aren't available on this page: the voice C clone lives on another machine, and Tarun's recording (`RECORD-ME-V1.md`) hasn't been made yet. The narration text is written so Tarun can read it aloud as-is.

[↑ Contents](#toc)

V12 · 13 Dec 2026 · one-stop page for Tarun's CSEF 2027 project · every earlier version (V1–V11) is kept below, unchanged

# Contents — where we are, and where everything is

**H1 · THE ERROR HAS A PATTERN** Reproduced (V7). Shape is a plateau, then a cliff beyond \~70 kb. **V11:** re-verified 8 Dec from recovered code, 30 of 30 numbers match.

**H2 · THE FIX TRANSFERS** **V12:** Fulco was a first test, not blind (we saw it before choosing the fit set). Half-passes on Fulco (V8). Morris test inputs built in V9: 32 pairs. Model run not started. **V10:** Morris alone has \~33% power; pooling the 5 held-out K562 screens already on disk (101 pairs) gives \~82%.

**H3 · RANKING KEPT** Holds (V8): Spearman moves by about 0.02.

**BLOCKING** GPU run needs Sathya's approval and `nvidia-smi`. Pre-analysis plan not yet written. SRC message not yet sent. **V11:** code and data are now in one repo, `CTSEF-TWG1`.

**NEXT DEADLINES** **Advisor meeting with Mr. Courtemanche, 9 Dec** · RSI 11 Dec (eligible; date from guide sites) · JSHS 14 Dec · MIT THINK 1 Jan · CSEF fair 15 Feb 2027

[▶ Play the 52-step narrative Pictures + narration, from "what is an enhancer?" to folding and next steps](#play) [★ Advisor meeting, 9 Dec Transcript to read aloud, asks, likely questions, timeline (V11)](#v11) [What's new in V10 Is the data enough? Power, sources, what the GPU run will show](#v10) [All 38 artifacts Visual narratives, plans, forms, letters](#artifacts) [What changed and why Version history + corrections log](#changelog)

## By topic

| Hypotheses | [Submitted H1–H3](#submitted) V2 [Decision flow](#flow) V2 [Three necessary conditions](#h6-three) V6 [H3 subtlety](#h6-h3) V6 [Refinements R1–R9](#h6-ref) V6 [Paste-ready wordings](#h6-paste) V6 [Impact of Morris on H1–H3](#v9-impact) V9 |
| --- | --- |
| Results | [H1 reproduced: plateau + cliff](#d7-says) V7 [Findings F1–F3](#d7-three) V7 [H2 first run](#h2-result) V8 [What does not transfer](#h2-shape) V8 [Morris inputs: checks + findings](#v9-find) V9 |
| Plan changes | [Five method changes](#h2-change) V8 [Isotonic vs shuffle control](#h2-control) V8 [Step 4b positive control](#v5-fix) V5 [Four new pre-analysis rules](#v9-impact) V9 [Corrections log](#changelog) |
| Data | [Every dataset, counted](#v10-have) V10 [Have vs need, per hypothesis](#v10-need) V10 [Where to get more](#v10-more) V10 [Raw data, GPU coverage, who to contact](#v10-raw) V10.1 [Where datasets are](#data) V2 [Scoping funnel](#scope5-funnel) V6 [Public data locations](#scope5-data) V6 [Published predictions in hand](#d7-have) V7 [Held-out set audit](#h2-exam) V8 [Morris files on disk](#v9-built) V9 |
| Biology / disease | [Block 4: the variant screen](#block4) V4 [HbF and BCL11A](#b4-bio) V4 [The weak point](#b4-bridge) V4 [AP Bio: why Block 4 matters](#v5-why) V5 [The human part](#v5-human) V5 |
| Novelty | [Verdict](#v5-verdict) V5 [Novelty ledger](#v5-ledger) V5 [New vs published](#b4-new) V4 [Every source](#v5-lib) V5 |
| Competitions | [Routes and deadlines table](#routes) V1 [Status corrections](#v9-status) V9 |
| Distance & folding | [Correction, distance, folding, 70 kb](#v12) V12 [H4: does folding beat distance?](#v12-h4) V12 [V12 next steps](#v12-next) V12 |
| Advisor meeting | [Transcript to read aloud](#v11-say) V11 [Three asks](#v11-ask) V11 [Likely questions](#v11-qa) V11 [Timeline to 15 Feb](#v11-time) V11 [Verified this week](#v11-proof) V11 |
| Next steps | [What the GPU run will show](#v10-run) V10 [V10 next steps](#v10-next) V10 [What's new in V9](#v9) V9 [AI work vs manual work](#v9-next) V9 |

## By version

| [V12](#v12) | 13 Dec · What "correction" means; what distance is; DNA folding; where 70 kb comes from; Fulco not blind; H4 (folding vs distance) proposed; player steps 41–52 |
| --- | --- |
| [V11](#v11) | 8 Dec · Advisor meeting with Mr. Courtemanche: spoken transcript, asks, likely questions, timeline; code recovered and re-verified; repo consolidated |
| [V10](#v10) | 7 Dec · Is the data enough? Every dataset counted; power simulation; nuances; where to get more; what the GPU run will and won't show |
| [V9](#v9) | 7 Dec · Contents panel; Morris inputs built and checked; impact on plan and hypotheses |
| [V8](#h2run) | 7 Dec · H2 first run; held-out swap to Morris; isotonic control flaw |
| [V7](#realdata) | 6 Dec · Real numbers; H1 reproduced; fit on Gasperini; AlphaGenome 2 |
| [V6](#hyp6) | 6 Dec · Hypotheses as three conditions; R1–R9; [data scope](#scope5) |
| [V5](#v5) | 6 Dec · Literature re-audit; novelty ledger; Kircher; 4b fix |
| [V4](#block4) | 6 Dec · Block 4: the HbF variant screen |
| [V3](#play) | 6 Dec · The narrated player (now 32 steps) |
| [V2](#v2) | 6 Dec · The submission, decision flow, datasets |
| [V1](#v1) | 6 Dec · Recap of Comp-1–5 and CTSEF; [artifact shelf](#artifacts) |

Standing rule from V9 on: each new version adds one row to *By version*, adds its sections to *By topic*, refreshes the five status boxes, and adds its player steps. Nothing above or below is deleted.

V12 · 13 Dec 2026 · from questions after the advisor-meeting prep · all of V11 and earlier kept below

# The correction is arithmetic, distance is a stand-in for folding, and folding is the next test

Plain-language version with pictures: [Tarun's project, explained simply](https://claude.ai/artifact/Bus1yioDAGYQf8qu9qYocs) (30-step walkthrough). The player on this page adds steps 41–52 (milestones J and K).

## 1 · What we clarified

- **Correction = arithmetic on the model's output.** corrected = AI number × exp(−(a + b·log10 distance)), with a and b learned on Gasperini. For Borzoi that's ×2.81 at 2 kb and ×8.30 at 100 kb. The model itself is never changed. MEASURED `h2final.py`
- **Distance = letters along the string**, from the middle of the switch to the gene start. Checked by hand on the FTL row: 48,965,372 − 48,962,508 = 2,864. MEASURED
- **DNA folds.** A far switch can touch its gene through a loop, so sequence distance is only a stand-in for 3D contact. INFERRED from general biology
- **70 kb is a data-picked round number:** the boundary of Gasperini's last quartile (67 kb for Borzoi, 69 kb for AlphaGenome 2). The correction doesn't use it. MEASURED `h1.txt`
- **Fulco was not a blind test.** The code keeps Fulco out of the fit, but the switch of fit set was decided after seeing Fulco. The blind test is the pooled five-screen run. INFERRED
- **Folding data exists and is public.** Fulco 2019 built the Activity-by-Contact model on it; K562 Hi-C is in GEO GSE63525 (Rao 2014); AlphaGenome predicts contact maps. We just never downloaded it. MEASURED from sources

## 2 · Proposed H4: does folding beat distance? NOT RUN

Look up K562 Hi-C contact for each switch–gene pair. Compare four corrections, each learned on Gasperini and frozen: M0 one number, M1 distance, M2 contact, M3 both. Test on unseen screens with the same bootstrap and shuffle check. H4 passes only if M2 or M3 beats M1 with the whole 95% range below zero.

Checks before running it: a novelty check, the ABC thesis section on distance vs Hi-C, hg19→hg38 coordinates, and a rule for pairs closer than one Hi-C bin.

## 3 · V12 next steps

1. Write the pre-analysis plan (H2 blind test + H4), dated and read by Mr. Courtemanche.
2. Build inputs for the five pooled screens; GPU run (Sathya's approval + `nvidia-smi`).
3. Download K562 Hi-C on the local machine; contact lookup script.
4. Novelty check and the ABC thesis.
5. January: H2 analysis, H4, Block 4. Late January: board. 15 Feb: fair.

---

V11 · 8 Dec 2026 · prep for Tarun's meeting with Mr. Kyle Courtemanche (Newington High), 9 Dec · all of V10 and earlier kept below

# Advisor meeting, 9 Dec: three results, three changes, three asks

A transcript Tarun can read aloud as written: 668 words, about 5 minutes at a calm pace. The focus is on process: what was registered, what changed and why, what needs a signature, and the timeline to 15 Feb. The science is kept at AP Biology level. Every number comes from `CTSEF-TWG1\analysis\VERIFY-REPORT.md`.

[Transcript](#v11-say) [Asks](#v11-ask) [Likely questions](#v11-qa) [Timeline](#v11-time) [Verified this week](#v11-proof)

MEASURED rerun 8 Dec INFERRED our proposal NOT CHECKED unverified

## 1 · The transcript (read aloud)

Bring one printed page: the timeline table below and the plain-English result card. If he asks to see the code, open `analysis\scripts\h2final.py` and run `python analysis\scripts\h2final.py` from the repo folder. The run takes seconds.

1 · Opening · \~15 s

Thank you for making time, Mr. Courtemanche. I'd like to use about ten minutes. First, where the project stands. Second, what I changed in the method and why. Third, three things I need from you before the winter break.

2 · The project in thirty seconds · \~45 s

AI models can now read raw DNA and predict how much an enhancer, a switch that can sit far away from a gene, turns that gene up. The models get the order of the switches mostly right, but they get the size wrong, and the error gets worse the farther the switch is from the gene. Published benchmarks have measured that error. Nobody has corrected it, and nobody has tested whether a correction still works on a different lab's experiment. That is my project: build the correction, freeze it, and test it on data it has never seen.

3 · Result one: the error has a pattern · \~30 s

Hypothesis one is supported. I used published predictions from three models on two public CRISPR screens. On the larger screen, Gasperini, Borzoi predicts only about a fifth of the measured effect. On the Fulco screen the shortfall is about ten times worse for the farthest switches than for the nearest ones. The shape is interesting: roughly flat up to about seventy thousand base pairs, then a cliff.

4 · Result two: the fix partly transfers · \~45 s

Hypothesis two is half supported. I fitted the correction on Gasperini, froze it, and applied it unchanged to Fulco. The error score dropped from about three with no correction, to one point five five with one simple multiplier, to one point three six with the distance correction. The confidence interval for that last improvement does not include zero, and AlphaGenome 2 shows the same pattern. But the steepness did not transfer: Fulco's decline is about twice as steep. So the level of the correction carries over, and the slope depends on the experiment.

5 · Result three: ranking is kept · \~15 s

Hypothesis three holds. Correcting the sizes barely changes the order. The rank correlation moves by about two hundredths.

6 · What I changed, and why · \~45 s

I made three changes to the method. The title and the three hypotheses are the same. One: I fit on Gasperini instead of Fulco, because Fulco has only a handful of far pairs. Two: the held-out test set. The registered one, Reilly, has eight usable pairs and only one far one, so it cannot test hypothesis two. I moved to Morris, then simulated the statistics and found Morris alone would miss a real effect two times in three. Pooling five independent K562 screens gives one hundred and one pairs and about eighty-three percent power. Three: I switched from isotonic to linear regression, because my own shuffle control showed that isotonic regression produces a fake downward trend even from scrambled data.

7 · What I verified this week · \~30 s

The code from the sixth of December was lost in a chat file, so this week we recovered the seven scripts word for word from the transcript and reran them from the raw data. All thirty recorded numbers reproduced. I reran them on our own computer too, and they match. Everything now lives in one folder, CTSEF-TWG1, which goes to a private GitHub repository.

8 · What is still weak · \~30 s

I want to be upfront about the limits. Fulco has only three far pairs for Borzoi, and my two slope p-values are not corrected for testing two models. The run on the pooled held-out screens has not happened yet, because it needs a GPU. The disease part, Block 4, has not started. And the scripts were written with an AI assistant, Claude. I'm disclosing that on Form 2A, and I need to be able to explain every line myself.

9 · What I need from you · \~45 s

Three asks. First, I'm writing a pre-analysis plan this week that fixes every rule before the GPU run. Could you read it, and date or sign it, so it's on record before the results exist? Second, the held-out set changed from what I registered. Can you help me decide whether CSEF's review committee needs to be told, and which forms need your signature? Third, could you look at my timeline to the fifteenth of February and tell me if it's realistic, and could we set a regular check-in? Thank you.

## 2 · What I need from you (leave these with him in writing)

1. **Read and date the pre-analysis plan**. Written this week, before the GPU run, so the rules are on record before any results exist.
2. **SRC / forms**. Does changing the held-out set (Reilly → five pooled K562 screens) need a notice to CSEF's review committee? Which forms need your signature?
3. **Timeline and check-ins**. Is the plan to 15 Feb realistic? A regular check-in time.

NOT CHECKED Which CSEF and ISEF forms need a teacher's signature depends on his role (adult sponsor, designated supervisor or advisor only), and on whether CSEF treats a change of held-out dataset as a change to the research plan. That is why these are questions, not statements. INFERRED The project is computational only and uses public, de-identified data, so no human-subjects or lab-safety approvals are expected.

## 3 · Questions he may ask, with short answers

Q1 · Isn't this just curve-fitting?

The correction is frozen before it sees the test data, it has to beat a one-number baseline, and a shuffle control checks it isn't an artefact. The shuffle control is how I caught the isotonic problem.

Q2 · What if hypothesis two fails?

That's still a result: it means the correction is specific to one experiment. I'd report it with the controls intact. The power simulation is there so a failure would be a real answer, not just too little data.

Q3 · Which parts did the AI do, and which did you?

Claude helped write the analysis scripts and the documents. I chose the question, and I have to understand and defend every step. It's disclosed on Form 2A: the scripts were written on 6 Dec, recovered and rerun on 8 Dec, and every prediction comes from Alan Murphy's published outputs.

Q4 · Do you need a lab or human subjects?

No. It's computational only, using public data that's already de-identified and covers no human subjects. The risk assessment (Form 3) covers computer use.

Q5 · Why does this matter to patients?

Most disease-linked DNA changes sit in switches like these, not in genes. Deciding which one matters means knowing how big its effect is, not just its rank. Block 4 tests this on the fetal-haemoglobin switch (BCL11A) linked to sickle-cell disease.

Q6 · Why not run the model yourself?

For hypothesis one and the first test of hypothesis two I used published predictions, so the numbers can be checked. Only the held-out run needs new predictions, and that needs a GPU.

## 4 · Timeline to the fair INFERRED proposed, for him to check

| By 14 Dec | Pre-analysis plan written, dated and reviewed; inputs built for the five pooled screens |
| --- | --- |
| By 21 Dec | GPU run: Borzoi on about 101 held-out pairs |
| Early Jan | H2 analysis, exactly as the plan says, with controls |
| Mid Jan | Block 4: calibrated variant screen (BCL11A) |
| Late Jan | Abstract, board, write-up; update forms if needed |
| Early Feb | Practise the judge pitch |
| 15 Feb 2027 | CSEF fair |

The GPU run depends on Sathya's approval and on whether the local GPU is enough (`nvidia-smi`). If it slips past 21 Dec, the Block 4 dates move with it. The fair date stays fixed.

## 5 · Verified this week (8 Dec) MEASURED

- The 6 Dec analysis code existed only as a file card in the Tarun-Comp-4 chat. The seven scripts were recovered **word for word** from its transcript; the only edit turns hardcoded paths into flags (`--results`, `--bench`, `--out`).
- Rerun from the raw benchmark CSVs: **all 30 recorded numbers reproduce**. Examples: Borzoi error score 2.989 / 1.547 / 1.362; primary endpoint −0.185, CI \[−0.325, −0.039\]; slope difference p = 0.014 (Borzoi) and 0.041 (AlphaGenome 2).
- Rerun on Windows: `ds`, `h1`, `h2` and `h2final` match byte for byte. `h2b` and `h2c` differ only in the sign of a zero (−0.0000 vs +0.0000) on one interval bound, which doesn't change any verdict.
- New nuance: the isotonic shuffle control clearly fails for Borzoi (71% of the span survives the shuffle). For AlphaGenome 2 it passes only by a hair, with the interval's lower bound at +0.0003, while 84% of the span survives. The switch to linear regression stands, and the write-up should cite both models.
- One repo, `CTSEF-TWG1` (168 files, 8.1 MB), for GitHub `tsat2026/CTSEF-TWG1` (private). Personal and admin files stay out.

Not shown by this check: that the scripts are byte-identical to the lost zip; anything about the pooled held-out run, which hasn't been executed.

---

V10 · 7 Dec 2026 · data-adequacy deep dive (chainaim-prelim-research + chainaim-deep-dive) · all of V9 and earlier kept below

# Is the data enough? For H1, yes. For H2, Morris alone is not — but the fix is already on disk

Every count below was measured today from the benchmark files on disk, or simulated from the published predictions. The simulation script is `MORRIS\analysis\power_h2_slope.py`.

[What we have](#v10-have) [Have vs need](#v10-need) [Nuances](#v10-nuance) [Where to get more](#v10-more) [What the GPU run will show](#v10-run) [Next steps](#v10-next)

MEASURED counted or run today INFERRED our reasoning or design NOT CHECKED unverified

## 1 · What we have: every screen in the benchmark, counted

#### Correction (V10.1): "on disk" means processed tables, not raw data

V10 first said "the data to settle H2 is already on disk". Checked file by file: `CTSEFProject\DATA\` holds **236 files, 18.7 MB in total** MEASURED. They are **processed summary tables, one row per enhancer–gene pair** (effect size, p-value, power, distance), plus published model predictions, gene annotations, Gasperini's guide *positions*, and the `ENCODE_CRISPR_data` *pipeline code*. There are **no raw data**: no single-cell counts, no sequencing reads, no per-guide or per-replicate measurements.

The H1/H2/H3 tests need one measured effect per pair, which the processed tables provide, so the counts below stand. What raw data would add is listed in section 4b.

"Usable" means: significant knockdown, more than 990 bp from the gene, and inside Borzoi's 262 kb reach. Only usable pairs can calibrate a magnitude. MEASURED

| Screen | Role | Cell | Tested | Usable | Beyond 70 kb | Enhancers | Low-power hits |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Gasperini 2019 | fit set | K562 | 5,299 | 328 | 57 | 328 | 57 |
| Nasser 2021 (Fulco) | fit-side | K562 | 3,751 | 82 | 13 | 72 | 15 |
| Schraivogel 2020 | fit-side | K562 | 1,306 | 22 | 1 | 19 | 2 |
| Morris 2023 | held-out | K562 | 184 | 32 | 13 | 29\* | 7 |
| Xie 2019 | held-out | K562 | 441 | 36 | 9 | 37\* | 4 |
| Klann 2021 | held-out | K562 | 33 | 16 | 5 | 19\* | 15 |
| DC-TAP (K562) | held-out | K562 | 1,252 | 9 | 3 | 12\* | 1 |
| Reilly 2021 | held-out (registered) | K562 | 8 | 8 | 1 | 8\* | 8 |
| Guckelberger (HCT116) | held-out | HCT116 | 396 | 20 | 12 | 34\* | 5 |
| Nasser 2021 | held-out | GM12878 / Jurkat | 143 | 22 | 4 | 22\* | 2 |
| DC-TAP (WTC11) | held-out | WTC11 | 1,921 | 14 | 1 | 14\* | 0 |

\* Enhancer count before the 262 kb filter. "Low-power hits" = significant pairs with under 50% power to detect a 25% effect. The **five green rows are all K562, all held-out, and all already on disk: 101 usable pairs, 31 beyond 70 kb** — against Morris's 32 and 13. MEASURED

**No leakage:** none of the 118 held-out K562 positives matches a training positive (same gene, same 1 kb element bin). MEASURED

**Punchline.** The project never had a data shortage. It had a data *routing* problem: the held-out screens that can settle H2 were sitting in the same file as Morris.

## 2 · Have vs need, hypothesis by hypothesis

The H2 question V8 left open is whether the distance *slope* transfers. V8 saw Fulco's slope differ from Gasperini's by about −0.79. How many held-out pairs does it take to detect a difference that size? Simulated from Gasperini's real residual scatter (SD ≈ 1.43 for Borzoi, 1.48 for AlphaGenome 2), 3,000 runs each: MEASURED

| Held-out test set | Pairs | Beyond 70 kb | Power, Borzoi | Power, AlphaGenome 2 |
| --- | --- | --- | --- | --- |
| Morris alone | 32 | 13 | 34% | 33% |
| Morris-like mix | 60 | — | 53% | 51% |
| All 5 held-out K562 screens | 101 | 31 | 83% | 81% |
| Morris-like mix | 150 | — | 85% | 83% |

**80% power is the usual bar.** Morris alone would miss a real slope difference two times in three. INFERRED The simulation treats pairs as independent and uses Gasperini's scatter, so real power is somewhat lower — shared enhancers (V9 M2) and a noisier held-out screen both cut it.

| Question | Data needed | Data we have | Verdict |
| --- | --- | --- | --- |
| H1 · does the error follow distance? | A few hundred pairs, with a real far band | Gasperini: 379 same-sign pairs with predictions, 87 beyond 70 kb (V7) | Enough |
| H2 · does the slope transfer? | \~100 held-out pairs, \~30 far (for 80% power) | 32 / 13 in Morris; 101 / 31 if all five K562 screens are run | Not enough — fixable from disk |
| H2 · does the level beat the baseline? | Fewer: V8 already showed it on Fulco's 46 | 32+ | Likely enough |
| H3 · is ranking kept? | Enough pairs per band to report a Spearman | 101 overall; small per band | Enough overall; per-band reported with n |
| Block 4 · does an element-level fix apply to single letters? | Measured single-letter effects in their native place, ideally erythroid | Kircher 2019 (on a plasmid, no native distance); Canver 2015 (BCL11A tiling) | Partial — the real gap |

## 3 · Nuances in the data we have

N1 · THE HELD-OUT SCREENS USE DIFFERENT ASSAYS

Gasperini, Morris, Xie and DC-TAP read out by single-cell RNA; Fulco and Reilly by FlowFISH; Klann by sorting. NOT CHECKED exact assay per screen against each paper. INFERRED This is useful, not a nuisance: if held-out slopes group by assay rather than by model, that answers V8's sharper question — is the steepness a property of the model or of the experiment?

N2 · SOME SCREENS ARE ALMOST ALL WEAK TESTS

Klann: 15 of 21 hits are low-power. Reilly: 8 of 8. MEASURED Their measured effects are the most likely to be inflated, so they get the V9 rule: report H2 with and without them.

N3 · LONG-RANGE PAIRS ARE RARE BY NATURE, NOT BY ACCIDENT

The 2025 DC-TAP-seq study found that most real enhancer effects are small (under 10%) and act over short distances (under 100 kb). READ (GEO GSE303901 summary) INFERRED So the far band will always be thin in any unbiased screen. That makes every far pair valuable, and makes pooling screens the right strategy rather than waiting for one big one.

N4 · THE SAME SCREEN IS COUNTED DIFFERENTLY IN TWO PLACES

Gasperini in the benchmark: 328 usable, 57 far. Gasperini in the prediction repo: 379 same-sign pairs, 87 far. MEASURED The two projects filter differently. The fit uses the prediction repo's version, so the write-up must say which one and why.

N5 · ONLY K562 HAS ENOUGH MODEL TRACKS

Borzoi has 94 RNA tracks for K562 against 3 for HCT116 (V8). So the 56 non-K562 held-out pairs can't be scored like-for-like with Borzoi. NOT CHECKED whether AlphaGenome 2 covers HCT116, GM12878 or WTC11 better.

N6 · THOUSANDS OF NON-SIGNIFICANT PAIRS ARE UNUSED

The K562 held-out screens tested 1,918 pairs; 118 were significant. MEASURED INFERRED Non-significant pairs can't calibrate a size, but they can check one thing: after correction, the model should not start predicting big effects where the lab saw none. That is a cheap false-alarm check worth adding to H3.

## 4 · Where to get more data, ranked by value per effort

| # | Source | Adds | Effort | Status |
| --- | --- | --- | --- | --- |
| 1 | Xie, Klann, DC-TAP (K562), Reilly — already in the benchmark file on disk | +69 pairs, +18 far. Takes H2 from \~33% to \~82% power | Low: same input builder with a different `--dataset-label`; \~3× the GPU time | Ready to build |
| 2 | Raw Morris STING-seq results | The paper screened far more elements than the 184 pairs the benchmark kept | Medium: download, apply the same filters | NOT CHECKED |
| 3 | Full DC-TAP-seq dataset (GEO GSE303901) | K562 and WTC11 screens beyond the pilot pairs in the benchmark | Medium | NOT CHECKED how many extra K562 positives |
| 4 | ENCODE4 CRISPRi screens (ENCODE portal) | 332 confirmed K562 CRE–gene links in the multicenter analysis; some overlap the benchmark | Medium-high: harmonize units and build | READ count; overlap NOT CHECKED |
| 5 | Raw Reilly ENCSR455UGU | Possibly more than the curated 8 pairs | Medium; the effect-unit join risk is still open (V6) | Open since V8 |
| 6 | Variant-FlowFISH (Martyn et al.; IGVF data portal) | Measured single-letter edits in their *native* place, for Block 4's bridge test | Medium; it covers PPIF in immune cells, not erythroid | READ summary |
| 7 | Canver 2015 BCL11A in-situ tiling | Native, erythroid, at the therapy target | Medium: supplementary tables | Named in V5; not downloaded |

INFERRED **Do #1 before the GPU run, not after.** Running 32 pairs now and 69 later would split H2 into two underpowered tests. One run on 101 pairs, written into the pre-analysis plan first, is cleaner and only costs GPU time.

## 4b · Raw data, what the GPU run covers, and who to contact

| Gap | Why it matters | Fixed by the GPU run? | Fixed by public raw data? | Needs the authors? |
| --- | --- | --- | --- | --- |
| Predicted effect for held-out pairs | H2 and H3 cannot be scored without it | **Yes** — this is the only thing it fixes | — | Maybe not: the prediction repo's authors may already have run these screens (ask first; could save the GPU run) |
| Assay noise ceiling (R4) | Separates model scatter from experiment scatter | No | Partly: GEO/ENCODE raw files allow replicate-level effects NOT CHECKED per screen | Possibly, for replicate tables not deposited |
| Effect units harmonised across screens | Pooling screens assumes one scale | No | Yes in principle: re-run the benchmark pipeline on raw files | Licence for `ENCODE_CRISPR_data` (none in the repo) |
| Pairs the benchmark filtered out (e.g. rest of Morris's elements) | More pairs, especially far ones | No | Partly: paper supplements and GEO NOT CHECKED | If per-pair tables were not deposited |
| AlphaGenome 2 predictions (lead model) | H2 for the lead model | No — Borzoi only | — | No: API terms to read |
| Single-letter, native, erythroid effects (Block 4) | The bridge test | No | Partly: Kircher (GEO GSE126550), Canver 2015 supplements | Possibly, for BCL11A-region data |

### Public raw sources (check these before contacting anyone)

- **Gasperini 2019** — GEO `GSE120861` (single-cell CRISPRi). READ accession (V2)
- **Fulco 2019** — paper supplementary tables. NOT CHECKED whether guide-level counts are included
- **Reilly 2021** — ENCODE `ENCSR455UGU`
- **DC-TAP-seq** — GEO `GSE303901` READ
- **ENCODE4 CRISPR screens** — ENCODE portal
- **Morris 2023, Xie 2019, Klann 2021** — accessions NOT CHECKED

### Who to contact, and what to ask (only after the public check)

| # | Who | Ask | Value |
| --- | --- | --- | --- |
| 1 | Authors of `seq2func_crispri_eval` (Murphy & Koo) | Do predictions already exist for the held-out benchmark screens (Morris, Xie, Klann, DC-TAP, Reilly)? | Could replace the GPU run entirely, with identical settings to the fit set |
| 2 | Maintainers of `CRISPR_comparison` / `ENCODE_CRISPR_data` (Engreitz lab) | Licence for the unlicensed pipeline; newest benchmark version; any replicate-level tables | Clears the licence flag; harmonised units; noise ceiling |
| 3 | Morris 2023 (STING-seq) authors | Full per-element effect table beyond the 184 benchmark pairs | More held-out pairs |
| 4 | BCL11A enhancer groups (Bauer / Canver) | In-situ single-variant effect tables | Block 4 bridge, at the therapy target |

INFERRED Order: #1 first, because a yes saves both money and a week. Outreach is sent by Tarun, in his own words, and disclosed on ISEF Form 2A as support received. Author names beyond those on the repos and papers above are NOT CHECKED.

## 5 · What the pending GPU run will show, and what it won't

The run asks Borzoi, for each held-out pair: how much does expression drop when this enhancer is scrambled? That gives the missing *predicted* column. Everything else is already on disk.

IT WILL SHOW

#### Four answers

- **H1 again:** does the plateau-then-cliff appear in new screens?
- **H2 level:** does the frozen Gasperini correction beat one global multiplier on unseen screens?
- **H2 slope:** is the held-out slope like Gasperini's or like Fulco's — and does it group by assay?
- **H3:** is ranking against the measurements kept?

IT WILL NOT SHOW

#### Three gaps

- **AlphaGenome 2**, the lead model since V8 — it runs through Google's API, whose terms are unread. This run is Borzoi only.
- **Single-letter effects** for Block 4.
- **Non-K562 cells**, because of the track gap (N5).

POSSIBLE OUTCOMES

#### Each is a result

- **Beats baseline, slope like Gasperini:** the fix transfers across single-cell screens; Fulco was the outlier.
- **Beats baseline, slope differs:** level transfers, steepness is assay-dependent — V8's finding, now with power.
- **Does not beat baseline:** H2 fails cleanly, with controls intact.

INFERRED Cost scales with pairs: \~4,800 forward passes for 32 pairs means roughly 15,000 for 101 — about 3–5 h on an A10G or 10–15 h on an RTX 3060.

## 6 · Next steps

### AI can do these (no GPU, no approval)

1. **Build inputs for all five held-out K562 screens** with `make_morris_inputs.py --dataset-label`, one folder each plus a pooled folder and manifest.
2. **Pre-analysis plan V1**: V8's five changes, V9's four rules, and V10's: pool the five screens; primary H2 test on the pool; per-assay slopes as secondary; the false-alarm check (N6).
3. **Re-run the power simulation with enhancer-level resampling**, for an honest number.
4. **Check sources #2–#4**: how many extra K562 positives exist in raw Morris, full DC-TAP and ENCODE4.
5. **Read the AlphaGenome API terms** (lead model) and check its track coverage for non-K562 cells.

### Manual — Sathya / Tarun

1. Approve pooling the five screens into one run (changes the run size from 32 to \~101 pairs).
2. Paste `nvidia-smi` output — decides local GPU or AWS.
3. Approve the run.
4. SRC message to CSEF: the held-out set is now "five independent K562 screens, Morris the largest" rather than one screen.

Not checked in V10: assay type per screen; raw Morris, full DC-TAP and ENCODE4 counts; AlphaGenome track coverage; the effect of shared enhancers on power. Each is listed above as a next step.

---

V9 · 7 Dec 2026 · Morris held-out inputs built · all of V8 and earlier kept below

# The Morris test set is ready: 32 pairs, not 35 — and four rules it adds to the plan

V8 picked Morris 2023 (STING-seq) as the held-out screen. V9 pulled it out of the benchmark, put it in the exact format the Borzoi code expects, and checked it on a CPU. No model has been run. Files live in `CTSEFProject\MORRIS\`.

[What was built](#v9-built) [Checks and findings](#v9-find) [Impact on plan and hypotheses](#v9-impact) [Which earlier pages this updates](#v9-old) [Status corrections](#v9-status) [Next steps](#v9-next)

READ read from files or code in this session INFERRED our reasoning NOT READ unverified

## 1 · What was built

Where Morris lives: the `heldout_5_cell_types` file of the `CRISPR_comparison` benchmark, label `Dataset = "Morris"`, not the K562 training file. READ

| Filter | Pairs left | Why |
| --- | --- | --- |
| Morris rows, K562 | 184 | Every pair the screen tested |
| Regulated = TRUE | 35 | Only significant knockdowns carry a measured size to calibrate against — same rule as Gasperini's input file |
| Inside Borzoi's window | 32 | Borzoi sees 262,144 letters each side of the gene start. HSP90AA1 (465 kb), PCBP2 (852 kb) and DENR (940 kb) are out of reach |

### Files on disk

- `make_morris_inputs.py` — builds the inputs; every setting is a flag (`--dataset-label`, `--seq-len`, `--min-enh-dist`, `--tss-source collapsed|ensembl`, `--low-power-threshold`, `--out-dir`)
- `morris_dataset.py` — a Morris loader built on the repo's own Gasperini loader; only the file-reading step differs
- `test_morris_borzoi.py` — the GPU runner, generated from the repo's Gasperini runner; adds `--limit` (smoke test) and `--exclude_low_power`
- `inputs\` (main) and `inputs_alt_ensembl_tss\` (sensitivity) — pairs, gene starts, exons, and `MANIFEST.json` with SHA-256 fingerprints of every input and output

INFERRED `MANIFEST.json` is the project's first real provenance record — the "signed receipt" from the submitted title, in working form.

## 2 · Checks passed, and six findings

DIRECTION

32 / 32 OK

Every measured effect is a knockdown, 0.07 to 0.67, on the repo's own scale (fold change = 1 + EffectSize, as for Fulco).

DISTANCES

WITHIN 2 bp

Distances computed here match the benchmark's own `distanceToTSS`.

EXONS

32 / 32 GENES

Fetched from Ensembl the same way the repo did for Fulco and Gasperini. 3 to 109 exons each, no failures.

LOADER

RUNS

The repo's own filters keep all 32; the 2-pair smoke-test flag works.

M1 · THE LONG-RANGE TEST IS 13 PAIRS, NOT 16

V8 counted 16 Morris pairs beyond 70 kb. All three pairs Borzoi cannot reach are long-range, so **13 remain**. Still four times Fulco's 3, but smaller than planned. READ

M2 · 32 PAIRS, ONLY 26 ENHANCERS

One chr19 element controls APOE, APOC1 and NECTIN2; HBA1/HBA2, CD52/SH3BGRL3, TFRC and FCMR also share. READ INFERRED Pairs that share an enhancer are not independent, so confidence intervals must resample enhancers, not pairs, or they will look tighter than they are.

M3 · SEVEN LOW-POWER HITS

Seven pairs had under 50% power to detect a 25% effect (lowest: FCMR 0.04). READ INFERRED When a weak test still comes out significant, the measured effect tends to be too big ("winner's curse"). That makes the model look more shrunk than it is — which flatters the correction. So they are flagged, not dropped, and H2 is re-run without them.

M4 · WHERE A GENE "STARTS" IS NOT SETTLED

For 11 of 32 genes, the benchmark's gene start and Ensembl's differ by more than 1 kb (PIK3CB 76 kb, SLC43A3 30 kb, EXOC6 22 kb). Five of them are long-range pairs. READ Distance is the only input to the correction, so this choice moves the answer. Main analysis: the benchmark's own start (its distances match the measurements). Sensitivity: Ensembl's.

M5 · A FEW EXONS BELONG TO NEIGHBOURS

The repo's exon lookup picks up exons of an overlapping neighbour gene for 10 of 32 genes (16 of 1,428 exons). Gasperini's table has the same quirk (84 of 331 genes), so the comparison stays like-for-like. READ

M6 · TWO SMALL NOTES

EGFL7 (2.7 kb) and B3GNT2 (2.1 kb) are longer than the 2 kb that gets shuffled. WDR61 is now named SKIC8 in Ensembl (same ID). READ

## 3 · Impact on the project as submitted, and on each hypothesis

| Part of the submitted plan | What V9 changes |
| --- | --- |
| Title and final goal | Nothing. Still "trustworthy genomic AI: correct, validate independently, with provenance". |
| Fitting set | Nothing new. Gasperini since V7. |
| Held-out set | Morris confirmed usable: 32 pairs, 13 long-range, same cell type and readout tracks as the fitting set. |
| Estimator | Nothing new. Unconstrained fit since V8. |
| Controls and statistics | Bootstrap must resample by enhancer (M2). TSS source must be fixed in advance (M4). Low-power sensitivity added (M3). |
| Provenance | First working manifest exists (`MANIFEST.json`). |
| Block 4 (HbF screen) | Nothing. BCL11A (55–62 kb) and HBS1L-MYB cores (71–84 kb) are well inside the 262 kb window. |

H1 · EXISTS?

#### Unaffected

Morris will be a third screen on which to re-check the plateau-and-cliff shape once predictions exist, with 13 far pairs.

H2 · GENERAL?

#### Directly affected

Morris is now the test that decides it. The far band rests on 13 pairs; 5 move with the TSS choice; 2 are low-power. Each needs a rule written down before the run, or the result can be argued either way.

H3 · SAFE?

#### Unaffected in principle

Spearman on 32 pairs is computable. Per-band checks will have small counts, so every band reports its n.

**Bottom line.** The hypotheses do not change. V9 adds four *method* rules: (1) exclude pairs outside the model's window; (2) resample by enhancer; (3) benchmark TSS as primary, Ensembl TSS as sensitivity; (4) report H2 with and without the 7 low-power pairs. Like V8's five changes, these go into the dated, hashed pre-analysis plan **before** the GPU run, and into the SRC message to CSEF.

## 4 · Which earlier pages this updates

| Earlier page | What it said | What V9 adds |
| --- | --- | --- |
| [V8 · held-out audit](#h2-exam) | Morris: 35 pairs, 16 beyond 70 kb | 32 within Borzoi's reach, 13 beyond 70 kb |
| [V8 · what must change](#h2-change) | "Needs a Morris dataset loader" | Built and checked (section 1) |
| [V7 · the far band decides everything](#d7-design) | Count the long-range pairs before fitting | Done for Morris: 13 |
| [V6 · refinements R6–R8](#h6-ref) | Thresholds must be pre-declared | Four more rules join them (section 3) |
| [Research Plan — FINAL](https://claude.ai/artifact/7gJmqYKtKaPMAUCfuBASSK) | Held-out = Reilly HCR-FlowFISH | Morris, with the reasons in V8 and the inputs in V9 |
| [Multi-Angle View V4](https://claude.ai/artifact/UkFpkiu6UL4494KfrDMuxw) | Provenance as a signed manifest | First real manifest written |
| [Visual Track V1](https://claude.ai/artifact/7XPLfydq17GTrt7vXvMiiY) | Week 2: "run the AI on every pair" | Inputs ready; run waits on approval |
| [Visual Narrative V3](https://claude.ai/artifact/S6DBZ9dFQz2mL1pW4FDjZ3) | The registered story | Still correct; this page's player carries the newer steps |

## 5 · Status corrections

- **RSI:** the [routes table](#routes) says "advised skip" and asks about age. Tarun is a junior (class of 2028) and his age clears the bar, so he is eligible. Guide sites give the deadline as **11 Dec 2026, 11:59 pm ET** — still open on 7 Dec. NOT READ CEE's own deadline page was not loaded.
- **Project folder:** it is `C:\SATHYA\CHAINAIM3003\mcp-servers\TARUN\RESEARCH\CTSEFProject\`. Inside it are `DATA\` and now `MORRIS\`. **There is no `DESIGN\` folder yet**, so files earlier pages place there have not been extracted. READ

## 6 · Next steps to add the remaining insights

### AI can do these now (no GPU, no approval)

1. AI **Pre-analysis plan V1** — R6/R7/R8 thresholds plus V8's five changes and V9's four rules, dated and SHA-256 hashed. Must exist before the run.
2. AI **Morris scoring script, written before the run** — fit on Gasperini, freeze, score Morris; primary and all sensitivity versions fixed in advance.
3. AI **Correct the two V8 slope p-values** for testing two models.
4. AI **Re-check plateau vs cliff** with finer bins and bootstrapped intervals (H1b).
5. AI **Raw Reilly file and its Author Correction** — ENCSR455UGU may have more pairs than the curated 8.

### Manual — Sathya / Tarun (one at a time)

1. YOU Paste `nvidia-smi` output — decides local GPU vs AWS.
2. YOU Approve the Morris run.
3. YOU Create `CTSEFProject\DESIGN\` and extract `CTSEF-session-2026-12-06.zip` into it.
4. YOU Send the SRC question to CSEF covering every method change (V8 + V9).
5. YOU Decide on RSI before 11 Dec.
6. YOU Run the 2-pair smoke test, then the full run; copy the results CSV back.

Run command, cost and hardware are in `MORRIS\README.md`: about 4,800 forward passes; 1–1.5 h on an A10G or 3–5 h on an RTX 3060.

---

V5 · 6 Dec 2026 · literature re-audit · everything from V4, V3, V2 and V1 is kept below, unchanged

# Is this actually new? A fresh audit of the literature, and the one thing that just changed in the plan

Before adding anything, the question was asked plainly: **is this novel, unique and creative** — as trustworthy-AI work, and as biology? This section is the honest answer, with the evidence for each part. Two findings below change what Tarun does next. One is good news. One is a correction.

[The verdict](#v5-verdict) [Novelty ledger](#v5-ledger) [The bridge: resolved](#v5-kircher) [Plan change: 4b](#v5-fix) [Scope calculator](#v5-scope) [Why Block 4 matters](#v5-why) [The human part](#v5-human) [Every source](#v5-lib)

READ read from the source today INFERRED our reasoning, not a paper's claim NOT READ still unverified

## VERDICT Yes — but the novel part is narrower and sharper than "we fix AI genomics"

Three separate things get confused when people ask whether a project is new. Separating them is the whole answer.

**THE PROBLEM** Not new That models shrink distal enhancer effects is published and replicated. Tarun cites it. He must never claim it.

**THE FIX + TRANSFER TEST** New Nobody found has built a distance-conditional correction and frozen it for a cross-lab test. The field named this as the next step and did not take it.

**APPLYING IT TO HbF** New, and open A calibrated saturation screen of the fetal-haemoglobin loci does not appear to exist. The biology behind it is a live, unsolved search.

### The strongest single piece of evidence

In September 2026 a preprint reported that AlphaGenome "pervasively underestimates the effects of most causal variants," and that underestimated variants are **enriched far from their target gene**. READ That is Tarun's H1, found independently, in a newer model.

### And here is the opening

That same paper **does not build a correction**. It measures the problem and estimates that effects would need rescaling by roughly 50–100×, which the authors describe as a diagnostic, not a method. It **does not test whether any correction generalises** across datasets, labs or assays. Its proposed future work is to use perturbational data such as MPRAs and CRISPRi-FlowFISH. READ

**Tarun's registered plan is that future work.** He fits on CRISPRi-FlowFISH and tests transfer. The field wrote the next step down in September and he registered it in December.

### What stops this being a slam dunk — stated plainly

- **Post-hoc calibration is a standard technique, not an invention.** A 2026 preprint evaluated ten post-hoc calibration methods for clinical variant-effect predictors, isotonic regression among them. READ Tarun must claim the *application* — distance-conditional calibration of enhancer effect *magnitude* — not the method.
- **Distance-aware post-hoc recalibration already exists in a neighbouring field.** A 2026 method recalibrates immune-receptor binding predictions using a learned distance–performance relationship, post-hoc, with no retraining. READ Different meaning of "distance" — distance from training data, not genomic distance — but a judge could raise it, so Tarun should raise it first.
- **There is a real precedent for the transfer test failing.** In a 2026 single-cell foundation-model study, isotonic calibration cut calibration error 4–7× *without* hurting discrimination — but the calibrators **did not transfer across datasets**: K562-trained calibrators applied to a T-cell dataset got worse, not better. READ INFERRED This is the single most useful citation in this whole audit. It supports H3 in advance, and it makes H2 a genuinely open bet rather than a formality. Good science is a bet you could lose.
- **The window is closing.** The benchmark Tarun builds on now covers six models, and AlphaGenome 2 reaches over 90% of measured knockdowns out to 100 kb — though still under half beyond that. READ INFERRED The distal gap is shrinking in the near range. The far range is where the project should plant its flag.
- **The provenance manifest is the weakest novelty claim.** Signing data and code hashes is good practice, not a discovery. Keep it as rigour, not as a headline.

### Creative?

INFERRED Moderately, and in the way that counts for a fair. The creative move is not the maths — it is the **join**: noticing that the cell line the benchmark data comes from (K562, erythroid) is the same biology as a disease where "how much" is the clinical question, so the correction never has to leave the cell type it was fitted in. Most calibration work stops at the metric. Carrying it through to a named disease, a named therapy target and a named open GWAS question is the original part.

## LEDGER Every claim, sorted into published / new / open

Tap a row to see the evidence. Anything marked **Published** must be cited, never claimed.

Sequence models shrink distal enhancer effects PUBLISHED

Karollus 2023 showed Enformer strongly underestimates enhancer effects, particularly distal ones. Murphy & Koo's 2026 benchmark extended this to six models: all systematically underpredict knockdown magnitude, and the gap widens with enhancer-to-TSS distance. READ. Tarun cites this and must never claim it.

The shrinkage also affects single causal variants PUBLISHED

A Sept 2026 preprint found AlphaGenome pervasively underestimates most causal variant effects, with underestimated variants enriched far from their target gene. READ. Independent support for H1 in a newer model — and it arrived after the plan was written.

Post-hoc calibration of variant-effect predictors PUBLISHED

A 2026 preprint evaluated ten post-hoc calibration methods, including isotonic regression, for clinical variant-effect predictors. READ. The technique is standard. Claim the application, not the method.

Distance-aware post-hoc recalibration as an idea PUBLISHED

A 2026 immune-receptor binding method recalibrates predictions using a learned distance-performance relationship, post-hoc, with no retraining. READ. Different sense of distance, but close enough that Tarun should name it before a judge does.

Saturation mutagenesis of the BCL11A enhancer PUBLISHED

Canver 2015 performed Cas9-mediated in situ saturating mutagenesis of the BCL11A erythroid enhancer and found a discrete functional vulnerability. READ. The wet-lab version of 4a already exists for this one element — which is what makes it a usable control, not a competitor.

A distance-conditional correction for effect MAGNITUDE NEW

No paper found builds one. The Sept 2026 preprint explicitly does not fit or deploy a correction model — it estimates that \~50-100x rescaling would be needed and calls that a diagnostic. READ. This is Blocks 1-2.

Freezing the correction and testing it in another lab's assay NEW

No paper found tests whether such a correction generalises across datasets, labs or assays. READ. The closest precedent is a 2026 single-cell study where calibrators did NOT transfer across datasets — which makes this a real bet, not a formality. This is H2, the primary endpoint.

Calibrated in-silico saturation screen of the HbF loci NEW

No calibration-corrected saturation screen of BCL11A, HBS1L-MYB or HBG1/HBG2 was found. This is step 4a.

A ranked list of distal positions the correction promotes NEW

Step 4c. The one artifact in this project another researcher could directly act on.

Fitting the correction inside the disease's own cell type NEW

K562 is erythroid; Kircher's globin elements were assayed in HEL 92.1.7, also erythroid; PKLR was assayed in K562 itself. READ. So the correction never has to be extrapolated to a new cell type to speak about haemoglobin. INFERRED: this join appears to be unexploited, and it is the most creative part of the design.

Signed provenance manifest for every number NEW

Honest, and good practice — but it is rigour, not a discovery. Keep it out of the headline claim.

Does element-level calibration transfer to single variants? OPEN

Section 6's question, now testable against Kircher's measured single-letter data. Either answer is publishable. The episomal-MPRA limitation bounds what it can show.

Is the distal gap bias, or variance? OPEN

Gate D4. If the error is scatter rather than a systematic offset, no multiplicative fix can work, and the structured null becomes the result.

Can Reilly's CASA scores be converted to Fulco-style percent change? OPEN

The single biggest unresolved data-join risk. Not a calculation — it needs both methods sections read carefully.

Is the field about to close this gap first? OPEN

AlphaGenome 2 now reaches over 90% of measured knockdowns out to 100 kb, though still under half beyond that. READ. The near-range gap is narrowing fast. Plant the flag beyond 100 kb.

## RESOLVED The load-bearing question: which 20 elements did Kircher mutagenise?

V4 section 6 said Block 4 rests on an untested assumption, and that the fix was to check it against Kircher's measured single-letter data — *if* any of those 20 elements were globin-related. They are. READ

### Three of the twenty are erythroid, and one is the exact therapy target

- **BCL11A +58** — enhancer, phenotype listed as **"Sickle cell disease"**, 600 bp, assayed in HEL 92.1.7 (erythroid). GRCh37 2:60,722,075-60,722,674.
- **HBG1** — promoter, phenotype listed as **"Hereditary persistence of fetal hemoglobin"**, 274 bp, HEL 92.1.7. GRCh37 11:5,271,035-5,271,308.
- **HBB** — promoter, thalassaemia, 187 bp, HEL 92.1.7. GRCh37 11:5,248,252-5,248,438.
- **PKLR** — promoter, pyruvate kinase deficiency, 470 bp, assayed in **K562** — the same cell line as the Fulco fitting set.

The full set of 20 plus one ultraconserved element: promoters *TERT, LDLR, HBB, HBG, HNF4A, MSMB, PKLR, F9, FOXE1, GP1BB*; enhancers *SORT1, ZRS, BCL11A +58, IRF4, IRF6, MYC (×2), RET, TCF7L2, ZFAND3*; plus *UC88*. READ

### But read the dynamic range before celebrating

An MPRA can only measure a single-letter effect if the element drives enough expression for a change to be visible. Sorted by wild-type fold change, BCL11A +58 is **second weakest of eleven**:

SORT1 235.3×

IRF4 44.5×

IRF6 17×

ZFAND3 14.3×

UC88 9.3×

TCF7L2 9×

MYC rs11986220 5.5×

ZRS 4.2×

MYC rs6983267 2.8×

BCL11A +58 2.5×

RET 2×

Wild-type fold change over empty vector, from Kircher Supplementary Tables 1 and 2. Bar widths use a square-root scale so the weak elements stay visible beside SORT1.

INFERRED A 1.7× MPRA window leaves almost no room between a real effect and noise. That is very likely why the paper reports BCL11A among the lowest replicate correlations, and with the lowest agreement to DeepSEA scores of any element (0.03). READ **So the bridge test must not be run on BCL11A alone.** If it failed, nobody could tell a real calibration breakdown from a dead assay.

### Design change: run the bridge test across all ten enhancers, with BCL11A as the case study inside it

Ten elements sit at ten different native distances from their genes — which is exactly the axis the correction is a function of. One element at one distance cannot test a distance-dependent rule. Pooling gives power *and* spans the range.

The promoter table then becomes a **free negative control**: at distance ≈ 0 a well-formed distance correction should do almost nothing to HBB, HBG1 and PKLR. If it does something large there, the correction is misspecified. INFERRED

### The limitation that has to be stated with it

INFERRED Kircher is an **episomal MPRA** — the element sits on a plasmid, so it has **no native element-to-TSS distance**. The registered plan already excludes episomal MPRA as a *fitting* set for exactly this reason, so using it as a *test* is not a contradiction. But it bounds what the test can show:

- **It can test:** whether single-letter predictions are calibrated in size against measured single-letter effects, and whether applying the correction at each element's native genomic distance improves or degrades that agreement.
- **It cannot test:** whether the distance slope itself carries over to single letters — because the assay has no distance in it.

V5 states this limitation rather than letting a judge find it. That is the same move as V4 section 6, applied one level deeper.

## PLAN CHANGE Step 4b's positive control, as written, cannot work

### The Bauer variant is in +62. Kircher mutagenised +58.

V4 step 4b says the screen "must rediscover the Bauer motif-disrupting variant." That variant is **rs1427407**, and it had the strongest association to HbF level of any common variant in the enhancer (P = 7.23 × 10⁻⁵⁰). It sits **directly at the centre of a GATA1 and TAL1 binding peak in DHS +62**. READ

Kircher's construct is **+58 only**, 600 bp. **rs1427407 is not inside it.** So 4b's positive control cannot be checked against Kircher's measured data as written.

### The repair, and why it is an improvement

The +58 element is not a weak choice — it is the functionally critical one. When each site was deleted in CD34⁺-derived erythroblasts, **deleting +55 or +58 raised γ-globin, while deleting +62 did not.** READ And a 2015 CRISPR saturating-mutagenesis study of this same enhancer found a discrete vulnerability inside it — the "Achilles heel" — which became the basis for therapeutic editing. READ

### Replacement positive control for 4b

Use the **Canver 2015 +58 functional core** (the GATA1-motif vulnerability within DHS +58) as the thing the screen must rediscover, instead of rs1427407. It is in the right element, it is supported by in-situ functional data in real erythroid cells rather than only by association statistics, and it is the position the approved therapy actually targets. Keep rs1427407 as a **separate** check against the +62 element, which Tarun screens himself in 4a even though Kircher never measured it.

INFERRED This is a better control than the original. An association signal tells you a variant correlates with a trait in a population. A saturating-mutagenesis vulnerability tells you a position is required for the element to work. The second is the thing a sequence model should be able to see.

NOT READ The exact base coordinates of the Canver +58 functional core have not been pulled yet, and the Reilly 2021 Author Correction (doi 10.1038/s41588-021-00943-7) is still unread.

## SCOPE How big is step 4a really? Move the checkboxes.

V4 said HBS1L-MYB "must be narrowed — too big otherwise" without saying how big. Here are the actual numbers. Every base has 3 possible substitutions, and each one is scored twice — once raw, once corrected.

[x] BCL11A — three DHSs (+55, +58, +62), \~1 kb each — 3,000 bp [ ] BCL11A — entire 12 kb intronic enhancer instead — 12,000 bp [x] HBS1L-MYB — just the −84 and −71 kb cores (2 × 1.5 kb) — 3,000 bp [ ] HBS1L-MYB — the whole HMIP-2 LD block (24 kb) — 24,000 bp [ ] HBS1L-MYB — the full 79 kb associated segment — 79,000 bp [x] HBG1 and HBG2 upstream (2 × 2 kb) — 4,000 bp [x] Bridge test — Kircher's 11 enhancers — 6,169 bp [x] Negative control — Kircher's HBB, HBG1, PKLR promoters — 931 bp

**17,100** bases screened

**51,300** substitutions (×3)

**102,600** model runs (raw + corrected)

**28.5** GPU-hours at 1 s per run

### Where those region sizes come from

- **BCL11A:** the 12 kb intronic enhancer contains **three \~1 kb erythroid DHSs, +55, +58 and +62**, named for their distance in kb from the BCL11A TSS. READ Screening the three DHSs rather than all 12 kb is a 4× saving for no real loss.
- **HBS1L-MYB:** the associated SNPs lie in a nearly contiguous **79 kb** segment across three LD blocks; the key block, **HMIP-2, spans about 24 kb**; and within it the functional variants cluster under two LDB1-complex binding peaks at **−84 kb and −71 kb** from the MYB TSS. READ **That is the answer to "narrow it to what?"** — narrow to the −84 and −71 cores. It takes the region from 237,000 substitutions down to 9,000.
- **HBG1/HBG2 upstream:** the classic Xmn1-HBG2 polymorphism sits 158 bp upstream of HBG2. READ A 2 kb window on each promoter covers it comfortably.

### The headline

Narrowed properly, **all of step 4a is about 30,000 substitutions — roughly 17 GPU-hours** at one second per model run. The entire bridge test across Kircher's eleven enhancers is another \~10 GPU-hours. INFERRED, arithmetic from the sizes above. This is a weekend of compute on one rented GPU, not a supercomputer problem. Scope was never the risk. Data joining is.

## AP BIOLOGY Why Block 4 is the part that makes the whole project mean something

Blocks 1 to 3 prove a measurement is wrong and fix it. That is careful work, but on its own it is a statement about a *tool*. Block 4 is where the tool gets pointed at a person. Here is the chain, one link at a time, with nothing skipped.

### Link 1 — A gene is not a switch that is on or off. It has a volume knob.

In AP Biology you learn that transcription factors bind DNA and turn transcription on. The part that is easy to miss is that regulation is **quantitative**. An enhancer does not flip a gene on; it changes **how often** the gene fires. Two people can both "have" a working gene and still make very different amounts of its protein. For most traits that difference does not matter much. For a few, it is the difference between a hospital and a normal week.

### Link 2 — Fetal haemoglobin is the clearest example in human biology.

Haemoglobin is four protein chains. Before birth you make the **gamma** chain, from `HBG1` and `HBG2`, giving fetal haemoglobin (HbF). After birth a developmental switch turns gamma off and **beta** on, from `HBB`, giving adult haemoglobin. Same genome, different genes expressed at different life stages — textbook developmental gene regulation.

Sickle cell disease is one letter changed in `HBB`. The beta chain it makes sticks to its neighbours when oxygen is low, and the red cell collapses into a stiff crescent that jams capillaries. **Gamma chains do not do this.** So an adult who keeps making fetal haemoglobin is protected — and protected *in proportion to how much they make*. Not whether. How much.

### Link 3 — The brake on that switch is controlled from far away.

A repressor protein, **BCL11A**, is what shuts the fetal programme down. BCL11A is itself controlled by an enhancer **55,000 to 62,000 letters away**, inside its own second intron, active only in red-cell precursors. READ Cutting that enhancer is precisely what the approved CRISPR therapy does: remove the brake, fetal haemoglobin returns, the cells stop sickling.

**Now put the two halves together.** The one switch that decides how severe sickle cell disease is sits tens of thousands of letters from the gene it controls. And tens of thousands of letters out is exactly the range where every tested AI model shrinks the effect it predicts. READ

Drag: how far is the enhancer from its gene?

60 kb away ← the BCL11A enhancer lives here

measured in lab 100%

what the AI says 43%

Illustrative only — a simple decay curve to show the shape of the problem, NOT a fitted result. Fitting the real curve on Fulco data is step 3 of the project, and whether it is this smooth is exactly what H1 asks.

### Link 4 — Which is why a miscalibrated model hides things rather than getting them wrong.

Here is the part most people miss, and it is the intellectual core of the project. A model that **ranks** correctly but **shrinks** sizes does not produce a visibly wrong answer. It produces a **quiet reordering**. A distant variant that should have been candidate #3 becomes candidate #40. The lab tests the top 20. Nobody runs the experiment that would have revealed the error. The mistake is invisible *because* it determined what never got measured.

This is the bridge between the trustworthy-AI half and the biology half, and it is why the project is one project and not two. **Calibration is not a statistical nicety here. It is the thing that decides what science gets done next.**

### Link 5 — And there is a known gap for it to fill.

Three loci — BCL11A, HBS1L-MYB and the beta-globin cluster — are the established HbF regulators. In 1,006 Nigerian patients with sickle cell disease, variants at BCL11A and HBS1L-MYB together explained **24.1% of the variation**, and the authors state that **"a considerable hidden heritability remains,"** report haplotypes carrying **so-far unidentified causal variants**, and flag **three putative new trait-associated regions**. READ

Roughly three quarters of the inherited variation in a trait that governs how severe a disease is, still unaccounted for. And HBS1L-MYB — one of the two main known loci — is **intergenic**, sitting in the gap between two genes, with its functional cores 71 and 84 kb from the MYB promoter. READ Intergenic means distal. Distal means under-sized by the model.

INFERRED Our hypothesis, not anyone's finding: a model that systematically under-sizes distal effects will systematically under-rank candidate HbF-modifying variants in a region like HBS1L-MYB — and that is one plausible reason some hidden heritability has stayed hidden. Block 4 tests it. It may be wrong.

The self-sealing loop. Our framing of the published findings, not a figure from any paper.

## THE HUMAN PART Who this is actually about

It is easy to present this project as a statistics problem with a biology costume. It is worth being precise about the people at the end of the chain, without overclaiming what a high-school project delivers.

The difference between 5% fetal haemoglobin and 30% is the difference between a childhood spent in hospital and one spent in school.

Sickle cell disease is a pain disease. A crisis is capillaries blocked by stiffened red cells, and it is managed with opioids, oxygen and time. It damages organs cumulatively — spleen, kidneys, lungs, brain. It is one of the most common serious inherited conditions in the world, and its burden falls most heavily on people of African ancestry.

Fetal haemoglobin is the body's own built-in counter-measure, and some people simply keep making it. Understanding *why* some people do is not an academic question for them; it is the basis of every therapy in this space, including the approved CRISPR treatment that edits the BCL11A enhancer directly.

### Where the equity problem is

The Nigerian study above exists because most genetic studies of fetal haemoglobin were done in people of European ancestry, and the answers do not transfer cleanly. Its authors found haplotypes carrying unidentified causal variants in a West African cohort, and three regions nobody has resolved. READ

INFERRED So there is a second, quieter unfairness stacked on the first. The disease concentrates in populations that are under-represented in genomic reference data, which means the AI models trained on that data are least tested exactly where the disease is most common. A model that is miscalibrated in the distal regime, applied to a locus like HBS1L-MYB, in a population whose variants are thinnest in the training data, is a filter with three sources of error pointing the same direction. Step 4c filtering to real human variation **with attention to African-ancestry populations** is not a diversity gesture bolted on at the end. It is where the error is largest and therefore where the correction should matter most.

### What Tarun should and should not say

**SAY THIS** "I showed the instrument used to search for these variants is miscalibrated in a way that gets worse with distance, I built a correction, I tested whether it survives moving to another lab, and I showed it changes which variants you would test next."

**NEVER THIS** "I found a new cause of fetal haemoglobin variation" or "this could lead to a cure." Neither is true, and a judge who knows the field will stop listening at that sentence.

**AND IF IT FAILS** "Element-level calibration does not transfer to single-variant scoring" is a real result that warns a whole field away from a mistake. It is reportable, and it is honest. Plan to say it.

## SOURCES Every paper and dataset this project uses

Filter by role. Each entry says whether it was read directly in this session, or carried over from earlier chats and **not** re-verified today.

- [Karollus et al. (2023) — Current sequence-based models capture gene expression determinants in promoters but mostly ignore distal enhancers](https://genomebiology.biomedcentral.com/articles/10.1186/s13059-023-02899-9) **\[read today\]** Genome Biology. The original measurement of the distal shrinkage. PRIOR ART
- [Murphy & Koo (2026) — Benchmarking seq2func models on distal enhancer effects with CRISPRi screens](https://zenodo.org/records/24198935) **\[read today\]** Zenodo 24198935, v6. Six models; all underpredict knockdown magnitude, and the gap widens with distance. AlphaGenome 2 best. PRIOR ART
- [Genomics × AI blog — the same benchmark, write-up form](https://genomicsxai.github.io/blogs/2026-007/) **\[read today\]** Readable companion to the Zenodo record, with the distance-stratified figures. PRIOR ART
- [Causal variant underestimation is a major overlooked driver of sequence-to-function model underperformance (2026 preprint)](https://www.biorxiv.org/content/10.64898/2026.09.08.750172v1.full) **\[read today\]** bioRxiv. AlphaGenome pervasively underestimates causal variants; underestimated ones enriched far from target gene; builds NO correction; proposes CRISPRi-FlowFISH and MPRA as future work. The key novelty evidence. PRIOR ART
- [Gene- and domain-aware calibration increases the clinical utility of variant effect predictors (2026 preprint)](https://www.biorxiv.org/content/10.64898/2026.02.17.706269v2.full) **\[read today\]** bioRxiv. Ten post-hoc calibration methods incl. isotonic regression, for clinical VEPs. Shows the method class is standard. PRIOR ART
- [Kircher et al. (2019) — Saturation mutagenesis of twenty disease-associated regulatory elements at single base-pair resolution](https://www.nature.com/articles/s41467-019-11526-w) **\[read today\]** Nature Communications 10:3583. Over 30,000 measured single-letter changes. Contains BCL11A +58, HBG1, HBB and PKLR. The bridge-test dataset. DATA / TOOL
- [Kircher 2019 data — NCBI GEO GSE126550](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126550) **\[read today\]** Raw and processed MPRA data; effect estimates also at OSF doi:10.17605/OSF.IO/75B2M. Accession read today; data not yet downloaded. DATA / TOOL
- [Bauer et al. (2013) — An erythroid enhancer of BCL11A subject to genetic variation determines fetal hemoglobin level](https://pubmed.ncbi.nlm.nih.gov/24115442/) **\[read today\]** Science 342:253-257. Defines the +55/+58/+62 DHSs. rs1427407, the motif-disrupting variant, is in DHS +62 — NOT +58. This changes step 4b. BIOLOGY
- [Canver et al. (2015) — BCL11A enhancer dissection by Cas9-mediated in situ saturating mutagenesis](https://www.nature.com/articles/nature15521) **\[read today\]** Nature 527:192-197. Finds the functional vulnerability inside the enhancer. Proposed replacement positive control for step 4b. BIOLOGY
- [Ojewunmi et al. (2024) — The genetic dissection of fetal haemoglobin persistence in sickle cell disease in Nigeria](https://pmc.ncbi.nlm.nih.gov/articles/PMC11070134) **\[read today\]** Human Molecular Genetics 33(10):919-929, doi:10.1093/hmg/ddae014. 1,006 Nigerian SCD patients; BCL11A + HBS1L-MYB explain 24.1%; considerable hidden heritability remains; three putative new regions. BIOLOGY
- [Stadhouders et al. (2014) — HBS1L-MYB intergenic variants modulate fetal hemoglobin via long-range MYB enhancers](https://www.jci.org/articles/view/71520) **\[read today\]** J Clin Invest. HMIP-2 spans about 24 kb; functional variants cluster under LDB1 peaks at −84 and −71 kb from the MYB TSS. This is how to narrow step 4a. BIOLOGY
- [Thein, Menzel et al. (2007) — Intergenic variants of HBS1L-MYB are responsible for a major QTL on chromosome 6q23 influencing fetal hemoglobin levels in adults](https://www.pnas.org/doi/10.1073/pnas.0611393104) **\[read today\]** PNAS. The 6q23 HbF QTL; about 79 kb of associated segment across three LD blocks. BIOLOGY
- [Wahlberg et al. (2009) — The HBS1L-MYB intergenic interval shows characteristics of a distal regulatory region in erythroid cells](https://ashpublications.org/blood/article/114/6/1254/26187/) **\[read today\]** Blood 114(6):1254. Establishes the interval as a distal erythroid regulatory region. BIOLOGY
- [Single-cell foundation model interpretability study (2026)](https://arxiv.org/pdf/2602.17532) **\[read today\]** arXiv. Isotonic calibration cut calibration error 4-7x without hurting discrimination, but calibrators did NOT transfer across datasets. Supports H3 and makes H2 a genuine open bet. PRIOR ART
- [CaliPPer (2026) — distance-aware recalibration for binding prediction](https://arxiv.org/pdf/2606.07258) **\[read today\]** arXiv. Post-hoc recalibration from a learned distance-performance relationship, no retraining. Nearest methodological neighbour, different field. PRIOR ART
- [CIS-Δ benchmark (2026)](https://cerebralvalley.ai/e/built-with-claude-life-sciences/hackathon/gallery/278) **\[read today\]** Scores predicted change in expression against experimental truth; reports a naive distance-to-TSS baseline out-ranking Borzoi and Enformer on distal CRISPRi. A baseline Tarun should beat or explain. PRIOR ART
- [Fulco et al. (2019) — CRISPRi-FlowFISH, K562](https://pubmed.ncbi.nlm.nih.gov/?term=Fulco+Activity-by-contact+model+enhancer-promoter+regulation+thousands+CRISPR+perturbations) **\[not re-verified\]** THE FITTING SET. 3,863 element-gene pairs; 141 significant at FDR\<0.05 (109 decreases modelled, 32 increases reported separately). Figures carried over from earlier chats. DATA / TOOL
- [Reilly et al. (2021) — HCR-FlowFISH, ENCODE ENCSR455UGU](https://www.encodeproject.org/ENCSR455UGU/) **\[not re-verified\]** THE HELD-OUT SET. Different lab, assay and analysis model (CASA). Its Author Correction, doi:10.1038/s41588-021-00943-7 (8 Sep 2021), is STILL UNREAD and must be checked before the analysis relies on this data. DATA / TOOL
- [Gasperini et al. (2019) — GEO GSE120861](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE120861) **\[not re-verified\]** Proposed addition to the transfer ladder: 5,920 enhancers, 664 pairs. DATA / TOOL
- [Morris et al. (2023) — STING-seq](https://pubmed.ncbi.nlm.nih.gov/?term=Morris+STING-seq+blood+trait+loci) **\[not re-verified\]** Proposed addition: about 500 cCREs, 124 cis-target genes of 91 blood-trait loci, in erythroid progenitors. Disease-anchored. DATA / TOOL
- [ENCODE-rE2G / Gschwind et al. — CRISPR_comparison benchmarking workflow](https://github.com/EngreitzLab/CRISPR_comparison) **\[not re-verified\]** 10,356 element-gene pairs plus a harmonisation workflow; a possible shortcut for the data-join problem. Not yet examined. DATA / TOOL
- [GENCODE human gene annotation](https://www.gencodegenes.org/human/) **\[not re-verified\]** Supplies the TSS positions for every element-to-TSS distance. One release must be used for all datasets. DATA / TOOL
- [Lettre et al. (2008) — PNAS](https://pubmed.ncbi.nlm.nih.gov/?term=Lettre+BCL11A+HBS1L-MYB+fetal+hemoglobin+pain+crises) **\[not re-verified\]** BCL11A, HBS1L-MYB and the beta-globin locus account for over 20% of HbF variation and associate with pain-crisis rate. BIOLOGY
- [Haematologica (2022) — HbF threshold](https://pubmed.ncbi.nlm.nih.gov/?term=fetal+hemoglobin+sickle+cell+complications+haematologica+2022) **\[not re-verified\]** The roughly 30% HbF figure associated with near-absence of complications. BIOLOGY
- [Casgevy — FDA approval, December 2023](https://www.fda.gov/news-events/press-announcements) **\[not re-verified\]** CRISPR therapy editing the BCL11A erythroid enhancer in a patient's own blood stem cells. BIOLOGY
- [gnomAD](https://gnomad.broadinstitute.org/) **\[not re-verified\]** Population variation database used in step 4c to filter the ranked list to real human variation, with attention to African-ancestry populations. DATA / TOOL

Items marked **not re-verified** were taken from the submitted plan and earlier chats. Before the bibliography is finalised for the fair, each one needs its DOI confirmed against the publisher.

---

---

V8 · 7 Dec 2026 · H2 run for the first time · all of V7 and earlier kept below

# H2 half-passes: the correction beats the baseline, but its steepness does not transfer

Three things happened, in this order: the registered held-out set turned out to be unusable, a control caught a flaw in the registered method, and the corrected test then gave a real result. Full output and both scripts are in `23-H2-transfer-first-run-V1.md`.

[The exam has 8 questions](#h2-exam) [The control caught a flaw](#h2-control) [The result](#h2-result) [What does not transfer](#h2-shape) [What must change](#h2-change)

## 1 · The registered held-out set has 8 usable pairs

Before fitting anything, the question from V7 had to be answered: how many long-range pairs does the held-out set actually contain? The answer was already sitting in the `CRISPR_comparison` clone, in the `Dataset` column of the harmonized held-out file.

| Dataset | Cell type | Regulated pairs | Beyond 70 kb | Median kb |
| --- | --- | --- | --- | --- |
| Reilly 2021 — **the registered held-out set** | K562 | 8 | 1 | 22.6 |
| Morris 2023 (STING-seq) | K562 | 35 | 16 | 55.4 |
| Guckelberger 2024 | HCT116 | 34 | 26 | 141.5 |
| Xie 2019 | K562 | 42 | 15 | 37.3 |
| Klann 2021 | K562 | 21 | 10 | 69.6 |

Eight pairs, one of them long-range — in the only band where the distance term does anything. **The registered held-out set cannot test the registered hypothesis.**

Caveat worth keeping: this is the benchmark's power-filtered version of Reilly, not the raw ENCSR455UGU screen, which tested far more elements. The raw file may do better and is still worth checking. The curated version is unusable.

#### Morris is the replacement, and HCT116 is not — for a reason worth knowing

HCT116 has the most long-range pairs, so it looks like the obvious pick. But Borzoi's own track list, which ships in the prediction repo, settles it: **K562 has 529 tracks of which 94 are RNA; HCT116 has 26 tracks of which 3 are RNA.** The published readout averages over K562's 94. Three tracks is a far noisier measurement and not comparable to the fitted set.

Morris is K562, the same cell type as the fit set, so the identical 94 tracks apply with no change to the readout. And it is still a genuine H2 test: different laboratory, different assay (single-cell CRISPRi with multimodal readout), different analysis model. The registered H2 asks for a different lab, assay and analysis — not a different cell type. Reilly was K562 too.

## 2 · The control caught a flaw in the registered method

The first run used isotonic regression, exactly as the submitted plan specifies, with a label-shuffle control, also as the plan specifies. **The control failed:** scrambling the distances still produced an apparent improvement.

That was not noise. Isotonic regression is *constrained* to produce a monotone decreasing fit, so it produces a decreasing correction even from pure noise. Measured directly:

| Estimator | Fitted span, real distances | Fitted span, shuffled distances | Shuffle control |
| --- | --- | --- | --- |
| Isotonic (monotone-constrained) | 0.773 | 0.550 | FAILS |
| Linear (unconstrained) | 1.221 | 0.187 | VALID |

Isotonic recovers **71% of its real span from shuffled data**. The constraint smuggles the answer past the control. The unconstrained fit loses 85% of its span when shuffled, which is what a working control looks like.

#### This is a flaw in the submitted plan, and it is reportable

The plan specifies isotonic regression *and* a label-shuffle control. Those two choices are incompatible: a shape-constrained estimator cannot be invalidated by shuffling its labels, because the shape survives the shuffle. Either the estimator must be unconstrained, or the control must permute something else.

Stated as a finding: **a label-shuffle control is not a valid negative control for a monotone-constrained corrector.** That is a genuine methodological result, it was found by taking a failed control seriously rather than explaining it away, and it is the kind of thing that distinguishes understanding a pipeline from running one.

Every number below therefore uses an unconstrained linear fit of log(predicted ÷ measured) on log10(distance), with the shuffle control passing.

## 3 · The result: fit on Gasperini, frozen, applied to Fulco

The metric is MACE, the mean absolute calibration error in log2 units: **0 is perfect**, and lower is better. The baseline to beat is a single global multiplier that ignores distance.

| Variant | Borzoi MACE | AlphaGenome 2 MACE |
| --- | --- | --- |
| raw, no correction | 2.989 | 1.602 |
| global rescale — the baseline | 1.547 | 1.308 |
| distance correction | 1.362 | 1.150 |

PRIMARY ENDPOINT

BEATS BASELINE

Borzoi dMACE −0.185, 95% CI \[−0.325, −0.039\]. AlphaGenome 2 −0.158, CI \[−0.301, −0.012\]. Both intervals exclude zero.

SHUFFLE CONTROL

VALID

Shuffled dMACE median +0.0003 for Borzoi, −0.0037 for AlphaGenome 2, both intervals spanning zero. The gain genuinely comes from distance.

H3 · RANKING

HOLDS

Spearman against measurement moves −0.019 (Borzoi) and −0.023 (AlphaGenome 2). Sizes are fixed at almost no cost to order.

SHAPE TRANSFER

SHAPES DIFFER

Gasperini slope −0.638 vs Fulco −1.424 (p = 0.014) for Borzoi; −0.699 vs −1.237 (p = 0.041) for AlphaGenome 2.

The frozen Borzoi correction reads: multiply by exp(−(1.076 − 0.638 × log10 d)), which is **×2.81 at 2 kb and ×8.30 at 100 kb**. For AlphaGenome 2 it is ×0.92 at 2 kb and ×3.00 at 100 kb — essentially no correction at short range, which matches V7's finding that it is already calibrated there.

## 4 · What transfers, and what does not

Fulco's decline is roughly **twice as steep** as Gasperini's. The consequence is visible band by band: a correction fitted on Gasperini overshoots at short range and badly undershoots at long range on the held-out screen.

| band | n | raw | after baseline | after distance correction |
| --- | --- | --- | --- | --- |
| under 10 kb | 20 | 0.349 | 1.917 | 1.272 |
| 10 to 30 kb | 17 | 0.152 | 0.834 | 0.839 |
| 30 to 70 kb | 6 | 0.040 | 0.219 | 0.270 |
| over 70 kb | 3 | 0.016 | 0.086 | 0.122 |

Borzoi. 1.00 would be perfect. Three pairs carry the bottom row.

**The honest reading of H2.** A distance-aware correction beats the naive baseline on a held-out screen, with a valid control — so the *existence* of a distance term transfers. But the *steepness* is assay-dependent, which is exactly the failure mode H2 was written to detect. As the plan says, a clean failure with controls intact is itself a result.

#### What this does to the project's question

The project began as “the models shrink distant effects, and I will fix it.” The data points somewhere sharper: **is distance miscalibration a property of the model, or of the experiment that measured it?** The early answer is partly both. That is a better question, it survives the frontier model, and it was arrived at by measurement rather than framing.

#### Why this is not yet settled

- Fulco contributes 46 usable pairs with **3 beyond 70 kb**, so its slope is poorly determined and p = 0.014 is suggestive, not conclusive.
- The two p-values are not corrected for testing two models.
- Nothing is frozen or hashed yet, and the pre-analysis plan with the R6–R8 thresholds is still unwritten.
- Re-running the transfer against Morris, which has 16 long-range pairs instead of 3, is what would settle it. That needs model inference and has not been run.

## 5 · What must change, and what stays

| Item | From | To | Because |
| --- | --- | --- | --- |
| Fitting set | Fulco | **Gasperini** | Fulco has 6 and 3 pairs in the bands that matter; Gasperini has 91 and 87 |
| Held-out set | Reilly | **Morris 2023** | Reilly has 8 usable pairs, 1 long-range; Morris has 35 and 16, same cell type |
| Estimator | Isotonic | **Unconstrained fit** | The monotone constraint survives a label shuffle, so the control is meaningless |
| Lead model | Borzoi | **AlphaGenome 2** | Borzoi's general miscalibration is largely solved; the long-range failure survives in AlphaGenome 2 |
| H1b wording | monotone decline | **plateau then cliff** | The first three Gasperini bands are flat; the fall is beyond 70 kb |

**All five are changes to the method, not to the hypotheses.** H1, H2 and H3 still claim exactly what they claimed on 1 December. That keeps this defensible as a pre-analysis refinement rather than moving the goalposts — but it has to be written down and dated *before* anything is frozen, and the fitting-set and held-out-set swaps should be mentioned to the SRC in the same message as the approval question.

#### Not yet done, and deliberately waiting

The Morris inference run is specified but **not started**, pending explicit approval. It needs an indexed hg38 FASTA, `borzoi-pytorch` with the `johahi/borzoi-replicate-*` weights, a Morris dataset loader in the repo's format, and an Ampere-or-newer GPU. Roughly 4,800 forward passes at the published defaults (N = 50 shuffles, batch 2), which is about 1–1.5 hours on an A10G or 3–5 hours on an RTX 3060. All licences involved are MIT except the unlicensed `ENCODE_CRISPR_data` pipeline, which should be read but not copied, and the AlphaGenome API, whose terms need reading first.

---

## Version history — what each version added, and what changed

Standing rule for this page: **every version keeps all content from every previous version.** From V9 on, each version also updates the [Contents panel](#toc) at the top: one new row under *By version*, its sections under *By topic*, and the five status boxes. Nothing is trimmed or replaced. New material is added on top, and anything that turned out to be wrong is corrected in place and recorded here rather than quietly deleted.

| Version | Added | Changed or corrected |
| --- | --- | --- |
| V1 | Recap of ten Tarun-comp and CSEF threads; problem, approach, progress; status table of every competition route; links to all 40 project artifacts. | — |
| V2 | The submitted plan block by block; H1/H2/H3 with failure conditions; hypothesis decision flowchart with a pivot box per gate; datasets table; narration inventory; first-principles reading order. | CSEF status: “closed” → “moving forward”. Fitting set: V1 said eQTL data; the FINAL plan fits on Fulco CRISPRi, with eQTLs only an eligible data type. |
| V3 | Narrated player, 14 steps, from “what is an enhancer” to the final hypothesis, with one picture and one AP-Biology-level idea per step. | — |
| V4 | Block 4: the calibrated in-silico variant screen, the fetal-haemoglobin biology from first principles, the four steps 4a–4d, and the element-vs-single-variant bridging assumption. Player to 20 steps. | — |
| V5 | Novelty audit ledger, claim by claim, with published / new / open status. *Published from a separate session; left untouched by later versions.* | — |
| V6 | The three hypotheses derived as three necessary conditions; what each contributes; nine refinements R1–R9; paste-ready refined wordings; the pre-analysis-plan governance note; the noncoding-genome scoping funnel and every public dataset location. Player to 23 steps. | H3 ambiguity raised: “must not cost ranking” has two readings, and only the one measured against *truth* is right. Reordering is intended. |
| V7 | First version built on real numbers. H1 reproduced from published predictions; per-distance-band ratio tables for three models on both screens; findings F1–F3; what the correction physically is, with the lookup table and the global-rescale comparison; the far-band consequence for H2. Player to 26 steps. | F1 fitting set: Fulco → **Gasperini** (Fulco has 6 and 3 usable pairs in the bands that matter; Gasperini has 91 and 87). F2 shape: H1b assumed a monotone decline; the data shows a plateau then a cliff at \~70 kb. F3 target model: Borzoi → **AlphaGenome 2**, which is already calibrated under 70 kb. New blocker: HCR-FlowFISH long-range coverage is unknown and decides whether the registered held-out set can test H2 at all. |
| V8 | H2 run for the first time. Held-out availability audit across five candidate screens; the isotonic-vs-shuffle control diagnosis; the transfer result with primary endpoint, valid shuffle control and H3 check; the shape-transfer test; the five method changes. Player to 29 steps. | Held-out set: Reilly → **Morris 2023** (Reilly has 8 usable pairs, 1 long-range). Estimator: isotonic → **unconstrained linear**; the monotone constraint survives a label shuffle, making the registered control invalid. H2 verdict: primary endpoint beats baseline for both models, but the distance slope differs between screens (p = 0.014 and 0.041), so the shape is assay-dependent. Not HCT116: it has only 3 Borzoi RNA tracks against K562's 94. |
| V12 | Clarifications after the advisor prep: correction is arithmetic, what distance means, folding, the 70 kb origin, Fulco not blind, H4 proposed. Player to 52 steps (milestones J, K). | Honesty: Fulco relabelled as a first test, not blind. New hypothesis: H4, folding vs distance (not run). |
| V11 | Advisor-meeting prep for Mr. Courtemanche (9 Dec): a spoken transcript in nine beats, three asks, six likely questions, a timeline to 15 Feb, and a verified-this-week summary. Player to 40 steps (milestone I). | Code provenance: the 6 Dec scripts were lost, then recovered word for word and rerun, with 30 of 30 numbers reproduced. Nuance added: the AlphaGenome 2 isotonic control passes only by a hair (+0.0003). Folder: `CTSEFProject` + `RESEARCH-ZIP-HallCOMP-Dec8` → `CTSEF-TWG\CTSEF-TWG1`. |
| V10 | Data adequacy: every benchmark screen counted; power simulation for the H2 slope test; nuances N1–N6; seven data sources ranked; what the GPU run will and won't show; next steps. Player to 35 steps (milestone H). | Held-out set: Morris alone (32 pairs, \~33% power) → proposed pool of five held-out K562 screens (101 pairs, 31 far, \~82% power). Run size: \~4,800 forward passes → \~15,000 if pooled. |
| V9 | Contents panel with live status, start-here buttons, by-topic and by-version tables, and a floating back-to-contents button. Morris inputs built in `CTSEFProject\MORRIS\` and checked; six findings M1–M6; impact on plan and hypotheses; links to the earlier pages updated; next steps split into AI and manual. Player to 32 steps. | Morris size: 35 pairs → **32** inside Borzoi's window; 16 long-range → **13**. New method rules: resample by enhancer; fixed TSS source; low-power sensitivity; window exclusion. RSI: "advised skip" → eligible, deadline 11 Dec still open. Folder: no `DESIGN\` folder exists yet. |

### Corrections log — things stated earlier that turned out to be wrong

Kept visible on purpose. A project whose provenance claim is “anyone can reproduce every number” cannot hide its own revisions.

| Claim | Was | Now | Found |
| --- | --- | --- | --- |
| CSEF 2027 route | School and independent paths closed; CT-STEM the only route to ISEF 2027 | CSEF said move forward; target 15 Feb 2027 | V2 |
| What the correction is fitted on | eQTL data | Fulco CRISPRi in the submitted plan; Gasperini on the data's own evidence | V2, revised V7 |
| Kircher's 20 elements | Unknown, flagged as load-bearing for Block 4 | Known. BCL11A enhancer, HBB and HBG1 promoters are all in the set; HBG1 is annotated “hereditary persistence of fetal hemoglobin” and is among the high-reproducibility elements | V7 research |
| Where the predictions live | Possibly in the Zenodo deposit | Zenodo holds only figures, markdown and PDFs. The prediction CSVs are committed to the author's GitHub repo | V7 research |
| Count of prediction files | Expect 22 `_results.csv` | 40 — 20 per screen. The earlier figure was simply a miscount | V7 research |
| Shape of the distance effect | Monotone decay with distance (H1b) | Flat to \~70 kb, then a sharp fall. Still correctable, but a step rather than a slope | V7 |
| Held-out set | Reilly / HCR-FlowFISH, as registered | Morris 2023. Reilly's curated version has 8 usable pairs and 1 beyond 70 kb. The raw ENCSR455UGU screen is still unchecked | V8 |
| Curve estimator | Isotonic regression, as registered, with a label-shuffle control | Unconstrained fit. Isotonic recovers 71% of its real fitted span from shuffled data, so the shuffle control cannot invalidate it | V8 |
| Size of the inference job | “A few hundred forward passes” | \~4,800 at the published defaults (N=50 shuffles, batch 2). The earlier figure ignored the shuffle count | V8 |
| Usable Morris pairs | 35 pairs, 16 beyond 70 kb | 32 inside Borzoi's 262 kb reach, 13 beyond 70 kb. The 3 dropped were all long-range | V9 |
| Where Morris sits | Not stated | `heldout_5_cell_types` file, `Dataset = "Morris"`, not the K562 training file | V9 |
| Project folder | `mcp-servers\CTSEFProject\` with a `DESIGN\` subfolder | `mcp-servers\TARUN\RESEARCH\CTSEFProject\`; only `DATA\` and `MORRIS\` exist | V9 |
| RSI | Advised skip; age unanswered; deadline treated as passed | Eligible (junior, age clears the bar); deadline 11 Dec 2026 per guide sites, still open on 7 Dec | V9 |
| Morris settles H2 | "Re-running against Morris, which has 16 long-range pairs, is what would settle it" (V8) | Morris alone gives \~33% power to detect V8's slope difference. Pooling the five held-out K562 screens gives \~82% | V10 |
| "The data is on disk" | Implied raw, comprehensive data (V10 first wording) | Processed per-pair tables only: 236 files, 18.7 MB. No raw counts, reads or replicate data | V10.1 |

### Still open, carried forward

- HCR-FlowFISH distance distribution — decides whether the registered held-out set can test H2. Answerable from a file, no model run. **Highest priority.**
- SRC approval status with CSEF, and whether the fitting-set change needs disclosing.
- Reilly 2021 Author Correction (8 Sep 2021) — never read.
- Whether the element-level correction transfers to single-variant scores (Block 4 section 6). Kircher data now makes this testable for the globin elements, though it is a reporter assay and so tests only part of the bridge.
- Three refinement thresholds (R6, R7, R8) must be written down and hashed before any correction is fitted.

---

V7 · 6 Dec 2026 · first version built on real numbers · all of V6, V5, V4, V3, V2, V1 kept below

# The data is in hand, H1 is reproduced, and the shape of the error is not what the plan assumed

Every number on this page was computed from published model predictions in `github.com/Al-Murphy/seq2func_crispri_eval`, commit `3628b604`, 13 Nov 2026. No model was run. The workbook `22-CRISPRi-predictions-explained-V1.xlsx` carries the same numbers as live formulas.

[What we now have](#d7-have) [What the data says](#d7-says) [Three findings](#d7-three) [What the correction does](#d7-what) [What it means for the test](#d7-design)

## 1 · What we now have, and what it cost

The biggest schedule risk is gone. The predictions already exist, published and committed to git: **40 prediction files** covering six models across two CRISPRi screens, each row carrying the element-to-TSS distance, the measured effect and the predicted effect on the same fractional scale.

- **Fulco 2019** — 62 to 63 pairs, distances 1.3 to 106 kb
- **Gasperini 2019** — 352 to 438 pairs depending on model, distances 1.0 to 261 kb (to 505 kb for AlphaGenome)
- Models: Enformer, Borzoi and Flashzoi (4 replicates, 2 windows, 2 ensembles), Cerberus, NTv3, AlphaGenome, AlphaGenome 2
- Units, from the repo's own README: `pred_delta = (pred_wt − pred_crispri_mean) / (pred_wt + 1e-8)`. The measured column is on the same fractional scale, so one divides cleanly by the other.
- Build: GRCh38 throughout; the source repo lifted Gasperini from hg19 itself.

**No GPU is needed to test H1.** That removes roughly two weeks from the schedule and, better, removes the risk that the whole project stalls on compute.

What is *not* there: **no predictions exist for HCR-FlowFISH** (Reilly 2021, ENCSR455UGU), which is the registered held-out set. That remains the one place a model must actually be run.

## 2 · What the data says

The quantity below is **ratio = predicted ÷ measured**, averaged over the usable pairs in each distance band. 1.00 would be perfect. 0.25 means the model predicted a quarter of the real effect, so it is four times too small.

### Gasperini, 417 pairs — the plateau and the cliff

| distance band | n | Borzoi | AlphaGenome | AlphaGenome 2 |
| --- | --- | --- | --- | --- |
| under 10 kb | 107 | 0.388 | 0.623 | 0.936 |
| 10 to 30 kb | 94 | 0.494 | 0.727 | 1.080 |
| 30 to 70 kb | 91 | 0.445 | 0.731 | 1.024 |
| over 70 kb | 87 | 0.218 | 0.402 | 0.775 |

**Read the first three rows again.** They do not decline. For Borzoi they go 0.388, 0.494, 0.445 — flat, if anything rising. For AlphaGenome 2 they sit at 0.94, 1.08, 1.02, which is essentially calibrated, and the middle band slightly *over*-predicts. The fall happens in one place: **beyond 70 kb**.

So the correct description of the failure is not “predictions decay steadily with distance.” It is **“calibration holds out to roughly 70 kb, then collapses.”** A plateau and a cliff, not a slope.

### Fulco, 63 pairs — the right shape, the wrong sample size

| distance band | n (Borzoi) | Borzoi | AlphaGenome | AlphaGenome 2 |
| --- | --- | --- | --- | --- |
| under 10 kb | 20 | 0.347 | 0.622 | 0.797 |
| 10 to 30 kb | 17 | 0.213 | 0.309 | 0.491 |
| 30 to 70 kb | 6 | 0.068 | 0.182 | 0.268 |
| over 70 kb | 3 | 0.022 | 0.090 | 0.160 |

Fulco shows a textbook monotone decline — and it rests on **six pairs and three pairs** in the two bands that matter. A curve fitted on three points is not a result. Fulco cannot carry the fit.

### What a ratio cannot be computed on

A ratio needs both numbers pointing the same way. Some predictions have the **wrong sign**: the experiment measured the gene going down, the model predicted it going up. With Borzoi that is **17 of 63** Fulco pairs (27%) and **38 of 417** Gasperini pairs (9%). Those rows cannot enter a multiplicative correction at all. That is not a data-cleaning nuisance; it is a stated limit on what this kind of fix can reach.

## 3 · Three findings that change decisions

F1 · GASPERINI MUST BE THE FITTING SET

The plan names Fulco as the fitting set. The data says otherwise. Fulco has 6 and 3 usable pairs in the two long-range bands, where the entire effect lives; Gasperini has 91 and 87. Fulco's range (1.3–106 kb) also sits *inside* Gasperini's (1.0–261 kb), so fitting on Fulco and testing on Gasperini means extrapolating past 106 kb, while the reverse direction is clean interpolation.

**Decision: fit on Gasperini, test on Fulco and on HCR-FlowFISH.** This is a change of direction from the registered plan, so it needs stating plainly in the report, with this table as the reason.

F2 · THE SHAPE IS A CLIFF, WHICH WEAKENS H1b

Refinement H1b assumed the relationship is monotone in log distance, which is what makes the fitted curve uniquely invertible. Binned at this resolution it is not cleanly monotone: the first three Gasperini bands are flat or rising. Isotonic regression would collapse them into a single step, which is honest but means the fitted “curve” is closer to a two-level step function than a decay.

That is still perfectly correctable — a step is a function too — but it changes the claim. It must be tested at finer bins with bootstrapped intervals before either shape is asserted.

F3 · ALPHAGENOME 2 MOVES THE TARGET

AlphaGenome 2's overall ratio is 0.854 against Borzoi's 0.221, and under 70 kb it is calibrated to within a few percent. The general shrinkage problem the submitted plan describes has been largely solved by the newest model in the eight weeks since the plan was written.

What survives is narrower and more interesting: **a long-range calibration failure that persists even in a model that is otherwise well calibrated** (AlphaGenome 2's distance slope is still significant at p = 1.2e-08, and its farthest band still falls to 0.775). A project that corrects only Borzoi now looks dated. A project that shows the long-range failure survives the frontier model does not.

## 4 · What the correction is actually doing, given this data

Strip away the vocabulary. **The correction is a lookup table.** One column is distance, the other is a number to multiply by. Nothing more.

Read straight off the Gasperini/Borzoi column: the model is 1÷0.388 = 2.6× too small under 10 kb, 2.0× at 10–30 kb, 2.2× at 30–70 kb, and 4.6× too small beyond 70 kb. Invert those and you have the correction:

| if the enhancer is this far away | multiply Borzoi's answer by |
| --- | --- |
| under 10 kb | 2.6× |
| 10 to 30 kb | 2.0× |
| 30 to 70 kb | 2.2× |
| over 70 kb | 4.6× |

Fitting it properly means a smooth monotone function rather than four steps, fitted on Gasperini, frozen, hashed. But that table *is* the correction, and it is worth seeing how small the idea is.

#### Why it is worth doing at all: compare it against the lazy version

The naive baseline — the thing the correction must beat, and the plan's primary endpoint — is a **single global multiplier**: scale everything by one number, ignoring distance. Suppose that number is about 2.3×, the overall average. Apply it to the four bands and the ratios become roughly:

- under 10 kb: 0.388 × 2.3 ≈ **0.89**
- 10 to 30 kb: 0.494 × 2.3 ≈ **1.14**
- 30 to 70 kb: 0.445 × 2.3 ≈ **1.02**
- over 70 kb: 0.218 × 2.3 ≈ **0.50** — still half the true size

Illustrative arithmetic on the band averages, not the fitted result. The real fit and its confidence intervals are the next step.

And there is the answer to “what are we trying to do?” **A single global rescale already fixes the first three bands.** The distance term earns its keep in exactly one place: beyond 70 kb, where the lazy version leaves predictions 2× too small and the distance-aware version does not.

**So the goal of the correction, stated precisely for this dataset:** make the model's predicted effect sizes usable as real magnitudes *at long range*, where they are currently wrong by a factor of two to five, without disturbing the short range where they are already close, and without breaking the ranking the model already gets roughly right.

#### Three things the correction is deliberately not

- **Not a retrained model.** No weights are touched. The correction is computed from public sequence and annotation only (premise P0), which is what lets another researcher apply it to their own predictions in an afternoon.
- **Not a fix for sign errors.** The 9–27% of pairs where the model predicts the wrong direction stay wrong. Multiplying a wrong sign by 4.6 gives a confidently wrong answer. This limit gets reported, not hidden.
- **Not an improvement in ranking.** Correlation is already decent (Cerberus reaches 0.70 Pearson on Fulco). The correction targets *size*. H3 only asks that size be fixed without ranking getting worse.

#### What success looks like, as a number

Fit on Gasperini, freeze, apply to a held-out screen, and ask: does the band table go from (0.39, 0.49, 0.45, 0.22) toward (1.0, 1.0, 1.0, 1.0) by more than a global rescale manages, with a bootstrap interval on the difference that excludes zero? And does the label-shuffle control destroy the gain? That is H2, and it is now a concrete computation on data in hand.

## 5 · The consequence nobody had noticed: the far band decides everything

If the distance term only adds value beyond 70 kb, then **H2 will be decided entirely by the long-range pairs in the held-out set**. Everything closer than that is a tie between the correction and the lazy baseline.

Now count the long-range pairs available to test on:

- **Fulco: 3 pairs beyond 70 kb.** A transfer test on Fulco cannot resolve H2. It will come back inconclusive no matter how good the correction is, because there is nothing to measure it on.
- **HCR-FlowFISH: unknown.** Its distance distribution has never been checked, and it is the registered held-out set.

#### This is now the single highest-value unknown in the project

How many HCR-FlowFISH pairs sit beyond 70 kb? If the answer is a handful, the registered held-out set cannot test the registered hypothesis, and a third screen is needed — most likely the 10,356-pair ENCODE-rE2G benchmark, which ships in `EngreitzLab/CRISPR_comparison` already in GRCh38 with `distanceToTSS` precomputed.

This is answerable from files, with no model run: download the ENCSR455UGU table and plot its distance histogram. It should be done before any correction is fitted, because it decides which dataset the frozen correction gets tested on.

#### And one tie back to the disease

The BCL11A erythroid enhancer sits at +55 to +62 kb — right at the lip of the cliff. The HBS1L-MYB intergenic region sits further out. So the band where the correction matters most is also the band where the fetal-haemoglobin modifiers live. That is a coincidence worth stating once, carefully, and not over-selling: it means the correction is being tested in the distance regime that the Block 4 screen depends on.

---

V6 · 6 Dec 2026 · the V5 novelty audit above is kept untouched

# The three hypotheses are three necessary conditions for a correction to be worth anything

Built up from what a correction physically is, then each hypothesis explained by what breaks without it, then nine proposed refinements with paste-ready wordings.

[What a correction is](#h6-what) [The three conditions](#h6-three) [Each one in turn](#h6-each) [The H3 subtlety](#h6-h3) [Nine refinements](#h6-ref) [Paste-ready wordings](#h6-paste) [Can we even change them?](#h6-gov) [Scoping the noncoding genome](#scope5)

## 1 · What a correction physically is, and why distance is the only legal input

The model hands you a predicted effect. The truth is a measured effect. You want to close the gap. So you are looking for a function that takes the prediction and returns something closer to the truth:

corrected = predicted × f(distance)

Two choices are buried in that one line, and both need justifying from first principles.

#### Why the input is distance, and nothing else

Whatever goes inside `f` has to be something you know **at the moment you make the prediction** — that is, without knowing the answer. If `f` needed the measured effect, you would need the experiment you were trying to avoid, and the correction would be useless to anyone.

What do you legally know? The DNA sequence, and the gene annotation. Distance between an element and the gene's start comes straight out of the annotation (GENCODE). So distance is **available, free, and prior work already says the error depends on it**. That is why it is the input.

**Premise P0 (the usability premise), currently unstated in the plan.** The correction must be computable from public sequence and annotation alone. This is what makes it a tool other researchers can apply, rather than a description of two datasets. Every design choice below follows from it, so it is worth writing down as an explicit premise.

#### Why multiply rather than add

Enhancer effects are proportions — a gene's output drops by 40%, or by 9%. Model error on that kind of quantity behaves proportionally too: the published finding is that predictions come out *a fraction* of the true size, not short by a fixed number of percentage points. A fixed subtraction would be nonsense here (it could push a small effect below zero). A multiplier is the natural shape, which is also why the plan inverts the fitted ratio curve to get the correction.

## 2 · The three conditions, derived

Now ask what has to be true of the world for `corrected = predicted × f(distance)` to be a good correction. Three things, and they are not arbitrary — each one is a necessary condition, and together they are close to sufficient.

DOES IT EXIST?

#### H1 · The error has a pattern

There has to *be* a function to fit. If the gap between predicted and measured is random scatter rather than a systematic shift that tracks distance, then no `f(distance)` can exist.

Without H1: there is nothing to build. The project becomes a measurement of how unfixable the models are.

IS IT GENERAL?

#### H2 · The pattern belongs to the model

The function has to describe **the model's behaviour**, not the quirks of the one experiment it was fitted on. Only then does applying it to new data make sense.

Without H2: you have fitted one laboratory's assay. The correction is an overfit and nobody else can use it.

IS IT SAFE?

#### H3 · Fixing size does not break order

The models already rank enhancers roughly correctly. A correction that repairs the sizes while damaging the ranking has taken away as much as it gave.

Without H3: the correction is a trade, not an improvement, and cannot be recommended.

Why the order matters: H2 is not even askable until H1 holds, and H3 only matters once there is a correction to apply.

Notice also that the three map onto three different kinds of scientific question. H1 asks whether the phenomenon is real. H2 asks whether a finding generalises beyond where it was found. H3 asks whether an intervention does net good. Those are the three questions any applied science has to answer, which is why this set feels complete rather than invented.

## 3 · What each one does for the end goal

### H1 · Existence: you can only correct a consistent error

Think of two broken bathroom scales. The first reads 5 pounds light every single time. You can correct it: add 5. The second gives a different answer each time you step on it — 150, then 162, then 149. There is no number to add. It is not *wrong*, it is *unreliable*, and no amount of arithmetic fixes unreliable.

That is exactly the bias-versus-variance question at gate D4. H1 asks which scale the AI model is. If the predicted-to-measured gap slides smoothly downward as distance grows, it is the first scale, and `f(distance)` exists. If the gap is just noisier at long distances with no consistent direction, it is the second scale, and the honest finding is that **a whole class of fix cannot work** — which is a stronger statement than most people expect from a correction project.

**What H1 contributes to the end goal:** it establishes that the target of the project exists before any effort is spent building it. It is the go/no-go gate.

### H2 · Generality: the difference between a finding and a coincidence

Suppose H1 holds and you fit a beautiful curve on Fulco's data. There are two very different reasons that curve could look good.

1. It captures something true about how the model handles long-range DNA interactions. That would be a property of the model, and it would show up in anyone's data.
2. It captures something about Fulco's specific assay — how CRISPRi-FlowFISH measures RNA, how their statistics flag significance, what their guide RNAs happened to cover. That would be a property of one experiment.

From inside one dataset, these two look **identical**. You cannot tell them apart by fitting better or checking your work more carefully. The only way to separate them is to freeze the curve and test it somewhere it has never been — a different lab, a different assay, a different analysis model. That is why the held-out set is Reilly's HCR-FlowFISH and not a random split of Fulco. A random split would re-ask question 1 and 2 together and give a falsely reassuring answer.

**What H2 contributes to the end goal:** it is the entire difference between "a correction" and "a correction worth publishing". Without it the work describes two files on a hard drive.

### H3 · Safety: the model already does something right

The published failure is specific: these models get the **order** of enhancers roughly right and the **sizes** wrong. So the model is not simply bad; it is good at one job and bad at another. Any correction is therefore an intervention on a partly working system, and interventions can do collateral damage.

H3 is the check that the thing that already worked still works afterwards. In medicine it is the question of side effects: a drug that cures one symptom and causes a worse one is not an improvement.

**What H3 contributes to the end goal:** it turns "the numbers are closer to the truth" into "a researcher should actually adopt this", which are not the same claim.

## 4 · The subtlety hiding in H3, and it matters

The submitted H3 says the correction must not cost ranking. Read carefully, there are two completely different things that could mean, and only one of them is right.

WRONG READING

#### "The ranking must not change"

If the ranking cannot change, the correction accomplishes nothing. The whole point of the decision layer — and of Block 4's candidate list — is that distant variants **move up**. A correction that leaves the order untouched has no downstream consequence at all.

RIGHT READING

#### "The ranking must not get worse against the truth"

The order should change. What must not happen is that the **new** order agrees with the measured data *less* well than the old one did. That is a comparison against reality, not against the model's previous opinion.

In symbols, the quantity to protect is

Spearman(corrected, measured) ≥ Spearman(raw, measured) − tolerance

and emphatically **not** Spearman(corrected, raw), which would reward doing nothing.

And a monotone multiplicative correction genuinely can reorder pairs: multiply a near element's prediction by 1.1 and a far one's by 3, and the far one may overtake. So reordering is expected, intended, and must be measured against truth rather than suppressed.

This is the kind of ambiguity a sharp judge finds in thirty seconds. Resolving it in the lab notebook, before any data is seen, costs nothing now and is very expensive to fix later.

## 5 · Nine refinements

None of these change what the hypotheses mean. They make each one say exactly what will be computed and what number decides it. See section 7 on whether this is allowed.

R1 · SPLIT H1 INTO THREE TESTABLE PARTS

As written, H1 bundles three claims that can come apart: that a distance dependence exists at all; that it is **monotone** (never reverses); and that the error is **bias** rather than variance. You could easily find a real but non-monotone dependence, or monotone bias sitting on top of huge scatter. Testing them separately means a partial result is still a clean result.

- **H1a** the gap depends on distance at all
- **H1b** the dependence is monotone, so the fitted function can be inverted uniquely
- **H1c** the error is bias-dominated, so a shift can fix it

Why monotonicity is not cosmetic: a multiplicative correction is the *inverse* of the fitted curve, and an inverse is only guaranteed to exist and be unique if the curve is monotone. Isotonic regression enforces this by construction, which is why the plan already chose it.

R2 · WORK IN LOG SPACE, NOT IN RATIOS

The plan regresses the **predicted-to-measured ratio** on log distance. A ratio is unstable when its denominator is small, and the denominator here is a measured value that carries its own error. Significance filtering guarantees the denominator is not zero, but not that it is far from zero, so a handful of small measured effects can produce enormous ratios and dominate the fit.

Fitting `log(predicted) − log(measured)` instead fixes three things at once: the quantity is symmetric, its spread is far more stable, and a multiplicative correction becomes a simple additive shift in log space — which is the natural form rather than an inversion applied afterwards.

R3 · BOTH AXES HAVE ERROR, SO SAY WHICH REGRESSION

Ordinary regression assumes the x-axis is known exactly. Here both predicted and measured values carry uncertainty, and that alone biases a fitted slope toward zero — which is the very effect being studied. Report the slope in both directions, or use an errors-in-variables estimator such as Deming regression, and state which is primary. Otherwise a judge can argue that part of the measured shrinkage is an artifact of the statistics rather than the model.

R4 · "VARIANCE" NEEDS THE ASSAY'S OWN NOISE AS A REFERENCE

If H1 lands on the variance branch, there are two possible explanations: the model is genuinely noisy at distance, or the **experiment** is noisy at distance and the model is being blamed for it. These cannot be separated without knowing how much scatter the assay contributes on its own, measured from replicate guide RNAs or replicate experiments.

So the variance branch needs a **reproducibility ceiling**: the best agreement any predictor could achieve given the measurement error present. Without it, "variance" is an unsafe conclusion. With it, the claim becomes precise and much stronger.

R5 · CHECK THE TWO DATASETS COVER THE SAME DISTANCE RANGE

H2 is a transfer test, but if Fulco's pairs cluster at one distance range and Reilly's at another, then part of what is being called transfer is actually **extrapolation** beyond where the curve was ever fitted. Those are different claims with different strengths.

Report the overlapping distance range, make transfer *inside* that range the primary result, and report performance outside it separately and labelled as extrapolation. This closes a hole before anyone finds it.

R6 · ONE PRIMARY ENDPOINT, DECLARED WITH A NUMBER

H2 currently names two improvements (slope toward 1, lower calibration error) and separately names the global-rescale baseline as the primary endpoint. If the two metrics disagree, there is no stated rule for what happens. Pick one metric, one comparator, one direction and one decision rule, and write it down before looking at the held-out data. For example: mean absolute calibration error on the held-out set must be lower than the global-rescale baseline's, with a bootstrap confidence interval on the difference excluding zero. Everything else becomes secondary and reported.

R7 · MAKE THE SHUFFLE CONTROL A QUANTITATIVE GATE

"The label-shuffle control should remove any gain" is a direction, not a threshold. State it as a number: with distances shuffled, the improvement over baseline must have a confidence interval that includes zero. If a shuffled correction still helps, something is wrong with the pipeline and no result from it can be trusted. That makes the control a real gate rather than a reassuring sentence.

R8 · DEFINE "MATERIALLY" FOR H3, AND CHECK IT PER BIN

H3 says Spearman will not degrade "materially". Pre-declare the tolerance, and check it within distance bins as well as overall, because an overall figure can stay flat while a particular distance range is badly damaged. A worked example of a declaration: overall Spearman falls by no more than 0.02, and no distance bin falls by more than 0.05. The exact numbers are Tarun's to choose, but they have to be chosen **before** the data is seen.

R9 · WRITE DOWN PREMISE P0

State explicitly that the correction may use only information available without the answer — sequence and public annotation. It is already true of the design, it is the reason distance is the input, and it is what makes the output a tool rather than a description. An unstated premise cannot be credited.

## 6 · Paste-ready refined wordings

Same meaning as the submitted versions, with the operational detail made explicit. For the lab notebook and the final report.

#### P0 · Premise (new, stated not tested)

The correction may use only information available at prediction time: public DNA sequence and public gene annotation. Element-to-transcription-start-site distance satisfies this; the measured effect does not. This premise is what makes the result usable by a third party rather than a description of two datasets.

#### H1 · Existence (split into three)

**H1a.** The discrepancy between predicted and measured effect magnitude, computed as log(predicted) − log(measured), depends on element-to-TSS distance. Fails if no dependence survives measurement error, assessed against the assay's own reproducibility ceiling.

**H1b.** That dependence is monotone in log distance, so the fitted function admits a unique inverse. Fails if a monotone fit is rejected against a flexible alternative.

**H1c.** The discrepancy is bias-dominated rather than variance-dominated: the mean signed discrepancy varies with distance by more than the residual spread does, after accounting for the reproducibility ceiling. Fails if the pattern is scatter rather than shift, in which case no multiplicative correction can work — itself a reportable limit on this class of model.

#### H2 · Generality

A distance-only correction fitted on the fitting set and applied **without refitting** to a held-out dataset from a different laboratory, assay and analysis model will reduce magnitude error relative to a single global rescaling. **Primary endpoint:** mean absolute calibration error on the held-out set, within the distance range covered by both datasets, with a bootstrap confidence interval on the difference from the global-rescale baseline excluding zero. **Secondary and reported:** measured-on-predicted slope, per-bin results, and performance outside the shared distance range, labelled as extrapolation. **Required control:** with distances shuffled, the improvement's confidence interval must include zero. Fails if the correction improves only the dataset it was fitted on, which would indicate it learned that assay's artifacts; such a failure with controls intact is itself a result.

#### H3 · Safety

Correcting magnitudes does not degrade ranking **against the measured data**. Spearman correlation between corrected predictions and measured effects will fall by no more than a pre-declared tolerance relative to raw predictions versus measured effects, overall and within every distance bin that has a reported count. The comparison is explicitly against measurement, not against the uncorrected predictions: reordering of pairs is expected and intended, since it is what allows the decision layer and the variant screen to change which candidates reach the top. Fails if agreement with measurement degrades beyond tolerance, making the correction a trade rather than an improvement.

## 7 · Are we even allowed to change the hypotheses now?

#### Read this before using the refined wordings

The plan was submitted on 1 December, so the registered H1, H2 and H3 are the ones in the submitted document. Rewriting a registered hypothesis after submission is the kind of thing that looks like moving the goalposts, and it is worth avoiding.

The good news is that none of the nine refinements change what any hypothesis **claims**. They specify how it will be measured and what number decides it. In research practice that is a **pre-analysis plan**, and writing one before touching the data is a mark of rigour rather than a change of plan. The registered wording stays the hypothesis; the refinements become the stated method for testing it.

Two practical rules follow. First, date and hash this document **before** any data is downloaded, so the sequence is provable from the provenance manifest. Second, if Tarun wants the refined wordings to appear as the hypotheses themselves in the final report, confirm with CSEF first in one short email rather than assuming.

Our reading, not a quoted rule: we have not checked CSEF's written policy on post-submission changes to a research plan. Treat the paragraph above as reasoning to confirm, not as a quoted regulation.

#### What this buys at judging

Three hypotheses with vague thresholds invite the question "how would you know if you were wrong?". Three hypotheses with pre-declared numbers, a named primary endpoint, a quantitative negative control and a dated hash answer that question before it is asked. The science is the same; the defensibility is not.

---

V6 · also new · which part of the genome is in scope, and where every file lives

# Which part of the noncoding genome is in the study, and where every dataset lives

The noncoding genome is about 98% of three billion bases. The project does not search it. The measurements define the study region, and the measured part turns out to be small enough to enumerate completely.

## 1 · The funnel, with real numbers

The registered plan already fixes the unit of analysis: one element-gene pair carrying a measured effect, the element's position, and the gene's start. So the study region is **exactly where someone has already run a CRISPR experiment and published the number**. Everything else is out of scope by definition, not by choice.

| Level | Size | Source |
| --- | --- | --- |
| Human genome | \~3.1 Gb | — |
| Candidate switches (cCREs) | 2.37 million | ENCODE expanded registry (Moore et al., Nature 2026) |
| Actually perturbed by CRISPR | 24.85 Mb = 0.82% | ENCODE multicenter CRISPRi analysis (Nat Methods 2024): >540,000 perturbations |
| cCREs touched by a perturbation | 11,447 of 2,348,854 = 0.49% | same |
| Perturbed bases with regulatory function | 994,400 of 24,848,100 = 4.0% | same |
| Harmonized element-gene pairs | 10,356 | ENCODE-rE2G benchmarking set |
| Significant pairs in the fitting set | 141 (109 decreases modelled) | Fulco et al. 2019 |

**Read the highlighted row again.** Less than one percent of the human genome has ever been perturbed this way. That is the entire possible universe for Blocks 1 to 3, and it is a published, downloadable list. Tarun is not sampling the noncoding genome; he is working on the whole of the measured part of it.

That is a sentence worth saying to judges: *"my study set is not a selection, it is the complete set of distal element-gene pairs with published effect sizes in this cell type."* No cherry-picking is possible, and the claim is checkable.

#### Block 4 uses a different selection rule, on purpose

The variant screen cannot use "wherever CRISPRi has been run", because it scores single letters rather than whole elements. There, **disease genetics picks the region**: the fetal-haemoglobin loci, because that is where the clinical question is already known to live. Two different, defensible selection rules for two different blocks, each stated.

## 2 · Where the public data is

All of the following is open. No application or institutional access is needed.

#### Effect-size data — the core

- **ENCODE portal** — encodeproject.org. The held-out set is `ENCSR455UGU`. Significant regions from the Reilly lab's K562 FlowFISH CRISPRi screens, analysed with the Sabeti lab's CASA pipeline, are downloadable there. ENCODE data is also mirrored at `registry.opendata.aws/encode-project`.
- **Fulco et al. 2019** — supplementary tables of the Nature Genetics paper.
- **Gasperini et al. 2019** — GEO accession `GSE120861`.
- **ENCODE-rE2G benchmark** — GitHub `EngreitzLab/CRISPR_comparison` and `argschwind/ENCODE_CRISPR_data`.
- **ENCODE noncoding CRISPR screens** — 109 screens, with predesigned guide RNAs targeting 3,275,697 ENCODE SCREEN candidate CREs and standardized file formats.
- **IGVF** — files at `data.igvf.org`, catalog API at `api.catalogkg.igvf.org`, plus an AWS Open Data mirror. Already hosting CRISPRi Perturb-seq and prime-editing variant-effect file sets from the Engreitz lab at Stanford.
- **CCGR portal** (Duke) — browsable by assay, including Flow-FISH CRISPR screen and Perturb-seq, with K562 among the biosamples.

#### Annotation layer

- **ENCODE SCREEN** — screen.encodeproject.org, with cCRE trackhubs for human on both hg19 and GRCh38. That dual build is useful for the genome-version check.
- **GENCODE** — gencodegenes.org, for transcription start sites and therefore all distances.

#### Variant layer, for the Block 4 screen

- **gnomAD v4** — 807,162 individuals (730,947 exomes, 76,215 genomes), all on GRCh38. For noncoding work the genomes matter; v3.1 released 759,302,267 short nuclear variants from 76,156 genomes, which carry forward into v4.
- **Kircher et al. 2019** supplement — the measured single-letter data needed for the bridge test in Block 4, section 6.

#### The find worth chasing first

ENCODE publishes a tool whose stated purpose is to *re-analyze and harmonize Nasser et al. 2021, Gasperini et al. 2019 and Schraivogel et al. 2020 CRISPR perturbation data for ENCODE distal regulation E-G benchmarking*.

That is close to the exact job identified as the project's biggest data risk: reconciling genome builds and effect units across datasets. If it also covers Fulco and Reilly, a week of fiddly work may already be done, version-controlled, and far better for provenance than a hand-rolled join.

Its exact dataset coverage has NOT been confirmed. That is a lookup, not a claim, and it is high on the task list because it could change the whole Week 0 plan.

#### The three data-join risks, all still unchecked

1. **Effect units.** Fulco reports a percent change in RNA; Reilly's CASA model may report a different kind of score. If these are not reconciled, H2 compares apples to oranges. This is the single biggest risk.
2. **Genome build.** Older datasets often use hg19 while ENCODE uses GRCh38. One build must be chosen and everything converted to it.
3. **Leakage.** If the same element-gene pair appears in both datasets, the held-out set is not truly unseen. Such pairs must be removed or reported separately.

---

V4 · 6 Dec 2026 · keeps all of V3, V2 and V1 below

# Block 4: turning the correction into a tool that finds new candidate variants

Blocks 1 to 3 stay exactly as registered. This adds one block on top, written at AP Biology level, with the biology built up from first principles and the one honest weakness stated plainly.

[Why a model is a filter](#b4-why) [The biology](#b4-bio) [Why size is the question](#b4-howmuch) [What the screen does](#b4-screen) [The four steps](#b4-steps) [The weak point](#b4-bridge) [What is actually new](#b4-new)

## 1 · An AI model is not an answer machine. It is a filter.

Start with the practical problem a researcher faces. Suppose you think the DNA switch controlling a gene has an important change somewhere inside it. The switch is 1,000 letters long. Each letter could be changed to any of three other letters. That is about **3,000 possible single-letter changes** in one small switch. Across a whole region of a chromosome it is tens of thousands.

A laboratory cannot test tens of thousands of changes one at a time. A real experiment might test ten, or twenty, or a few hundred. So somebody has to decide **which ones get tested**. That decision is where AI is actually used today: the model scores every possible change, the scores get ranked, and the top of the list goes to the lab.

Now the key insight of this whole project. If the model's scores are systematically too small for switches that sit far from their gene, then every distant candidate is pushed **down** the ranked list. The lab tests the top twenty, the distant ones were number forty and number sixty, and nobody ever finds out they mattered. The error is invisible, because no experiment was ever run on the thing that got filtered out.

The funnel. The project's whole claim is that calibration decides who enters it.

So "can this find new insights?" has a precise answer: **the fix does not discover a variant. It changes which variants a researcher would look at next.** That is a smaller claim than curing a disease, and a much stronger one than it sounds, because it is checkable.

## 2 · The biology, from the ground up

### Haemoglobin is a four-part protein, and the parts change as you grow

Red blood cells carry oxygen using a protein called haemoglobin. One haemoglobin molecule is built from **four smaller protein chains** called globins: two of one kind and two of another. Different globin genes are switched on at different stages of life.

- Before birth, a fetus makes mostly **fetal haemoglobin (HbF)**, built from two alpha chains and two gamma chains. The gamma chains come from genes called `HBG1` and `HBG2`.
- Within months after birth, the body switches to **adult haemoglobin (HbA)**, built from two alpha chains and two beta chains. The beta chain comes from the `HBB` gene.

This is a textbook example of **developmental gene regulation**: the gene sequence never changes, but which genes are transcribed changes with the organism's stage of life. The switch is run by transcription factors.

### Sickle cell disease is a single-letter change in the adult beta gene

In sickle cell disease, one letter in `HBB` changes, which changes one amino acid in the beta chain. That single substitution makes haemoglobin molecules stick to each other when oxygen is low, which deforms the red blood cell into a stiff crescent. Stiff cells block small blood vessels, which causes pain crises and organ damage.

**The crucial consequence:** the sickling problem lives in the *beta* chain. Fetal haemoglobin uses *gamma* chains instead, so it does not sickle. A person with sickle cell disease who keeps making fetal haemoglobin as an adult is protected, in proportion to how much they make.

### BCL11A is the brake, and its switch sits far away

Why does the body stop making fetal haemoglobin? A transcription factor called **BCL11A** acts as a repressor: when BCL11A is present in red blood cell precursors, it silences the gamma-globin genes and the fetal programme shuts down.

Now the part that makes this project's target disease: **BCL11A itself is controlled by an enhancer that is far from it, and that enhancer is specific to red blood cells.** Bauer and colleagues (Science, 2013) found the region inside an intron of BCL11A and named its three active parts by their distance from the gene's start: **+55, +58 and +62 kilobases** — that is, 55,000 to 62,000 letters downstream. Each piece is only a few hundred letters long.

They also found something directly relevant to Tarun: a **common single-letter variant inside that enhancer** that disrupts a transcription factor binding site, lowers BCL11A slightly, and raises fetal haemoglobin. Less brake, more HbF.

This logic is now a medicine. The CRISPR therapy **Casgevy**, approved by the FDA in December 2023, edits the erythroid-specific enhancer of BCL11A in a patient's own blood stem cells. Cutting the enhancer removes the brake, fetal haemoglobin comes back, and the cells stop sickling.

Bauer et al. 2013 (Science) for the +55/+58/+62 enhancer and the motif-disrupting variant; FDA, Dec 2023, for Casgevy.

## 3 · In this disease, "how much" *is* the clinical question

For most genetic questions, researchers ask yes or no: does this variant do something? For fetal haemoglobin, the answer is already yes, and the useful question is **how much**.

- HbF above about **30%** is associated with an almost complete absence of complications in sickle cell disease (Haematologica, 2022).
- Common variants at three loci — **BCL11A**, **HBS1L-MYB** and the beta-globin locus — account for more than **20%** of the variation in HbF levels in patients, and these same variants are associated with the rate of pain crises (Lettre et al., PNAS 2008).
- A large study in Nigeria found BCL11A and HBS1L-MYB variants explained **24.1%** of the variation, and stated plainly that **considerable hidden heritability remains** — plus it flagged three possible new regions and haplotypes carrying still-unidentified causal variants (Ojewunmi et al., Human Molecular Genetics 2024).

**Read that last point carefully.** Roughly three-quarters of the inherited variation in fetal haemoglobin is still unexplained. This is not a closed textbook topic. It is an open search, happening now, with a direct line to how severe a patient's disease will be.

And one of the two main known loci, **HBS1L-MYB**, is an **intergenic** region: it sits in the gap between two genes rather than inside either one. Intergenic means distal, and distal is precisely where the models under-size effects. That is the overlap this project exploits.

One inference of ours, not a claim from any paper: if a model systematically under-sizes distal effects, it will systematically under-rank candidate HbF-modifying variants in a region like HBS1L-MYB. That is one plausible reason some of the hidden heritability has stayed hidden. It is a hypothesis Block 4 tests, not an established fact.

## 4 · What an in-silico saturation screen actually is

"In silico" means in the computer. "Saturation" means you do not pick and choose: you test **every** possibility.

In the lab, saturation mutagenesis means building thousands of DNA versions, each with one letter changed, and measuring them all at once. Kircher and colleagues (Nature Communications, 2019) did exactly this for 20 disease-associated promoters and enhancers, producing measurements for over **30,000** single-letter substitutions and deletions.

In the computer, the same idea costs no reagents. For a 1,200-letter enhancer:

1. Take the real human DNA sequence of the region.
2. Change position 1 from its real letter to each of the three alternatives. Run the model on each. Record the predicted change in gene activity.
3. Repeat for position 2, position 3, and so on to the end.
4. You now have roughly 3,600 predictions: a complete map of which letters matter and by how much.

That map is the screen. The ranked top of it is the candidate list. **Tarun runs this twice** — once with the raw model and once with his frozen distance correction applied — and compares the two rankings.

Compute note: the BCL11A enhancer pieces are only a few hundred letters each, so that region is easily feasible. The HBS1L-MYB intergenic region is far larger and will need to be narrowed to the parts already implicated, or the run will not fit in the time available. Working out those exact sizes is one of the first tasks.

## 5 · Block 4, in four steps

STEP 4a · THE SCREEN

#### Score every single-letter change, twice

Regions: the **BCL11A erythroid enhancer** (+55, +58, +62), the **HBS1L-MYB** intergenic region, and the region upstream of **HBG1/HBG2**. For each possible substitution, record the raw model's predicted effect and the corrected one. Output: two ranked lists of the same variants.

STEP 4b · THE POSITIVE CONTROL

#### Check the screen can find answers that are already known

Before trusting any new name on the list, the screen has to rediscover the old ones. The motif-disrupting BCL11A enhancer variant from Bauer 2013 should score highly. If known HbF-raising variants do not rank near the top, the screen is not working and nothing below it can be believed. This is the scientific equivalent of calibrating a thermometer in ice water before using it.

STEP 4c · THE DELIVERABLE

#### Report which variants the correction promotes

Compare the two rankings and report the positions that move **up** once the distance correction is applied, filtered to places where real human variation actually exists (using a population database such as gnomAD, with attention to African-ancestry populations, since that is where sickle cell disease is most common). Output: a short, ranked, honest candidate list — *"a calibrated model says these distal positions are being under-weighted."*

STEP 4d · THE OPEN SEARCH

#### Point the same screen at the regions nobody has resolved

Run it over the three putative new trait-associated regions flagged in the Nigeria study. This is where the project touches a live question directly rather than re-deriving a known answer. Whether the screen nominates anything or nothing, the result is reportable.

## 6 · The weak point, stated before anybody asks

#### Two different quantities are being connected

The correction in Blocks 1 to 3 is fitted on **CRISPR interference** data. CRISPRi silences an **entire switch** — several hundred letters at once — and measures how far the gene's output drops. That is the effect of removing a whole element.

The Block 4 screen asks about the effect of changing **one single letter**. That is a different measurement.

Assuming a correction fitted on whole-element removal applies to single-letter changes is an **assumption**, not a result. If a judge finds it before Tarun states it, the project looks careless. If Tarun states it first and tests it, the project looks rigorous.

#### How to test the bridge instead of assuming it

The Kircher 2019 dataset is quantitative, single-letter, and measured in a laboratory, across 20 disease-associated regulatory elements. If any of those 20 elements are globin-related or otherwise usable, Tarun can check directly whether the distance correction improves single-variant predictions or not.

- **If the bridge holds:** Block 4's candidate list rests on tested ground.
- **If the bridge fails:** that is itself a clean, publishable finding — "element-level calibration does not transfer to single-variant scoring" — and it warns the whole field against a mistake it would otherwise make. Block 4 then reports the limitation instead of the candidate list.

Open task, and it is load-bearing: we have not yet verified which 20 elements Kircher used. That lookup decides whether Block 4 is validated or merely assumed, so it comes first.

## 7 · What is genuinely new, and what is confirmation

| Piece | Status | Why |
| --- | --- | --- |
| Models shrink distal enhancer effects | Already published | Karollus 2023; Toneyan & Koo 2024; Murphy & Koo 2026. Tarun cites it, does not claim it |
| BCL11A enhancer controls fetal haemoglobin | Already published | Bauer 2013; the basis of an approved therapy |
| A distance correction that transfers between labs | **New** | Blocks 1-3. The benchmarks measured the gap and stopped there |
| Calibrated in-silico screen of the HbF loci | **New** | Block 4a-4b. Nobody has run a calibration-corrected saturation screen on these regions, as far as we have found |
| A ranked list of under-weighted distal positions | **New, and usable** | Block 4c. This is the artifact a researcher could act on |
| Does element-level calibration apply to single variants? | **New question** | Section 6. Either answer is a result |
| Signed manifest for every number | **New in this context** | Anyone can reproduce the list rather than taking it on trust |

#### How Tarun should say it out loud

"I did not discover a cause of fetal haemoglobin variation. I showed that the instrument researchers use to look for one is miscalibrated in a way that gets worse with distance, I built a correction, I proved the correction survives being moved to another laboratory's data, and I showed that correcting it changes which variants you would test next. The next person's search starts from a better filter."

Sources for this section are listed in the submission's bibliography and in the datasets table further down this page. Claims attributed to a paper were read from that paper's abstract or summary; the two inferences of ours are labelled as such in sections 3 and 4.

---

V2 · 6 Dec 2026 · keeps all of V1 below

# What Tarun submitted to CSEF, how each hypothesis plays out, and where the data lives

Status: CSEF said to move forward (your report, 6 Dec). There are about 10 weeks to 15 Feb 2027, and about 8 of those are for analysis. The quoted plan text below is the FINAL four-block plan, which I read directly today.

[The submission](#submitted) [Hypothesis flow](#flow) [Pivot history](#pivots) [Datasets](#data) [Narrations](#narr) [First principles](#fp) [All artifacts](#artifacts)

## The submission, block by block

Source: [CSEF 2027 Research Plan — FINAL (four blocks)](https://claude.ai/artifact/7gJmqYKtKaPMAUCfuBASSK), read 6 Dec. On disk: `CTSEFProject\DESIGN\03-research-plan-v5-SUBMITTED.txt` and `…-PASTE-READY.txt` (paths from past chats).

### 1 · Problem

Most disease-linked variation sits in enhancers, often hundreds of kilobases from the gene they control. AI models predict enhancer effects from DNA. They rank enhancers roughly correctly but **shrink the size** of the effects, and the shortfall grows with distance (Karollus 2023; Toneyan & Koo 2024; Murphy & Koo 2026).

Measuring this bias is established work. Correcting it is not. The question: can a correction **transfer** between labs and assays, with every number reproducible?

### 3 · Method in one line

**Fit and transfer.** Fit a distance-only correction on Fulco's CRISPRi-FlowFISH screen (141 significant pairs; the 109 decreases are modelled). Freeze it. Apply it unchanged to the HCR-FlowFISH screen ENCSR455UGU, which comes from a different lab using a different assay. Measure the slope, the calibration error and Spearman, before and after.

**Controls:** a label shuffle, a within-dataset split (the upper bound), and a single global rescale (the baseline to beat; beating it is the primary endpoint). Then a disease-variant re-rank, bootstrapped confidence intervals, and a signed manifest.

### 2 · Hypotheses (the actual wording, shortened)

**H1 · The shortfall is structured**

The gap between predicted and measured effects varies systematically with enhancer-to-TSS distance, and can be fitted as a monotone function on one dataset.

Fails if no reliable distance dependence survives measurement error.

**H2 · The correction transfers**

Applied unchanged to a different lab's assay, the correction moves the measured-on-predicted slope toward 1 and lowers the calibration error.

Fails if it only helps the dataset it was fitted on, which would mean it learned that assay's quirks. A clean failure with controls intact still counts as a result.

**H3 · Ranking is not sacrificed**

Spearman correlation does not drop materially after the correction.

Fails if it does, which would make the correction a bad trade.

4 · Bibliography: Fulco 2019, Karollus 2023, Avsec 2026 (AlphaGenome), Reilly 2021, Toneyan & Koo 2024, Murphy & Koo 2026 (Zenodo). Links are in the datasets table below.

---

## What happens at each hypothesis: the decision flow

The steps and the failure conditions are from the submitted plan. The "if it fails" pivots are my reading of the plan's own failure clauses \[inferred\], and they're open for Tarun to change.

**0 · Build the pairs.** Download Fulco and ENCSR455UGU. For each element–gene pair record: the measured effect, the element's position, and the gene's TSS. Compute the distance from GENCODE. Keep the significant pairs (141 in Fulco: 109 decreases modelled, 32 increases reported separately).

→

**Pivot if blocked:** if a file lacks positions or a usable effect column, swap in another qualifying dataset (CRISPRi, Perturb-seq, or fine-mapped eQTLs with a published conversion). Never use an episomal MPRA.

predict every pair with Borzoi or Enformer: reference sequence vs the same sequence with the element deleted

**H1 · Does the predicted/measured ratio fall with log-distance?** Fit it with isotonic regression, cross-check with a monotone spline, and bootstrap the CI.

no →

**H1 fails: report a structured null.** Check whether contact frequency fits better than distance, and whether the gap is variance rather than bias. The plan counts either outcome as a result.

yes: invert the fitted curve to get a multiplicative, distance-only correction, then freeze it

**H2 · On ENCSR455UGU, does the frozen correction beat a single global rescale?** Slope closer to 1, lower calibration error, and a CI that excludes zero. The label-shuffle control must lose the gain.

no →

**H2 fails: the correction learned assay quirks.** Report it as a clean failure with controls intact, and compare against the within-dataset split to show how big the gap is.

yes

**H3 · Is Spearman preserved after the correction?** Check overall and within each distance bin, with every bin showing its count.

no →

**H3 fails: a bad trade.** Report the trade-off between size and ranking. A correction that hurts ranking can't be recommended.

yes

**Decision layer.** Re-rank disease-associated noncoding variants before and after. Do different variants reach the top?

→

**Provenance.** Every run emits a signed manifest: data URLs, the fit/held-out split, file hashes, model version, date and commit.

---

## Pivot points that shaped the submission

- Comp-3 · 27 Nov Two directions, perturbation models (D1/D2) and enhancer shrinkage (D6), merged into one thesis: *models get the average right and shrink individual effects*.
- Comp-4 · 29 Nov P1 (audit) and P1.5 (correct from the model's internals) laid out, with P1.5 picked. The submission went with a **P1-style output correction plus a transfer test**, which fits the 8-week window. P1.5 remains a future extension.
- Comp-5 · 29 Nov The "where is the human?" critique. A sickle cell / fetal haemoglobin anchor was proposed and **not adopted** in the submission, which uses a general disease-variant decision layer instead.
- CTSEF-2 · 1 Dec MPRA ruled out as the fitting set because excision destroys native distance; the final plan excludes episomal reporters. Provenance became a signed SHA-256 manifest, with ZK proofs left as future work. Fulco figures verified as 3,863 pairs, 141 significant.
- CTSEF-3 · 1 Dec The general AI-disclosure sentence was removed from Box 4. Disclosure goes on ISEF Form 2A instead.
- cellGemma-1 · 2 Dec CellGemma was judged not to fit (no DNA input, no distance axis). Cite it as future work only.
- Open Reference 4 (Reilly 2021) has an Author Correction (Sep 2021) that was never checked. Check it before the analysis relies on that dataset.

---

## Where the datasets are

Accession numbers and DOIs are as written in the submission. "Search" links go to PubMed searches, because I didn't re-check those DOIs today. As far as the chats show, none of the data has been downloaded yet.

| Role | Dataset | Where | What it gives |
| --- | --- | --- | --- |
| Fitting set | Fulco et al. 2019, CRISPRi-FlowFISH, K562 | [Paper (search)](https://pubmed.ncbi.nlm.nih.gov/?term=Fulco+Activity-by-contact+model+enhancer-promoter+regulation+thousands+CRISPR+perturbations); supplementary tables | 3,863 element–gene pairs; 141 significant at FDR\<0.05 (109 down, 32 up) |
| Held-out set | Reilly et al. 2021, HCR-FlowFISH | [ENCODE ENCSR455UGU](https://www.encodeproject.org/ENCSR455UGU/) · [paper (search)](https://pubmed.ncbi.nlm.nih.gov/?term=Reilly+HCR-FlowFISH+cis-regulatory+elements) | A different lab, assay and analysis model, so this tests real transfer |
| Benchmark / prior art | Murphy & Koo 2026 | [Zenodo 24198935](https://zenodo.org/records/24198935) (doi:10.5281/zenodo.24198935) | Shows every model under-predicts knockdown, and more so with distance. Possibly reusable prediction tables \[inferred\] |
| Distances | GENCODE gene annotation | [gencodegenes.org](https://www.gencodegenes.org/human/) | TSS positions for element-midpoint-to-TSS distance |
| Model (primary) | Borzoi or Enformer | Openly released weights | Reference vs element-deleted predictions |
| Model (second) | AlphaGenome (Avsec 2026) | If its terms permit | Second model family |
| Prior art | Karollus 2023; Toneyan & Koo 2024 | [Karollus (search)](https://pubmed.ncbi.nlm.nih.gov/?term=Karollus+sequence-based+models+promoters+ignore+distal+enhancers) · [Toneyan (search)](https://pubmed.ncbi.nlm.nih.gov/?term=Toneyan+Koo+cis-regulatory+interactions+deep+neural+networks) | The documented decay with distance |
| Project files | Plan, narrations, audio | `C:\SATHYA\chainaim3003\mcp-servers\TARUN\RESEARCH\CTSEFProject\` → `DESIGN\`, `TARUN-ASUS\` | Paths from past chats. Not re-listed today, because no folder is connected to this chat |

---

## Narrations already made for this submission

[Visual Narrative V1](https://claude.ai/artifact/KCx5iqH92mHPWueujg9HH1)

16 beats with SVG infographics and a narration engine: why it matters, where the data is, the approach, punchlines. On disk: `DESIGN\10-visual-narrative-V1.html`, `DESIGN\narration-V1.json`.

[Visual Narrative V2](https://claude.ai/artifact/MuBGAywmSJkkGy6D4YSpLe)

All of V1, plus an explanation of Spearman correlation: it scores order only, so a twentyfold size error can't show up in it. That's the core of H3.

[Visual Narrative V3](https://claude.ai/artifact/S6DBZ9dFQz2mL1pW4FDjZ3) start

The latest version (1 Dec, 21:23 UTC).

**Tarun's own voice (voice A)**

No audio exists yet. Voice A has to be Tarun reading, and can't be synthesised. The script is `TARUN-ASUS\VOICE-SAMPLE\RECORD-ME-V1.md`: 16 beats, about 9.5 minutes. Clips made so far live in `TARUN-ASUS\RESEARCH\audio\` and weren't bundled into the published pages, so playback in the links may be silent.

Not included: "Demo narration — transcript and voice" (30 Nov, 7 beats). It doesn't appear to belong to this project. Tell me if it does.

---

## First principles behind the submission: read in this order

1. [Comp-4 V3 — Explained from scratch](https://claude.ai/artifact/QEPH6K9QnpQLPETiAYNKXX): what a sequence-to-function model is, and what "shrinking" means
2. [Comp-5 V8 — Why this matters](https://claude.ai/artifact/LGGPHW6YwEhVgQHoodDMFD): effect size as how often the gene fires (burst frequency), at AP Biology level
3. [Comp-4 V4 — What the work actually is](https://claude.ai/artifact/2c6udJZjFf9RCvwyu1nQ46)
4. [Comp-4 V7 — Novelty and impact](https://claude.ai/artifact/7vrYV4RxWyFN11Dmo4o9bm): what is already published, and what isn't
5. [The Project Case V1](https://claude.ai/artifact/AigpAn5MERgeNtJoZVb6D9): 3,451 words covering the three hypotheses, the six-move method, and what could kill it
6. [Multi-Angle View V4](https://claude.ai/artifact/UkFpkiu6UL4494KfrDMuxw): the MPRA and provenance fixes
7. [Four-Lens Critique and 8-Week Scope](https://claude.ai/artifact/5zsmxuj6iDcFo34uVKE8bC): the plan that fits the window to 15 Feb

---

**V1, kept in full.** V2 corrections are marked inline.

# Tarun's research: one project, sharpened over ten chats. Still no results, and the next deadlines are close

This page recaps Tarun-Comp-1 to Comp-5, the CSEF chats (CTSEF-1 to 4), cellGemma-1, "ISEF routes and feeder fairs" and "Tarun's CT science fair application". Below the recap are links to all 40 artifacts.

Everything here comes from past chats, and the latest is dated 2 Dec 2026. None of the deadlines have been re-checked on the official sites today (6 Dec).

**1 project** Correct how AI DNA models shrink distant-enhancer effects

**~~CSEF 2027 closed~~ CSEF: moving forward** Plan submitted 1 Dec. **V2 correction:** you reported on 6 Dec that CSEF said move forward

**0 results yet** No analysis has been run. This blocks JSHS and CT-STEM Completed

**Next: 11 Dec · 14 Dec · 1 Jan** RSI (advised skip) · JSHS · MIT THINK (advised)

## How it got here

1. **Comp-1** 26–27 Nov\
   Grounding in genome editing and the virtual cell; first principles V1
2. **Comp-3** 27 Nov\
   Two strands merged into one thesis: models shrink case-specific effects
3. **Comp-4** 28–30 Nov\
   V1–V7: P1 audit, P1.5 picked, novelty and impact checked
4. **Comp-5** 29 Nov\
   V8 "why", V9 merge; "where's the human?" critique
5. **CTSEF-1 to 3** 30 Nov–1 Dec\
   Title locked, plan cut to 955 words, forms and letters; submitted
6. **CSEF closed** 1 Dec\
   Ms. Brown: school and independent paths closed
7. **Routes now** 2 Dec\
   CT-STEM, JSHS, THINK, STS; decisions still open

---

## The problem

AI models that read DNA and predict how strongly genes switch on (Enformer, Borzoi, AlphaGenome) usually **rank** enhancers in the right order. But they **shrink the size** of each enhancer's effect, and the shrinkage gets worse the farther the enhancer sits from its gene.

Researchers increasingly use these models to decide which noncoding disease variants get a closer look. A model that ranks correctly while under-sizing effects looks accurate on the usual metric, yet it quietly under-weights the most distant variants.

The bias itself is already published (Karollus et al. 2023). The open problem is **correcting** it.

Source: Tarun-Comp-3 and Comp-4; CTSEF-2 impact statement

## Registered title

*Trustworthy Genomic AI: Deterministic Correction of Distance-Dependent Error in AI Prediction of Disease-Causing Regulatory Variants, with Independent Validation and Provenance* (176 characters; the form allows 180)

### Novelty claim

- A correction rule fitted on one lab's data
- The same rule applied **unchanged** to a different lab's assay (the transfer test)
- A signed manifest, so anyone can reproduce every number

Source: CTSEF-1, CTSEF-2

---

## The approach, as it evolved

- **Comp-3:** two directions were drifting apart: perturbation models (D1/D2, the Arc Virtual Cell Challenge) and distance-dependent shrinkage in Enformer and AlphaGenome (D6). They were merged into one thesis: *both families get the average right and shrink the deviations toward zero*. The plan had four steps. (A) Use Gasperini data to find the best accuracy the experiments themselves allow. (B) Reproduce Enformer's results on the Fulco data. (C) Try simple linear probes before sparse autoencoders. (D) Extend to perturbation models.
- **Comp-4:** three projects laid out, named P1, P1.5 and P2:
  - **P1:** audit and correct the model's output. This is data analysis and needs no deep learning.
  - **P1.5:** learn the correction from the model's internal activations. It has the same shape as the ICOR and Mpox (Saathvik Kannan) winners and was the pick at the end of Comp-4.
  - **P2:** kept as a separate option.

  You pushed back on several claims. As a result, "decoding" stopped being described as mechanism, the claim that nobody reads hidden layers was withdrawn, and regression slopes stopped being quoted as accuracy.
- **Comp-5:** V8 explains the biology: an enhancer's "effect size" physically means how often the gene fires (burst frequency). Your critique was that ICOR, Mpox and last year's winner each had a human story, and this project didn't. The proposed fix was to tie it to one disease where effect size is the clinical question: **sickle cell and fetal haemoglobin**. Not yet decided: a multi-ancestry benchmark may overlap and was to be checked first.

## The method that was submitted

- **Models:** Borzoi and Enformer first, AlphaGenome second.
- **Fit the correction on** ~~eQTL data.~~ **V2 correction: the FINAL plan fits on Fulco CRISPRi (K562); eQTLs are only listed as an eligible data type.** MPRA was dropped as the fitting set because that assay strips out the native distance; it moved to a "mechanism" tier instead. Fulco 2019 CRISPRi: 3,863 enhancer–gene pairs, of which 141 are significant (109 decreases, 32 increases).
- **Then test it unchanged on** HCR-FlowFISH data (Reilly 2021, ENCODE ENCSR455UGU), from another lab using another assay.
- **Decision layer:** how the corrected scores change which disease variants get flagged.
- **Provenance:** a signed SHA-256 manifest. Zero-knowledge proofs are future work only.
- **CellGemma:** cite it as future work and leave it out of scope. It takes no DNA sequence and gives no distance axis.
- **Open item:** Reference 4 has an Author Correction (Sep 2021) whose contents were never checked.

Source: CTSEF-2, CTSEF-3, cellGemma-1

---

## Progress and routes

As of 2 Dec, from the chats "ISEF routes and feeder fairs" and "Tarun's CT science fair application". Not re-verified today.

| Route | Deadline | Status | What it needs / note |
| --- | --- | --- | --- |
| CSEF 2027 → ISEF 2027 | 15 Feb 2027 (unverified) | ~~Closed~~ Moving forward (your report, 6 Dec) | Plan (955/1000 words) and forms went in; the registration chair said the paths were already closed |
| CT-STEM Completed Project | Jan 2027 | Call planned 2 Dec. Outcome unknown | The only remaining route to ISEF 2027: its top 7 projects go to CSEF via the 15 Feb lane. Needs a finished poster and abstract, about 6 weeks of real work ("Sprint A"). Newington isn't in their school list, so the "Other" option needs checking |
| CT JSHS | 14 Dec 2026 | Blocked: no results | Requires completed original work. An email to Brittany Knight asking whether they want the abstract or the full paper was drafted; whether it was sent is unknown. No route to ISEF |
| RSI | 11 Dec 2026 | Advised skip | Estimated odds about 1% or less for Tarun (Claude's own judgement, not an official figure). Requires age 16 by 1 Jul 2027 (unanswered) |
| MIT THINK | 1 Jan 2027 | Recommended. Draft awaiting your okay | Proposal-based, so no results needed. The CSEF plan can be adapted once the official rules are checked |
| Regeneron STS 2028 | \~5 Nov 2027 | Ahead | Seniors only, solo work. Needs a mentor recommendation (Mr. Kocherla is a candidate) |
| CSEF 2028 | Sep 2027 reg. | Ahead | Results come after college decisions, so this matters less for applications |

### Open decisions

- Do you and Tarun commit to Sprint A (CT-STEM)? Did the 2 Dec call happen?
- Was the JSHS email sent?
- Should the CSEF plan be adapted into a THINK V1?
- Re-anchor on sickle cell / fetal haemoglobin, or keep the general framing?
- Files not yet written: the CellGemma assessment (files 18 and 19), the dates in principal letter V4, the v2 of file 06, and the README index in `CTSEFProject\DESIGN\`.
- Save the `/tarun-first-principles-assembly` skill. Its card from Comp-4 may never have been saved.
- Machine split: `Tarun-comp-1\` exists only on the other machine. This machine (desktop-clqrarm) has only `TARUN\RESEARCH\`.

---

## All artifacts

Each link opens the artifact in its own tab. Marked start: the best place to begin.

### Understanding: start here

- [Genome editing meets the virtual cell — V1](https://claude.ai/artifact/AxpiQhtyLKdG3K6dq7pv63) 26 Nov
- [Tarun-comp-1 — First Principles V1](https://claude.ai/artifact/8tiM8fRvFWSrZEzEoV9fYb) 27 Nov
- [Comp-4 V3 — Explained from scratch](https://claude.ai/artifact/QEPH6K9QnpQLPETiAYNKXX) start 29 Nov
- [Comp-4 V4 — What the work actually is](https://claude.ai/artifact/2c6udJZjFf9RCvwyu1nQ46) 29 Nov
- [Comp-5 V8 — Why this matters (biology)](https://claude.ai/artifact/LGGPHW6YwEhVgQHoodDMFD) start 29 Nov
- [Comp-5 V9 — Complete (V7 + V8 merged)](https://claude.ai/artifact/R7zeMNidLivtbxagCRW8Kk) start 29 Nov

### Understanding: the registered project

- [Trustworthy Genomic AI — Visual Narrative V1](https://claude.ai/artifact/KCx5iqH92mHPWueujg9HH1) 1 Dec
- [Trustworthy Genomic AI — Visual Narrative V2](https://claude.ai/artifact/MuBGAywmSJkkGy6D4YSpLe) 1 Dec
- [Trustworthy Genomic AI — Visual Narrative V3](https://claude.ai/artifact/S6DBZ9dFQz2mL1pW4FDjZ3) start 1 Dec
- [CSEF 2027 — The Project Case V1](https://claude.ai/artifact/AigpAn5MERgeNtJoZVb6D9) 1 Dec
- [CSEF 2027 — Multi-Angle View V2](https://claude.ai/artifact/ML5Ywtm79UNvmpx3UonwA3) 1 Dec
- [CSEF 2027 — Multi-Angle View V3](https://claude.ai/artifact/TQuVZCaHmUBBX8oAhd2SgK) 1 Dec
- [CSEF 2027 — Multi-Angle View V4](https://claude.ai/artifact/UkFpkiu6UL4494KfrDMuxw) start 1 Dec
- [CSEF 2027 → ISEF — Visual Track V1](https://claude.ai/artifact/7XPLfydq17GTrt7vXvMiiY) 1 Dec

### Project design (Tarun-Comp-4)

- [V1 — First-Principles Assembly](https://claude.ai/artifact/RVUuzysdrSyHYNHuLTmdGC) 29 Nov
- [V2 — Candidate submissions by competition](https://claude.ai/artifact/DgXYN1qpmhkztzAWxaQACG) 29 Nov
- [V5 — Five projects, five competitions](https://claude.ai/artifact/BA4bBCbeB38oCUR2Xb9JuH) 29 Nov
- [V6 — Build the fix (adds P1.5)](https://claude.ai/artifact/7JsznxxVpj48jnYZRjTQwy) 29 Nov
- [V7 — Novelty and impact](https://claude.ai/artifact/7vrYV4RxWyFN11Dmo4o9bm) start 29 Nov
- [V7 — Novelty and impact (copy)](https://claude.ai/artifact/WgQouEBTQDoC9YWV8FTyv1) 29 Nov

### Research plan versions

- [Research Plan — P1 v1 (doc)](https://claude.ai/artifact/L5kNXL5WJNChcTpiCrZ1jZ) 1 Dec
- [Four-Lens Critique and 8-Week Scope V1](https://claude.ai/artifact/5zsmxuj6iDcFo34uVKE8bC) 1 Dec
- [Research Plan — v4, form blocks (doc)](https://claude.ai/artifact/3a12PLfn1QHK9WFjEaqyco) 1 Dec
- [Research Plan — judge view](https://claude.ai/artifact/FRqLFBaVF4v3EJmPx6W8p2) 1 Dec
- [Submission 1 (as submitted)](https://claude.ai/artifact/7F8jsucC97iXUwZd4ECoEs) 1 Dec
- [Submission 2 (more flexible)](https://claude.ai/artifact/DDurVCdP6cYM8NDkhrCtAW) 2 Dec
- [Submission 3 (fits the limit)](https://claude.ai/artifact/961E4XdtFWS1WkpLV5P3XF) 2 Dec
- [Paste-ready (955 words, per box)](https://claude.ai/artifact/UnisLzTbAwb25JNknrLPFb) 2 Dec
- [Research Plan — FINAL (four blocks)](https://claude.ai/artifact/7gJmqYKtKaPMAUCfuBASSK) start 2 Dec

### Forms, letters and logs

- [Registration — form answers v1 (doc)](https://claude.ai/artifact/D2zs8yswifvdepGgbR2HNR) 1 Dec
- [ISEF Form 3 risk assessment v1 (doc)](https://claude.ai/artifact/2g9G4pdhSHFPLFTN4RnU2o) 1 Dec
- [ISEF Form 2A support disclosure v1 (doc)](https://claude.ai/artifact/1bPzYbgNVTZHHSwxZE2wLx) 1 Dec
- [Email to registration chair v1 (doc)](https://claude.ai/artifact/UkxoSuxMeLEPmE7bJnmRdi) 1 Dec
- [Letter to Principal V1 (doc)](https://claude.ai/artifact/ADvPjLgWoJ7ap4wcLnfSvz) 1 Dec
- [Letter to Principal V2 (doc)](https://claude.ai/artifact/Jv4EhUVsBvDyfRhWJCQuQW) 1 Dec
- [Letter to Principal V3 (doc)](https://claude.ai/artifact/WctNGxpvmyHU2bQspVGQ4b) 1 Dec
- [Letter to Principal V4 (doc)](https://claude.ai/artifact/AYbFwXXamdfvW2PPPp3kH7) start 2 Dec
- [Session Log — 1 Dec 03:40 ET](https://claude.ai/artifact/CyNvJTGGzQ7P1bhFDLuWxi) 1 Dec