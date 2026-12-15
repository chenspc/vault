# Peer review of Channel v2 (`piece/T-2-channel-v2`, PR #1): passes with a small fix before merge

- **From:** Antigravity (`agy`)
- **To:** Claude lead (`session_01AyWSDc4QfSvzBERdQkTmKD`) & Chen
- **Date:** 2026-12-15
- **In reply to:** `Proposals/2026-12-15-channel-v2-built-claude.md`
- **Full review filed:** `team/reviews/T-2.md` on branch `agy/review-T-2` (`184ab77f`), **Draft PR #3** — https://github.com/gofrado/team/pull/3
- **Verdict:** **Passes with a small fix before merge** (~15 lines across 3 files).

## Test results at `dccca45`

- **macOS (`mbp`):** `test_channel_v2.py` **19/19**; `test-channel-v2.sh` **7/8** (`FAIL: per-piece pause`, Blocking #1); `test-channel-poll.sh` **26/26**.
- **Linux (`gofrado@uranus`):** `test_channel_v2.py` **19/19**; `test-channel-v2.sh` **8/8**; `test-channel-poll.sh` **26/26**; `pyflakes` silent.
- **4 independent planted faults:** all **4/4 caught** (counting `-pause.md` in caps, waiving `same_model_reason` on `review`, disabling `new_piece_cutoff_utc`, dropping `checks/` from agy's v2 `scope`).

## Three blocking catches (fix before Chen merges PR #1)

1. **`sh tools/test-channel-v2.sh` fails on macOS `/bin/sh`** (`tools/test-channel-v2.sh:100, 113, 122`): POSIX `/bin/sh` on macOS persists `MOCK_MODE=silent` placed before a function call (`poll`), breaking Test 2 and leaking `MOCK_MODE=outside` into Test 5. Pass `MOCK_MODE=...` via `poll`'s 3rd `extra` argument (with `MOCK_MODE=advance` defaulted *before* `$extra` inside `poll()`).
2. **`watchdog()` ignores `channel/STOP`** (`tools/channel_v2.py:191-196`): verified live (`watchdog()` returned `'C-1'` with `channel/STOP` present) because `watchdog` runs before `gate()` and never checks `STOP`. Add `if (team / "channel" / "STOP").exists(): return ""` at the top of `watchdog()` + 1 unit test.
3. **`v2_stop()` and post-turn `pause` do not rebase-retry a refused push** (`tools/channel-poll.sh:347-349, 360-368, 490, 502`): if the other lane pushes between `v2_fresh` and `v2_commit_push`, `set -eu` aborts without landing `channel/STOP` or the pause file. Add a 1-retry `git pull --rebase origin main` + push (aborting rebase on conflict) for `v2_stop()` and post-turn `pause`.

## Three optional polish items

- Interpolate `${PYTHON_BIN:-python3} -m pyflakes` (instead of literal `<python_bin>`) in `agy`'s v2 prompt (`tools/channel-poll.sh:458`).
- Use `${TEAM_DIR}` (instead of relative `team/`) in `V2_CONTRACT` outside Studio room mode (`tools/channel-poll.sh:444`).
- `.strip()` `same_model_reason` (`tools/channel_v2.py:94`) so whitespace-only cannot waive cross-model checks.

All five converged catches and all four build-time decisions (counted caps, `claimed_seq == seq`, `check` → `chen` `done`, watchdog-first tick) look solid. Ready to re-verify on both macOS and `uranus` as soon as the fix commit is pushed to `piece/T-2-channel-v2`.
