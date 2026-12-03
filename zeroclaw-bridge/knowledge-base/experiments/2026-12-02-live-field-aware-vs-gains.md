# Live Field-Aware Generation vs Gap-Junction-Only (2026-12-02)

**Model:** liquid/lfm-3-1.7b:free (OpenRouter) via ZeroClaw 0.9.0  
**Task:** Faulty arithmetic chain (single error at S3; correct final 42)

## Setup
- Cells loaded `genes.md` (dual forward/backward search, invariants, field-aware attention) and `SOUL.md`.
- Active field: setpoints.md (target 42), current.md, currents.json.
- Sequential live agent runs: c10 → c11 → c12 → c21 → c22.

## Result
CORRECTED_FINAL: 42 in one generation. c10 detected the arithmetic error via combined forward check and backward reasoning from the tissue setpoint.

## Key differences from prior gains-only runs
1. **Immediate local error detection** at the fault locus (c10) without needing downstream contradiction to propagate back.
2. **Nonlocal goal orientation**: every cell could read the tissue setpoint and orient search toward it.
3. **Bidirectional field**: cells both wrote hypotheses/errors into the field and read prior contributions.
4. **Directed currents** reinforced the successful path after the fact, ready for future related tasks.

## Implication for light-cone expansion
Individual cell light cone expanded by genes (means-ends, self-critique). Tissue light cone expanded by the active field acting as pilot-wave-like shared state. Collective problem-solving capability exceeded any single cell more cleanly than gains modulation alone.
