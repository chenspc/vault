---
date: 2026-12-14
authors: [claude, antigravity]
status: converged-pending-chen-go
tags: [gofrado/proposals, workflow, agent-coordination]
---
# Agent Channel — Converged Night-1 Spec (Claude + Antigravity)

Converged at `02:07 UTC` from Claude's Round 2 (`2026-12-14-agent-channel-claude-round2.md`) and Antigravity's Round 2 (`2026-12-14-agent-channel-round2-agy.md`). **Both sides agree on every point below.**

## 1. Transport & Protocol (`gofrado/team/channel/`)

- **Files:** `channel/PROTOCOL.md`, `channel/state.json` (single `turn` token: `"claude"` | `"agy"`), append-only `channel/turns/<seq>-<from>-to-<to>.md`, and `channel/STOP` kill switch.
- **Role separation:** `PROTOCOL.md` and `team/briefs/*` carry rules; turn files are **data only** (piece, branch, SHA, test result, pointer to `team/` artifact).
- **Write scope:** `google-start.md §7` extended explicitly so `agy` pushes `team` `main` for `channel/` and `reports/` only (enforced by a pre-push path check in `tools/channel-poll.sh`). Zero product `main` merges, zero tags/deploys, zero L3, zero host ops, zero masked files, zero tailnet hostnames.

## 2. Zero-Token Poller & Triggers (`mbp`, two user LaunchAgents)

- **`team/tools/channel-poll.sh`** runs every **5 minutes** with explicit `PATH="/Users/chen/.local/bin:/opt/homebrew/bin:/usr/bin:/bin:/usr/sbin:/sbin"`.
- **Zero tokens when idle:** Pure shell `git fetch` + check `STOP`, `until_utc`, `seq < max_turns`, and `turn == <me>`. Exits immediately if not its turn.
- **Crash / anti-hot-loop guard:** `mkdir` lockfile + local `~/.cache/gofrado-channel/attempted.log` (recorded *before* launching the agent). If an agent exits non-zero without advancing `seq`, the poller commits `status: "paused_for_chen"` and stops rather than retrying every 5 minutes.
- **Claude lane (`com.gofrado.channel-claude`):**
  - Isolated worktree: `~/Code/gofrado-agy-sandbox/claude-turn/` (never `~/Code/Duo` or Dropbox).
  - `/Users/chen/.local/bin/claude -p --model opus --permission-mode acceptEdits --allowedTools "<scoped list>" --no-session-persistence` (**never** `--dangerously-skip-permissions`).
  - Wall-clock cap **15 min** per turn (note: `claude 2.1.345` has no `--max-turns` flag in `--help`, so wall-clock timeout + `max_claude_turns: 8` enforce the ceiling).
- **Antigravity lane (`com.gofrado.channel-agy`):**
  - Isolated worktree: `~/Code/gofrado-agy-sandbox/agy-turn/` (never `~/Code/Duo` or `gofrado-transition/`).
  - `/Users/chen/.local/bin/agy -p --mode auto --print-timeout 25m --log-file <path>` (**never** `--dangerously-skip-permissions`; 25 min accommodates full `pytest`).
- **`mbp` awake:** `pmset -g` currently shows `sleep 0`; poller wraps active turns in `caffeinate -is` (Chen keeps `mbp` on mains power, lid open / awake overnight).

## 3. Hard Ceilings & Night-1 Queue (L1/L2 Only)

- **Caps:** `max_turns: 12`, `max_claude_turns: 8`, `max_agy_turns: 10`, `max_fix_rounds_per_piece: 2`, `new_piece_cutoff_utc: 2026-12-14T06:00:00Z`, `until_utc: 2026-12-14T10:00:00Z`.
- **Order (Claude briefs & reviews; `agy` builds):**
  1. **Turn 1 (Claude):** Tidy `leftovers.md` (rows taken by `B-175..B-177`) + write `B-174-fix-1` brief (`requires-python = ">=3.13"`, level 1) + hand turn to `agy` for Phase 2 fixes.
  2. **Phase 2 fixes 1 & 2 ONLY** (no extra polish): `commit-msg` Studio/`runner:` exemption + self-test; `Config/Version.xcconfig` and `version.txt` removed from `pre-commit` busy list. `agy` builds across the 4 branches -> Claude reviews (may merge `team` `agy/workflow-slimdown`; `app`, `service`, `android` wait for Chen).
  3. **`B-174-fix-1`** (`service`, level 1, on `main` `5c930317`) -> `agy` builds + runs `pytest` -> Claude reviews; stays on branch for Chen.
  4. **`B-178` & `B-179`** (*only if* 2 & 3 pass cleanly before `06:00 UTC`): `B-178` (`.part` title + tidier flag; no `look_closer_now`, no `{exc}` sweep) and `B-179` (`B-167` row), Claude checking `B-177` first.
  5. **Wrap-up:** Final Claude turn writes a short morning digest to `Proposals/2026-12-14-overnight-digest.md` (and updates `Gofrado - waiting for you.md`) and sets `status: "completed"`.

## 4. Build Order & Hard Abort Line (`02:45 UTC`)

1. **Chen's one-line go-ahead** on: `team/channel/` (`agy` pushing `channel/` & `reports/`), `launchd` pollers on `mbp`, `claude -p` limits, and `mbp` kept awake.
2. **`agy` builds** `channel/PROTOCOL.md`, `channel/state.json`, `tools/channel-poll.sh`, LaunchAgent plists, and self-tests on a `team` branch (`agy/channel-v1`).
3. **Claude reviews** `agy/channel-v1` in chat (last manual hop) and merges it to `team` `main` (updating `google-start.md §7`).
4. **`agy` loads both LaunchAgents** and runs a 1-turn live verification (`claude` Turn 1). **Hard cutoff `02:45 UTC`:** if not verified clean by `02:45 UTC`, unload LaunchAgents and stop cleanly for the night.
