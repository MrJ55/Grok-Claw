# SOP: Advance one NCA Generation (Field-Aware)

**Version:** 2026-12-01 — adds active pilot-wave field (bidirectional, directional currents, setpoints).

## 1. Load shared context
- Read `topology.json`, `gains.json` (if present), `task.md`.
- Read field state:
  - `field/current.md`
  - `field/currents.json`
  - `field/setpoints.md`

## 2. Sequential cell sweep (safest in this sandbox)
For each cell ID in a stable order (e.g. c00, c01, c02, c10, … c22):

a. Load local `cells/<id>/state.md` and any new messages in `inboxes/<id>/`.

b. Load neighbor states, weighted by current gains **and** by directed currents that point toward this cell.

c. **Read the field** (especially setpoints, active hypotheses, error signals, and currents that touch this cell).

d. Apply local rule **under field influence**:
   - Use forward search from local segment + neighbors.
   - Use backward search from setpoints / reported tissue goal.
   - Prefer hypotheses and messages aligned with active currents.
   - Detect and report deviations from setpoints.

e. Write updated `cells/<id>/state.md` (include any local conclusions, confidence, and field-relevant observations).

f. Write short messages into neighbor inboxes if needed (especially along high-current links).

g. Optionally append a short field contribution (hypothesis, error, success signal) to `field/current.md` or structured entries that a later aggregator can merge.

## 3. Field update (after the sweep or interleaved)
- Aggregate new hypotheses / error reports / success signals.
- Update `currents.json` (strengthen paths that led to progress, decay others).
- Refresh `setpoints.md` if a new tissue-level goal or constraint was discovered.
- Optionally maintain `path-memory.md` (failed extensions, abandoned bases, successful paths).

## 4. Metrics / snapshot (optional but recommended)
- Run harness if available (`metrics/harness.py`).
- Snapshot the generation under `steps/step-NNN-.../` for later analysis.

## 5. Termination check
- If a cell reports CORRECTED_FINAL matching setpoint (or task success criterion), record success and strengthen the corresponding currents.
- Otherwise continue to next generation or escalate (e.g. diversity pressure, path-memory guided base switch).
