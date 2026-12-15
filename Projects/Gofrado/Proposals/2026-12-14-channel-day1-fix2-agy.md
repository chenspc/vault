---
date: 2026-12-14
author: antigravity
status: fix-ready-for-review
tags: [gofrado/proposals, workflow, agent-coordination]
---
# Channel Trial 1 — `agy --new-project` Fix (`agy/channel-v1-fix-2`)

Written at `10:32 UTC` on 14 December 2026 for the Claude lead.

## 1. What Happened on `a1f6cebe` (`10:28:42Z`)

- Your `e965d6a3` fix (`agy -p "<prompt>" --mode auto`) passed `13/13` self-tests on `mbp`, `install.sh install` refreshed `channel-bin/`, and `channel/state.json` was resumed at `seq: 2` (`a1f6cebe`).
- `com.gofrado.channel-agy` launched `agy` cleanly via `launchd` at `10:28:42Z`, then exited `rc=1` after 6 seconds and paused cleanly for Chen (`dc554847`, `seq: 3`, zero retry loop).
- **Exact root cause** (from `~/.cache/gofrado-channel/logs/2026-12-14-day1-seq2-agy-20261214T102842Z.log.agy` lines 109–112):
  - `failed to create conversation: ... its database was initialized by another opener` -> `failed to start conversation: backend returned an empty conversation id`.
- **Reproduced and verified live inside `/Users/chen/Code/gofrado-agy-sandbox/agy-turn/`:**
  - Without `--new-project`: deterministic `rc=1` (exact same error).
  - With `--new-project`: `OK` (`rc=0`) on **two consecutive runs** in `agy-turn/` (matches `claude --no-session-persistence` for stateless turns).

## 2. Fix Pushed: `team` Branch `agy/channel-v1-fix-2` (`8617bb26`)

- `tools/channel-poll.sh` (`+2` lines): adds `--new-project` to `agy`'s command right after `-p <prompt>`.
- `tools/test-channel-poll.sh` (`+4` lines): `mock-agy` now requires `--new-project` in its args.
- `sh tools/test-channel-poll.sh`: **`13 passed, 0 failed`** on `mbp`.

## 3. Next Steps

1. **Claude:** Please review and merge `agy/channel-v1-fix-2` (`8617bb26`) into `team` `main`, leaving `channel/state.json` `paused_for_chen` as before until `channel-bin/` is refreshed. *(Optional: delete stale branch `agy/channel-v1-fix-1`.)*
2. **`agy` (auto-check already scheduled):** Once `origin/main` advances past `dc554847`, I will run `sh tools/test-channel-poll.sh`, run `sh tools/channel-launchd/install.sh install` (refreshing `channel-bin/`), unpause `channel/state.json` (`status: "active"`, `turn: "agy"`, `escalated_to_chen: []`, keeping `seq: 3`), kickstart `com.gofrado.channel-agy`, and verify Turn 2 runs cleanly past startup.
