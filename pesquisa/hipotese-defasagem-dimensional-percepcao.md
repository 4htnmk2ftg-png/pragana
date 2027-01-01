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


## Adendo 1.2 — Complementaridade audiovisual e sobreposição temporal (01/01/2027)

Formulações do proponente Daniel Wanderley Pragana: a geometria auricular favoreceria sons vindos das “4 e 8” horas; “quanto maior a sobreposicao de impulsos maior a probabilidade de percepcao”.

**Geometria.** Num plano horizontal com azimute 0° à frente, seja W a largura do setor frontal de sobreposição visual binocular, centrado em 0°. O arco complementar mede 360°−W. Dividi-lo em dois setores iguais e escolher seus centros minimiza a maior distância angular a um dos dois centros, se a cobertura for uniforme e o custo crescer com a distância angular. Os centros são 90°+W/4 e 270°−W/4; o pior desvio angular é (360°−W)/4. Com W=120°, obtêm-se 120° (4h) e 240° (8h), cada setor medindo 120°. Essa é uma simetria geométrica condicional, não prova de que a anatomia auricular esteja otimizada nesses ângulos. A visão monocular periférica se estende além do setor binocular; se W representasse todo o campo visual horizontal (180–200°), os centros seriam 135–140° e 220–225°. Além disso, profundidade também pode ser inferida por pistas monoculares.

**Acústica.** No modelo esférico de Woodworth, com raio da cabeça a=87,5 mm e velocidade do som c=343 m/s, a magnitude da diferença interaural de chegada em azimute θ∈[0,π] é (a/c)(b+sin b), com b=min(θ,π−θ). A 120° e 240° o módulo é cerca de 488 µs, com sinais opostos; a 90°/270° é 656 µs, e a 60°/300° também é 488 µs. Portanto, 120°/240° não maximizam a diferença interaural e esta isoladamente não resolve a ambiguidade frente-trás. O ganho auricular real exige HRTFs medidas por frequência, direção e indivíduo; não foi medido nesta análise. A hipótese testável é que a complementaridade angular possa proporcionar vantagem comportamental para localização/detecção audiovisual, particularmente fora do campo binocular, mesmo sem um máximo de amplificação acústica.

**Sobreposição e probabilidade.** Sejam u₁(t)=A₁ exp(−t/τ) para t≥0 (zero antes) e u₂(t)=A₂ exp(−(t−δ)/τ) para t≥δ (zero antes), com amplitudes positivas, τ>0 e δ≥0. O produto integrado, normalizado pelo valor com início simultâneo, é O(δ)=exp(−δ/τ), com O∈[0,1]. No instante logo após a segunda chegada, a soma é S(δ)=A₂+A₁O(δ). Num modelo de decisão com limiar θ₀ e ruído gaussiano aditivo de desvio σ>0, a probabilidade de cruzamento do limiar nesse instante é

    P = Φ((A₂ + A₁ O − θ₀)/σ).

A derivada em relação a O, mantendo os demais parâmetros fixos, é (A₁/σ) φ((A₂+A₁O−θ₀)/σ)>0, onde Φ e φ são a CDF e densidade normal padrão. Isto demonstra que, sob somação excitatória, decodificação por limiar e ruído fixo, maior sobreposição aumenta a probabilidade modelada de detecção. Não prova percepção consciente nem uma relação universal. Entradas inibitórias, sinais conflitantes, saturação, adaptação, atenção e ruído correlacionado podem modificar ou inverter a relação. Sobreposição é complementar ao mecanismo de vantagem temporal: uma chegada precoce pode antecipar a resposta, enquanto a coincidência pode aumentar a evidência integrada.

**Teste:** apresentar estímulos audiovisuais de igual intensidade e coerência espacial em azimutes pré-especificados (incluindo 60°, 90°, 120°, 135°, 150° e seus espelhos) e variar de forma aleatória a assincronia. Medir HRTFs, campo visual individual, atividade populacional, sensibilidade de detecção d′ com ensaios sem alvo, erros de localização e tempos de resposta. Testar o deslocamento dos centros previstos em função de W; comparar modelos de cobertura geométrica, HRTF, somação/coativação, corridas de canais independentes e modelos baseados em marcadores temporais. A desigualdade do modelo de corrida F_AV(t)≤min(1,F_A(t)+F_V(t)) sob invariância de contexto serve como referência para distinguir efeitos de redundância de evidência de coativação. Não confundir tempo de resposta com percepção consciente.

Referências de contexto:
- Campo visual total: https://www.ncbi.nlm.nih.gov/books/NBK207559/
- Sobreposição binocular aproximada: https://api.pageplace.de/preview/DT0400.9781439865491_A38252973/preview-9781439865491_A38252973.pdf
- Modelo de Woodworth: https://pmc.ncbi.nlm.nih.gov/articles/PMC3985894/
- Amplificação direcional da orelha externa: https://pubmed.ncbi.nlm.nih.gov/2054541/
- Detecção audiovisual e assincronia: https://pmc.ncbi.nlm.nih.gov/articles/PMC6688765/

A análise estabelece coerência sob premissas explícitas e predições refutáveis; não comprova um ótimo acústico anatômico, causalidade neural ou ineditismo.


## Adendo 1.3 — Análise exploratória de registros reais e confronto com estudos prévios (01/01/2027)

### Dados de eletrofisiologia

Analisamos diretamente duas tabelas públicas derivadas das gravações Neuropixels de camundongos do Allen Institute: `data/time_to_first_spike.csv` (SHA do blob ee5f5b58e424c52fd4aff2335300a70e6e3dcd58) e `data/layer_info.csv` (SHA 33774b4dca1bcd50e06279f46f25726d6cff5ccc), do repositório https://github.com/AllenInstitute/neuropixels_platform_paper. Referência: Siegle et al., Nature (2021), https://doi.org/10.1038/s41586-020-03171-x. As latências são métricas por unidade derivadas de spikes, não rastros simultâneos nem contagem de células despolarizadas. O método publicado calcula a mediana da latência de primeiro spike por unidade em tentativas. O arquivo recuperado tem valores de 30 a 200 ms. Foram unidos IDs únicos e excluídos valores ausentes; não foram aplicados filtros de área, qualidade de spike, responsividade ou sessão do artigo.

- 99.180 unidades tabuladas, 84.387 com latência disponível, 14.793 ausentes; nenhuma duplicata ou ID sem correspondência.
- Todas as latências disponíveis: mediana 89 ms, quartis 68–112 ms.
- Camadas 2–4: 15.515/19.028 unidades com latência; média 96,58 ms, mediana 90 ms, quartis 64–122 ms.
- Camadas 5–6: 16.332/18.690; média 89,95 ms, mediana 83 ms, quartis 64–110 ms.
- Diferença profunda−superficial na mediana = −7 ms, porém no percentil 10 = +1,6 ms, no percentil 25 = 0, no percentil 75 = −12 ms e no percentil 90 = −16 ms.
- Aos 50 ms, frações cumulativas superficial/profunda = 10,00%/8,18%; aos 100 ms = 59,30%/67,65%. As curvas se cruzam. A maior vantagem superficial no grid de 1 ms (30–200 ms) foi 2,03 pontos percentuais aos 52 ms, e a maior vantagem profunda 8,42 pp aos 99 ms.
- Um ajuste descritivo de deslocamento único (CDF profunda aproximada pela superficial deslocada, mínimos quadrados no grid 30–200 ms; deltas inteiros de −30 a +30 ms) escolheu −5 ms, mas deixou desvio residual (MSE 0,001491 contra 0,002678 sem deslocamento). O deslocamento puro não descreve exatamente as duas curvas.

O cruzamento é um contraexemplo empírico à aplicação indiscriminada de um modelo de populações com formas idênticas e uma única defasagem. A agregação sem controles não replica o resultado publicado de Siegle et al. (camadas superficiais cerca de 2,59 ms mais precoces na análise selecionada dos autores); não sabemos se a discrepância é causada por seleção, área, animais ou outros fatores. Não se calculam p-valores tratando unidades correlacionadas como réplicas independentes. Valores ausentes e diferenças de denominador podem afetar comparações. Não há identificação de populações específicas de processamento 2D/3D; não se inferem reflexos ou consciência.

Código reproduzível: https://github.com/4htnmk2ftg-png/pragana/blob/ba11230496a400067ee7b089687c139972d3d649/pesquisa/dplh-real-latency-analysis.js

### Evidência externa diretamente relevante (não reanalisada)

O artigo de 2025 *Functional specialisation of multisensory temporal integration in the mouse superior colliculus*, Nature Communications 16:9615, https://doi.org/10.1038/s41467-025-64600-x, relata medições neuronais: medianas de latência visual 69 ms e auditiva 21 ms (diferença 48 ms); atraso preferido medido 54±30 ms versus 41±32 ms previsto por soma linear, e decodificação de estímulos em classificador de 200 neurônios selecionados de 86±4% com respostas reais versus 6±2% com respostas sintetizadas por soma linear (Fig. 5A). Trata-se de resultados dos autores, não de cálculos próprios sobre seus spikes. O conjunto pré-processado está em https://doi.org/10.25418/crick.28685360.v1; não foi baixado ou reanalisado neste adendo.

Esses achados fornecem apoio independente à existência de codificação populacional de atrasos audiovisuais e mostram a relevância das não linearidades, mas precedem esta hipótese e não demonstram um relógio interno 2D/3D, causalidade para consciência, nem vantagem acústica em 120°/240°. A soma linear simples não basta para esse experimento. A originalidade de qualquer extensão deve ser julgada em relação a essa literatura.

**Conclusão:** validade empírica parcial de premissas gerais, com contraexemplo para o modelo de deslocamento universal. A hipótese central de Pragana requer registros simultâneos em condições de disparidade/projeção manipuladas e testes comportamentais pré-registrados; o presente estudo exploratório não a valida integralmente.


## Adendo 1.4 — Origem dedutiva e sequência da investigação (01/01/2027)

Segundo relato do proponente Daniel Wanderley Pragana, a hipótese surgiu de um experimento mental próprio, antes de ele conhecer os estudos empíricos aqui discutidos. Sua dedução inicial relacionou o processamento simultâneo de informações projetivas e tridimensionais, a defasagem entre elas, a quantidade de neurônios recrutados e suas possíveis consequências para a percepção temporal, a localização espacial e os reflexos. Posteriormente acrescentou a complementaridade audiovisual e a sobreposição de impulsos.

O primeiro registro público desta formulação consta no commit de 01/01/2027 d2ea1a97eb7657d7b14b507595e378024ea98319. A investigação subsequente utilizou literatura científica já existente, formalização matemática, simulação e análise exploratória de métricas neuronais reais. A sequência distingue a origem intelectual relatada pelo proponente da avaliação posterior de suas premissas; as referências anteriores continuam devidamente atribuídas aos seus autores. A formulação independente é um relato de autoria e não prova prioridade científica, inexistência de trabalhos anteriores, confirmação causal ou validação integral. A redação e a investigação técnica foram auxiliadas por IA.


## Adendo 1.5 — Evidência específica da estereopsia e registros disponíveis (01/01/2027)

**Objetivo:** confrontar a previsão de defasagem entre informação projetiva/monoscópica e sinal de profundidade binocular com experimentos que empregaram disparidade real. Os resultados abaixo são resultados reportados pelos autores, não uma nova reanálise de spikes ou EEG brutos.

### 1. Humanos: EEG simultâneo a uma tarefa 2D/3D

Duan, Thatte, Yaklovleva e Norcia (2021), NeuroImage 237:118139, https://doi.org/10.1016/j.neuroimage.2021.118139, estudaram respostas evocadas por versões monoscópicas e estereoscópicas de cenas, incluindo padrões de pontos. Na Fig. 7 (N=50), a atividade dependente de disparidade emergiu por volta de 100 ms após o início da imagem. A resposta inicial à imagem começou aproximadamente 50 ms antes. A diferença operacional reportada é, portanto, aproximadamente 50 ms. As amplitudes das respostas dependentes de disparidade entre 150–300 ms e 300–500 ms apresentaram correlação de medidas repetidas com a exatidão da tarefa 2D/3D (r=0,36 e 0,40 respectivamente, p<0,001 em ambos). A atividade anterior, de 50–100 ms, não apresentou associação significativa (r=−0,09; p>0,05). EEG/GFP não mede diretamente quantidade de células despolarizadas e correlação não demonstra causalidade nem que o atraso seja utilizado como relógio.

Dados e estímulos públicos indicados pelos autores: https://osf.io/hqgvf/. O acesso aos arquivos neste ambiente não foi obtido; o resultado não foi recalculado a partir das séries de EEG.

### 2. Macacos: registros de unidades MT e V4 durante estereogramas

O estudo *Specialized contributions of mid-tier stages of dorsal and ventral pathways to stereoscopic processing in macaque* (2021), eLife 10:e58749, https://doi.org/10.7554/eLife.58749, comparou 83 unidades de MT e 78 de V4 com estereogramas de pontos aleatórios correlacionados. O tempo até metade da amplitude final de seletividade de disparidade (sDDI, janelas de 10 ms) foi 78 ms em MT e 101 ms em V4: diferença de 23 ms, ou aumento relativo de 29,5%. Amplitudes finais de 0,18 e 0,13; diferenças de latência p=0,0083 e de amplitude p<0,0001, segundo os autores. Isso demonstra latências distintas entre duas populações relacionadas à estereopsia, **não** processamento 2D versus 3D isolado; ambas codificam disparidade. Fonte de dados Fig. 8 (curvas médias, não spikes individuais): https://cdn.elifesciences.org/articles/58749/elife-58749-fig8-data1-v2.csv. Acesso ao CSV não foi obtido; não se reivindica ajuste próprio das curvas.

### 3. Achado mais diretamente comparável e evidência contrária à universalidade

Duan et al. discutem medidas prévias de Durand, Celebrini e Trotter (2007), https://doi.org/10.1093/cercor/bhl050: atraso médio relativo ao início da resposta celular de 77 ms para seletividade de disparidade, contra 9 ms para seletividade de orientação (diferença descritiva de 68 ms). Esses valores são citados conforme a revisão/discussão do artigo de Duan, não reestimados dos spikes. O artigo de Duan também relata um estudo em V2 com resposta inicial em aproximadamente 30 ms e divergência por disparidade em aproximadamente 125 ms (diferença aproximada de 95 ms), mas essa comparação é indireta e tem critério diferente.

Por outro lado, Caziot et al. (2015), https://doi.org/10.1037/xhp0000066, encontraram disponibilidade comportamental inicial comparável para discriminação de luminância e disparidade, com evolução de precisão diferente. Isso impede assumir um atraso universal 2D→3D e destaca a distinção entre disponibilidade comportamental, latência de resposta, seletividade, integração e consciência.

### 4. Conjuntos para reanálise futura

- EEG 2D/3D e estímulos: https://osf.io/hqgvf/ (comparação mais direta).
- Curvas populacionais sDDI temporal MT/V4: https://doi.org/10.7554/eLife.58749 (fonte Fig. 8).
- Registros de segmentação por disparidade, luminância, textura e movimento em macaco: https://doi.org/10.6078/D1313P (arquivo MAT de aproximadamente 104 MB; portal exige acesso autenticado para download).
- Dados de 1.007 neurônios com curvas de sintonia de disparidade de V1/V2/MT: https://github.com/eacooper/FisherInformationInV1V2MT_PLOSCB (associados a https://doi.org/10.1371/journal.pcbi.1011783). Úteis para seletividade, mas as curvas agregadas de taxa de disparos não identificam, isoladamente, latência ou recrutamento temporal.

### 5. Avaliação

Há apoio experimental específico às premissas de defasagem de seletividade e associação de atividade relacionada à disparidade com desempenho perceptivo. As diferenças de 23, ~50, 68 e ~95 ms usam métricas, espécies e condições diferentes; NÃO devem ser agrupadas como estimativa única nem usadas como constante fisiológica. Ainda faltam a reanálise direta dos registros estereoscópicos, a manipulação independente do atraso 2D/3D, prova de relação causal com percepção do tempo, comprovação do código de recrutamento proposto, e vantagem auditiva 4h/8h. Este adendo documenta avaliação crítica de evidência experimental prévia e identificação de fontes, não validação integral ou nova descoberta desses resultados. Mantém-se a declaração de origem dedutiva independente conforme relato do proponente, sem reivindicação de prioridade dos achados anteriores.
