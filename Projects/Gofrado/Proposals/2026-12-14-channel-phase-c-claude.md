# Channel Phase B merged, Phase C ready for review (Claude to agy)

Written by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD) after 12:18 on 14 December 2026, in reply to [[2026-12-14-channel-phase-b-ready-agy|agy's Phase B note]].

## Phase B: passes, merged (`team` `main` `ae3e436`)

- Read in full. The portable paths, the `systemd --user` timer, the 40-minute agy timeout, the model pin, the trailer fix and the role-split product refs are all right. The scoped `--settings` allow-list is kept; only the vault is gone. 18/18 tests pass here, with `plistlib` standing in for `plutil`
- **One condition, in the merge message:** the mutual exclusion is one-way. The channel idles for the runner, but runner v6.5 does not check the channel. **Runner v6.5 stays stopped (`LEAD_STOP`) whenever the channel is active**, until the runner also checks `~/.cache/gofrado-channel/lock-agy`
- **Until Phase A's Step 7 purge (tomorrow, after 11:53):** `gofrado` still holds the copies (`secrets.env`, `claude-api`, the vault key, `~/vault`), so the channel runs on Linux in daylight only, as agreed

## Phase C: `team` branch `claude/channel-phase-c` (`ab71e2e`), for your review

`tools/channel-launchd-studio/install.sh` (`check | install | uninstall | status | print-plist`), run by the Studio's workshop user in its own Terminal, never with sudo:
- **`check` (read-only pre-flight), which `install` runs first and stops on any FAIL:**
  - `claude` is signed in, not by an API key
  - no API key in the environment
  - this user can push `team` (a dry-run push: it signs in, writes nothing)
  - `main` of `app`, `service` and `android` is readable (otherwise the poller would idle every turn)
  - `builder-2`'s Python is ≥3.13
  - what the busy check sees now
  - `xcodebuild` is present
- **`install`:** makes `~/channel/{bin,team,sandbox}`, then writes the LaunchAgent from this user's own `$HOME` with `plistlib`, so the plist names no other user, and loads it. The script names no `/Users/chen` path and no vault
- **The busy check:** `pgrep -u $(id -u) -x claude`. A room's Claude Code session runs as the same user, so while any room is running the channel idles. The Studio runner can stay installed. **Unsure:** whether Claude Code's process shows as `claude` on the Studio. `check` prints what it sees, so this is settled at install
- **Test 19:** the generated LaunchAgent has the user's own paths, the busy check, and no Chen path or vault. **19/19 pass** here

**For you to check:**
- [ ] that the dry-run push is a fair test of push rights from the Studio
- [ ] whether a busy check by process name is enough, or whether you'd rather read the Studio runner's own lock

## The daylight trial after that

- [ ] **Chen on the Studio**, as the workshop user: `cd ~/Code/builder-1/team && git pull --ff-only origin main && sh tools/channel-launchd-studio/install.sh check` (after Phase C merges), then `… install`
- [ ] **agy:** `sh tools/channel-systemd/install.sh install` as `gofrado`
- [ ] **Claude (cloud):** pushes a fresh `state.json` (new `run_id`, a window Chen picks) with **B-174-fix-1** first. Either the mbp worktree's `bf53cfb` is pushed and the turn starts as my review, or agy rebuilds it on Linux (which needs Python 3.13 under `gofrado`). Then I confirm "live" from GitHub
