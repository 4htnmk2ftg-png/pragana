# Interseção das heterogeneidades intratumorais

**Autor da hipótese: Daniel Wanderley Pragana** · Recife, Brasil · 1º de janeiro de 2027 · Versão 1.0

[English / metodologia completa](README.md) · [Código e entradas](README_inputs.md) · [Ranking dos 621 genes](tradeoff_candidates.csv)

Proponho buscar o núcleo de expressão compartilhado entre as populações heterogêneas de um tumor, compará-lo com células e tecidos normais e usar essa informação para investigar alvos de tratamento. O objetivo futuro é obter atividade nas células malignas com inatividade em sangue e tecidos saudáveis. Isso constitui uma hipótese de pesquisa, não um tratamento estabelecido.

A conservação é definida como a menor prevalência de expressão do gene entre os grupos malignos. A separação conservadora é essa prevalência menos a maior prevalência entre grupos não malignos. Retirar a interseção dos normais não equivale a retirar sua união.

A reanálise computacional do GSE72056 considerou 4.645 células de 19 pacientes, com 1.169 células malignas de oito pacientes elegíveis em 22 grupos transcricionais. Foram encontrados 16 genes detectados em todas essas células; 172 com prevalência mínima de 80% por grupo, e 621 com prevalência mínima de 50%. As referências normais do Human Protein Atlas contemplaram 51 tecidos e 155 tipos celulares. Nenhum gene passou simultaneamente pelos filtros exploratórios de conservação e baixa expressão normal.

HSP90AB1 apresentou a maior separação conservadora dentre os 16 universais (100% versus 95,2% no grupo não maligno de maior detecção). HSPD1 e ATP1A1 tiveram diferenciais maiores com cobertura ligeiramente inferior. Esses genes também têm funções normais; não se deve presumir seletividade terapêutica.

Na validação cruzada interna, retirando um paciente por vez, a seleção dos 16 genes pela interseção alcançou 99,72% de cobertura média no pior grupo maligno dos pacientes excluídos, igual à seleção pela frequência global. Não se demonstrou superioridade estatística sobre essa alternativa.

O estudo é exploratório, sem revisão por pares ou ensaios in vitro. As células não malignas do GSE72056 são do microambiente tumoral; os atlas são agregados. Expressão de RNA não prova dependência funcional, seletividade proteica, segurança ou eficácia. A hipótese é de autoria de Daniel Wanderley Pragana; formalização, análise computacional, código e preparação do texto tiveram assistência do ChatGPT. Não se reivindica ineditismo sobre métodos preexistentes de interseção ou otimização maximin.
