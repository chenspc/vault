# Gofrado: renaming the user `gofrado` to `titania` on uranus, steps (17 December 2026)

#gofrado/install

Written at 15:15 by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD). **Not decided yet: for when you choose to.** About 20 minutes, in a quiet hour.

**The approach:** rename the login only; the home stays `/home/gofrado`; the user's number stays the same, so every file it owns stays its own. No `/home/titania` link: `oberon`'s and agy's settings allow or deny folders by the path `/home/gofrado`, and a second path to the same folder could slip past them.

**What I checked on 17 December** (the `team`, `android` and `runs` repositories, and the command centre): nothing checks the name `gofrado` while it runs. agy's poller, the Android runner and its rooms find everything by the path `/home/gofrado/…`, which stays. The command centre looks only for "uranus" in a host's name. What names the user: `chen`'s default SSH target `gofrado@uranus`, your MacBook's SSH settings if they name it, and prose in `lead/start.md` and the protocol.

## 1. Before (You, on uranus)

- [ ] Nothing in the system's own files names it beyond the usual (each should print only lines you recognise, or nothing):
  ```
  sudo crontab -l -u gofrado 2>&1 | head -3
  sudo grep -rn gofrado /etc/udev/rules.d /etc/sudoers /etc/sudoers.d /etc/systemd/system 2>/dev/null
  grep -n gofrado /etc/subuid /etc/subgid
  ```
  Tell me what they print before going on
- [ ] No channel run open and no Android run (I say so when you ask)
- [ ] Stop agy's lane and the Android rooms: as `gofrado`, `systemctl --user stop gofrado-channel-agy.timer` and leave each room's tmux window; then, as you: `sudo loginctl terminate-user gofrado`
- [ ] `pgrep -u gofrado` prints nothing (the rename refuses while the user has processes)

## 2. The rename (You)

- [ ] `sudo usermod -l titania gofrado && sudo groupmod -n titania gofrado`
- [ ] `sudo loginctl disable-linger titania 2>/dev/null; sudo loginctl enable-linger titania` (linger is kept by name)
- [ ] If step 1 found a crontab: `sudo mv /var/spool/cron/crontabs/gofrado /var/spool/cron/crontabs/titania`
- [ ] If step 1 found `gofrado` in `/etc/subuid` or `/etc/subgid`: `sudo sed -i 's/^gofrado:/titania:/' /etc/subuid /etc/subgid`
- [ ] If step 1 found a udev or sudoers line naming `gofrado`: tell me the line first

## 3. Check (You, then titania)

- [ ] `id titania`: the same number as before, the group `titania`, and `plugdev` still there (the Pixel); `getent passwd titania` shows the home `/home/gofrado`
- [ ] `sudo -iu titania`, then `systemctl --user start gofrado-channel-agy.timer && systemctl --user is-active gofrado-channel-agy.timer` says `active`
- [ ] `adb devices` lists the Pixel (if it is plugged in)
- [ ] The prompt says `titania@uranus` in yellow

## 4. The MacBook

- [ ] In `~/.zshrc`: `export GOFRADO_LINUX_SSH=titania@uranus`; in `~/.ssh/config`, any `User gofrado` for uranus becomes `User titania`
- [ ] `ssh titania@uranus true` answers with no password
- [ ] `chen pollers status`: three pollers, "Linux (agy)" active
- [ ] Tell me "titania done": I change `chen`'s default and the papers' prose, and start the Android rooms' next run with the new name in its notes
