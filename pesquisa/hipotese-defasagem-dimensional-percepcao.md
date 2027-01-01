# Hipótese da Defasagem Dimensional da Percepção
**Dimensional Perceptual Lag Hypothesis (DPLH)**

**Proponente:** Daniel Wanderley Pragana  
**Data da formulação:** 1 de janeiro de 2027  
**Versão:** 0.1 — hipótese científica, não validada experimentalmente

## Formulação original

> se vc ve em 2d e 3d ao mesmo tempo vc ve em quantas dimensoes?
>
> o delay emtre ambas da a const do tempo e reflexos e nocao espacial

## Proposição

O sistema visual processa, em paralelo, informações projetivas (bidimensionais) e informações relacionadas à profundidade e à estrutura tridimensional. A hipótese de Pragana propõe que diferenças na dinâmica temporal dessas representações possam funcionar como uma referência interna para a organização do tempo perceptivo, a noção espacial e a coordenação de respostas visuomotoras rápidas.

Não se propõe a existência de cinco dimensões espaciais físicas, nem que a visão seja a origem do tempo físico. O termo “constante do tempo” designa aqui uma eventual escala temporal interna, a ser medida, e não uma constante universal estabelecida. A percepção temporal também existe sem visão.

## Formalização operacional

Para um evento visual e uma tarefa previamente definida, sejam t₂D e t₃D os instantes em que critérios comparáveis de disponibilidade de informação bidimensional e de profundidade são atingidos. Define-se:

**Δt = t₃D − t₂D**

Δt pode ser positivo, nulo ou negativo e variar com estímulo, indivíduo, tarefa, atenção e qualidade da informação. É necessário distinguir latência neural, duração da integração, tempo de decisão e tempo de resposta motora. Um atraso não é por si só evidência de um mecanismo causal de percepção temporal.

Hipótese central: manipulações seletivas de Δt, controladas as demais variáveis sensoriais e motoras, poderão modificar a ordenação temporal percebida, a precisão espacial ou o desempenho visuomotor.

## Predições testáveis

1. Alterar experimentalmente a disponibilidade de pistas de profundidade em relação a pistas projetivas poderá alterar julgamentos de ordem ou simultaneidade temporal.
2. Respostas visuomotoras poderão apresentar diferentes relações com as duas escalas temporais, conforme a tarefa exija ou não estimativa de profundidade.
3. A relação entre defasagem e precisão espacial poderá depender da congruência temporal das pistas.
4. Se existir uma escala temporal individual relativamente estável, ela deverá apresentar reprodutibilidade entre sessões. A ausência dessa estabilidade enfraqueceria a interpretação de “constante”.

## Protocolo experimental preliminar

- Estímulos estereoscópicos controlados, com alterações independentes no momento de aparecimento de pistas projetivas e de disparidade binocular.
- Condições monocular e binocular, controles de contraste, luminância, movimento, dificuldade, atenção e latência do equipamento.
- Medidas: limiares de discriminação temporal, erro de profundidade, latência e exatidão das respostas visuomotoras; opcionalmente, EEG e rastreamento ocular.
- Delineamento intraindivíduo, ordem aleatorizada, pré-registro das hipóteses, cálculo amostral e comparação com modelos alternativos de integração e decisão.
- Critério de refutação: ausência de relação reproduzível entre a manipulação seletiva da defasagem e os desfechos, em condições com potência e controles adequados, ou desempenho equivalente de explicações alternativas sem a defasagem proposta.

## Contexto e limites científicos

Já existem estudos sobre assincronia perceptiva de atributos visuais, integração temporal da estereopsia e processamento de disparidade binocular. Eles fornecem contexto, mas não demonstram a hipótese aqui apresentada. Em especial, há evidência de que informação de profundidade pode estar disponível tão cedo quanto informação de luminância, embora a precisão possa crescer em ritmos diferentes. Portanto, nenhum atraso universal ou necessariamente positivo entre processamento 2D e 3D é assumido.

A possível contribuição específica desta proposta é a investigação integrada de uma defasagem operacional entre representações projetivas e de profundidade como possível referência para percepção temporal, desempenho visuomotor e noção espacial. Seu ineditismo acadêmico não foi estabelecido por revisão sistemática.

## Referências iniciais

- Moutoussis K, Zeki S. A direct demonstration of perceptual asynchrony in vision (1997). https://pmc.ncbi.nlm.nih.gov/articles/PMC1688275/
- Moutoussis K, Zeki S. Functional segregation and temporal hierarchy of the visual perceptive systems (1997). https://pmc.ncbi.nlm.nih.gov/articles/PMC1688701/
- Quaia C, Sheliga BM, Optican LM, Cumming BG. Temporal Evolution of Pattern Disparity Processing in Humans (2013). https://www.jneurosci.org/content/33/8/3465
- Fast perception of binocular disparity. https://pmc.ncbi.nlm.nih.gov/articles/PMC13482778/
- Stereoscopic depth processing in the visual cortex: a coarse-to-fine mechanism. https://www.nature.com/articles/nn986

## Autoria

A formulação original é atribuída a Daniel Wanderley Pragana; a organização técnica e a redação foram auxiliadas por inteligência artificial. Este registro público documenta a divulgação da proposta, sem alegar validação, revisão por pares, exclusividade jurídica sobre a ideia abstrata ou prioridade científica comprovada. Nenhuma licença aberta adicional é concedida por este documento.


## Adendo 1.1 — Recrutamento populacional como código temporal (01/01/2027)

**Esclarecimento do proponente, Daniel Wanderley Pragana:** “no volume de neuronios ativado!!!”. A proposta refere-se à população de neurônios recrutados, e não à amplitude da despolarização individual.

Sejam P e D populações funcionais associadas a pistas projetivas e de profundidade, possivelmente sobrepostas. Para cada população i, defina-se a latência de início L_i, a quantidade de neurônios recrutáveis M_i e a distribuição cumulativa F_i dos tempos de recrutamento após L_i, com F_i(s)=0 para s≤0. O valor esperado do número cumulativo de neurônios que atingiram um critério de ativação até t é C_i(t)=M_i F_i(t−L_i). A contagem não equivale à amplitude de um potencial de ação, à quantidade instantânea de neurônios ativos ou ao volume anatômico medido por fMRI.

Sob M_P=M_D=M e F_P=F_D=F não decrescente, L_P<L_D implica C_P(t)≥C_D(t), com desigualdade estrita enquanto F(t−L_P)>F(t−L_D). Essa é uma consequência matemática condicional, não uma demonstração de igualdade das populações no cérebro.

Para F(s)=1−exp(−s/τ), s>0, com Δ=L_D−L_P>0 e t≥L_D, as frações recrutadas f_i=C_i/M permitem recuperar a defasagem:

    Δ = τ ln[(1−f_D)/(1−f_P)].

A identidade exige a mesma constante τ, critérios comparáveis, M conhecidos e frações abaixo da saturação. Ela propõe um possível código populacional de intervalo, mas não prova que o cérebro compute esse logaritmo nem que Δ constitua um relógio geral.

Exemplo puramente simulado: M=1000, τ=20 ms, L_P=0, L_D=20 ms. Aos 40 ms, C_P≈865 e C_D≈632; diferença ≈233. A partir das frações exatas, a equação devolve 20 ms.

Para populações com duração de ativação finita h, um modelo simples para número simultaneamente ativo é A_i(t)=M_i[F_i(t−L_i)−F_i(t−L_i−h)]. Nesse caso, chegar primeiro não garante mais neurônios simultaneamente ativos em todos os instantes. Diferenças de tamanho, ganho, inibição, duração ou sobreposição também podem inverter a comparação. Um volume físico só pode ser estimado com medidas espaciais e densidade celular apropriadas; sinais de EEG, fMRI e imagem óptica não são contagens diretas de células.

**Predição experimental:** manipular seletivamente o atraso entre pistas projetivas e de profundidade, calibrar separadamente curvas de recrutamento, medir latências e recrutamento populacional por métodos neurofisiológicos adequados e testar se um decodificador populacional recupera atrasos novos em dados independentes. Controlar contraste, atenção, intensidade, inibição, adaptação, sobreposição das populações e duração da ativação. Comparar modelos com e sem latência e com curvas de recrutamento distintas. Se o desequilíbrio não predizer o atraso após esses controles, a hipótese específica será enfraquecida.

Referências de contexto (não demonstram a hipótese):
- Optimal Temporal Decoding of Neural Population Responses in a Reaction-Time Visual Detection Task. https://doi.org/10.1152/jn.00698.2007
- The stimulus-evoked population response in visual cortex of awake monkey is a propagating wave. https://pmc.ncbi.nlm.nih.gov/articles/PMC4015334/
- Optimal decoding of correlated neural population responses in the primate visual cortex. https://pmc.ncbi.nlm.nih.gov/articles/PMC1851689/

Redação técnica assistida por IA. Validação matemática condicional e proposta experimental; nenhuma validação empírica ou prioridade científica reivindicada.
