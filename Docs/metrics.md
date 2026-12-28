# Metrics

Four measures, computed in `notebooks/03_baselines_and_evaluation.ipynb`.
Two score individual drug–disease pairs; two give each disease equal weight.

| Metric | How it is calculated | What it tells us |
| --- | --- | --- |
| Filtered MRR | Average the reciprocal ranks of the hidden pairs, after removing the other known positives for that query | How early a known use returns. Rank 1 contributes 1, rank 10 contributes 0.1 |
| Hits@10 | The share of hidden pairs whose filtered rank is 10 or better | How often the recorded drug appears near the top |
| Macro Recall@50 | For each disease, the fraction of its hidden drugs inside the top 50; then average across diseases | How much of a disease's treatment list comes back. Averaging per disease stops a disease with many drugs dominating |
| Contraindication@50 | For each disease, the share of its top 50 carrying a recorded contraindication; then average | How often these flags appear. It cannot establish safety and must be read alongside retrieval |

## Filtering

Filtered MRR and Hits@10 remove the other known positives for each query, so a drug is not penalised for being
outranked by another correct answer. The top-50 list keeps all test positives together and removes training and
validation positives. All four exclude the 123 disputed pairs.

## Results

Test pairs: 1,171 for random pair, 1,231 for disease holdout. Random scores are expectations, not a sampled run.

| Split | Model | Filtered MRR | Hits@10 | Macro Recall@50 | Contraindication@50 |
| --- | --- | --- | --- | --- | --- |
| Random pair | Random | 0.0012 | 0.13% | 0.63% | 0.25% |
| Random pair | Popularity | 0.1260 | 14.60% | 31.50% | 1.39% |
| Random pair | Shared proteins | 0.0124 | 2.56% | 7.83% | 1.52% |
| Disease holdout | Random | 0.0012 | 0.13% | 0.63% | 0.16% |
| Disease holdout | Popularity | 0.1272 | 14.78% | 25.87% | 1.30% |
| Disease holdout | Shared proteins | 0.0069 | 1.71% | 7.08% | 1.08% |

Popularity leads on every headline measure. The shared-protein score is limited by coverage: only 183 of the
1,231 hidden pairs in disease holdout share any protein with their disease. Among those 183 the median rank is
98; among the remaining 1,048 it is 4,114.
