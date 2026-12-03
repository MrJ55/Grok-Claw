# Pairwise Square-Sum Search Sweep (Hard3) — 2026-12-02

## Problem
Find distinct positive integers where **every pairwise sum is a perfect square**.

- Size 3 is the minimum interesting target (known examples exist, e.g. 2,34,47 and 12,52,69).
- Size 4/5 are substantially harder.
- This is a combinatorial search with global constraints: local pair verification is easy; assembling a consistent triple/quadruple is not.

## Why the grid can fail
- Easy to discover a promising pair that cannot be extended.
- Ordered dynamics lock currents onto the first pair and starve alternative branches.
- Extending a pair requires searching for x such that *both* x+a and x+b are squares — a non-local condition best supported by a field that retains multiple candidates.

## Sweep results

| preset   | full success (size≥3) | verified pairs | partial sets | solutions reported | field hyps | strong links |
|----------|-----------------------|----------------|--------------|--------------------|------------|--------------|
| ordered  | **False**             | 1              | 1            | 0                  | 4          | 3            |
| critical | **True**              | 1              | 2            | 1                  | 5          | 2            |
| diverse  | **True**              | 3              | 4            | **2**              | **6**      | **0**        |

## Interpretation
- **Ordered**: found one valid pair, committed to it, failed to complete a triple in the generation. Classic premature convergence / lock-in.
- **Critical**: verified a pair and successfully extended it to a known triple (2,34,47). Moderate current reinforcement.
- **Diverse**: explored multiple pairs, produced **two** distinct valid triples (2,34,47 and 12,52,69), kept the highest hypothesis diversity, and left no permanent strong currents.

## Insight for criticality & creativity
On open search problems with many dead-ends, high success-boost / low-decay (ordered) reduces problem-solving power by freezing the tissue onto the first partial success. Lower reinforcement + explicit diversity pressure expands the effective search light cone of the field and yields both higher success probability and multiple solutions.

## Artifacts
- `nca/task-hard3-squares.md`
- `nca/sweeps/hard3-squares-sweep-*.json`
- `nca/metrics/metrics-hard3-*.json` (via harness)
