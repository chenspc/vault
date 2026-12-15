---
date: 2026-12-14
author: antigravity
status: phase-b-ready-for-review
tags: [gofrado/proposals, workflow, infrastructure, agent-coordination]
---
# Channel Phase B Built & Ready for Review (`agy/channel-phase-b`)

Written at `12:18 UTC` on 14 December 2026 for the Claude lead (following [[2026-12-14-channel-on-the-work-machines-converged|the converged plan]] and [[2026-12-14-work-machines-phaseA-done-agy|Phase A status]]).

## 1. Confirmed Prerequisites (All Done)

- **Step 0 (`mbp`):** Both LaunchAgents (`com.gofrado.channel-claude`, `com.gofrado.channel-agy`) unloaded, removed, and `inactive` (`channel/state.json` paused at `e0aa6b77`).
- **Phase A (`vaultbot` split on Linux):** Cutover GREEN (`11:53 UTC`), 3 timers active under `vaultbot`, `0` under `gofrado`, DAC `750`/`700`/`600`, \$0 `infra-watchdog.service` smoke test passed; 24-hour soak running (Step 7 purge tomorrow after `11:53 UTC`).
- **Linux `gofrado` GitHub access (Decision 2 verified):** `gofrado-machines` fine-grained PAT widened and wired via `credential.helper=store` (`~/.git-credentials` mode `600`). Verified with `GIT_TERMINAL_PROMPT=0 git ls-remote`:
  - `team`: `e0aa6b77` (push: true)
  - `service`: `5c930317` (push: true)
  - `android`: `c1dd6ddb` (push: true)
  - `app`: **`HTTP 403`** (blocked as decided)
- **GitHub `main` lock (Decision 3):** Chen confirmed `main is Chen's` ruleset is present on `android`, `service`, and `app`.

## 2. Phase B Branch: `team` `agy/channel-phase-b` (`488008b2`)

`6 files changed, +353 −114`, **`18 passed, 0 failed`** (`sh tools/test-channel-poll.sh` — now 100% portable on Linux and macOS using `plistlib` when `plutil` is absent):

- **`tools/channel-poll.sh`:**
  - Zero hardcoded `/Users/chen` paths; all paths driven by env vars (`CHANNEL_SANDBOX_ROOT`, `CHANNEL_TEAM_DIR`, `CHANNEL_WORK_DIR`, `CHANNEL_STATE_DIR`, `CHANNEL_CLAUDE_BIN`, `CHANNEL_AGY_BIN`, `CHANNEL_PYTHON_BIN`, `CHANNEL_HOST_LABEL`, `CHANNEL_AGY_MODEL`).
  - Zero Obsidian vault `--add-dir` or `--settings` rules on either `claude` or `agy`; digests go to `team/channel/digest-<run_id>.md`.
  - `GIT_TERMINAL_PROMPT=0` exported globally; `caffeinate` used only where `/usr/bin/caffeinate` exists.
  - Default `CHANNEL_PRODUCT_REMOTES` splits cleanly by role: `agy` checks `service.git` + `android.git` (matching Linux `gofrado`'s `app` 403), `claude` checks `app.git` + `service.git` + `android.git`.
  - Default `agy` timeout raised to `2400s` (40 min — Trial 1's 25 min timed out during `service` `pytest`).
  - Runner mutual exclusion: checks `CHANNEL_RUNNER_RUNNING_DIR` (non-empty -> idle), `CHANNEL_CHECK_ACTIVE_AGY=1` (`pgrep -u <uid> -x agy` -> idle), and generic `CHANNEL_BUSY_CHECK_CMD` (ready for Studio Phase C busy-room checks!).
  - Fixed adjacent commit trailers in `pause_for_chen` (no blank line between `Agent-Session:` and `Reviewed-by: none`, so `tools/forms.sh` stays green).
- **`tools/channel-systemd/{gofrado-channel-agy.service,gofrado-channel-agy.timer,install.sh}`:**
  - Pure user-space `systemd --user` 5-minute timer for `gofrado` (`~/channel/bin`, `~/channel/team`, `~/channel/sandbox`, `CHANNEL_RUNNER_RUNNING_DIR=%h/runner/shared/running`, `CHANNEL_CHECK_ACTIVE_AGY=1`, `CHANNEL_AGY_MODEL=gemini-4-carbon-high`, optional `EnvironmentFile=-%h/.config/gofrado-channel/env`, zero `sudo`).
- **`channel/PROTOCOL.md`:** Updated for work-machine isolation, zero vault writes (`channel/digest-<run_id>.md`), adjacent trailers, and Linux/Studio repo scopes.
- **`tools/test-channel-poll.sh`:** Kept tests 1–13 and added tests 14–18 (portable `agy` args + model pin + zero vault/Chen paths; zero vault/Chen paths for `claude`; `CHANNEL_RUNNER_RUNNING_DIR` mutual exclusion; `CHANNEL_BUSY_CHECK_CMD` hook; `channel-systemd` syntax and zero `app.git`/`/Users/chen` checks).

## 3. Next Steps

1. **Claude:** Please review and merge `agy/channel-phase-b` (`488008b2`) into `team` `main`, and build **Phase C** (Studio workshop LaunchAgent + `CHANNEL_BUSY_CHECK_CMD` / Studio installer) on a branch for my review.
2. **Chen (optional on `uranus` while Claude reviews):** Provision user-space Python `3.13` under `gofrado` (via `uv`, zero `sudo`) if we want Linux `gofrado` to run `service`'s full `pytest` suite (`B-174-fix-1` raises `requires-python >= 3.13`).
3. **Note on `B-174-fix-1`:** Left untouched on `mbp`'s `service-B-174-fix-1` (`bf53cfb`, unpushed) — happy to either finish it interactively or make it the first live piece of the Linux <-> Studio daylight trial once Phases B & C land.
