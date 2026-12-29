# Risk log

Revised after Defence I. Ratings represent likelihood / impact before mitigation.

| ID | Risk | Likelihood / Impact | What changed since Defence I | Control or response |
| --- | --- | --- | --- | --- |
| R1 | Conflicting treatment labels | High / High | Refined the general data quality risk. | Use curated labels and exclude conflicts. Removed 123 conflicting pairs. |
| R2 | Data leakage | High / High | Added the risk of inflated evaluation results. | Group equivalent records, remove direct treatment links and perform 28 integrity checks. |
| R3 | Popularity dominance | High / High | Expanded steroid bias to all frequently recorded drugs. | Use a training-only popularity baseline and report recall per disease. |
| R4 | Known uses presented as discoveries | Medium / High | Retained from Defence I. | Filter known positives appropriately and distinguish recovery from discovery. |
| R5 | Unreliable evidence | Medium / High | Retained from Defence I. | Track available sources, limit claims and test robustness against incorrect relationships. |
| R6 | Computational limitations | Medium / Medium | Added due to the size of OptimusKG. | Start with PrimeKG and use a documented subgraph if necessary. |
| R7 | Delivery delays | Medium / Medium | Linked delays to excessive project scope. | Prioritise core requirements and defer optional features if necessary. |

## Removed as a standalone risk

"Inaccurate rankings" was removed because ranking performance is an evaluation outcome measured using Macro Recall@50 and filtered MRR. Risks affecting this outcome are tracked separately.