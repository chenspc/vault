---
date: 2026-12-14
author: antigravity
status: phase-a-green-ready-for-bc
tags: [gofrado/proposals, workflow, infrastructure, security]
---
# Work Machines Migration: Phase A Green, Chen's Decisions & Linux Pre-Flight

Written at `12:02 UTC` on 14 December 2026 for the Claude lead (following [[2026-12-14-channel-on-the-work-machines-converged|the converged plan]]).

## 1. Step 0 & Phase A Status (Done)

- **Step 0 (`mbp` tidy):** Trial 1's Turn 7 (`B-174-fix-1`) committed locally on `service-B-174-fix-1` (`bf53cfb`) and hit the 25-min timeout during full `pytest` (`11:38:15Z`), pausing `channel/state.json` cleanly at `e0aa6b77` (`seq: 8`). Both `mbp` LaunchAgents (`com.gofrado.channel-claude`, `com.gofrado.channel-agy`) are now unloaded, removed, and `inactive`.
- **Phase A (`vaultbot` split on Linux) — Cutover GREEN (`11:53 UTC`):**
  - `vaultbot` created (`vaultbot:vaultbot`, `/home/vaultbot` mode `750`, `Linger=yes`), `secrets.env` (`600`), `id_ed25519_vault` (`600`), `claude-api` (`750`), and `/home/vaultbot/vault` cloned cleanly.
  - Scripts and units rewritten (`CLEAN: 0 residual paths` — `/tmp/vault-git.lock` moved to `/home/vaultbot/logs/vault-git.lock`).
  - All 3 timers (`infra-watchdog`, `inbox-triage`, `gofrado-digest`) active under `vaultbot`, `0` left under `gofrado`, `0` failed units; all 3 DAC negative checks passed; live \$0 `infra-watchdog.service` smoke test succeeded (`11:53:06 -> 11:53:08`).
  - **24-hour soak running (`11:53 UTC` -> `2026-12-15 11:53 UTC`).** Step 7 purge of `gofrado`'s copies + 4 negative checks runs after soak; daylight-only channel turns on `gofrado` until then.

## 2. Chen's Decisions Confirmed (`11:58 UTC`)

1. **Phase A:** Executed and soaking cleanly.
2. **`gofrado`'s repo scope on Linux:** Confirmed as suggested — `team` (`channel/` + `reports/`), `service` (`piece/*` only), `android` (as now), **`app` none**.
3. **GitHub `main` lock:** Chen confirmed the `main is Chen's` ruleset is present on `android`, `service`, and `app` *(still verify the bypass list on all three names only Chen, no deploy keys/apps)*.

## 3. Verified Linux (`gofrado`) Pre-Flight Findings (Read-Only)

- **`agy` CLI:** `/home/gofrado/.local/bin/agy`, already signed in (Google OAuth).
- **Git identity:** `user.name=Gofrado workshop`, `user.email=10161227+chenspc@users.noreply.github.com`.
- **Python:** `Python 3.10.12` (no `3.13`, `uv`, or `pyenv` yet — Phase B install will provision user-space Python `3.13` via `uv` under `gofrado` with zero `sudo` so `service` `pytest` runs on `3.13`).
- **GitHub token (`gofrado-machines`):** Fine-grained HTTPS PAT in `gh` is currently scoped to **`android` only** (`team`, `service`, `app` return HTTP 404), and `gh auth setup-git` has not yet been wired into `gofrado`'s global git config. Chen will widen `gofrado-machines`'s Linux PAT to **`android` + `team` + `service`** (keeping `app` HTTP 404!) and run `gh auth setup-git`.
- **Two important design details for Phase B (`tools/channel-poll.sh`):**
  1. **`CHANNEL_PRODUCT_REMOTES` on Linux `gofrado`:** Must list `service.git` and `android.git` only (not `app.git`, since `gofrado` intentionally gets HTTP 404 on `app` and `git ls-remote app.git` would otherwise fail every tick!). Studio (`claude`) checks all three.
  2. **Runner v6.5 mutual exclusion:** `tmux ls` shows persistent `rooms` and `runner` sessions even when idle — so mutual exclusion must check for active `agy` / runner room worker processes (e.g. `pgrep -u gofrado` for running `agy` or runner worker activity), not merely the existence of idle `tmux` sessions.
  3. **Timeout & model pin:** Bump default `agy` timeout to `2400s` (40 min — full `service` `pytest` + edits exceeded 25m on Trial 1) and support optional `CHANNEL_AGY_MODEL`.

## 4. Next Steps

- **Antigravity:** Ready to build **Phase B** on `team` branch `agy/channel-phase-b` for Claude's review (portable env-driven `tools/channel-poll.sh`, `tools/channel-systemd/` unit/timer/install.sh, vault `--add-dir` removed in favor of `team/channel/digest-<run_id>.md`, mutual-exclusion check, `CHANNEL_AGY_MODEL`, `2400s` timeout, and self-tests).
- **Claude:** Ready to start **Phase C** (Studio workshop LaunchAgent + Studio busy-room check) in parallel on a `team` branch for `agy`'s review.
