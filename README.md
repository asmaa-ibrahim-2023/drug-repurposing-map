# AETHER — Explainable drug repurposing on biomedical knowledge graphs

NGU CSAI 490 Senior Project I. Team: Asmaa Ibrahim (lead), Belal Ehab,
Hana Nada, Kenzy Ahmed. Advisor: Dr. Nehal Ali.

AETHER ranks already-approved drugs as repurposing candidates for diseases
that have no recorded treatment, and shows the biological path behind every
ranking. 15,532 of the 17,080 diseases in PrimeKG have no treatment recorded.

PrimeKG is the benchmarking graph: it is widely published, so our numbers can
be compared against the state of the art. OptimusKG (Scientific Data, 2026)
is being introduced next; it carries a source reference on each relationship,
which PrimeKG does not.

## Status

Defence II proof of concept. A path-based baseline runs end to end on PrimeKG
and is evaluated against a popularity baseline under a leakage-safe protocol.
The model that must beat these baselines is our next step.

## Repository layout

| Path | What it does |
| --- | --- |
| `notebooks/01_meet_the_graphs.ipynb` | Loads and profiles PrimeKG and OptimusKG. Records decisions P1–P18. |
| `notebooks/02_primekg_preprocessing.ipynb` | Collapses 8,100,498 stored rows into 4,050,249 canonical relationships, builds labels and both evaluation splits, runs 28 integrity and leakage checks. |
| `notebooks/03_baselines_and_evaluation.ipynb` | Scores three ranking algorithms and writes the results table. |
| `scripts/download_data.py` | Fetches PrimeKG into `data/`. |
| `scripts/defence_ii_live_demo_cell.py` | Live demo: ranks candidates for one held-out disease and shows the shared proteins behind each. Paste as the last cell of notebook 03. |
| `outputs/nb02/` | Written by notebook 02: manifest with the seed, the input SHA-256 and the 28 check results. |
| `outputs/nb03/` | Written by notebook 03: results table and figures. |
| `requirements.txt` | Pinned dependencies. |

`data/` is gitignored; kg.csv is ~1 GB.

## Running it

```bash
pip install -r requirements.txt
python scripts/download_data.py
jupyter notebook notebooks/
```

Run the notebooks in order: 01, then 02, then 03. Notebook 02 halts if any of
its 28 integrity checks fails, so a completed run is itself the evidence that
the graph and the splits are sound.

## Results

Disease-holdout split, test partition, 7,957 candidate drugs.

| Algorithm | Filtered MRR | Hits@10 | Macro Recall@50 |
| --- | --- | --- | --- |
| Random (computed analytically) | 0.0012 | 0.13% | 0.63% |
| Drug popularity | 0.1272 | 14.78% | 25.87% |
| Shared proteins | 0.0069 | 1.71% | 7.08% |

Popularity never looks at the disease and still beats the mechanism-based
score. The reason is measurable: only 183 of 1,231 held-out drug–disease
pairs share any protein at all, so for 85% of pairs the two-hop biological
path is absent from the graph and the score is zero before any modelling
choice is made. Among pairs that do share a protein, MRR rises to 0.0389.
The scorer is not broken; the evidence is missing. That is what per-
relationship provenance in OptimusKG is meant to address.

## AI use

Claude was used for code development and ChatGPT for technical review against
the thesis and requirements. Every team member owns named files in this
repository and can walk through them.
