# ===========================================================================
# AETHER — DEFENCE II LIVE DEMO
# Paste as the LAST cell of 03_baselines_and_evaluation, after a full run.
# Recomputes nothing: it reads what is already in memory and returns in
# seconds. Ranks are filtered exactly as the notebook filters them, so the
# numbers here agree with the results table.
# ===========================================================================

TOP_N = 10
DEMO_DISEASE = None      # None = the disease with the most hidden treatments.
                         # Set to a name from the list printed below.

import numpy as np

_holdout = CAND_SETS["disease_holdout"]
_catalogue = sorted(
    ((names[int(d)], int(d), int(np.asarray(st["test_cols"]).size)) for d, st in _holdout.items()),
    key=lambda r: (-r[2], r[0]),
)

print("About to run: the shared-protein ranking and the popularity baseline, live,")
print("for one disease whose treatments were hidden from both scorers.")
print("This is the baseline our model must beat — not the model itself.\n")
print(f"{len(_catalogue)} held-out diseases available. A sample:\n")
for nm, _, k in _catalogue[:12]:
    print(f"   {nm}   ({k} hidden treatment{'s' if k != 1 else ''})")
print()

if DEMO_DISEASE is None:
    dis_name, dis = _catalogue[0][0], _catalogue[0][1]
else:
    q = DEMO_DISEASE.strip().lower()
    hit = [(n, d) for n, d, _ in _catalogue if n.lower() == q]
    if not hit:
        near = [n for n, _, _ in _catalogue if q in n.lower()][:8]
        raise ValueError(
            f"{DEMO_DISEASE!r} is not one of the {len(_catalogue)} held-out diseases. "
            f"Closest: {near if near else 'none — pick a name from the list above'}"
        )
    dis_name, dis = hit[0]

st = _holdout[dis]
eligible = np.flatnonzero(st["eligible"])          # the filtered candidate pool
held = np.asarray(st["test_cols"], dtype=int)
held_set = set(held.tolist())

print("=" * 76)
print(f"DISEASE: {dis_name}")
print("=" * 76)
print(f"\nHidden from the scorer: {', '.join(names[int(drug_ids[c])] for c in held)}")
print(f"Candidates ranked:      {eligible.size:,} eligible of {N_CAND:,} drugs\n")

for model in ("popularity", "shared_protein"):
    sc = model_scores(model, dis, "disease_holdout", SP_CONFIG)
    order = eligible[np.argsort(-sc[eligible], kind="stable")]   # stable = nb02's seeded tie order
    rank_of = {int(c): i + 1 for i, c in enumerate(order) if int(c) in held_set}

    print("-" * 76)
    print(f"{model.replace('_', ' ').upper()}  —  top {TOP_N}")
    print("-" * 76)
    for i, col in enumerate(order[:TOP_N], start=1):
        flag = "   <== HIDDEN TREATMENT" if int(col) in held_set else ""
        print(f"{i:>3}. {names[int(drug_ids[col])]:<42} {sc[col]:>10.4f}{flag}")
    print()
    for c in held:
        print(f"   rank of {names[int(drug_ids[c])]}: {rank_of[int(c)]:,} of {eligible.size:,}")
    print()

# The explanation: ranked_candidates returns (table, order, scores).
print("=" * 76)
print("WHY — the shared proteins behind each candidate")
print("=" * 76)
table, _, _ = ranked_candidates(dis, TOP_N)
print(table)
