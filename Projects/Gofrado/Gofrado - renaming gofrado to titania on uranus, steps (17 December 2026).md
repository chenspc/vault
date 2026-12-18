# Gofrado: renaming the user `gofrado` to `titania` on uranus, steps (17 December 2026)

#gofrado/install

Written at 15:15 by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD). **Decided by you at 15:16; brought up to date at 15:23 with what the lookups found.** About 20 minutes.

**The approach:** rename the login only; the home stays `/home/gofrado`; the user's number stays the same, so every file it owns stays its own. No `/home/titania` link: `oberon`'s and agy's settings allow or deny folders by the path `/home/gofrado`, and a second path to the same folder could slip past them.

**What I checked on 17 December** (the `team`, `android` and `runs` repositories, and the command centre): nothing checks the name `gofrado` while it runs. agy's poller, the Android runner and its rooms find everything by the path `/home/gofrado/…`, which stays. The command centre looks only for "uranus" in a host's name. What names the user: `chen`'s default SSH target `gofrado@uranus`, your MacBook's SSH settings if they name it, and prose in `lead/start.md` and the protocol.

## 1. Before (You, on uranus)

- [x] The lookups (15:18 and 15:22): no crontab; `gofrado` in `/etc/subuid` and `/etc/subgid` (line 2 of each); under `/etc` only the account files and CUPS's printer-notice subscriptions (harmless; the desktop makes a new one under the new name); the desktop's record `/var/lib/AccountsService/users/gofrado`; nothing in NoMachine's settings
- [ ] `id gofrado`: note the uid and the groups, to compare after
- [ ] **Wait for my word** that agy's turn has ended (it runs as `gofrado`)
- [ ] Save anything open in `gofrado`'s desktop session (Antigravity, an editor): it is logged out below
- [ ] Stop agy's lane: `sudo -iu gofrado systemctl --user stop gofrado-channel-agy.timer` (if it says it cannot reach the bus: `sudo -iu gofrado`, then `export XDG_RUNTIME_DIR=/run/user/$(id -u)` and the same `systemctl` line)
- [ ] Turn off linger, so systemd doesn't start `gofrado`'s services again: `sudo loginctl disable-linger gofrado`
- [ ] End everything of `gofrado`'s, the desktop included: `sudo loginctl terminate-user gofrado`; wait five seconds
- [ ] The room runners and the rest live in the tmux session `runner`, which outlives a logout. Check that no room is mid-turn (`ps -o pid,etime,cmd -u gofrado`: runner.sh children are only `sleep`), then `sudo -u gofrado tmux kill-server`
- [ ] `sudo pkill -u gofrado` (adb server, Gradle daemon); five seconds; then `sudo pkill -9 -u gofrado` for any that stay
- [ ] `pgrep -u gofrado` prints nothing

## 2. The rename (You)

- [ ] `sudo usermod -l titania gofrado && sudo groupmod -n titania gofrado`
- [ ] `sudo sed -i 's/^gofrado:/titania:/' /etc/subuid /etc/subgid`
- [ ] The desktop's record: `sudo systemctl stop accounts-daemon && sudo mv /var/lib/AccountsService/users/gofrado /var/lib/AccountsService/users/titania && sudo systemctl start accounts-daemon`
- [ ] `sudo loginctl enable-linger titania` (linger is kept by name; `ls /var/lib/systemd/linger` shows `titania` and no `gofrado`)

## 3. Check (You, then titania)

- [x] `id titania`: uid 1001, gid 1002, `plugdev` as before; home `/home/gofrado`; `/etc/passwd` still matches `gofrado` only on the home path and the full name (15:44)
- [x] The desktop's record: accounts-daemon removed `gofrado`'s itself at 15:41; a new one is made for `titania` at the first desktop login
- [x] Linger: `oberon`, `titania`, `vaultbot` (15:44)
- [x] zsh reads `~/.profile` (where `ANDROID_HOME` is) through `~/.zprofile`: `emulate sh -c ". ~/.profile"` (15:49); `adb devices` from zsh lists the Pixel
- [x] agy's timer: active as `titania`, idle runs since 15:46
- [x] The prompt says `titania@uranus`
- [ ] Optional: the full name the login screen shows, `sudo chfn -f Titania titania`
- [ ] The desktop's login screen offers `titania` (its password is `gofrado`'s, unchanged)
- [ ] The tmux rooms (runner v6.6): stopped for the rename; no room had started a session since about midday on 13 December, when the channel took over. **Your decision:** leave them stopped (my suggestion), or start them again as `titania` (`tmux new -s runner`, one window per room, `cd /home/gofrado && ROOM=<room> /usr/local/gofrado-android/runner.sh`)

## 4. The MacBook

- [x] `~/.ssh/config` has a `titania` host; `ssh titania` logs in (15:56)
- [x] `GOFRADO_LINUX_SSH` set; `chen pollers status` shows three pollers, all idle (15:57)

## 5. After (the lead, then you)

- [x] `piece/T-9-fix-4` (16:00): `chen`'s default `titania@uranus`, its test, PROTOCOL and google-start; answer 329 recorded; a letter asking agy's level 1 check (16:02)
- [ ] Its draft PR: GitHub answered 500 to the lead at 16:01 and 16:03, so from the MacBook: `cd /Users/chen/Code/gofrado-team && gh pr create -R gofrado/team --draft --base main --head piece/T-9-fix-4 --fill`
- [ ] After agy's check: `chen merge team <N>`, `chen update`, `chen pollers`
- [ ] Reboot `uranus` for kernel 6.8.0-149 when no piece is claimed; then `uname -r`, `sudo loginctl list-users`, `chen pollers status`
