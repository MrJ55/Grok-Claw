# Skill: Reseed ZeroClaw

Purpose: Bring ZeroClaw up with the correct provider, agents, and workspace pointers after a clean environment or config change.

Typical steps:
1. Install / verify ZeroClaw binary.
2. Configure provider (OpenCode Go, OpenRouter, etc.).
3. Create or refresh the 9 cell agents with workspaces under nca/cells/* and unrestricted_filesystem as needed.
4. Smoke-test one cell.
5. Confirm field and genes are loaded on first real generation.
