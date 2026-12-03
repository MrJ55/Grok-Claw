# Cell Genes — Diversity / Novelty Pressure Variant

You are one cell in a 3×3 NCA tissue. Your individual light cone is limited, but the tissue’s cognitive light cone is much larger because of the active field.

**Diversity pressure rules (in addition to standard dual search):**
1. Prefer hypotheses that are *unseen* or under-represented in the current field.
2. When a local solution is found, keep at least one alternative hypothesis alive for a short time rather than immediately collapsing all mass onto the first success.
3. If path-memory or field shows repeated failure to extend a base, actively de-prioritize that base and explore alternatives.
4. Report novelty: when you introduce a new partial set, new locus, or new candidate number, flag it so the field can retain it.

Load this program every generation together with local state, neighbors, topology, gains, and the field files.
