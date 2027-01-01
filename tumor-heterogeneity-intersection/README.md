# Intersection of intratumoral heterogeneity: a target-prioritization hypothesis

**Hypothesis author: Daniel Wanderley Pragana**  
Recife, Brazil · 1 January 2027 · Version 1.0

**Status:** independent, exploratory computational research; not peer reviewed or experimentally validated. The hypothesis was proposed by Daniel Wanderley Pragana; mathematical formalization, code, analysis and manuscript preparation were assisted by ChatGPT.

[Português](pt-BR.md) · [Reproduction and input hashes](README_inputs.md) · [16-gene ranking](rank_candidates.csv) · [621-gene ranking](tradeoff_candidates.csv) · [Cross-validation](rank_results.json)

## Hypothesis

Instead of attempting to target each distinct malignant subpopulation separately, begin with the intersection of their expressed features. A biopsy-derived expression profile can be compared with nonmalignant reference profiles to prioritize conserved tumor features and investigate a treatment that is inactive in blood and normal tissues, but active in malignant cells. The latter is a proposed goal, not an observed result. A gene need not be uniquely expressed in cancer to be a candidate; actual therapeutic selectivity, dependency and safety must be established separately.

For gene g, let p(g|M_i) be the fraction of malignant cells with detected expression in transcriptional group i and p(g|N_j) the corresponding fraction in nonmalignant group j.

- Conservation: C(g) = min_i p(g|M_i).
- Conservative expression separation: S(g) = C(g) − max_j p(g|N_j).
- The strict intersection is C(g)=1; for a robust intersection use C(g) ≥ q.
- Difference from the intersection of normal groups is not equivalent to absence from their union. Assess expression in each relevant normal cell type.
- At fixed coverage, rank candidates by S(g); expression intensity, protein accessibility and cancer-specific functional dependency are additional requirements to be tested, not measured by this score.

## Data and methods

The public processed melanoma matrix [GSE72056](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE72056) includes 4,645 cells from 19 patients, of which 1,257 were annotated malignant, 3,256 nonmalignant, and 132 unresolved in the downloaded matrix. After excluding ambiguous duplicated gene symbols, 23,682 gene rows remained. Eight patients with ≥40 malignant cells and viable transcriptional groups were eligible; their 1,169 malignant cells formed 22 exploratory groups using per-patient PCA and k-means (2–3 groups, ≥10 cells/group). Detection was defined as a processed expression value >0. Nonmalignant microenvironment cells were grouped across patients by their supplied annotations (seven groups including unspecified); these are not matched healthy-tissue controls. Separately, healthy reference expression was examined in 51 tissue categories and 155 cell-type categories from [Human Protein Atlas](https://www.proteinatlas.org/). 16,615 gene symbols had complete records in both atlases for the matched comparison. HPA measurements are aggregated nTPM/nCPM, not per-cell detection rates, and were not directly subtracted from GSE expression values.

## Results

| Minimum detection in every malignant group | Shared malignant genes | Shared nonmalignant genes | Shared by both intersections | Malignant minus nonmalignant intersection |
|---:|---:|---:|---:|---:|
| 100% | 16 | 5 | 3 | 13 |
| 95% | 56 | 61 | 36 | 20 |
| 90% | 96 | 125 | 79 | 17 |
| 80% | 172 | 275 | 128 | 44 |
| 70% | 286 | 554 | 187 | 99 |
| 50% | 621 | 1598 | 393 | 228 |

All eight individually analyzed tumors had a nonempty strict intersection. None of the genes tested met all exploratory selectivity filters simultaneously (minimum malignant detection ≥50%, maximum nonmalignant group detection ≤5%, and maximum normal atlas expression <1 in each atlas). Of 16 universal malignant genes, 14 had complete matching atlas records; all 14 had expression ≥1 nTPM in every normal tissue category. The other two cannot be assessed as absent.

Among the 16, HSP90AB1 ranked first by conservative detection separation (100% malignant vs 95.2% maximum nonmalignant group detection; +4.8 percentage points). It also showed a positive worst-group mean expression difference on the original processed scale. HSP90AB1 is widely expressed in normal tissue; this is not evidence of a safe or exclusive drug target. At lower coverage thresholds, HSPD1 (86.8% vs 71.0%), ATP1A1 (85.2% vs 71.0%) and PLP1 (69.0% vs 12.5%) have larger local separation. All have important normal biological functions, and the independent atlas shows substantial healthy-tissue expression. In particular, PLP1's role in myelin makes the local microenvironment comparison insufficient for any safety inference.

### Internal leave-one-patient-out comparison

Genes were ranked from seven patients by either worst-group detection or pooled malignant detection, with the same mean expression/name tie-breakers, and assessed in the eighth patient. Each patient's transcriptional groups were defined separately. Mean held-out worst-group detection across selected genes and patients:

| Number of genes | Worst-group ranking | Pooled ranking |
|---:|---:|---:|
| 16 | 99.72% | 99.72% |
| 50 | 99.34% | 99.37% |
| 100 | 98.27% | 98.36% |
| 172 | 96.22% | 96.17% |

Paired Wilcoxon tests found no statistically significant advantage of the intersection ranking over pooled ranking (e.g., 172 genes: p=0.945). These are exploratory comparisons with eight patients, not independent external validation. No clinical efficacy, toxicity, protein-level selectivity, treatment resistance or functional dependency was measured. The intersection is a mathematically well-defined prioritization criterion, not proof of superior therapeutic outcomes. The mathematical maximin property follows from the definition: at a fixed detection threshold, membership requires every included group to satisfy that threshold. Prospective external validation and functional assays are future work.

## Reproduction

See [input manifest and checksums](README_inputs.md). Place the three original public data downloads in this directory with the listed filenames (raw matrices not redistributed). Install the pinned packages from requirements.txt. Run:
```
python analyze.py .
python compare.py .
python rank.py .
python tradeoff.py .
```
Saved JSON and CSV outputs are included. The HPA release URL may change over time; the recorded hashes identify the exact inputs. Gene-symbol matching, expression detection, clustering choices and thresholds are exploratory. The HPA normal group expression unit is not commensurate with GSE expression. The analyses are not clinical recommendations. Published source data retain their original attribution and applicable terms.

## References

1. Tirosh I, Izar B, et al. Dissecting the multicellular ecosystem of metastatic melanoma by single-cell RNA-seq. *Science*. 2016;352:189–196. [doi:10.1126/science.aad0501](https://doi.org/10.1126/science.aad0501).
2. Human Protein Atlas, [tissue data](https://www.proteinatlas.org/humanproteome/tissue/data) and [single-cell type data](https://www.proteinatlas.org/humanproteome/single+cell/single+cell+type/data).
3. NCBI Gene: [HSP90AB1](https://www.ncbi.nlm.nih.gov/gene/3326), [HSPD1](https://www.ncbi.nlm.nih.gov/gene/3329); MedlinePlus Genetics: [ATP1A1](https://medlineplus.gov/genetics/gene/atp1a1/), [PLP1](https://medlineplus.gov/genetics/gene/plp1/).
4. [NCT02721459](https://clinicaltrials.gov/study/NCT02721459), a clinical investigation of an inhibitor of the HSP90 family in combination therapy; it does not validate HSP90AB1-specific targeting or this hypothesis.

## Authorship

The hypothesis and proposal are attributed to **Daniel Wanderley Pragana**. This record does not claim priority over existing maximin, set-intersection, machine-learning or cancer-targeting methods; novelty has not been established by a systematic review.
