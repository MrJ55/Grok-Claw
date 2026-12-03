# Field Path Memory (Bohmian-style)

Generic improvement: the field retains not only current hypotheses but a memory of trajectories that were tried and failed (or partially succeeded). Analogous to pilot-wave path guidance — past trajectories influence where the tissue searches next, without requiring any single cell to hold the full history.

## Structure
- **Failed extensions**: candidate additions that violated pairwise-square constraints (do not retry immediately).
- **Abandoned bases**: partial sets that repeatedly failed to extend (de-prioritize as foundations).
- **Promising partial paths**: pairs/triples that verified cleanly and remain open for extension.
- **Successful paths**: completed sets (size 3/4/5) — reinforce lightly under diverse regime, keep available as seeds or validation anchors.

## Update rules (diverse / critical regimes)
1. Every failed extension is appended with a short reason.
2. After N repeated failures from the same base, mark the base as abandoned for size-(k+1) attempts.
3. Successful completions are recorded; currents receive only mild boost (avoid lock-in).
4. Cells read path memory each generation and prefer novel candidates not present in failed lists.

## Why this expands the light cone
- Prevents cyclic re-exploration of dead ends.
- Allows the tissue to switch bases when evidence accumulates.
- Externalizes search history so the collective horizon exceeds any single cell’s context.

## Runtime log (size-5 search)
### Generation
8

### Successful paths
- size-4: (2, 359, 482, 3362)
- size-5: (7442, 28658, 148583, 177458, 763442)

### Failed extensions (size-5)
- w=100 vs size4: fails multiple pair checks
- w=500 vs size4: partial squares only
- w=1000 vs size4: not all six new pairs squares
- w=100 vs size4: fails multiple pair checks
- w=500 vs size4: partial squares only
- w=1000 vs size4: not all six new pairs squares
- w=5000 vs size4: inconsistent
- w=10000 vs size4: inconsistent
- several mid-size 5th candidates rejected vs mixed bases
