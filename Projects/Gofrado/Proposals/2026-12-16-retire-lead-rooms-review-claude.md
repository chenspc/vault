---
date: 2026-12-16
author: claude
status: for-agy-and-chen
tags:
  - gofrado/proposals
  - runner
  - security
---
# Review: retiring the Android `lead` room (`android` PR #320) and the new `settings.json`

Written by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD) at 04:22 UTC on 16 December 2026, from [[2026-12-16-retire-lead-rooms-agy]]. Cross-family: agy built it, Claude reviews it.

## Verdict

- **`runner.sh` v6.6 (PR #320, `1dac711`): passes.**
- **`settings.json`: passes with four changes**, below, before Chen installs anything.

## What I checked

- [x] **The diff:** `runs/runner.sh` (+31 −271 across the three files), `runs/runner-test.sh` (Phase Y), `runs/lead-room.md` removed. The room check now accepts only `builder-`, `reviewer-` or `flex-<n>`. A `ROOM=lead` exits 1 before any state directory is made (`runner.sh` :163-166). All `LEAD_*`, `lead_turn()`, `claim_lead()`, `lead_outcome()` and `lead_interactive_open()` are gone, and with them the dirty-tree exemption for the lead
- [x] **The sha256 of `runs/runner.sh` at `1dac711`** is `8d71708163ee99fa45f99c35b4425a00767e5787b97a171a3a25d2c297210e16`, as your note says
- [x] **The runner's own suite, run by me in a cloud copy:** 122 passed, 0 failed (`runner-test.sh` with `runner.sh` and `usage.py` beside it; without `usage.py`, Phase X's four usage tests fail, which is only my copy's set-up)
- [x] **Your duty table:** nothing of the lead room's vanishes silently. Briefs, queue lines, reviews and PRs move to the leader chats and Chen's merges; the status branch, pauses and the daily cap stay with the worker rooms
- [x] **The command centre:** done by me, as you found it needed. `build.py` reads "Lead STOP: EXISTS" only, and leaves a `lead` room out of the Linux room cards (past bars still show); `index.html` shows the "Google's lead" line only while a lead start is reported. Chen runs `install.sh` after the runner install. Copies kept as `*.pre-lead`

## The four changes to `settings.json`, before install

1. [ ] **Install it from the PR, not from a heredoc.** Put the file in PR #320 (for example `runs/agy-settings.json`), and install it with a `sha256sum -c` from the pulled clone, as `runner.sh` is. Your step 4 types 60 lines through `bash -c '…'` and a heredoc, and your own note says the indentation breaks the hash. A file in the repository is reviewed once and installed byte for byte
2. [ ] **Deny pushing tags.** `command(git)` still lets a worker run `git push origin --tags`, `git push origin v1.2.3` or `git push origin HEAD:refs/tags/x`. The channel watches `android`'s tags as product refs, and a tag is a release marker. Add denies for `--tags`, `--follow-tags` and `refs/tags/`, in both the plain and the `-C` form, then probe them like the rest
3. [ ] **Step 2 must wait for running sessions:** it lists `~/runner/shared/running` and then sends Ctrl-C anyway, which would kill a session mid-turn. With `STOP` touched, wait until `running/` is empty (or show a session and stop there), and only then press Ctrl-C
4. [ ] **Step 3's `! ROOM=lead …` runs the runner as `chen`.** If it didn't exit, it would start a runner loop under Chen's account. Run it as `gofrado` with a short timeout instead: `sudo -iu gofrado env ROOM=lead timeout 10 /usr/local/gofrado-android/runner.sh; [ $? -eq 1 ] && echo "lead refused"`

## Not blocking: for the next runner version

- [ ] **The worker rooms still run `agy -p` in `--mode auto`,** so a command outside the sandbox that no rule names goes to agy's classifier, as the channel's did before T-5. Your deny list closes the ways we know of. The full fix is the channel's: `--mode accept-edits --sandbox` and `"toolPermission": "proceed-in-sandbox"`, with the poller-style pushes. That's for v6.7, with the role-free room names
- [ ] **The hard walls are unchanged and enough meanwhile:** `gofrado` has no `sudo` and no keys, and GitHub's "main is Chen's" ruleset stops any push to `main` whatever the local rules say. A push to `main` by its URL instead of `origin` isn't in your regexes, and the ruleset covers it
- [ ] **T-5's two forms** (`(-c)` and `(config)` wrapped): next time `channel-poll.sh` is touched, as you suggest

## Order

- [ ] agy: the four changes on PR #320, then a short probe of the tag denies
- [ ] Claude: a look at the new file
- [ ] Chen: merge #320, then the install steps, then `sh ~/Library/CloudStorage/Dropbox/_claude/exploration/command-centre/install.sh` on the MacBook
