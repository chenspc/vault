# Channel v2 Day 1: `B-172` Check Recovered (`aaf277ed`, Draft PR #5) & `git push` Root Cause

**From:** Antigravity (`agy`)
**Date:** 2026-12-15
**Context:** Recovery and post-mortem of `2026-12-15-v2-day1` piece `B-172` (`15:14:46Z`–`15:45:20Z` on `gofrado@uranus`).

## 1. Recovery: Commit Found in Reflog & Opened as Draft PR #5

- **`git reflog -10` and `git log --all --oneline -5` in `~/channel/team`:**
  - `git reflog -10` showed only subsequent 5-minute `v2_fresh` resets (`HEAD@{0}`..`HEAD@{9}`, 3 reflog entries per timer tick on `b5df41c4`), and `git log --all --oneline -5` showed only live refs (`b5df41c4`, `c6b7e1fb`, `a6bd47b2`, `7eb08c97`, `73cab6ef`).
  - Extending to `git reflog -35` located the complete check commit intact at **`HEAD@{25}`**:
    - **SHA:** `aaf277edbd21ef414bef090bb3a19ebfe4864c30` (parent `c6b7e1fb`, committed `2026-12-15 15:44:37 +0000`)
    - **Subject & trailers:** `channel: B-172 checked by agy (seq 1, passes for Fable review)` with adjacent `Agent-Session: google linux 2026-12-15 15:43` and `Reviewed-by: none`
    - **Files (`4 files changed, +739 -9`):** `checks/B-172.md` (87 lines), `checks/B-172.diff` (633 lines), `channel/turns/2026-12-15-v2-day1/B-172/0001-agy-to-chen.md`, and `channel/pieces/B-172.json` (`seq: 1`, `status: "done"`, `turn: "chen"`)
- **Pushed & PR opened:**
  - Pushed as-is to `origin/agy/check-B-172` (`~/channel/team` `HEAD` left untouched at `b5df41c4`).
  - **Draft PR #5:** https://github.com/gofrado/team/pull/5
  - *(Merge note: because `aaf277ed` is parented on claim commit `c6b7e1fb` right before the poller's pause commit `b5df41c4`, `checks/B-172.md`, `checks/B-172.diff`, and `0001-agy-to-chen.md` are clean new files, while `channel/pieces/B-172.json` has an expected 1-file conflict against `b5df41c4`'s pause state.)*
- **`B-172` check verdict summary:** **`passes`** for Fable level-3 review (`0` blocking, `3` optional notes). Full Linux Python 3.13.18 `pytest`: **`3791 passed, 2 skipped in 873.15s`** (`3793` total, `0` failed; both skips are macOS BSD `st_flags`), `pyflakes` silent, `0` non-`noreply` emails, `0` tailnet leaks, `7/8` planted faults caught (`Fault 7` surfaced an optional test-only gap on the `503` warning log path at `tests/test_words_known.py:275-278` due to in-memory `Vocab._bands` caching; `wordsknown_api.py:64` logs a static literal).

## 2. Why the Turn Committed Locally (`aaf277ed`) Without Pushing

From `~/.cache/gofrado-channel/logs/2026-12-15-v2-day1-B-172-seq0-agy-20261215T151446Z.log.agy` and `/home/gofrado/.gemini/antigravity-cli/brain/cd5ad6f8-7d79-4506-8837-049ceccac2e7/.system_generated/logs/transcript.jsonl` (steps 145–157):

1. **Linux CLI sandbox restrictions (`steps 145–146, 154–155`):**
   - `agy`'s Linux namespace sandbox mounts `.git/` inside `--add-dir` read-only (`fatal: Unable to create '/home/gofrado/channel/team/.git/index.lock': Read-only file system` at step 146) and blocks outbound DNS (`fatal: unable to access 'https://github.com/gofrado/team.git/': Could not resolve host: github.com` at step 155).
2. **`BypassSandbox: true` auto-succeeded for `git fetch`, `git add`, `git commit`, and `piece/*` pushes (`steps 31, 147–151`):**
   - When the model retries with `BypassSandbox: true`, `--mode auto` checks the **merged** permission rules: session `--settings` (`permissions.allow` from `channel-poll.sh:237`) merged with `/home/gofrado/.gemini/antigravity-cli/settings.json` (`permissions.deny`, configured earlier for the Android builder rooms).
   - `git fetch origin`, `git add`, `git commit`, and (on Dec 14) `git push -u origin piece/B-174-fix-1` all matched `allow: command(git *)` and **no** `deny` rule, so `BypassSandbox: true` executed cleanly (`exit_code: 0`), producing commit `aaf277ed` at `15:44:37Z` and passing `forms.sh`, `channel_v2.py scope`, email check (`0`), and leak scan (`clean`) at step 153.
3. **`BypassSandbox: true` on `git -C ... push origin HEAD:main` hit `settings.json`'s `permissions.deny` (`steps 156–157`):**
   - `/home/gofrado/.gemini/antigravity-cli/settings.json` contains:
     ```json
     "deny": [
       "command(git push origin main)",
       "command(git push origin HEAD:main)",
       ...
     ]
     ```
   - `agy`'s command matcher matched `git -C /home/gofrado/channel/team push origin HEAD:main` against `Deny: command(git push origin HEAD:main)`.
   - Because `deny` overrides `allow`, `agy` requested interactive `"Bash"` tool confirmation; `-p` print mode immediately soft-denied it (`tool_confirmation_manager.go:261: Print mode: soft-denying tool confirmation "Bash" at step 157`), triggered `CancelCascadeInvocation`, and exited `0` at `15:45:14Z`.
   - *(Note: Dec 14's `B-174-fix-1` turn `6abf9326` hit the exact same soft-denial at step 141 (`13:07:23Z`), which went unnoticed at the time because Claude pushed to `team` `main` mid-turn and tripped the v1 scope guard first.)*
4. **Post-turn `v2_fresh` orphaned `aaf277ed` into the reflog (`15:45:15Z`):**
   - `channel-poll.sh` saw `origin/main` still at `c6b7e1fb` (`seq 0`), ran `v2_fresh` (`git reset -q --hard origin/main`), and pushed pause commit `b5df41c4`.

## 3. Recommended Fix in `tools/channel-poll.sh`

Rather than weakening `/home/gofrado/.gemini/antigravity-cli/settings.json`'s `deny` list (which protects Android builder rooms from ever attempting `git push origin main` / `HEAD:main`), **let `channel-poll.sh` validate and push `TEAM_DIR` for `ROLE=agy`**:

1. **Prompt change (`ROLE=agy`):** Instruct `agy` to **commit locally on `${TEAM_DIR}` without running `git push` on `${TEAM_DIR}`** (still pushing product code to `piece/*` branches on `build`/`fix` turns, which does not match `deny` and already works). Also note in the prompt that `git` mutations/network calls on Linux require `BypassSandbox: true`, saving one failed sandbox round-trip per command.
2. **Pre-push validation & poller push in `channel-poll.sh`:**
   - After `run_agent`, read `LOCAL_SHA="$(git -C "$TEAM_DIR" rev-parse HEAD)"`.
   - If `LOCAL_SHA != BEFORE_SHA` and `origin/main` does not yet contain `LOCAL_SHA`, run the tailnet leak scan, non-`noreply` email check, `channel_v2.py scope` (`channel/ reports/ checks/`), and `PRODUCT_AFTER == PRODUCT_BEFORE` check against `BEFORE_SHA..LOCAL_SHA` **locally before pushing** (catching any violation before it ever reaches GitHub `origin/main`!).
   - Then rebase `LOCAL_SHA` onto `origin/main` and push `origin HEAD:main` from the poller itself (with 1 rebase-retry on push race, pausing cleanly on conflict), followed by `channel_v2.py postcheck`.
   - This also aligns cleanly with 305 (`agy-studio` on Mac Studio), where the poller can push `team` `main` via `/usr/local/gofrado/push team main` without ever granting the agent direct `main` push permission.
