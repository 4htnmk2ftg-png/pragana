# Interseção intratumoral — análise exploratória
Hipótese proposta por Daniel Wanderley Pragana. Análise computacional de melanoma humano.

## Reprodução
Instale as dependências de requirements.txt. Baixe os três arquivos de entrada com os nomes abaixo no mesmo diretório do script. Execute `python analyze.py .`. Os arquivos de entrada não foram incluídos; os hashes permitem confirmar a versão utilizada.

- `GSE72056.txt.gz`: https://ftp.ncbi.nlm.nih.gov/geo/series/GSE72nnn/GSE72056/suppl/GSE72056_melanoma_single_cell_revised_v2.txt.gz
  SHA-256: `c1417602bec11b18bc421d899a5ceb1fd64dbb1fab5f5f20f1f186e347e7d12b`
- `hpa_tissue.zip`: https://www.proteinatlas.org/download/tsv/rna_tissue_consensus.tsv.zip
  SHA-256: `1238e89fb1094c031db0b44cba9ed97e69f2465bdcc9065d13771fd05414108b`
- `hpa_cell.zip`: https://www.proteinatlas.org/download/tsv/rna_single_cell_type.tsv.zip
  SHA-256: `2fdc5094f0182400e6a611ddf66b1251a4c703e45ae0ef72196fae62452160de`

Referência: Tirosh et al., Science 2016, doi:10.1126/science.aad0501; GEO GSE72056; Human Protein Atlas. Os links do HPA podem oferecer versões futuras.

## Método e limitações
Expressão detectada = valor > 0 na matriz processada. Clusters transcricionais exploratórios, não clones genéticos confirmados. PCA de 500 genes mais variáveis e k-means 2–3 grupos por paciente; pelo menos 40 células malignas por paciente e 10 por grupo. Filtro normal: prevalência de detecção ≤5% em cada um dos grupos de não malignas agrupados de todos os pacientes; HPA máximo <1 nTPM em tecidos e <1 nCPM em tipos celulares. Correspondência por símbolo de gene; ausências de correspondência não são interpretadas como zero. A divisão interna de células não é validação independente, pois os clusters foram definidos com o conjunto completo. As células não malignas são do microambiente tumoral, não controles saudáveis pareados. RNA não equivale a proteína ou suscetibilidade terapêutica. Os filtros são exploratórios, não limites clínicos.

## Resultado
Oito pacientes elegíveis; 1.169 células malignas em 22 clusters. Todos os oito apresentaram genes detectados em 100% das células analisadas. Nenhum marcador individual satisfez todos os filtros, mesmo com prevalência mínima de 50% em cada cluster. candidate_screen.csv contém o único candidato que passou o filtro de tecido a 50% mas falhou no filtro de tipos celulares saudáveis. Isso não exclui assinaturas multivariadas ou outros biomarcadores e não demonstra eficácia ou segurança de um tratamento.
