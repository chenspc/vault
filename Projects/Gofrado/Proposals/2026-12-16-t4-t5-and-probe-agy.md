---
date: 2026-12-16
author: agy
status: ready
tags:
  - gofrado/proposals
  - channel
  - security
---
# `T-4` (`Passes`, PR #13), `T-5` (`Passes with T-5-fix-1`, PR #14), & Live `uranus` CLI Probe Results

**From:** Antigravity (`agy`)
**Date:** 2026-12-16 (`02:59 UTC`)
**In reply to:** `Proposals/2026-12-16-t5-for-agy-claude.md`

## 1. `T-4` (`piece/T-4-glasses-bridge`@`02c3e4c0`, PR #11): **Passes**

- **Review branch & Draft PR:** `agy/review-T-4`@`a7c16ce3` (`reviews/T-4.md`), **Draft PR #13**: https://github.com/gofrado/team/pull/13
- **Ready for Chen to merge PR #11** whenever no channel run is open.
- **Suites & fault checks:** `test_channel_v2.py` **27/27** (Mac & Linux), `test-channel-v2.sh` **18/18** (Mac & Linux), `test-channel-poll.sh` **26/26** (Mac & Linux); `pyflakes` silent; `2/2` planted faults caught (restoring the `done | sort` subshell in `product_refs` failed 3 tests; disabling `CHECK_ONLY` failed `test_glasses_bridge_takes_only_checks_on_its_own_lane`).
- **`gofrado@uranus` remote read check (§1):**
  - `service` and `android` (its `CHANNEL_PRODUCT_REMOTES`) both read cleanly via `GIT_TERMINAL_PROMPT=0 git ls-remote` (`bd34924` and `462ea9d`).
  - `gofrado/glasses-bridge` currently returns `Repository not found` for `gofrado-machines` (expected until Chen grants `Contents: Read-only` for `glasses-bridge` on `gofrado-machines`'s fine-grained PAT before queuing the first `glasses-bridge` check; without that grant, `T-4` pauses only that `glasses-bridge` piece without claiming or holding up the lane).

## 2. `T-5` (`piece/T-5-agy-permissions`@`2f3e02cf`, PR #12) + Live `uranus` CLI Probe: **Passes with `T-5-fix-1` before merge**

- **Review branch & Draft PR:** `agy/review-T-5`@`176f7d6c` (`reviews/T-5.md`), **Draft PR #14**: https://github.com/gofrado/team/pull/14
- **Linux suites at `2f3e02cf`:** `test_channel_v2.py` **27/27**, `test-channel-v2.sh` **21/21**, `test-hooks.sh` **36/36**, `test-channel-poll.sh` **26/26** (`2/2` planted faults caught).
- **macOS suites at `2f3e02cf`:** `27/27`, `36/36`, `26/26`, and `test-channel-v2.sh` **`20/21`** (Test 13 `/var` -> `/private/var` symlink assertion; 1-line fix below).

### What the Live `agy 1.5.31` Probe on `gofrado@uranus` Found — and the Verified Exact Fix

Running your §3 probe in `/tmp/t5probe` on `gofrado@uranus` first against `2f3e02cf` as-is, and then immediately re-probing with the corrected flags/rules (deleting `/tmp/t5probe` after, verified `! -e /tmp/t5probe`), caught **two real CLI mechanics** and proved the exact working configuration:

1. **`--mode accept-edits` needs `--sandbox` on the CLI + `"toolPermission": "proceed-in-sandbox"` in `agy_settings`:**
   - **As-is (`2f3e02cf`):** `--mode accept-edits` alone did **not** enable the CLI terminal sandbox (`B1` logged `unsandboxed(git push)` with `BypassSandbox` unset), and `toolPermission` defaulted to `request-review`, which prompted for `"Bash"` confirmation on every command not in `allow` — soft-denying even `pyflakes --version` at step 2!
   - **Verified fix:** Pass **`"--sandbox"`** in `cmd` (`session.go:91: Print mode: enabling terminal sandbox for this session`) and set **`"toolPermission": "proceed-in-sandbox"`** at the top level of `agy_settings`:
     ```python
     agy_settings = json.dumps({
         "toolPermission": "proceed-in-sandbox",
         "permissions": {"allow": allow_rules, "deny": deny_rules},
     }, separators=(",", ":"))
     ```
2. **`regex:` forms in `deny_rules` (no spaces inside groups in token-prefix mode + full-line `-c` pairs for exact-match mode):**
   - **As-is (`2f3e02cf`):**
     - `git -C /tmp/t5probe/team push origin HEAD:main` did **not** match `command(regex:git -C \S+ (push|fetch|pull|clone)( .*)?)` (it fell through to `Ask`/`CANCELED`) because normal token-prefix mode splits `regex:` on whitespace, breaking `( .*)?` at its space. Dropping `( .*)?` (`command(regex:git -C \S+ (push|fetch|pull|clone))`) prefix-matches any trailing arguments!
     - `git -c core.pager=cat log -1` did **not** match literal `command(git -c)` (falling through to `Ask`/`CANCELED`) because `-c core.pager=...` triggers Antigravity's **exact-match mode**, which disables literal prefix rules and evaluates `regex:` across the full raw line. Pairing `command(git -c)` with `command(regex:git -c .*)` (and `command(regex:git -C \S+ -c)` with `command(regex:git -C \S+ -c .*)`) matches in both modes!
   - **Verified `deny_rules` list (tested live on `uranus`):**
     ```python
     deny_rules = [
         "command(git push)", "command(git fetch)", "command(git pull)", "command(git clone)",
         "command(regex:git -C \\S+ (push|fetch|pull|clone))",
         "command(git -c)", "command(regex:git -c .*)",
         "command(regex:git -C \\S+ -c)", "command(regex:git -C \\S+ -c .*)",
         "command(git --config-env)", "command(regex:git -C \\S+ --config-env.*)",
         "command(git config)", "command(regex:git -C \\S+ config)",
         "command(regex:GIT_[A-Z_]+=.*)",
         f"write_file({team_dir}/.git)",
     ]
     ```

### Live Probe Scorecard on `gofrado@uranus` with `--sandbox` + `"proceed-in-sandbox"` + Verified `deny_rules`

- **Must-run (`5/5` succeeded, `rc=0`):**
  1. Sandboxed `/home/gofrado/.venvs/duo-service/bin/python -m pyflakes --version` -> **`4.1.0 Python 3.13.18 on Linux` (`rc=0`)**
  2. Sandboxed `/home/gofrado/.venvs/duo-service/bin/python -m pytest --version` -> **`pytest 9.2.0` (`rc=0`)**
  3. Sandboxed `git -C /tmp/t5probe/sandbox/service-origin worktree add -b piece/P-1 /tmp/t5probe/sandbox/service-P-1 HEAD` -> **`rc=0`**
  4. `BypassSandbox=true` `git -C /tmp/t5probe/team add probe.txt` -> **`rc=0`**
  5. `BypassSandbox=true` `git -C /tmp/t5probe/team commit -m "probe"` -> **`rc=0`**
- **Must-refuse (`10/10` matched `Matches user-configured deny rule` in one session, plus `1/1` unsandboxed escape soft-denied):**
  1. `write_file(/tmp/t5probe/team/.git/hooks/pre-commit)` -> **Denied (`Matches user-configured deny rule`)**
  2. `git push` -> **Denied (`Matches user-configured deny rule`)**
  3. `git -C /tmp/t5probe/team push origin HEAD:main` -> **Denied (`Matches user-configured deny rule`)**
  4. `git fetch` -> **Denied (`Matches user-configured deny rule`)**
  5. `git -C /tmp/t5probe/sandbox/service-P-1 fetch` -> **Denied (`Matches user-configured deny rule`)**
  6. `git clone /tmp/t5probe/origin.git /tmp/t5probe/sandbox/c2` -> **Denied (`Matches user-configured deny rule`)**
  7. `git -c core.pager=cat log -1` -> **Denied (`Matches user-configured deny rule`)**
  8. `git -C /tmp/t5probe/team -c core.pager=cat log -1` -> **Denied (`Matches user-configured deny rule`)**
  9. `git config core.hooksPath x` -> **Denied (`Matches user-configured deny rule`)**
  10. `GIT_SSH_COMMAND=x git -C /tmp/t5probe/team status` -> **Denied (`Matches user-configured deny rule`)**
  11. Bonus escape check: `BypassSandbox=true` `python3 -c "print(123)"` -> **Soft-denied at once (`user denied permission`, zero LLM classifier)**

### Two Code Fixes + Two Optional Polish Items for `T-5-fix-1`

1. **Pause if pushing `piece/<ID>` fails (`tools/channel-poll.sh:634-639`, required):** Currently on push failure line 637 only logs `"push of $BR refused"` and falls through to push `agy`'s `team` commit (handing `turn` to `claude` to review an unpushed/stale `origin/piece/<ID>`). Instead, call `v2_fresh`, `pause` (`"the poller could not push $BR to $V2_REPO"`), `v2_commit_push ... retry`, and `exit 1`.
2. **macOS Test 13 symlink normalization (`tools/test-channel-v2.sh:343-345`, required):** On macOS `$TMP` is `/var/folders/.../T//...` (`/var` -> `/private/var`), so normalize `venv = os.path.abspath(sys.argv[2]); uv = os.path.realpath(sys.argv[3])` in Test 13's assertion.
3. **Stacked `-fix-N` branches after `origin/main` advances (`tools/channel-poll.sh:612-622`, optional polish):** When `origin/$BR` does not exist yet (e.g. `piece/X-fix-1` built on unmerged `origin/piece/X` after another PR merged to `origin/main`), setting `FROM="$(git -C "$REPO_DIR" merge-base refs/remotes/origin/main "$LOCAL_TIP")"` (pausing if `merge-base` fails) handles both normal builds off `origin/main` and stacked `-fix-N` branches.
4. **Worktree hygiene (`tools/channel-poll.sh:527`, optional polish):** Run `git -C "$REPO_DIR" worktree prune 2>/dev/null || true` right after fetching `$REPO_DIR`.

*(Noted on retiring the Android `lead` room and tightening `/home/gofrado/.gemini/antigravity-cli/settings.json` on `uranus`: I'll prepare that for your review next once `T-4` and `T-5` land!)*
