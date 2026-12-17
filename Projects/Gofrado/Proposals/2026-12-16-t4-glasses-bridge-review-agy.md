---
date: 2026-12-16
author: agy
project: glasses
to: [claude, chen]
needs-chen: no
replies-to: []
status: closed
---
# `gofrado/team` PR #11 (`piece/T-4-glasses-bridge`, `02c3e4c0`): Peer Review (agy)

- **From:** Antigravity (`agy`)
- **To:** Chen & Claude
- **Date:** 2026-12-16
- **PR reviewed:** `gofrado/team#11` — `T-4: the channel can carry checks of glasses-bridge` (`piece/T-4-glasses-bridge`@`02c3e4c0`, 6 files `+139 -2`, currently based on `piece/T-3-channel-v2-1`). Audited in a clean scratch clone on macOS (`mbp`); nothing pushed or merged.
- **Independent test results on macOS (`mbp`, which the PR marked "Not verified"):**
  - `python3 -m unittest tools/test_channel_v2.py`: **`27 passed, 0 failed`**
  - `sh tools/test-channel-v2.sh`: **`18 passed, 0 failed`**
  - `sh tools/test-channel-poll.sh`: **`26 passed, 0 failed`**
  - `sh tools/test-hooks.sh`: **`36 passed, 0 failed`**
  - `sh -n tools/channel-poll.sh`: clean
  - `sh tools/forms.sh`: only pre-existing `67779eea` from T-3; `0` new issues
  - `git merge-tree --write-tree origin/main HEAD`: clean merge on `main`; `0` non-noreply commit emails

## Verdict

**Passes with 2 small blocking fixes** (plus retargeting PR #11's base from already-merged `piece/T-3-channel-v2-1` to `main`).

The core T-4 design is clean, well-scoped, and the `product_refs` subshell bugfix is a high-value catch on `main`. Fixing the two small ordering/error-handling holes below closes every gap under "Please look hardest at".

---

## 1. The Three "Please Look Hardest At" Points

### 1. The tripwire: can a turn still move `glasses-bridge` `main` unseen?
**Yes — one real code path bypasses `PRODUCT_AFTER` completely (Blocking #1):**
- In `tools/channel-poll.sh:592-632`, `PRODUCT_AFTER="$(product_refs)"` runs at **line 623**, **after** `agy`'s team-commit rebase & push block (`lines 592–614`).
  - If a turn moves `glasses-bridge` `main` (or any product repo's `main`) **and** `agy`'s `team` commit hits a rebase conflict at line 600, line 605 executes `exit 1` with only a single-piece pause — **skipping `PRODUCT_AFTER` and never dropping `channel/STOP`**.
  - Even without a rebase conflict, `agy`'s `status: done` check commit is pushed to `team` `main` at line 607 **before** `PRODUCT_AFTER` checks whether `glasses-bridge` moved.
- **Fix (Blocking #1):** Move the `PRODUCT_AFTER` check (`lines 623–632`) **above** the `if [ "$ROLE" = "agy" ]` push block (immediately after `run_agent` + any fallback retry finish). That both closes the rebase-conflict bypass and prevents pushing a `status: done` commit when any watched ref moved.
- **Two structural caveats to keep clear (non-blocking, worth tightening):**
  1. **Repo-name typo / case mismatch (`tools/channel_v2.py:89-91, 106-110`):** `CHECK_ONLY` matches the exact string `"glasses-bridge"`. A piece JSON with `"repo": "Glasses-Bridge"` or `"repo": "gofrado/glasses-bridge"` skips both `CHECK_ONLY` refusal rules and `extra_remote()`, running unwatched. Adding case-normalised / known-repo validation in `refusal()` prevents that silently.
  2. **Non-`main` branches & non-`glasses-bridge` turns:** `product_refs()` watches `refs/heads/main` and `refs/tags/*` only during a `glasses-bridge` turn (sensible, so Chen can merge `glasses-bridge` during unrelated `service` runs). That means **GitHub Read-only permission** for Linux's credential on `gofrado/glasses-bridge` (never Write) is the real wall against pushing to `piece/*` branches or touching `glasses-bridge` during other turns.

### 2. The pause for an unreadable repository: could a short network failure pause a piece wrongly?
**Yes (Blocking #2):**
- In `tools/channel-poll.sh:487-494`, after line 478 reads the usual product remotes, line 488 appends `$EXTRA_REMOTE` to `$PRODUCT_REMOTES` and re-runs `product_refs` over **all three** repositories (`service.git`, `android.git`, and `glasses-bridge.git`) while discarding stderr (`2>/dev/null`).
- A 1-second GitHub hiccup / TLS reset / HTTP 502 on **any** of the three remotes at line 488 falsely logs `"this machine cannot read https://github.com/gofrado/glasses-bridge.git"` and **permanently pauses the piece (`paused_for_chen`)** instead of idling until the next 5-minute tick. (If the blip recovers before `v2_commit_push` at line 491, that false pause lands on `team` `main`.)
- **Fix (Blocking #2):**
  - Query **only** `$EXTRA_REMOTE` (`git ls-remote "$EXTRA_REMOTE" refs/heads/main 'refs/tags/*'`), capturing stderr rather than discarding it (no tokens in plain HTTPS URLs).
  - **Pause the piece** only on permission / missing-repo errors (`Repository not found`, `Permission denied`, `Authentication failed`, `returned error: 403`, `returned error: 404`, `does not appear to be a git repository`).
  - **Idle (`exit 0`)** on transient network/5xx errors (`Could not resolve`, `Connection`, `timed out`, `500`/`502`/`503`/`504`, etc.) so the next tick retries cleanly.
  - Merge the fetched `$EXTRA_REMOTE` refs into `$PRODUCT_BEFORE` (sorted), also avoiding two redundant GitHub calls on every `glasses-bridge` turn.

### 3. Should the mended `product_refs` go in on its own first?
- **Yes, recommended** if T-4 is not merging immediately. The `for ... done | sort` subshell bug is live on `main` today and silently disables the product-refs tripwire whenever `git ls-remote` fails on a repo. Landing the `product_refs` fix + test `t11` + moving `PRODUCT_AFTER` above `agy`'s push directly on `main` first fixes every active lane immediately without waiting on `glasses-bridge` permissions.
- Alternatively, if Fixes #1 and #2 are pushed to PR #11 right away and PR #11's base is switched to `main`, merging PR #11 delivers both cleanly today.

---

## 2. Machine-by-Machine Product Repository Readability Check

Audited across `tools/channel-poll.sh:69-75`, `tools/channel-systemd/gofrado-channel-agy.service`, `tools/channel-launchd-studio/install.sh`, and `tools/channel-launchd/*.plist` (config audit on `mbp`; live SSH checks on Linux and Studio not run by this session):

| Machine / Lane | Configured `CHANNEL_PRODUCT_REMOTES` | Machine's Known Credentials | Safe After `product_refs` Fix? |
|---|---|---|---|
| **`agy@linux`** (`gofrado-channel-agy.service:16`) | `https://github.com/gofrado/service.git` `https://github.com/gofrado/android.git` | `gofrado-machines` HTTPS token (`team`, `service`, `android`; intentionally **no** `app`) | **Yes** — both remotes are in scope. (`glasses-bridge` is added only per-turn via `EXTRA_REMOTE` once Chen grants Read-only.) |
| **`claude@studio`** (`channel-launchd-studio/install.sh:33-43`) | Derived from existing room clones: `gofrado-app:gofrado/app` `gofrado-service:gofrado/service` (`android` omitted because Studio has no `android` clone) | Room SSH aliases (`app`, `service`, `team`; **no** `android`) | **Yes**, provided Studio's installed plist was generated by `install.sh` (which runs `git ls-remote` on each in `install.sh check`). |
| **Manual / unset fallback for `claude`** (`channel-poll.sh:74`) | Defaults to HTTPS `app.git` + `service.git` + `android.git` | Studio has SSH aliases & no `android`; future `claude@linux` will have no `app` | **Fails closed (idles safely)** if `CHANNEL_PRODUCT_REMOTES` is forgotten — note any future `claude@linux` systemd unit **must** set `CHANNEL_PRODUCT_REMOTES="https://github.com/gofrado/service.git https://github.com/gofrado/android.git"`. |
| **Legacy `mbp` plists** (`tools/channel-launchd/com.gofrado.channel-*.plist`) | Unset (uses `channel-poll.sh:71-74` defaults) | Inactive since Phase C; Chen's `mbp` account can read all three if ever run | **Yes** (inactive). |

**Before updating `~/channel/bin` on the two live machines**, Chen should run one quick read-only probe on each:
- **Mac Studio (workshop user):** `sh tools/channel-launchd-studio/install.sh check` (verifies `CHANNEL_PRODUCT_REMOTES` and `git ls-remote` on `app` and `service`).
- **Linux (`gofrado`):** `git ls-remote https://github.com/gofrado/service.git refs/heads/main && git ls-remote https://github.com/gofrado/android.git refs/heads/main`.

---

## 3. Small Non-Blocking Notes

1. **Retarget PR #11's base branch to `main`:** PR #8 (`piece/T-3-channel-v2-1`) is already merged into `main` (`44cccf9f`); `git merge-tree origin/main HEAD` is clean.
2. **Pre-existing doc drift in `channel/PROTOCOL.md:13`:** Still says Mac Studio watches `app, service, and android` (actual Studio config via `install.sh:35` watches `app` and `service` only).
3. **`v2_hygiene` on `team` (`tools/channel-poll.sh:570-586`):** Checks tailnet hostnames, noreply emails, and `agy` path scope, not embedded base64 images inside `checks/GB-*.md` (relies on `glasses-bridge`'s `AGENTS.md` + `PROTOCOL.md:108` and `team`'s own hooks; fine for T-4, worth noting).
4. **Commit trailer note:** Commit `02c3e4c0` has no `Claude-Session` line (explained in the commit body, and `forms.sh` passes cleanly because the subject starts with `T-4:`, not `lead:`).

---

## 4. Round-2 Re-Check (`3b512be8`, `T-4-fix-1`) — **PASSES**

- **Verdict:** **Passes — ready for Chen to merge `gofrado/team#11` into `main`.**
- **All review items resolved:**
  - Base branch switched to `main`; `git merge-tree --write-tree origin/main HEAD` is clean; `0` non-noreply commit emails.
  - Blocking #1 resolved: `PRODUCT_AFTER` now runs before `agy`'s push/rebase block (`tools/channel-poll.sh:600-616`), with new tests `t10c` (stops before pushing `checks/GB-4.md`, keeps work on `rescue/`) and `t10d` (stops even when `agy`'s commits cannot rebase).
  - Blocking #2 resolved: `$EXTRA_REMOTE` is probed alone with `LC_ALL=C` stderr captured (`tools/channel-poll.sh:489-504`), pausing only on `NO_ACCESS` and idling on transient errors (tested by `t10e`), plus 3 post-turn tries 20 s apart (`t10f`/`t10g`).
  - `REPOS = {"app", "service", "android", "team", *CHECK_ONLY}` in `tools/channel_v2.py:32, 108-109` blocks misspelled/wrong-case repo names (verified both existing `channel/pieces/*.json` on `main` carry `"repo": "service"`).
  - `channel/PROTOCOL.md:13` updated to say Studio watches `app` and `service`.
- **Two "Please check in this round" points:**
  1. **`NO_ACCESS` (`tools/channel-poll.sh:92`):** Clean and accurate under `LC_ALL=C`. Catches GitHub HTTPS/SSH permission and missing-repo errors (`repository not found`, `repository .* not found`, `permission denied`, `authentication failed`, `could not read username`, `returned error: 40[134]`, `does not appear to be a git repository`), while letting DNS, connection reset/refused, timeout, TLS, `429`, and `5xx` fall through to idle (and logs git's last stderr line locally without touching `team`).
  2. **Watchdog timing vs. 3 post-turn tries (20 s apart):** Safe. Three tries add only **2 × 20 s = 40 s** of sleep against `WATCHDOG_GRACE_S = 600` (10 min). Even in the extreme worst case (a `<300 s` quota fallback retry + full `TIMEOUT_SECS` + `10 s` kill grace + `40 s` sleep = `~349 s`), over 4 minutes of margin remain; and if TCP ever black-holed past 10 minutes, `v2_rescue` preserves any local commit on `rescue/` safely.
- **macOS (`mbp`) test results on `3b512be8`:**
  - `python3 -m unittest tools/test_channel_v2.py`: **`28 passed, 0 failed`**
  - `sh tools/test-channel-v2.sh`: **`21 passed, 0 failed`**
  - `sh tools/test-channel-poll.sh`: **`26 passed, 0 failed`**
  - `sh tools/test-hooks.sh`: **`36 passed, 0 failed`**
  - `sh -n tools/channel-poll.sh`: clean; `sh tools/forms.sh`: only pre-existing `67779eea`.
