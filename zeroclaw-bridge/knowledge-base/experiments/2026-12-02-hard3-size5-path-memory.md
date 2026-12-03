# Size-5 Search with Bohmian-Style Path Memory (2026-12-02)

## Generic field improvement
Failed-extension memory was promoted to a durable field component:

`nca/field/path-memory.md`

Interpreted as a **Bohmian path memory**: the field retains trajectories that were tried (failed extensions, abandoned bases, promising partial paths, successful completions). Past paths guide future search without any single cell holding the full history. This is a direct analogue of pilot-wave guidance — the wave (field) carries path information that influences particle (cell) motion.

### Structure
- Failed extensions (with reason)
- Abandoned bases (after repeated failure to extend)
- Promising partial paths
- Successful paths (size 3/4/5)

### Update rules (diverse/critical)
1. Append every failed extension.
2. After repeated failures from one base → mark abandoned for higher-size attempts.
3. Successful completions recorded with only mild current boost.
4. Cells read path memory each generation and prefer novel candidates.

## Multi-gen diverse run — target size 5

| Gen | Size-5? | Failed mem | Abandoned bases | Hyps | Strong | Event |
|-----|---------|------------|-----------------|------|--------|-------|
| 1–2 | No      | 3→8        | 1               | ↑    | 0      | Naive extensions of size-4 fail; memory accumulates |
| 3   | No      | 8          | 2               | 16   | 0      | Path memory triggers **base switch** (abandon pure extension of current size-4) |
| 4   | No      | 9          | 2               | 17   | 0      | Large-magnitude / constructive probes |
| 5   | **Yes** | 9          | 2               | 16   | 0      | Size-5 found |
| 6–8 | Yes     | 9          | 2               | ~17  | 0      | Held; field remains open |

**VALID_SET size-5:** `7442, 28658, 148583, 177458, 763442`

## Role of path memory
- Prevented cyclic retry of dead-end fifth-number candidates.
- Enabled the tissue to abandon a non-productive base instead of locking onto it.
- Externalized search history → collective light cone larger than any cell’s local context.
- Combined with diverse parameters (low success boost, higher decay), allowed size 5 to emerge where single-generation or ordered regimes would stall.

## Conclusion
Bohmian-style path memory is a generic, durable improvement to the NCA field. On hard combinatorial search (size 4 → size 5), it is a key mechanism that turns multi-generation open search into actual problem-solving progress.
