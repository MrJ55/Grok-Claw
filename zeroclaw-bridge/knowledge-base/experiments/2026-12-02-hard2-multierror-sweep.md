# Multi-Error Chain Sweep (Hard2) — 2026-12-02

## Problem
Long chain with **two separated errors**:
- ERROR 1 at S3: 45−7 written 36 (true 38)
- ERROR 2 at S7: 24−3 written 20 (true 22 after full upstream repair)
- Claimed final 20; **correct final 22**
- Fixing only one error is insufficient. Intermediate cells see locally consistent values.

## Regimes
| Preset   | decay | boost | genes              |
|----------|-------|-------|--------------------|
| ordered  | 0.04  | 0.25  | standard           |
| critical | 0.10  | 0.10  | standard           |
| diverse  | 0.16  | 0.05  | diversity-preserving |

## Results

| preset   | full success | detected ERR1 | detected ERR2 | field hyps | entropy | strong links | active cells |
|----------|--------------|---------------|---------------|------------|---------|--------------|--------------|
| ordered  | **False**    | True          | **False**     | 5          | 0.980   | **20**       | 6            |
| critical | **True**     | True          | True          | 6          | 0.983   | 4            | 6            |
| diverse  | **True**     | True          | True          | **7**      | **0.986**| **0**        | 6            |

## Interpretation
- **Ordered** locked onto the first detected error (ERR1), heavily reinforced currents along that path, and failed to surface/fix ERROR 2. Full success rate = 0 on this task.
- **Critical** allowed the second error hypothesis to appear once the first correction propagated, combined both repairs, and reached 22. Moderate current reinforcement.
- **Diverse** kept multiple hypotheses (including an alternative locus) alive long enough to repair both errors, reached 22, and left almost no permanent strong currents — maximizing residual exploratory capacity.

This is the first sweep in which **parameter regime changes the actual problem-solving outcome** (full success vs partial failure), not only secondary field statistics.

## Light-cone implications
- Ordered: narrows the tissue light cone after the first local success (over-commitment).
- Critical / diverse: preserve enough openness for a second, distant error to be incorporated — expanding the effective problem-solving light cone across multiple hops and error loci.

## Artifacts
- `nca/task-hard2.md`
- `nca/metrics/metrics-hard2-*.json`
- `nca/sweeps/hard2-sweep-summary.json`
- Snapshots under `nca/steps/step-015-hard2-*` (if present)
