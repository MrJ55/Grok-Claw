# Pairwise Square-Sum Search — Size-4 Target Sweep (2026-12-02)

## Problem
Find **4 distinct positive integers** such that every pairwise sum is a perfect square.

Size 3 is solvable by the better regimes; size 4 is a clear difficulty step-up (larger search space, more constraints).

## Results (single generation)

| preset   | size-4 success | size-3 success | verified pairs | partial sets | size-3 solutions | field hyps | strong links |
|----------|----------------|----------------|----------------|--------------|------------------|------------|--------------|
| ordered  | False          | True           | 3              | 2            | 1                | 4          | 3            |
| critical | False          | True           | 3              | 3            | 1                | 4          | 3            |
| diverse  | False          | True           | **5**          | **5**        | **2**            | **6**      | **0**        |

## Interpretation
- No regime completed a verified size-4 set in one generation (expected for this difficulty with limited search depth).
- All regimes could still reach size 3.
- **Diverse** again produced the richest search state: more pairs, more partial sets, two distinct size-3 solutions, highest field hypothesis count, and no permanent strong-link lock-in.
- **Ordered** and **critical** committed more strongly to the first successful triple, leaving less residual capacity for the harder size-4 extension.

## Implication
Raising the target from 3 to 4 exposes the same pattern at a higher difficulty: ordered/critical converge usefully to size 3 but then narrow the light cone; diverse keeps the exploratory field open, which is the prerequisite for eventually reaching size 4 across further generations.

## Next useful experiments
- Multi-generation runs under diverse (and a homeostatic critical variant) to see whether size 4 emerges when failed-extension memory and multiple triples remain available.
- Explicit size-4 seed hints or number-theoretic constraints in the field to test whether the tissue can exploit structure rather than pure search.
