# SOP: Reflection and Skill Evolution Loop

**Owner:** Grok + ZeroClaw assistant  
**Cadence:** When daemon is up, or on explicit request / end of a research turn  
**Output location:** `skills/`, `sops/`, `memory/`, `knowledge-base/`

## Trigger
- New traces appear in `traces/`
- User or Grok asks to “run reflection” or “improve skills”
- End of a multi-step research session

## Procedure
1. List recent files in `traces/` and relevant notes in `memory/` or `knowledge-base/`.
2. Summarize:
   - Successful patterns
   - Friction / failures / repeated work
3. Propose **at most 1–3** concrete improvements (prefer one high-quality item).
4. For each accepted improvement, write a Markdown file:
   - Path: `skills/YYYY-MM-DD-short-name.md` or `sops/YYYY-MM-DD-short-name.md`
   - Contents must include: purpose, steps or content, rationale, source, how to test.
5. Append a short entry to `memory/reflection-log.md` with date and what changed.
6. Optionally update a pattern or comparison note in `knowledge-base/`.

## Design constraints (sandbox reality)
- Prefer small, reviewable Markdown over complex autonomous code generation.
- Never rely on the process staying alive; the files *are* the memory.
- Keep improvements testable inside this environment.
