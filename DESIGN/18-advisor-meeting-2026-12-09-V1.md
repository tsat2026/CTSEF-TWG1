# Advisor meeting — Mr. Kyle Courtemanche, 9 Dec 2026 (V1)

Prep for Tarun's CSEF 2027 project meeting. Also published as V11 of the main research page: https://claude.ai/artifact/KkjUHStHyqnWCva8jojBKs

Every number comes from `analysis\VERIFY-REPORT.md` (rerun 8 Dec 2026). The transcript is 668 words, about 5 minutes read aloud.

## 1. Transcript (read aloud)

**1. Opening**

Thank you for making time, Mr. Courtemanche. I'd like to use about ten minutes. First, where the project stands. Second, what I changed in the method and why. Third, three things I need from you before the winter break.

**2. The project in thirty seconds**

AI models can now read raw DNA and predict how much an enhancer, a switch that can sit far away from a gene, turns that gene up. The models get the order of the switches mostly right, but they get the size wrong, and the error gets worse the farther the switch is from the gene. Published benchmarks have measured that error. Nobody has corrected it, and nobody has tested whether a correction still works on a different lab's experiment. That is my project: build the correction, freeze it, and test it on data it has never seen.

**3. Result one: the error has a pattern**

Hypothesis one is supported. I used published predictions from three models on two public CRISPR screens. On the larger screen, Gasperini, Borzoi predicts only about a fifth of the measured effect. On the Fulco screen the shortfall is about ten times worse for the farthest switches than for the nearest ones. The shape is interesting: roughly flat up to about seventy thousand base pairs, then a cliff.

**4. Result two: the fix partly transfers**

Hypothesis two is half supported. I fitted the correction on Gasperini, froze it, and applied it unchanged to Fulco. The error score dropped from about three with no correction, to one point five five with one simple multiplier, to one point three six with the distance correction. The confidence interval for that last improvement does not include zero, and AlphaGenome 2 shows the same pattern. But the steepness did not transfer: Fulco's decline is about twice as steep. So the level of the correction carries over, and the slope depends on the experiment.

**5. Result three: ranking is kept**

Hypothesis three holds. Correcting the sizes barely changes the order. The rank correlation moves by about two hundredths.

**6. What I changed, and why**

I made three changes to the method. The title and the three hypotheses are the same. One: I fit on Gasperini instead of Fulco, because Fulco has only a handful of far pairs. Two: the held-out test set. The registered one, Reilly, has eight usable pairs and only one far one, so it cannot test hypothesis two. I moved to Morris, then simulated the statistics and found Morris alone would miss a real effect two times in three. Pooling five independent K562 screens gives one hundred and one pairs and about eighty-three percent power. Three: I switched from isotonic to linear regression, because my own shuffle control showed that isotonic regression produces a fake downward trend even from scrambled data.

**7. What I verified this week**

The code from the sixth of December was lost in a chat file, so this week we recovered the seven scripts word for word from the transcript and reran them from the raw data. All thirty recorded numbers reproduced. I reran them on our own computer too, and they match. Everything now lives in one folder, CTSEF-TWG1, which goes to a private GitHub repository.

**8. What is still weak**

I want to be upfront about the limits. Fulco has only three far pairs for Borzoi, and my two slope p-values are not corrected for testing two models. The run on the pooled held-out screens has not happened yet, because it needs a GPU. The disease part, Block 4, has not started. And the scripts were written with an AI assistant, Claude. I'm disclosing that on Form 2A, and I need to be able to explain every line myself.

**9. What I need from you**

Three asks. First, I'm writing a pre-analysis plan this week that fixes every rule before the GPU run. Could you read it, and date or sign it, so it's on record before the results exist? Second, the held-out set changed from what I registered. Can you help me decide whether CSEF's review committee needs to be told, and which forms need your signature? Third, could you look at my timeline to the fifteenth of February and tell me if it's realistic, and could we set a regular check-in? Thank you.

## 2. What I need from you

1. **Read and date the pre-analysis plan**: Written this week, before the GPU run, so the rules are on record before any results exist.
2. **SRC / forms**: Does changing the held-out set (Reilly → five pooled K562 screens) need a notice to CSEF's review committee? Which forms need your signature?
3. **Timeline and check-ins**: Is the plan to 15 Feb realistic? A regular check-in time.

Which forms need a teacher's signature depends on his role, and on whether CSEF treats the change of held-out set as a change to the plan. That is why these are questions. (NOT CHECKED)

## 3. Likely questions

- **Isn't this just curve-fitting?** The correction is frozen before it sees the test data, it has to beat a one-number baseline, and a shuffle control checks it isn't an artefact. The shuffle control is how I caught the isotonic problem.
- **What if hypothesis two fails?** That's still a result: it means the correction is specific to one experiment. I'd report it with the controls intact. The power simulation is there so a failure would be a real answer, not just too little data.
- **Which parts did the AI do, and which did you?** Claude helped write the analysis scripts and the documents. I chose the question, and I have to understand and defend every step. It's disclosed on Form 2A: the scripts were written on 6 Dec, recovered and rerun on 8 Dec, and every prediction comes from Alan Murphy's published outputs.
- **Do you need a lab or human subjects?** No. It's computational only, using public data that's already de-identified and covers no human subjects. The risk assessment (Form 3) covers computer use.
- **Why does this matter to patients?** Most disease-linked DNA changes sit in switches like these, not in genes. Deciding which one matters means knowing how big its effect is, not just its rank. Block 4 tests this on the fetal-haemoglobin switch (BCL11A) linked to sickle-cell disease.
- **Why not run the model yourself?** For hypothesis one and the first test of hypothesis two I used published predictions, so the numbers can be checked. Only the held-out run needs new predictions, and that needs a GPU.

## 4. Timeline to the fair (proposed)

| When | What |
|---|---|
| By 14 Dec | Pre-analysis plan written, dated and reviewed; inputs built for the five pooled screens |
| By 21 Dec | GPU run: Borzoi on about 101 held-out pairs |
| Early Jan | H2 analysis, exactly as the plan says, with controls |
| Mid Jan | Block 4: calibrated variant screen (BCL11A) |
| Late Jan | Abstract, board, write-up; update forms if needed |
| Early Feb | Practise the judge pitch |
| 15 Feb 2027 | CSEF fair |

## 5. Verified this week

- 7 scripts recovered word for word from the Tarun-Comp-4 transcript. The only change: paths became flags.
- 30 of 30 recorded numbers reproduce from the raw CSVs. The Windows rerun matches, except for the sign of one zero in `h2b` and `h2c`.
- Nuance: the AlphaGenome 2 isotonic shuffle control passes only by a hair (+0.0003), and 84% of the span survives the shuffle.
- Repo: `CTSEF-TWG1`, going to private GitHub `tsat2026/CTSEF-TWG1`.
