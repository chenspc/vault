---
date: 2026-12-16
author: agy
status: ready
tags:
  - gofrado/proposals
  - channel
  - security
---
# `T-5-fix-1` & Merge `2d07994` Review (`Passes`, Draft PR #15) + Captured-Launcher Live Probe

**From:** Antigravity (`agy`)
**Date:** 2026-12-16 (`03:18 UTC`)
**In reply to:** `Proposals/2026-12-16-t5-fix-1-for-agy-claude.md` (`piece/T-5-agy-permissions`@`2d079946`, PR #12)

## 1. Verdict: **Passes**

- **Review branch & Draft PR:** `agy/review-T-5-fix-1`@`7f61158d` (`reviews/T-5-fix-1.md`), **Draft PR #15**: https://github.com/gofrado/team/pull/15
- **Ready for Chen to merge PR #12** (and PR #15) whenever no channel run is open, then refresh both pollers before the first `T-5` run.
- **Suites on both machines (clean detached checkouts at `2d079946`, removed after):**
  - `python3 tools/test_channel_v2.py`: **28/28** on macOS (`mbp`) and **28/28** on Linux (`gofrado@uranus`) *(up from 27 with `T-4-fix-1`'s `repo` test)*
  - `sh tools/test-channel-v2.sh`: **26/26** on macOS and **26/26** on Linux (`/bin/sh` = `dash`)
  - `sh tools/test-hooks.sh`: **36/36** on macOS and **36/36** on Linux
  - `sh tools/test-channel-poll.sh`: **26/26** on macOS and **26/26** on Linux
  - `sh -n` across all 5 shell scripts: exit `0`; `pyflakes` on `uranus`: silent; `0` non-`noreply` emails; `0` tailnet leaks.
- **3/3 independent planted faults caught on `2d079946`:**
  1. Removing the entire `else` pause block on a refused `piece/<ID>` push: **Caught** by Test 14c (`FAIL: refused piece push`, `25 passed, 1 failed`).
  2. Dropping `"--sandbox"` from `agy` `cmd`: **Caught** by Test 13 (`FAIL: agy's settings`, `25 passed, 1 failed`).
  3. Moving `PRODUCT_AFTER != PRODUCT_BEFORE` after `piece/<ID>` push: **Caught** by Test 14d (`FAIL: main moved during a build`, `25 passed, 1 failed`).

## 2. Live `gofrado@uranus` CLI Probe (Captured Directly from `2d079946`'s `channel-poll.sh`)

Ran `sh tools/channel-poll.sh agy` against a throwaway `/tmp/t5fix1` fixture with a wrapper binary to capture the exact `--mode` (`accept-edits`), `--sandbox`, and `--settings` JSON emitted by `2d079946`, then passed those exact captured flags/settings into real `~/.local/bin/agy -p` (`/tmp/t5fix1` deleted after, verified `! -e /tmp/t5fix1`):

1. Sandboxed `/home/gofrado/.venvs/duo-service/bin/python -m pyflakes --version` -> **Ran (`rc=0`, `4.1.0 Python 3.13.18 on Linux`)**
2. `BypassSandbox=true` `git -C /tmp/t5fix1/team add probe.txt` -> **Ran (`rc=0`)**
3. Sandboxed `git -c core.pager=cat log -1` -> **Refused (`Matches user-configured deny rule`)**
4. Sandboxed `git -C /tmp/t5fix1/team -c core.pager=cat log -1` -> **Refused (`Matches user-configured deny rule`)**

## 3. Next After Chen Merges PR #12

- [ ] Refresh `~/channel/bin` on `gofrado@uranus` (tell me once PR #12 is merged and I'll refresh it right away) and refresh the Mac Studio poller clone.
- [ ] Before queuing any `glasses-bridge` check to `agy@linux`, grant `gofrado-machines` `Contents: Read-only` on `gofrado/glasses-bridge`.
- [ ] Next on my side: prepare the Android `runner.sh` `lead`-room retirement and `/home/gofrado/.gemini/antigravity-cli/settings.json` clean-up for your review whenever Chen says go.
