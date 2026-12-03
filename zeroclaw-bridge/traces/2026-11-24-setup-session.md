# Trace: Initial ZeroClaw + Artifacts bridge setup
Date: 2026-11-24 / 2026-11-25

## What happened
- Multiple reinstalls of ZeroClaw required because sandbox state (binary, ~/.zeroclaw, running daemon) is ephemeral.
- Rust version on base image was too old; needed rustup to 1.100 before prebuilt install succeeded reliably.
- OpenCode Go key works via custom provider pointing at https://opencode.ai/zen/go/v1 with model deepseek-v4.1-flash.
- Config must be re-applied after every wipe; secrets cannot be left in plain files.
- Daemon can be started with nohup on 127.0.0.1:42617 but dies with the environment; browser cannot reach it.
- Artifacts directory is the only reliable long-term store.

## Friction observed
1. Repeated full reinstall + config restore costs time and tokens every new turn/session.
2. Risk profile defaults are very restrictive (workspace_only, limited allowlist) — good for safety, slows experimentation.
3. No automatic “is ZeroClaw alive?” check at the start of a turn.
4. Pairing code / gateway is useless from outside the sandbox.

## What worked
- File-based “bridge” under Artifacts survives.
- Explicit Instructions.md + config-snippet.toml make reseeding deterministic.
- Treating SOUL.md + SOPs + skills as the real memory is the right architecture for this environment.
