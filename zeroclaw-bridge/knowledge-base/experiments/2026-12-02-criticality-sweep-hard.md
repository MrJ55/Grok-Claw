# Criticality Parameter Sweep on Hard Nested Task (2026-12-02)

## Hard problem
Nested expression repair (ambiguous locus):
- S3 written `(22+4)*2 = 48` (true 52) → claimed final 12; true final **13**.
- Nested form + multiple plausible error loci make weak solo models fail more often; grid must recompute carefully and propagate.

## Infrastructure added
- `nca/metrics/harness.py` — computes success, field hypothesis count, field entropy proxy, active cells (light-cone proxy), strong current links.
- `nca/metrics/sweep_runner.py` — presets: ordered / critical / diverse.
- `nca/cell-genes-diversity.md` — novelty pressure (prefer unseen hypotheses, keep alternatives alive briefly).
- `nca/task-hard.md`

## Sweep results (same successful repair path, different field/current regimes)

| Preset   | decay | boost | genes          | success | field hyps | entropy | active cells | strong links |
|----------|-------|-------|----------------|---------|------------|---------|--------------|--------------|
| ordered  | 0.04  | 0.25  | standard       | True    | 2          | 0.960   | 3            | 16           |
| critical | 0.10  | 0.10  | standard       | True    | 2          | 0.954   | 3            | 1            |
| diverse  | 0.16  | 0.05  | diversity      | True    | 6          | 0.981   | 3            | 0            |

## Interpretation for criticality & light cone

- **Ordered**: heavy success reinforcement → many strong currents. Fast lock-in to the first working path. Light cone becomes narrow and stable (good for exploitation, poor for novelty). High risk of first-attractor trap on tasks with multiple viable repairs.
- **Critical**: moderate parameters → few strong links, still successful. Better candidate for the edge-of-chaos regime: information can propagate without freezing the entire gain graph.
- **Diverse**: low boost + high decay + diversity genes → highest field hypothesis count and entropy, almost no permanent strong links. Exploratory light cone is wider (multiple hypotheses retained). Success still achieved, but the tissue does not commit as hard to a single path—useful for novelty seeking and for tasks where the first hypothesis is wrong.

## Effect on tissue light cone
- Active-cell count (cells that meaningfully updated) stayed at 3 for this minimal path; the difference appears in **field state richness** and **current rigidity**.
- Under diverse settings the field itself becomes part of a larger, more flexible light cone: competing hypotheses remain visible to all cells, increasing the chance that a later generation or a harder variant can escape the first solution.
- Ordered settings shrink the effective exploratory light cone after the first success by over-strengthening currents.

## Next measurements
- Inject a second, better solution after the first success and measure whether ordered currents prevent rediscovery (expected) while diverse currents allow it.
- Add cascade_proxy by controlled local perturbation and compare avalanche size distributions across the three presets.
- Live multi-trial with ZeroClaw once rate limits allow, using the same harness.

## Files
- metrics-*.json under `nca/metrics/`
- presets in `metrics/sweep_runner.py`
