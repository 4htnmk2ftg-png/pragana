# Multibiguidade simultânea

Daniel Wanderley Pragana, Recife, 1º de janeiro de 2027

## Recalcular os resultados

Use Python 3.10 ou superior com NumPy instalado. Mantenha os arquivos na mesma pasta. O comando `python analyze.py` lê `pares.csv`, mostra as comparações e atualiza `resultados.json`. O cálculo não precisa de rede. O CSV não inclui textos, nomes, datas ou identificadores reais de conversas.

O programa reproduz a análise numérica a partir dos votos e da conciliação das extrapolações. A geração e a correção semântica são tarefas de IA que não podem ser regeneradas a partir das contagens. Os diálogos estão apenas no relatório privado. A amostra é selecionada, de um único autor, e não tem validação humana independente.

## Montagem da amostra

O conjunto de trabalho incluiu 1.016 pares após eliminar repetições textuais por normalização de caixa, acentuação e pontuação e revisar variantes quase idênticas. Os dois textos em cada par são falas do usuário, que podem ter uma resposta do assistente entre elas. Um par pode compartilhar uma fala com o próximo. O material disponível inclui a primeira amostra, sequências recentes e excertos recuperados por assunto e período. A busca cobriu anos anteriores, mas os trechos úteis vieram de abril de 2026 ao início de janeiro de 2027. A exportação integral não estava disponível. A seleção preservou abreviações, misturas de idiomas e falhas de transcrição, com ajustes em espaços, quebras, separadores e alguns identificadores.

Antes de examinar os resultados dos avaliadores, uma segunda revisão retirou 14 pares. O caso 207 era uma versão truncada. Os casos 281, 282, 285, 286 e 812 tinham limites de fala incertos. Os casos 358, 418 e 765 tinham ordem invertida em relação à base. O caso 371 repetia um trecho em redação indireta. Os casos 482, 561, 562 e 896 pulavam uma fala identificada em outra sequência. Os 1.002 restantes formam a amostra principal. A análise dos 1.016 permite conferir a sensibilidade a essa escolha.

Os 118 pares de partida mantiveram sua referência original de 264 unidades, para comparação. Para os novos casos, uma IA sem acesso às respostas redigiu uma a cinco unidades por caso, sem presumir motivações. Uma unidade pode ser uma intenção, um requisito, uma correção, uma função discursiva ou uma condição relevante. O indicador mistura requisitos compostos e sentidos pragmáticos.

## Interpretações e correção

Dois agentes de IA receberam contexto e duas falas, em blocos. Para cada caso um agente redigiu a versão dominante e o outro a simultânea. As instruções foram distribuídas por sorteio cruzado entre os redatores. Ao todo, cada redator produziu 508 respostas por instrução antes dos 14 cortes. O alvo foi 14 a 22 palavras, com teto de 35. As orientações de cada condição foram as seguintes.

- D prioriza a leitura dominante mais provável do conjunto, podendo incluir vários aspectos.
- S busca preservar simultaneamente os sentidos compatíveis que coexistem no conjunto.

Três avaliadores de IA viram as unidades esperadas e as sínteses em ordem sorteada, sem saber a instrução, e identificaram as unidades ausentes de cada resposta. Duas ou três marcações de presença valem um acerto. A rodada anterior também mostrava as falas de origem nessa etapa. Aqui as falas foram reservadas à auditoria. Três novos avaliadores viram uma resposta de cada vez em ordem embaralhada junto das falas de origem e do contexto, sem referência ou rótulo de estratégia. Uma extrapolação conta quando pelo menos dois identificam a mesma atribuição sem apoio suficiente. A comparação dos motivos foi feita sem mostrar a instrução. Contar uma omissão e descontar o mesmo item novamente por estar ausente é vedado.

A análise principal é pareada. Para cada resposta, o saldo é o número de acertos menos uma vez o número de extrapolações. Uma resposta completa recupera todas as unidades e não extrapola. O efeito é a média das diferenças de saldo S menos D. Pesos alternativos de zero e dois verificam sensibilidade. Os intervalos usam os percentis 2,5 e 97,5 de 50 mil reamostragens com reposição. O principal sorteia blocos completos e divide a soma das diferenças pelo número de pares de cada amostra. O secundário sorteia os pares isoladamente no peso um. As sementes e os recortes estão em analyze.py.

Blocos agrupam pares com o mesmo identificador local, falas idênticas normalizadas de 14 caracteres ou mais e algumas sobreposições identificadas na revisão. Um bloco pode abranger mais de uma conversa ou cobrir apenas parte dela. A análise com um par por bloco percorreu os casos novos em ordem pseudoaleatória com semente 18537 e dispensou falas já usadas ou ligadas à base de 118. O recorte de respostas com diferença de até duas palavras é exploratório, pois o tamanho surge depois da atribuição da instrução.

## Campos de pares.csv

| Campo | Conteúdo |
|---|---|
| caso, bloco | Números internos deste estudo, sem identificadores de conta |
| fonte | original, recente, mesmo_trecho ou trechos_separados. Os dois últimos vieram da busca |
| incluir | 1 para a análise principal e 0 para os 14 casos retirados |
| unico | 1 para o recorte sem repetição de falas e com um caso por bloco novo |
| simultanea_por | X ou Y, redator da interpretação simultânea |
| unidades | Quantidade de unidades de referência |
| acertos_D, acertos_S | Unidades reconhecidas por maioria |
| erros_D, erros_S | Atribuições sem apoio confirmadas por maioria, com conciliação do conteúdo |
| alertas_D, alertas_S | Avaliadores que sinalizaram pelo menos uma extrapolação, ainda que em aspectos diferentes |
| palavras_D, palavras_S | Contagem por separação em espaços |
| votos_D1 a votos_D5 e votos_S1 a votos_S5 | Votos de presença de cada unidade, de 0 a 3. O valor −1 indica unidade inexistente |

Em resultados.json, os campos 0, 1 e 2 correspondem ao peso de uma extrapolação. O campo ic contém o intervalo por blocos e pares contém o intervalo por pares individuais. A distribuição de acertos de cada estratégia segue de zero a cinco. O campo unanimidade conta decisões unânimes de presença ou ausência em ambas as estratégias.

O arquivo votos.csv contém os votos individuais de cobertura e um indicador binário de alerta na auditoria correspondente. O índice 1, 2 ou 3 identifica agentes diferentes em cada etapa. O campo de alerta não distingue o motivo e não deve ser somado como penalidade. As atribuições confirmadas em pares.csv incorporam a comparação de motivos.

## Interpretação

Na amostra principal, a simultânea captou 2.353 das 2.594 unidades e a dominante captou 2.254. A simultânea recebeu 79 descontos, a dominante recebeu 103. A vantagem no saldo foi de 123 pontos em 1.002 pares. O efeito foi de +0,123 ponto por par, com intervalo descritivo de +0,092 a +0,154. As taxas de cobertura arredondadas foram 90,7% e 86,9%. A diferença foi de 3,82 pontos percentuais antes do arredondamento. A comparação com os 118 pares iniciais é uma nova execução e usa os escores atuais. A primeira execução ficou em 255 contra 250 acertos, 10 contra 8 extrapolações, conforme o relatório anterior.

## Testes estatísticos exploratórios

Após examinar os resultados, acrescentei dois testes bilaterais. O teste de randomização condicionou o cálculo à quantidade de casos em que o redator X recebeu a instrução simultânea em cada lote. Sob a hipótese nula forte, o escore de cada redator em cada caso permaneceria inalterado em qualquer distribuição permitida das instruções. O cálculo pressupõe sorteios equiprováveis dentro dos lotes, independência entre lotes, exclusões independentes da atribuição e ausência de interferência entre casos. O valor de p foi de 5,71 × 10⁻¹⁵.

O segundo teste inverteu os sinais das diferenças líquidas agregadas por bloco. Sob a hipótese de sinais independentes e equiprováveis, condicionada às magnitudes observadas, o valor de p foi de 8,55 × 10⁻¹³. Nos 223 pares sem repetição de falas nem vínculo detectado com os originais, foi de 0,000235. O sorteio de instruções por redator não assegura simetria dos blocos. Os recortes se sobrepõem e os testes não tiveram ajuste por comparações múltiplas. Consulte [inference.py](inference.py) e [inference.json](inference.json).
