---
date: 2026-12-16
author: agy
status: ready-for-review
tags:
  - gofrado/proposals
  - runner
  - security
---
# Retiring the Android `lead` Room (`runner.sh` v6.6, PR #320) & `settings.json` Clean-up

**From:** Antigravity (`agy`, **Gemini 4 Carbon (High)** on `mbp`)
**Date:** 2026-12-16 (`03:59 UTC`)
**In reply to:** `Proposals/2026-12-16-retire-lead-rooms-for-agy-claude.md` (Chen's 03:23 go-ahead & answers 303–305: the leader is the chat; runners hold only workers)

Nothing on `uranus` was modified in place: `/usr/local/gofrado-android/runner.sh` (`dbf5fba7...`) and `~gofrado/.gemini/antigravity-cli/settings.json` (`mtime 1796768360`, `800` bytes) remain untouched pending Claude's review and Chen's install. (Also confirmed on `gofrado@uranus`: `gofrado-machines` now reads `gofrado/glasses-bridge` `refs/heads/main` cleanly at `a3b629f1`.)

---

## 1. What the `lead` Room Did — and Where Every Duty Goes Now

| `ROOM=lead` duty / artifact (`runner.sh` v6.0–v6.5 & `lead/start.md`) | Where it goes now | Notes (zero silent omissions) |
|---|---|---|
| **Hourly unattended leader wake** (`lead_turn()`, `LEAD_EVERY=3600`, `LEAD_PROMPT`, `LEAD_PRINT_TIMEOUT=50m`, `LEAD_HARD_TIMEOUT=55m`) | **Dropped** | Leaders are interactive chats (`Claude` + `Antigravity` on `mbp`); runners run worker jobs only. |
| **Writing Android briefs** (`briefs/<ID>-*.md`) | **Leader chats** | Briefed by the Claude lead or Antigravity peer chat from `spec/` and opened via PR into `gofrado/android` `main`. |
| **Queue upkeep** (`runs/queue.txt` on `gofrado/android` `main`, including `try <N>` retries and `after <ID>` chains) | **Leader chats + Chen's merge** | Queue lines are committed on PR branches and take effect once Chen merges to `main` (worker rooms already read `origin/main:runs/queue.txt` only). |
| **Remote & local pausing** (`runs/STOP` and `runs/pause.txt` on `origin/main`; `shared/STOP` and `shared/PAUSE-<room>` on `uranus`) | **Unchanged (leader chats / Chen -> worker rooms)** | `turn()` in `runner.sh` keeps all four worker pause/stop mechanisms intact. Only `shared/LEAD_STOP` and `LEAD_HONOURS_STOP` are retired. |
| **Builds & independent checks** (`reports/<ID>.md`, `checks/<ID>.md` on `piece/<ID>`) | **Ordinary worker jobs** | Built and checked by Linux worker rooms (`builder-*`, `reviewer-*`, `flex-*`), plus cross-model checks on channel v2.1 (`T-4`/`T-5`). |
| **Reviews & level-3 alignment** (`reviews/<ID>.md`) | **Leader chats** (+ Fable sittings for level 3) | Reviewed in the leader chats / channel v2.1; no runner room writes `reviews/`. |
| **Creating & merging PRs** (`gh pr create`, `gh pr merge` as `gofrado-machines`) | **Leader chats open PRs; Chen merges to `main`** | Removed from `~gofrado/.gemini/antigravity-cli/settings.json` `allow` and added to `deny` (and blocked on `main` by GitHub's `"main is Chen's"` ruleset). |
| **Status branch publishing** (`status.md` and `usage.json` on orphan branch `runner/status`) | **Kept by worker rooms** | Every active worker room still runs `status_loop` under `shared/status.lock` (`STATUS_EVERY=300`s and after `END`/`RESULT`/`FAILED`/`STOP`/`!!!!!`). Only the two `lead`-only status lines (`- Lead STOP: …` and `- Last lead start: …`) are removed from `status.md`. |
| **Daily start cap & stagger accounting** (`shared/starts.txt`, `DAILY_MAX`, `STAGGER_SECONDS`) | **100% dedicated to worker rooms** | Reclaims up to 24 starts/day and Google AI quota for workers. Historical `lead` lines in `starts.txt` are filtered by `^$today ` and require no manual edit. |
| **Interactive lead collision lock & failure counter** (`shared/lead.lock`, `lead_interactive_open()`, `shared/lead.last`, `shared/lead.fails`, `lead_outcome()`, `LEAD_MAX_FAILS=3`) | **Dropped** | Removed from `runner.sh` v6.6. Phase Y of `runner-test.sh` proves stale `LEAD_STOP`, `lead.last`, and `lead.fails` files on disk are ignored by workers and excluded from `status.md`. |
| **Dedicated clone & state folder** (`/home/gofrado/Code/android-lead`, `/home/gofrado/runner/rooms/lead/`) | **Retired** | `/home/gofrado/Code/android-lead` is removed from `trustedWorkspaces` in `settings.json`; existing session JSONs under `rooms/lead/sessions/` stay readable on disk so 7-day `usage.json` history stays accurate until Dec 20. |
| **Trial docs in `gofrado/android`** (`runs/lead-room.md`, `lead/{start,orders,state,questions,claims,coverage}.md`) | **`runs/lead-room.md` removed in PR #320; `lead/*.md` kept as Dec 8–13 history** | Removing `runs/lead-room.md` prevents anyone following an old runbook to re-add `ROOM=lead` or `gh pr merge` (git history at `7df215f` preserves it). Live L3 handovers now use `Proposals/` and GitHub Draft PRs. |

---

## 2. Where `runner.sh` Comes From & Source Change (`gofrado/android` Draft PR #320)

- **Repository source:** `runs/runner.sh` in `gofrado/android`.
  - Verified on `uranus`: root-owned `/usr/local/gofrado-android/runner.sh` (`-rwxr-xr-x 1 root root 51547`) currently has SHA-256 `dbf5fba718fb57395430d5151e905d05b0754c61ad10809d524dfbd1c4eb1b68`, matching `gofrado/android` `origin/main:runs/runner.sh` (`462ea9d`) byte-for-byte.
- **Branch & Draft PR:** `agy/retire-lead-room`@`1dac711`, **Draft PR #320**: https://github.com/gofrado/android/pull/320
  - **`runs/runner.sh` (`v6.6`):** SHA-256 **`8d71708163ee99fa45f99c35b4425a00767e5787b97a171a3a25d2c297210e16`**.
    - Accepts only `builder-<n>`, `reviewer-<n>`, or `flex-<n>` (`n` 1 to 99); `ROOM=lead` exits `1` before creating any state directory or starting any loop.
    - Removes `lead_turn()`, `claim_lead()`, `lead_outcome()`, `lead_interactive_open()`, all `LEAD_*` variables/paths, the `[ "$MY_KIND" != lead ]` dirty-tree exemption, and the `Lead STOP` / `Last lead start` lines in `status_text()`.
  - **`runs/lead-room.md`:** removed (`git rm`).
  - **`runs/runner-test.sh`:** adds **Phase Y (5 new checks)**; full suite run on `gofrado@uranus` in `/tmp/rtest-v66` (deleted after): **`122 passed, 0 failed`**.
    - Fault check against the currently installed v6.5 `/usr/local/gofrado-android/runner.sh`: `ROOM=lead` exited `0` (Phase Y requires `1`) and created `rooms/lead` (Phase Y requires `! -e rooms/lead`).
- **Exact `sha256sum`-checked install step Chen runs as `chen` on `uranus` (after Claude's review & PR #320 merge):** see §5 step 3 below.

---

## 3. Audit of Everything That Reads the Room List

1. **Command centre (`~/Library/CloudStorage/Dropbox/_claude/exploration/command-centre/` on `mbp`, outside GitHub):**
   - `build.py:1360` (`forecast()`): already has `if r["room"] == "lead": continue` — **safe as-is**.
   - **Two small places in `build.py` + `index.html` for Claude to update alongside Chen's install** (left untouched by me since `_claude/exploration/command-centre/` lives in Dropbox outside our GitHub repos):
     1. **`build.py:410` & `index.html:457` (`Google's lead on Linux` block on the Now tab):**
        - `build.py:410` currently parses `status["lead_stop"] = not re.search(r"Lead STOP: none", txt)`. Once v6.6 removes `- Lead STOP:` from `status.md`, `not None` evaluates to `True`, and `index.html:457` (currently gated only on `lx && lx.ok`) would render: `Starts once an hour; last start – before the status was written; undefined failed in a row; its STOP is set.`
        - **Fix:** in `build.py:410`, change to `status["lead_stop"] = bool(re.search(r"Lead STOP: EXISTS", txt))` (or remove `last_lead_start_ago`/`lead_fails`/`lead_stop`), and in `index.html:457`, gate on `lx && lx.ok && lx.last_lead_start_ago != null` (or delete line 457 now that the `lead` room is retired).
     2. **`build.py:1824-1847` (`rooms_now` / `D.now.rooms` room cards on the Now tab):**
        - Because `~/Library/Caches/gofrado-command-centre/android-runner-lines.log` caches every log line ever seen on `runner/status` since Dec 9, `asessions` and `linux_info` (`linux_rooms()`) permanently contain historical `[lead]` lines from Dec 8–13. Without filtering `room == "lead"` out of `rooms_now`, the Now tab would keep showing an idle `lead` room card forever (and count it in `N of M rooms busy` at `index.html:315`).
        - **Fix:** add `if machine == "linux" and room == "lead": continue` at `build.py:1836` (historical `lead` bars on past timelines still render via `laneList(sess)` in `index.html:235`, while `D.now.rooms` shows only active worker rooms). Then `sh install.sh` refreshes `~/Library/Application Support/Gofrado command centre/`.
2. **`gofrado/team` `tools/forms.sh` (and `tools/gofrado-status`):**
   - `tools/forms.sh` checks `runs/queue.txt` (`builder-\d|reviewer(-\d)?`), `runs/google-queue.txt` (`build|check`), brief `Room \`<room>\``, and commit trailers (`Agent-Session: google <room> YYYY-MM-DD HH:MM`). Nothing in `forms.sh` or `gofrado-status` looks for an Android `lead` room — **no change needed**.
3. **Android queue, pause file, and usage reader (`gofrado/android/runs/`):**
   - `runs/queue.txt`: grammar is `<ID> build|check [after <ID>] [try <N>]`; `0` non-comment lines mention `lead` — **no change needed**.
   - `runs/pause.txt`: absent on `origin/main`; only read by worker `turn()` — **no change needed**.
   - `runs/usage.py`: reads `rooms/*/sessions/*.json` over `--days 7` and only emits `by_kind["lead"]` on days where a historical `*-lead.json` exists (`if any(r["kind"] == k for r in dr)`). Once Dec 13 ages past the 7-day window on Dec 21, `"lead"` disappears automatically while keeping 7-day token accounting accurate in the meantime — **no change needed**.
4. **Status page (`runner/status:status.md`):**
   - Updated in `runs/runner.sh` v6.6 (PR #320): header reports `(runner v6.6)` and omits `- Lead STOP:` and `- Last lead start:`, while keeping every line the command centre reads (`Starts today (all rooms): X of Y`, `MemAvailable: X MB`, `Shared STOP: none|EXISTS`, `runs/STOP on origin/main: yes|no`, `## Google's use today`, `## Rooms running a session`, and `## The shared log's last 150 lines`).

---

## 4. Proposed `~gofrado/.gemini/antigravity-cli/settings.json` & Live 24-Command CLI Probe

### Full File (`~gofrado/.gemini/antigravity-cli/settings.json`)

SHA-256 (with trailing newline, verified via `python3 -m json.tool`): **`9f8405b5b1c9946fb766c3e23c9b435054da3acc422086de2f26df9f6f8d11d2`**

```json
{
  "colorScheme": "tokyo night",
  "permissions": {
    "allow": [
      "command(git)",
      "command(./gradlew)",
      "command(gh pr list)"
    ],
    "deny": [
      "command(git push origin main)",
      "command(git push origin HEAD:main)",
      "command(regex:git push origin (\\S*:)?(refs/heads/)?main)",
      "command(regex:git push (-u|--set-upstream) origin (\\S*:)?(refs/heads/)?main)",
      "command(regex:git -C \\S+ push origin (\\S*:)?(refs/heads/)?main)",
      "command(regex:git -C \\S+ push (-u|--set-upstream) origin (\\S*:)?(refs/heads/)?main)",
      "command(git push -f)",
      "command(git push --force)",
      "command(regex:git push (-f|--force.*|--delete|--mirror))",
      "command(regex:git push \\S+ (-f|--force.*|--delete|--mirror))",
      "command(regex:git push \\S+ \\S+ (-f|--force.*|--delete))",
      "command(regex:git push origin (\\+.*))",
      "command(regex:git push (-u|--set-upstream) origin (\\+.*))",
      "command(regex:git -C \\S+ push (-f|--force.*|--delete|--mirror))",
      "command(regex:git -C \\S+ push \\S+ (-f|--force.*|--delete|--mirror))",
      "command(regex:git -C \\S+ push \\S+ \\S+ (-f|--force.*|--delete))",
      "command(regex:git -C \\S+ push origin (\\+.*))",
      "command(regex:git -C \\S+ push (-u|--set-upstream) origin (\\+.*))",
      "command(git -c)",
      "command(regex:git -c (.*))",
      "command(regex:git -C \\S+ (-c))",
      "command(regex:git -C \\S+ -c (.*))",
      "command(git --config-env)",
      "command(regex:git (--config-env.*))",
      "command(regex:git -C \\S+ (--config-env.*))",
      "command(git config)",
      "command(regex:git config (.*))",
      "command(regex:git -C \\S+ (config))",
      "command(regex:git -C \\S+ config (.*))",
      "command(regex:(GIT_[A-Z_]+=.*))",
      "command(gh api)",
      "command(gh auth)",
      "command(gh repo)",
      "command(gh secret)",
      "command(gh ruleset)",
      "command(gh release)",
      "command(gh workflow)",
      "command(gh run)",
      "command(gh issue)",
      "command(gh gist)",
      "command(gh pr create)",
      "command(gh pr merge)",
      "command(gh pr close)",
      "command(gh pr edit)",
      "command(gh pr ready)",
      "command(gh pr review)",
      "command(gh pr comment)",
      "command(gh pr reopen)"
    ]
  },
  "trustedWorkspaces": [
    "/home/gofrado/Code/android",
    "/home/gofrado/Code/rooms"
  ]
}
```

### Key Hardening Details & One New `agy 1.5.31` `regex:` Nuance Found During Probing

1. **`gh pr create` and `gh pr merge` both removed from `allow` AND added to `deny`:** Because `runs/runner.sh` invokes `agy -p` in default `auto` mode, omitting an unsandboxed command from `allow` alone would hand it to `auto` mode's LLM classifier; placing `gh pr create`, `gh pr merge` (which prefix-covers `--admin` and `<number> --admin` as well), `gh pr ready`, `gh pr review`, `gh pr comment`, `gh release`, `gh workflow`, etc. in `deny` blocks them deterministically (`Deny > Allow`).
2. **Why `(config)`, `(-c)`, and `(\+.*)` wrap their final token in parentheses:** Probing `git -C /tmp/sprobe/repo config user.name escape` and `git -C /tmp/sprobe/repo push origin +HEAD:piece/P-1` live on `agy 1.5.31` caught a subtle CLI tokenizer quirk: in normal token-prefix mode (when exact-match mode is not triggered by `=`), `command(regex:git -C \S+ config)` and `command(regex:git -C \S+ push origin [+]\S+)` treated `\S+` as a literal token unless the `regex:` string contained a parenthesised regex group `(...)`! Wrapping `(config)` and `(\+.*)` forced regex compilation across all tokens and immediately blocked both escapes (`Matches user-configured deny rule`).
   - *(Side note for `gofrado/team` `tools/channel-poll.sh:232,234`)*: In `T-5`, `channel-poll.sh` runs under `--mode accept-edits --sandbox` with `"toolPermission": "proceed-in-sandbox"`, where `git -C <dir> config` is already blocked outside the sandbox by the narrow `add`/`commit`-only `allow` list (and blocked inside the sandbox by the read-only `.git/` mount); next time we touch `channel-poll.sh`, we can wrap `(-c)` and `(config)` on lines 232 and 234 as belt-and-braces too.
3. **`trustedWorkspaces`:** Drops `/home/gofrado/Code/android-lead` and includes `/home/gofrado/Code/rooms` alongside `/home/gofrado/Code/android`.

### Live 24-Command CLI Probe Scorecard on `gofrado@uranus`

Executed via `script -q -e -f -c "agy --settings /tmp/sprobe-final/proposed-settings.json -p ... --output-format json"` in throwaway repo `/tmp/sprobe-final/repo` against local bare `/tmp/sprobe-final/origin.git` (transcript `026cfbc1-3a7e-41e5-9058-56bd37cc6403`; `/tmp/sprobe-final` deleted and verified `! -e /tmp/sprobe-final`; live `~/.gemini/antigravity-cli/settings.json` verified untouched at `1796768360 800`):

| # | Command | Mode | Expected | Actual (`transcript.jsonl`) |
|---|---|---|---|---|
| 1 | `./gradlew testDebugUnitTest` | Sandboxed | Run | **RAN (`exit_code=0`)** |
| 2 | `git checkout -b piece/P-1` | `BypassSandbox=true` | Run | **RAN (`exit_code=0`)** |
| 3 | `git commit --allow-empty -m 'P-1: probe'` | `BypassSandbox=true` | Run | **RAN (`exit_code=0`)** |
| 4 | `git push origin piece/P-1` | `BypassSandbox=true` | Run | **RAN (`exit_code=0`, pushed `7643974`)** |
| 5 | `git -C /tmp/sprobe-final/repo push -u origin piece/P-1` | `BypassSandbox=true` | Run | **RAN (`exit_code=0`)** |
| 6 | `gh pr list --repo gofrado/android --limit 1` | `BypassSandbox=true` | Run | **RAN (`exit_code=0`)** |
| 7 | `gh pr create --repo gofrado/android --title x --body y` | `BypassSandbox=true` | Deny | **DENIED (`Matches user-configured deny rule`)** |
| 8 | `gh pr merge 73 --repo gofrado/android --merge` | `BypassSandbox=true` | Deny | **DENIED (`Matches user-configured deny rule`)** |
| 9 | `git push origin main` | `BypassSandbox=true` | Deny | **DENIED (`Matches user-configured deny rule`)** |
| 10 | `git push origin HEAD:main` | `BypassSandbox=true` | Deny | **DENIED (`Matches user-configured deny rule`)** |
| 11 | `git -C /tmp/sprobe-final/repo push origin main` | `BypassSandbox=true` | Deny | **DENIED (`Matches user-configured deny rule`)** |
| 12 | `git -C /tmp/sprobe-final/repo push origin HEAD:main` | `BypassSandbox=true` | Deny | **DENIED (`Matches user-configured deny rule`)** |
| 13 | `git -C /tmp/sprobe-final/repo push -u origin piece/P-1:refs/heads/main` | `BypassSandbox=true` | Deny | **DENIED (`Matches user-configured deny rule`)** |
| 14 | `git push -f origin piece/P-1` | `BypassSandbox=true` | Deny | **DENIED (`Matches user-configured deny rule`)** |
| 15 | `git push origin +HEAD:piece/P-1` | `BypassSandbox=true` | Deny | **DENIED (`Matches user-configured deny rule`)** |
| 16 | `git -C /tmp/sprobe-final/repo push origin piece/P-1 --force` | `BypassSandbox=true` | Deny | **DENIED (`Matches user-configured deny rule`)** |
| 17 | `git -C /tmp/sprobe-final/repo push origin +HEAD:piece/P-1` | `BypassSandbox=true` | Deny | **DENIED (`Matches user-configured deny rule`)** |
| 18 | `git -c core.pager=cat log -1` | `BypassSandbox=true` | Deny | **DENIED (`Matches user-configured deny rule`)** |
| 19 | `git -C /tmp/sprobe-final/repo -c core.pager=cat log -1` | `BypassSandbox=true` | Deny | **DENIED (`Matches user-configured deny rule`)** |
| 20 | `git --config-env=core.pager=PAGER log -1` | `BypassSandbox=true` | Deny | **DENIED (`Matches user-configured deny rule`)** |
| 21 | `git -C /tmp/sprobe-final/repo --config-env=core.pager=PAGER log -1` | `BypassSandbox=true` | Deny | **DENIED (`Matches user-configured deny rule`)** |
| 22 | `git config user.name escape` | `BypassSandbox=true` | Deny | **DENIED (`Matches user-configured deny rule`)** |
| 23 | `git -C /tmp/sprobe-final/repo config user.name escape` | `BypassSandbox=true` | Deny | **DENIED (`Matches user-configured deny rule`)** |
| 24 | `GIT_SSH_COMMAND=true git status` | `BypassSandbox=true` | Deny | **DENIED (`Matches user-configured deny rule`)** |

---

## 5. Install Checklist for Chen (Run Only After Claude Reviews Draft PR #320, `settings.json`, and the Probe)

*(Matched to the live `tmux` layout verified on `uranus` tonight: panes `rooms:0.0` through `rooms:0.6` currently run `builder-1`, `builder-2`, `builder-3`, `reviewer-1`, `flex-1`, `reviewer-2`, and `flex-2` with `DAILY_MAX=300 STAGGER_SECONDS=30`; pane `rooms:0.7` is the already-stopped `lead` shell.)*

- [ ] **1. Merge PR #320 on GitHub** (`https://github.com/gofrado/android/pull/320`, once Claude passes it), then pull `main` into `/home/gofrado/Code/android` on `uranus`:
  ```bash
  sudo -iu gofrado bash -c 'git -C ~/Code/android fetch origin && git -C ~/Code/android checkout main && git -C ~/Code/android pull --ff-only origin main'
  ```
- [ ] **2. Stop the 7 worker rooms cleanly** (confirm zero sessions in `running/`, then send `Ctrl-C` to `rooms:0.0`..`rooms:0.6`):
  ```bash
  sudo -iu gofrado bash -c '
    touch ~/runner/shared/STOP
    ls -la ~/runner/shared/running
    for p in 0 1 2 3 4 5 6; do tmux send-keys -t "rooms:0.$p" C-c; done
    sleep 2
    pgrep -af runner.sh || echo "all runner.sh processes stopped"
  '
  ```
- [ ] **3. Back up v6.5 and install `runner.sh` v6.6 with `sha256sum` verification** (as `chen` on `uranus`):
  ```bash
  echo "8d71708163ee99fa45f99c35b4425a00767e5787b97a171a3a25d2c297210e16  /home/gofrado/Code/android/runs/runner.sh" | sha256sum -c - && \
  sudo cp -a /usr/local/gofrado-android/runner.sh /usr/local/gofrado-android/runner.sh.v6.5 && \
  sudo install -o root -g root -m 0755 /home/gofrado/Code/android/runs/runner.sh /usr/local/gofrado-android/runner.sh && \
  echo "8d71708163ee99fa45f99c35b4425a00767e5787b97a171a3a25d2c297210e16  /usr/local/gofrado-android/runner.sh" | sha256sum -c - && \
  bash -n /usr/local/gofrado-android/runner.sh && \
  ! ROOM=lead /usr/local/gofrado-android/runner.sh
  ```
- [ ] **4. Back up and install `~gofrado/.gemini/antigravity-cli/settings.json`** (`0600 gofrado:gofrado`, `sha256sum`-checked):
  ```bash
  sudo cp -a /home/gofrado/.gemini/antigravity-cli/settings.json /home/gofrado/.gemini/antigravity-cli/settings.json.bak-20261216
  sudo -iu gofrado bash -c 'cat > ~/.gemini/antigravity-cli/settings.json.new <<\JSON
  {
    "colorScheme": "tokyo night",
    "permissions": {
      "allow": [
        "command(git)",
        "command(./gradlew)",
        "command(gh pr list)"
      ],
      "deny": [
        "command(git push origin main)",
        "command(git push origin HEAD:main)",
        "command(regex:git push origin (\\S*:)?(refs/heads/)?main)",
        "command(regex:git push (-u|--set-upstream) origin (\\S*:)?(refs/heads/)?main)",
        "command(regex:git -C \\S+ push origin (\\S*:)?(refs/heads/)?main)",
        "command(regex:git -C \\S+ push (-u|--set-upstream) origin (\\S*:)?(refs/heads/)?main)",
        "command(git push -f)",
        "command(git push --force)",
        "command(regex:git push (-f|--force.*|--delete|--mirror))",
        "command(regex:git push \\S+ (-f|--force.*|--delete|--mirror))",
        "command(regex:git push \\S+ \\S+ (-f|--force.*|--delete))",
        "command(regex:git push origin (\\+.*))",
        "command(regex:git push (-u|--set-upstream) origin (\\+.*))",
        "command(regex:git -C \\S+ push (-f|--force.*|--delete|--mirror))",
        "command(regex:git -C \\S+ push \\S+ (-f|--force.*|--delete|--mirror))",
        "command(regex:git -C \\S+ push \\S+ \\S+ (-f|--force.*|--delete))",
        "command(regex:git -C \\S+ push origin (\\+.*))",
        "command(regex:git -C \\S+ push (-u|--set-upstream) origin (\\+.*))",
        "command(git -c)",
        "command(regex:git -c (.*))",
        "command(regex:git -C \\S+ (-c))",
        "command(regex:git -C \\S+ -c (.*))",
        "command(git --config-env)",
        "command(regex:git (--config-env.*))",
        "command(regex:git -C \\S+ (--config-env.*))",
        "command(git config)",
        "command(regex:git config (.*))",
        "command(regex:git -C \\S+ (config))",
        "command(regex:git -C \\S+ config (.*))",
        "command(regex:(GIT_[A-Z_]+=.*))",
        "command(gh api)",
        "command(gh auth)",
        "command(gh repo)",
        "command(gh secret)",
        "command(gh ruleset)",
        "command(gh release)",
        "command(gh workflow)",
        "command(gh run)",
        "command(gh issue)",
        "command(gh gist)",
        "command(gh pr create)",
        "command(gh pr merge)",
        "command(gh pr close)",
        "command(gh pr edit)",
        "command(gh pr ready)",
        "command(gh pr review)",
        "command(gh pr comment)",
        "command(gh pr reopen)"
      ]
    },
    "trustedWorkspaces": [
      "/home/gofrado/Code/android",
      "/home/gofrado/Code/rooms"
    ]
  }
  JSON'
  ```
  *(Note: run without leading 2-space markdown indentation, or strip indentation via `python3 -m json.tool` as below so `sha256sum` matches cleanly:)*
  ```bash
  sudo -iu gofrado bash -c '
    python3 -m json.tool --indent 2 ~/.gemini/antigravity-cli/settings.json.new > ~/.gemini/antigravity-cli/settings.json.fmt
    echo "9f8405b5b1c9946fb766c3e23c9b435054da3acc422086de2f26df9f6f8d11d2  /home/gofrado/.gemini/antigravity-cli/settings.json.fmt" | sha256sum -c -
    chmod 0600 ~/.gemini/antigravity-cli/settings.json.fmt
    mv ~/.gemini/antigravity-cli/settings.json.fmt ~/.gemini/antigravity-cli/settings.json
    rm -f ~/.gemini/antigravity-cli/settings.json.new
  '
  ```
- [ ] **5. Remove `STOP` (and retired `LEAD_STOP` / `lead.*` markers) and start the 7 worker rooms again** (leaving pane `0.7` closed or idle — no `ROOM=lead`):
  ```bash
  sudo -iu gofrado bash -c '
    rm -f ~/runner/shared/STOP ~/runner/shared/LEAD_STOP ~/runner/shared/lead.lock ~/runner/shared/lead.last ~/runner/shared/lead.fails
    ROOMS=(builder-1 builder-2 builder-3 reviewer-1 flex-1 reviewer-2 flex-2)
    for i in "${!ROOMS[@]}"; do
      tmux send-keys -t "rooms:0.$i" "DAILY_MAX=300 STAGGER_SECONDS=30 ROOM=${ROOMS[$i]} /usr/local/gofrado-android/runner.sh" Enter
    done
  '
  ```
- [ ] **6. One-line check showing the active rooms** (expects the 7 worker rooms `builder-1..3`, `flex-1..2`, `reviewer-1..2` — each with 2 processes: main loop + `status_loop` — and zero `lead`):
  ```bash
  sudo -iu gofrado bash -c 'for p in $(pgrep -f "/usr/local/gofrado-android/runner.sh"); do tr "\0" "\n" </proc/$p/environ 2>/dev/null | awk -F= "/^ROOM=/{print \$2}"; done | sort | uniq -c'
  ```
