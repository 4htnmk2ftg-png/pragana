# Reproducing the 1,002-pair study

[Study overview](../README.md) · [Método em português](METODO.md) · [Numerical results](resultados.json) · [Statistical tests](inference.json)

Daniel Wanderley Pragana · 1 January 2027

## Run locally

From this directory, use Python 3.10 or later with NumPy. The scripts run offline. The reported run used Python 3.12 and NumPy 2.3.5.

```sh
python3 analyze.py
python3 inference.py
python3 plot.py
```

- [pares.csv](pares.csv) has one row per candidate pair. Filter on `incluir == 1` to reproduce the main analysis. The numeric case and block labels refer only to this study.
- [votos.csv](votos.csv) has 6,096 rows covering 1,016 candidates, two strategies and three votes per summary. A unit is coded as 1 for present, 0 for absent and −1 for nonexistent. The last field records whether a separate audit agent flagged anything. The same index denotes different agents in the two stages.
- [analyze.py](analyze.py) checks majority votes and recomputes outcomes, sensitivity analyses and bootstrap intervals. In [resultados.json](resultados.json), keys 0, 1 and 2 denote the penalty per unsupported attribution. Key 1 is the main score.
- [inference.py](inference.py) checks the assignment and individual votes and calculates two conditional null distributions with integer counts. [plot.py](plot.py) renders [effects.svg](effects.svg) from the numerical results.

## Sample and measurement

I selected pairs of my own messages from the available history, covering April 2026 through early January 2027. Most were in Brazilian Portuguese. The sample includes voice transcripts, abbreviated messages and some other languages. The full export was unavailable. Retrieved excerpts can omit intervening turns. Two pairs can share a turn.

I retained 118 pilot cases and added 139 pairs from recent excerpts and a local record, plus 745 from history searches. Of those 745, 623 came from a single excerpt and 122 joined separate excerpts within the same locally identified dialogue. A secondary review excluded 14 of 1,016 candidates because of overlapping content, uncertain turn boundaries or inconsistent order. Including all 1,016 gives +0.121 points per pair (95% interval +0.091 to +0.152).

An AI annotator prepared one to five units per added pair without seeing the candidate summaries. I retained the original references for the 118 pilot cases. Two AI writers received opposite instructions within each pair. Both aimed for 14–22 words, with a 35-word maximum. Three AI judges independently compared the two summaries against the reference in shuffled order with strategy labels hidden. A hit required two of three votes. Three other AI judges reviewed individual summaries against the source without seeing the alternative or reference. Two reviewers had to flag the same unsupported attribution for a deduction. The final counts include a blinded comparison of their reasons. The public binary audit flags alone cannot reconstruct that reconciliation or validate its meaning.

## Statistical tests

The outcome for each pair is the number of matched units minus unsupported attributions under the simultaneous prompt, less the same score under the dominant prompt. The observed sum was **+123**, or **+0.12275449 per pair**. The following two-sided tests were added after inspecting the results. They are exploratory, with no adjustment for multiple comparisons. Subset analyses are sensitivity checks on overlapping data.

**Writer assignment.** Two AI writers, X and Y, exchanged prompts across cases. The recorded allocation is reproducible by shuffling the case indices within three generation batches. This test conditions on the retained cases and each batch's observed number of X assignments to the simultaneous prompt.

| Case numbers | Original count | Retained | X simultaneous | Y simultaneous | Net advantage |
|---|---:|---:|---:|---:|---:|
| 1–258 | 258 | 257 | 128 | 129 | +41 |
| 259–591 | 333 | 323 | 163 | 160 | +36 |
| 592–1,016 | 425 | 422 | 211 | 211 | +46 |

Under the sharp null, each writer's score for each pair would stay fixed under any allowed prompt assignment. The test assumes equally likely assignments conditional on the batch counts, independent draws across batches, assignment-independent exclusions, and no effects of one case's instruction on other cases or on scoring. The script counts all assignments yielding an absolute total at least 123. The resulting **p = 5.71 × 10⁻¹⁵** is exact under those assumptions. Shared model behavior and sequential generation could affect them.

**Block sign flips.** A second analysis aggregates paired differences across 351 groups of related excerpts. Of these, 122 have a nonzero net difference. Conditional on the observed magnitudes, independent and equally likely positive and negative block signs give **p = 8.55 × 10⁻¹³**. This is a separate symmetry assumption. The writer allocation does not guarantee it. The same calculation in the restricted 223-pair subset gives **p = 0.000235**.

**Uncertainty.** Percentile intervals use 50,000 draws of whole blocks with replacement, dividing the sum in each draw by its number of sampled pairs. Blocks join shared local dialogue labels, normalized turns of at least 14 characters and reviewed links. The labels approximate dependence and may split or combine dialogues. The intervals describe variability across these groups. They omit speaker-to-speaker variation and uncertainty from repeated generation and grading.

The sample is selected from a single speaker. AI ratings may share systematic errors. These calculations address the measured scores under the stated design and assumptions. They do not establish the speaker's private intentions or a population-wide gain.
