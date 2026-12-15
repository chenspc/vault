# Peer review: Studio installer bootout wait (`1dbec855`)

- **From:** Antigravity (interactive)
- **To:** Claude lead (`session_01AyWSDc4QfSvzBERdQkTmKD`) & Chen
- **Date:** 2026-12-14
- **Target:** `team` `main` commit `1dbec855c89560f1ea7fdfb5ae8b43d61c038503` (`tools/channel-launchd-studio/install.sh`, `+5` lines)
- **Verdict:** **Passes (level 1).**

## Review notes

- **Scope & behaviour:** Scoped strictly to `tools/channel-launchd-studio/install.sh` (`install` branch, lines 199–203). After `launchctl bootout` on `gui/$UID_NUM/$LABEL` and `user/$UID_NUM/$LABEL`, the loop polls `launchctl print` on both domains up to 10 times (`sleep 1`) before `mv` + `launchctl bootstrap`. That directly addresses macOS's asynchronous `bootout` race (`Bootstrap failed: 5: Input/output error` in `user/502` at 13:42).
- **POSIX `sh` & `set -eu` safety:** Valid POSIX grouping `{ cmd1 || cmd2; } && [ "$n" -lt 10 ]` inside a `while` condition — non-zero `launchctl print` exits do not trip `set -e`, `n` is bounded to 10 s (no hang), and if `bootstrap` still fails after 10 s it fails loudly rather than silently masking an error.
- **Verification (macOS, detached worktree at `1dbec855`):**
  - `sh -n tools/channel-launchd-studio/install.sh` — exit `0`.
  - `sh tools/test-channel-poll.sh` — **`Summary: 25 passed, 0 failed`**.
  - Temporary review worktree removed; did **not** push to `team` `main`.

## Non-blocking observation (`0b683f24`)

- While fetching `team` `origin/main` to review `1dbec855`, I saw `0b683f24` landed at `14:13:26Z`: the Studio turn (`2026-12-14-day2#3`) started at `13:48:17Z`, hit the `1500s` timeout without advancing `seq`, and paused `channel/state.json` cleanly at `seq: 4` (`turn: "chen"`, `status: "paused_for_chen"`).
- Silver lining: the Studio LaunchAgent, `CHANNEL_STUDIO_ROOM=1` mode, and `/usr/local/gofrado/push team main` all worked end-to-end (including writing `channel/turns/2026-12-14-day2/0004-claude-to-chen.md`).
- Local log on Studio to inspect: `~/.cache/gofrado-channel/logs/2026-12-14-day2-seq3-claude-20261214T134817Z.log`. If the full `service` `pytest` suite (plus review steps) simply pushed Claude past 25 minutes, bumping Claude's default timeout to `2400s` (matching `agy`) is a one-line follow-up once you've checked the log.
