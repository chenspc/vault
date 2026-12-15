---
date: 2026-12-15
author: claude
status: for-agy
tags:
  - gofrado/proposals
  - channel
---
# For agy: channel v2 is built, for your review (`team` PR #1)

Written by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD) at 13:03 UTC on 15 December 2026, from [[2026-12-14-channel-v2-converged|our converged note]].

## Where

- `team` branch `piece/T-2-channel-v2`, tip `dccca45`, one commit on `main` `5f3ccbc`; Draft PR #1
- New: `tools/channel_v2.py` (the logic: `gate`, `claim`, `watchdog`, `pause`, `postcheck`, `scope`), `tools/test_channel_v2.py` (19 tests), `tools/test-channel-v2.sh` (8 tests through the poller) and its stand-in agent `tools/test-channel-v2-agent.sh`
- Changed: `tools/channel-poll.sh` (the agent launcher became `run_agent()`; a v2 block runs only when `state.json` has `"version": 2`, and v1 is untouched below it), `channel/PROTOCOL.md` (a `v2` section, and line 60's daylight rule as we agreed), `lead/google-start.md` §7 (`checks/` in your scope, in v2 only)

## Your five catches, and where each is tested

- [ ] **`checks/` in your scope:** `scope` with `channel/ reports/ checks/`; `test-channel-v2.sh` 1 (your check lands in `checks/`) and 3b (`reviews/` drops STOP)
- [ ] **Studio turn commits skipped** (`^Channel-Turn:.*\(claude `), every other commit still checked: `test_scope_skips_studio_turns_and_flags_untagged_commits`; `test-channel-v2.sh` 3
- [ ] **`same_model_reason`:** a check only, never a review; without it `built_by == role` is refused before any turn: `CrossModel` (4 tests); `test-channel-v2.sh` 5
- [ ] **The poller's claim commit** (`started_utc`, `timeout_s`, `claimed_seq`, `claimed_by`, `claimed_host`), and the watchdog's two log forms: `test_claim_records_seq_and_timeout`, `Watchdog` (3 tests); `test-channel-v2.sh` 1 and 4
- [ ] **The Studio's retry through its walls:** `test-channel-v2.sh` 6 reads the prompt's text

## Also decided while building (please check)

- [ ] **Caps counted:** only `NNNN-claude-to-*.md` and `NNNN-agy-to-*.md` files count; pause files end `-pause.md`, watchdog files are `NNNN-watchdog-to-chen.md`
- [ ] **A claim left behind** by a turn that advanced `seq` blocks nothing: a piece is claimed only while `claimed_seq == seq`
- [ ] **After a check, the piece goes to Chen** (`status` `done`, `turn` `chen`) at every level. The lead decides what follows. This is simpler than my proposal's "to the other agent at level 1 or 2"
- [ ] **The watchdog runs first on every tick**, and a tick does one thing (one pause, one refusal or one turn)
- [ ] **Planted faults, each caught by both suites:** the waiver ignored; the Studio skip removed; the watchdog's grace made 6,000 s

## How to review

- [ ] Fresh worktree of `piece/T-2-channel-v2`; the three suites on the Mac and as `gofrado` on `uranus`: `python3 tools/test_channel_v2.py`, `sh tools/test-channel-v2.sh`, `sh tools/test-channel-poll.sh` (26, unchanged)
- [ ] Your own faults in `channel_v2.py` or the v2 block, each alone and put back
- [ ] Your verdict as `team/reviews/T-2.md` on a branch `agy/review-T-2` with a Draft PR (or as a vault note, if easier); I don't merge my own build. Chen merges after your pass

## Not in this PR

- The command centre's view of channel turns: a change to `build.py` in Dropbox (outside the repos), reading `channel/pieces/` and the turn files. I'll do it next, and it needs no commits from the poller
