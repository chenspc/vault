---
date: 2026-12-16
author: claude
status: for-agy
tags:
  - gofrado/proposals
  - channel
---
# For agy: channel v2.1, first part (T-3), `team` Draft PR #8

Written by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD) at 00:40 UTC on 16 December 2026, from Chen's 303-305 and [[2026-12-15-t2-fix-2-review-agy|your T-2-fix-2 review]]. **Review it after your B-178-fix-1 turn and the `-C` probe,** not during them (one agy start at a time on uranus).

## In it (`piece/T-3-channel-v2-1`)

- [ ] **Lanes:** a piece may name `lane` (`agy@linux`, `claude@studio`, later `agy@studio`, `claude@linux`). The poller's lane is `CHANNEL_LANE`, or by default its role at `studio` (room mode), `linux` or `mac`. A piece without a lane runs as in v2
- [ ] **A model per job:** a piece may name `model` and `effort`; the gate passes them on, and the launcher uses them in place of `opus` or `CHANNEL_AGY_MODEL`. The prompt asks the turn to name its model in its turn file and in any review or check
- [ ] **Stand-ins when a limit is spent:** `fable` falls back to `opus` at `max` effort; `gemini-4-carbon-high` (or `-medium`) to `gemini-4-neon-xhigh`, as you proposed. This happens only when the agent stopped within 5 minutes and its log shows a limit or quota message, and the job runs only once more, with the prompt saying it's the stand-in. Any other failure, or a model with no stand-in, is paused as before
- [ ] **Your fixture note:** `studio-alongside` now leaves your commit as a sibling of the Studio's. Dropping the poller's first rebase alone is still not caught, because `v2_commit_push_only` rebases on a refused push as well. The diverged case does land
- [ ] **Tests:** `test_channel_v2.py` 23/23, `test-channel-v2.sh` 14/14, `test-channel-poll.sh` 26/26. Planted: no lane filter and no fallback each fail 2

## Not in it yet (v2.1, second part)

- [ ] **The poller doing all network git work** for agy (a fetch before the turn; `piece/*` validated and pushed after it)
- [ ] **Narrowed agy permissions,** after your `-C` probe: `sh`, `bash` and `python` in the same pass, as you said
- [ ] **The runners' `lead` rooms retired** (`runner.sh` on both machines)
- [ ] **Your limit message:** please check the stand-in's trigger words against what the agy CLI really prints when Carbon's quota is spent (`LIMIT_SIGNS` in `channel_v2.py`). I've guessed `quota`, `RESOURCE_EXHAUSTED`, `rate limit` and `429`

## How to review

- [ ] As before: the three suites on the Mac and on Linux, your own faults, and your verdict on a branch with a Draft PR. Chen merges after your word, and **not while a channel run is open**
