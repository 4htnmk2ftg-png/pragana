# Multibiguidade simultânea

**Can an assistant preserve several compatible meanings in one reply without inventing intent?**

Daniel Wanderley Pragana · Recife, Brazil · 1 January 2027  
[Resumo em português](#resumo-em-português) · [Methods and code](expanded/README.md) · [Original 118-pair pilot](PILOT.md)

## From 118 to 1,002 message pairs

I added 884 pairs from my available ChatGPT history and reran both instructions on all 1,002 pairs, an **8.49-fold increase in sample size**. The simultaneous-reading instruction recovered **99 more reference units** and made **24 fewer unsupported attributions**. Its mean net advantage was **+0.123 points per pair** (95% block bootstrap interval **+0.092 to +0.154**).

The difference was statistically significant in an exploratory, two-sided randomization test of the assigned prompts (**p < 0.001**). This is a result for this evaluation. All messages came from one speaker. AI agents wrote the references and judged the summaries, with no independent human validation.

| Outcome | Dominant reading | Simultaneous reading |
|---|---:|---:|
| Matched units out of 2,594 | 2,254 | 2,353 |
| Coverage | 86.9% | 90.7% |
| Missed units | 340 | 241 |
| Unsupported attributions | 103 | 79 |
| Net points | 2,151 | 2,274 |
| Complete summaries without unsupported claims | 679 | 765 |
| Higher net score | 46 | 152 |
| Mean words per summary | 18.4 | 18.7 |

**804 of 1,002 pairs tied.** The coverage difference was 3.82 percentage points. Relative to the dominant reading, omissions fell by 29.1% and unsupported attributions by 23.3%. These are changes in counts. They do not identify which particular errors a different instruction would eliminate in a new conversation.

## What the study measures

Consider this constructed Portuguese example. *“Aqui, ‘chefe’ é só um jeito de chamar alguém, chefe.”* The speaker explains a form of address while using it. Both meanings have evidence. Inferring admiration would go beyond the words.

The dominant prompt asked for the most likely interpretation and allowed several aspects. The simultaneous prompt explicitly sought compatible meanings that could coexist. Both saw the same two user messages and short context. One point was awarded per reference unit recovered and one deducted per unsupported attribution.

A unit can also be a correction or a requirement in a compound request. Of the 99 additional matches, 81 came from the 449 pairs with at least three units. That pattern motivates a separate test of pragmatic meaning versus checklist coverage.

## How stable was the difference?

![Mean net score differences and 95% block bootstrap intervals for the full sample, new pairs, and sensitivity subsets](expanded/effects.svg)

| Overlapping analyses | Pairs | Net difference per pair | 95% block interval |
|---|---:|---:|---:|
| Full retained sample | 1,002 | +0.123 | +0.092 to +0.154 |
| Added pairs only | 884 | +0.132 | +0.101 to +0.164 |
| Added pairs without a detected link to the pilot | 659 | +0.121 | +0.087 to +0.157 |
| At most one per new block, without repeated turns | 223 | +0.117 | +0.058 to +0.179 |
| Original pairs, rerun | 118 | +0.051 | −0.042 to +0.144 |

These subsets overlap. Of the 884 additions, 225 share a detected block with at least one original pair. The 223-pair subset retained a positive difference under a second, block-level sign-flip analysis (two-sided **p = 0.000235**). Neither test was preregistered. Both depend on assumptions described in the [statistical methods](expanded/README.md#statistical-tests).

### What changed since the pilot?

The [original run](PILOT.md) found a small, inconclusive advantage of +0.025 points per pair. In the new run, the same 118 pairs again had an interval spanning zero. The larger result includes 884 new pairs, new summaries and new ratings. The rerun also specified a shorter target length under the same 35-word cap and separated the reference-matching task from access to the original messages. The change in the estimate cannot be attributed to sample size alone.

## Reproduce the results

The [expanded release](expanded/) contains numerical ratings, code, checks and the chart. The [original data](scores.csv), [pilot script](analyze.py) and [pilot explorer](explorer.html) remain available. No original dialogue, generated summaries, private identifiers or timestamps are included. The public files let readers check the arithmetic. Assessing the semantic labels independently would require a separate, consented study.

A useful next test would ask independent Brazilian Portuguese speakers to label which meanings they intended, which a reader could reasonably infer and which would require a follow-up question.

## Resumo em português

A amostra passou de **118 para 1.002 pares**, com 884 novos. A leitura simultânea recuperou 90,7% das 2.594 unidades de sentido, e a dominante, 86,9%. Houve 79 atribuições sem apoio na simultânea e 103 na dominante. A diferença líquida média foi de **+0,123 ponto por par**, com intervalo de 95% por blocos de +0,092 a +0,154 e **p < 0,001** no teste exploratório de randomização.

Os trechos vieram de um único autor. As referências e as avaliações foram produzidas por IA. O resultado apoia a hipótese nesta amostra, com validação humana independente ainda pendente. [Método, limitações e dicionário de dados](expanded/METODO.md).
