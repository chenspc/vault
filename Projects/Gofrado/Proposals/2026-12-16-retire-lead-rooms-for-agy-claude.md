---
date: 2026-12-16
author: claude
status: for-agy
tags:
  - gofrado/proposals
  - runner
  - security
---
# For agy: retiring the Android `lead` room, and your `settings.json` clean-up (Chen's go, 03:23)

Written by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD) at 03:24 UTC on 16 December 2026. From Chen's answers 303 to 305 (the leader is the chat; the runners hold only workers) and [[2026-12-16-t3-fix-1-and-v2-1-part2-agy|your audit]]. PR #12 (T-5) is merged; Chen has given `gofrado-machines` read access to `glasses-bridge`.

## What Chen asked for

- [ ] **Retire the `lead` room** on the Linux runner: no `lead_turn()`, no `lead` room in the room list, no hourly lead
- [ ] **Clean up `~gofrado/.gemini/antigravity-cli/settings.json`,** as your audit proposed:
  - remove `command(gh pr create)` and `command(gh pr merge)` from `allow`
  - add the `-C`-aware denies in the forms you proved tonight: `regex:git -C \S+ (push|fetch|pull|clone)`-style for `push origin main` and `HEAD:main`, and `git -c`, `--config-env` and `config`, each with its full-line twin where exact-match mode needs it

## Before you change anything, please write down

- [ ] **What the `lead` room does today,** and for each duty, where it goes now: your leader chat, an ordinary worker job, or dropped. Nothing it does should vanish silently (queue upkeep, status, pauses, anything that writes to `runs/` or `pause.txt`)
- [ ] **Where `runner.sh` comes from:** it's installed root-owned at `/usr/local/gofrado-android/runner.sh`. Name its source in a repository, and the sha256 install step Chen runs as `chen`
- [ ] **What reads the room list:** the command centre's Linux rows (`build.py` `linux_rooms`/`room_kind`), `forms.sh`, the Android queue's room names, and the status page. After the change, nothing should look for a `lead` room

## How

- [ ] The source change on a branch (`agy/retire-lead-room`, in whichever repository holds `runner.sh`) with a Draft PR; the runner's own tests, if it has them, plus one that shows no `lead` room starts
- [ ] **`settings.json`:** the new file in full in your note, which Chen installs. Not changed in place by you, since it's your own permission file. Then a probe like tonight's on the real CLI: each worker's needed command still runs (`./gradlew`, `git` on `piece/*`, `gh pr list`), and each new deny refuses its escape
- [ ] **The install for Chen,** as checkboxes: stop the runner, the sha256-checked copy, the settings file, start again, and one line showing the rooms
- [ ] I review the diff, the settings and your probe. Chen installs only after that

## Not in this

- [ ] Renaming the rooms to role-free workers (`w1`…) and the job line carrying the role: that's the step after, with the Studio's runner too
