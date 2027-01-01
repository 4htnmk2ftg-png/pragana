# Multibiguidade simultânea

**Can an assistant preserve several compatible meanings in one reply without inventing intent?**

Daniel Wanderley Pragana · Recife, Brazil · 1 January 2027  
Exploratory, AI-assisted study of Brazilian Portuguese dialogue · [Resumo em português](#resumo-em-português)

An assistant can understand a request and miss what the speaker is doing by making it. Consider a constructed example in Portuguese, *“Aqui, ‘chefe’ é só um jeito de chamar alguém, chefe.”* The speaker explains a local form of address and uses it in the very same sentence. Both observations have textual evidence. Concluding that the speaker admires the listener would require more evidence.

I call this coexistence of meanings *multibiguidade simultânea*. The question is whether asking a model to look for compatible meanings improves what it expresses in a short answer, after accounting for unsupported claims.

## Results

Across 118 message pairs, the simultaneous prompt recovered **five additional units** and made **two additional unsupported attributions**. At one point per attribution, its net advantage was **3 points across 118 pairs**. The estimate is small and inconclusive.

| Measure | Dominant reading | Simultaneous reading |
|---|---:|---:|
| Reference units matched, out of 264 | 250 (94.7%) | 255 (96.6%) |
| Mean units matched per response | 2.12 | 2.16 |
| Missed units | 14 | 9 |
| Unsupported attributions | 8 | 10 |
| Net points | 242 | 245 |
| Mean net points per pair | 2.05 | 2.08 |
| All units captured without unsupported claims | 99 | 101 |
| Higher net score, out of 118 pairs | 7 | 10 |

There were **101 ties**. The mean paired difference was +0.025 points, with a descriptive 95% bootstrap interval of **−0.042 to +0.093**. The interval includes zero.

| Exact number of units | Pairs with this many reference units | Dominant responses matching this many | Simultaneous responses matching this many |
|---:|---:|---:|---:|
| 1 | 13 | 20 | 17 |
| 2 | 73 | 70 | 72 |
| 3 | 26 | 24 | 24 |
| 4 | 3 | 2 | 3 |
| 5 | 3 | 2 | 2 |

In the 105 pairs with at least two reference units, the simultaneous reading captured two or more in 101 cases, compared with 98 for the dominant reading. Requiring zero unsupported attributions reduced those counts to 93 and 91. In the 13 single-unit pairs, both prompts matched all units, but the simultaneous prompt added two unsupported claims. This subgroup observation needs independent testing.

## Study design

1. **Material.** The sample contains 118 selected pairs of user messages, each with a short context. Both strategies saw both messages. Several pairs may come from the same conversation. The sample reflects one user's interactions.
2. **Generation.** Two AI agents each wrote 118 summaries. Assignment was randomized across pairs, with 59 summaries per strategy for each agent. The dominant instruction prioritized the most likely reading and allowed multiple aspects. The simultaneous instruction explicitly sought compatible meanings that could hold together. Each summary had a 35-word limit. Mean lengths were 23.6 and 24.2 words respectively.
3. **Reference.** An AI-generated reference, prepared separately and reviewed before scoring, listed one to five units per pair. A unit could be a communicative act, intention, correction or substantive requirement. The count includes compound requests as well as pragmatic meaning. It measures content expressed in a summary.
4. **Matching.** Three AI judges saw both summaries in shuffled order with the strategy labels withheld. A reference unit earned one point if at least two judges recognized it. All three agreed on 518 of 528 unit-level decisions. An omitted unit earned zero.
5. **Unsupported claims.** The initial joint evaluation flagged no unsupported attributions. A subsequent, stricter audit asked three other AI judges to inspect each summary separately against the source, without the reference or the alternative summary. Two judges had to flag the same unsupported claim for a deduction. A plausible guess presented as certain could incur a penalty. The two stages occasionally disagreed about whether a speaker's emotional state was sufficiently supported. We retained both judgments, so a match and a deduction can offset each other.
6. **Uncertainty.** We resampled paired score differences 50,000 times with replacement, using the 2.5th and 97.5th percentiles. This describes variation across the selected pairs. It does not capture dependence within a conversation, repeated generations or changes in judges.

### How much does the penalty matter?

The score for a reply is the number of matched units minus the penalty multiplied by the number of unsupported claims.

| Penalty per claim | Dominant | Simultaneous | Difference |
|---:|---:|---:|---:|
| 0 | 250 | 255 | +5 |
| 1 | 242 | 245 | +3 |
| 2 | 234 | 235 | +1 |

## Reproduce the scores

- [scores.csv](scores.csv) contains five integer counts for each pair. Rows are sorted by counts. Repeated rows represent distinct pairs with identical scores.
- [analyze.py](analyze.py) computes the tables and paired interval. Run `python analyze.py` with Python and NumPy installed. The sorted row order can change individual bootstrap draws.
- [explorer.html](explorer.html) is a self-contained score explorer. Download the file and open it locally to vary the penalty or select a subgroup. No network access is required.

The release omits chat text, generated summaries, identifiers and timestamps. It permits checking the arithmetic. Independent verification of labels or regeneration of the private texts would require additional data and consent.

## What would make a stronger test?

The reference and scores came from AI, with no independent human validation. The agents may share biases. Only one summary per condition per pair was scored. A stronger evaluation would use independent speakers, new conversations, repeated generations, native-speaker ratings and a rule for handling uncertain implications specified before scoring. Raters could record separately what the speaker confirmed, what the wording supports, and what remains merely possible.

## Resumo em português

A hipótese de Daniel Wanderley Pragana é que uma mesma fala pode cumprir várias funções ao mesmo tempo. Em 118 pares de mensagens, a leitura simultânea identificou 255 de 264 unidades de sentido, e a dominante identificou 250. Houve 10 atribuições sem apoio na simultânea e 8 na dominante. Descontando um ponto por atribuição, os saldos foram 245 e 242.

A diferença foi pequena. A leitura simultânea venceu em 10 pares, a dominante em 7 e houve 101 empates. A referência e a avaliação foram feitas por IA, sem validação humana independente. Os dados públicos permitem conferir as contas e preservam o conteúdo das conversas.
