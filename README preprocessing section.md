## Preprocessing (Notebook 02)

Notebook 02 turns raw PrimeKG into two separate inputs for Notebook 03: a scoring graph without treatment labels, and the treatment answers.

### Collapsing reverse duplicates

PrimeKG stores relationships in both directions, so the raw file has 8,100,498 rows. Hiding a drug-disease link while keeping its reverse copy would leave the answer in the graph, so reverse duplicates are collapsed before anything is split.

Ignoring drug-protein roles, the rows describe 4,050,064 facts. Keeping 185 additional role distinctions gives 4,050,249 relationships.

### Separating the answers

Removing the 42,631 indication, off-label and contraindication edges leaves 4,007,618 relationships. This is the scoring graph.

The answers are kept separately as 11,708 treatment pairs covering 1,546 diseases:

- 9,388 indications and 2,568 off-label records are combined.
- The 125 pairs carrying both labels are counted once (11,831 pairs).
- The 123 pairs that also carry a contraindication are excluded.

### The two splits

The pairs are divided into training, validation and test sets in two ways.

| Split | How it works | Test pairs | Test diseases |
| --- | --- | --- | --- |
| Random pair | Selected pairs are hidden. Other treatments for the same disease can remain in training. | 1,171 | 622 |
| Disease holdout | All treatment labels for a disease are hidden together. | 1,231 | 154 |

A held-out disease keeps its protein links, so it can still be ranked.

### Seeded tie order

Drugs with equal scores are ordered using a fixed order generated with seed 42 and saved with the Notebook 02 outputs. Repeated runs therefore give the same ranks. The order among tied drugs has no biological meaning.

### Checks

All 28 integrity and leakage checks pass, and six further diagnostics are recorded. These cover the risks we could specify. Unknown aliases and indirect shortcuts may remain.
