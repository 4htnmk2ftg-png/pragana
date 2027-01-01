# Princípio da Moeda Mínima e Copa do Mundo

**Proposta de Daniel Wanderley Pragana** · Recife, Brasil · 1º de janeiro de 2027 · Versão 2.0

[English](../README.md) · [Dados mensais](monthly.csv) · [Código em Python](simulate.py)

## E se a moeda escolhida definisse a sede da Copa?

A cada quatro anos, escolhe-se a moeda elegível de menor valor nominal por unidade. Ela passa a servir como referência internacional de pagamentos e o país que a emite recebe a próxima Copa do Mundo masculina. A sede anterior fica fora de uma escolha. Depois, pode voltar.

Na proposta original, a referência mudaria assim que outra moeda passasse a valer menos. Nesta versão, o país mantém a referência por 48 meses, mesmo que sua moeda se valorize. Ao fim do ciclo, sedia o torneio. A hipótese é que o uso da moeda nos pagamentos e os gastos ligados à Copa possam ampliar a demanda por ela e gerar renda local. O saldo para os moradores depende de quanto dinheiro fica no país e de quanto custa organizar o evento.

## Quais seriam as sedes?

As escolhas abaixo são hipotéticas. O cálculo usa junho como data fixa de seleção e vai até maio do quarto ano seguinte, independentemente do mês real do torneio.

| Escolha | Copa | Sede simulada | Moeda na escolha | Meses como a de menor valor |
|:--|:--|:--|:--|--:|
| Jun/2010 | 2014 | São Tomé e Príncipe | Dobra (STD) | 2/48 |
| Jun/2014 | 2018 | Irã | Rial (IRR) | 46/48 |
| Jun/2018 | 2022 | Venezuela | Bolívar (VEF, depois VES) | 24/48 |
| Jun/2022 | 2026 | Irã | Rial (IRR) | 27/48 |

Nos 192 meses de junho de 2010 a maio de 2026, a regra mensal teria oito trocas e cinco emissores. A quadrienal teria três trocas e três emissores. A moeda fixada coincidiu com o mínimo em **99 de 192 meses (51,6%)**. Nos outros 93 meses, outra moeda valia menos por unidade. Houve mais estabilidade na escolha do emissor. Isso não informa se o câmbio ficou mais estável.

**Ciclo incompleto de 2026 a 2030.** O Irã teria sido escolhido de novo em junho de 2026. Como o país já teria sediado a edição anterior, a regra selecionou o Líbano, segundo colocado. A libra libanesa foi a mais barata em zero dos sete meses observados até dezembro de 2026. Esses meses ficam fora dos totais acima. A [FIFA já definiu as sedes reais de 2030 e 2034](https://inside.fifa.com/organisation/congress/extraordinary-congress-2024).

## Como conferir

Se um euro compra q unidades de uma moeda, uma unidade vale 1/q euro. Ordenamos as moedas pela quantidade de unidades por euro, da maior para a menor. A exclusão da sede anterior vale só na escolha. A comparação mensal considera todas as moedas da amostra. Quando a unidade muda durante um ciclo, o país mantém a posição.

As [cotações contábeis do InforEuro](https://commission.europa.eu/funding-and-tenders/procedures-guidelines-tenders/information-contractors-and-beneficiaries/exchange-rate-inforeuro_pt) abrangem janeiro de 2010 a dezembro de 2026. A seleção mensal em toda essa série teve nove trocas em 204 meses. Para comparar com as quatro Copas, restringimos as duas regras aos mesmos 192 meses completos.

O arquivo monthly.csv contém a quantidade de moedas por mês, as duas primeiras posições e a cotação venezuelana após a reforma de outubro de 2021. Duas posições bastam porque apenas um emissor fica impedido e os dois primeiros eram distintos em todos os meses. O código corrige sobreposições de unidades antigas e novas no primeiro dia do mês.

Execute `python3 simulate.py` na pasta deste arquivo com Python 3.9 ou posterior. Para reconstituir as posições a partir da API da Comissão Europeia, use `python3 simulate.py --online`. Revisões da fonte podem alterar os resultados.

## Um teste de robustez

Se a Venezuela mantivesse a escala anterior a outubro de 2021, cada cotação posterior em bolívares por euro seria multiplicada por um milhão. Mantidos os demais preços, a sede simulada de 2030 mudaria do Líbano para a Venezuela. Essa diferença decorre só da unidade escolhida. Uma aplicação exigiria definir como tratar cortes de zeros antes da seleção.

## O que precisaria ser testado

O cálculo mantém os câmbios históricos. Ele não estima a valorização causada pela adoção da moeda, os investimentos necessários, o emprego, os ganhos líquidos das famílias ou os efeitos sobre a paz. O valor nominal de uma unidade também não mede a pobreza do país.

Uma primeira experiência poderia comparar pagamentos simulados de mesmo valor econômico, medindo tarifas de conversão, prazo e risco cambial. Os custos de sediar o torneio e a renda que permanece na economia local precisariam de avaliação separada. A simulação não verifica interesse do país, segurança, direitos humanos, capacidade fiscal ou infraestrutura. Esses temas exigem análise antes de qualquer candidatura. Consulte a [avaliação das candidaturas pela FIFA](https://inside.fifa.com/organisation/media-releases/bid-evaluation-reports-for-2030-and-2034-editions-of-fifa-world-cup-tm).

O objetivo mais amplo é explorar uma transição voluntária e negociada para reduzir a dependência de uma única moeda dominante, com participação dos Estados Unidos e respeito à soberania monetária. A cooperação e a paz são objetivos da proposta. A simulação não permite concluir que mudar a moeda de referência encerraria guerras.

A proposta é independente. Esta publicação registra a formulação e a autoria de Daniel Wanderley Pragana, sem reivindicar exclusividade sobre conceitos monetários preexistentes. O texto não concede licença nem transfere direitos.
