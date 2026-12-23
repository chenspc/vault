# Gofrado: the Studio's half of the shared queue, your steps for 24 December
#gofrado/start

**By the Claude lead** (https://claude.ai/code/session_01AyWSDZnVPQVfNzDM6NvZyT), 23 December 2026. The steps are agy's, from `team/checks/T-47-check-agy.md` section 7, unchanged. About 5 minutes, **on the Studio, in your own account**, all in one Terminal window.

**Not before I say so in the chat:** the room `builder-1` is emptied first. The other five rooms may work all the while. If anything prints `FAIL`, or something you do not expect: stop there and send it to me. Each part has its way back.

### Part A — On the Studio (`studio`), in Chen's own admin account, with `sudo` (~2 min; rooms may be working)

**A.1. Fast-forward `~/Code/team`, verify macOS `/bin/sh` parses all six scripts, and create `/var/db/gofrado-lock`:**

```sh
cd ~/Code/team && git fetch -q origin && git checkout -q main && git merge -q --ff-only origin/main && git log --oneline -5
/bin/sh -n tools/channel-poll.sh && /bin/sh -n tools/channel-busy && /bin/sh -n tools/gofrado-studio/push && /bin/sh -n tools/gofrado-agy/push && /bin/sh -n tools/channel-launchd-studio/lock-folder.sh && /bin/sh -n tools/channel-launchd-studio/install.sh && echo ALL READ
ls -la /usr/local/gofrado/push /usr/local/gofrado-agy/push
sudo sh tools/channel-launchd-studio/lock-folder.sh make
sh tools/channel-launchd-studio/lock-folder.sh status
```

- **Seen:** `git log --oneline -5` shows `T-47` on `main`; `ALL READ`; `lock-folder.sh make` prints `made` (first run) + four `ok` lines (`root:wheel 0755` on `/var/db/gofrado-lock`, `root:wheel 0666, empty` on `sim.lock`, `xcodebuild-1.lock`, and `xcodebuild-2.lock`) + `lock folder stands`, and `status` repeats the four `ok` lines + `lock folder stands`.

**A.2. Back up the pre-P6 push helpers once and atomically install both updated push helpers (`install -S`):**

```sh
[ -e /usr/local/gofrado/push.before-p6 ] || sudo cp -p /usr/local/gofrado/push /usr/local/gofrado/push.before-p6
[ -e /usr/local/gofrado-agy/push.before-p6 ] || sudo cp -p /usr/local/gofrado-agy/push /usr/local/gofrado-agy/push.before-p6
sudo install -S -o root -g wheel -m 0755 tools/gofrado-studio/push /usr/local/gofrado/push
sudo install -S -o root -g wheel -m 0755 tools/gofrado-agy/push /usr/local/gofrado-agy/push
ls -l /usr/local/gofrado/push /usr/local/gofrado/push.before-p6 /usr/local/gofrado-agy/push /usr/local/gofrado-agy/push.before-p6
grep -c -- '--ensure-draft-pr' /usr/local/gofrado/push /usr/local/gofrado-agy/push
```

- **Seen:** `install -S` prints nothing; `ls -l` shows `-rwxr-xr-x  1 root  wheel` on both installed `push` binaries alongside both `.before-p6` backups; `grep -c` prints `/usr/local/gofrado/push:3` and `/usr/local/gofrado-agy/push:3`.

**Part A — The way back (only if ever needed; atomic `install -S`, never `cp -p` onto a live script):**

```sh
sudo install -S -o root -g wheel -m 0755 /usr/local/gofrado/push.before-p6 /usr/local/gofrado/push
sudo install -S -o root -g wheel -m 0755 /usr/local/gofrado-agy/push.before-p6 /usr/local/gofrado-agy/push
```

### Part B — Immediately in the SAME Studio admin terminal (entering `celebrimbor`'s `launchd` domain via `launchctl asuser`), ~3 min

**B.1. Update `celebrimbor`'s `~/channel/bin`, mark `builder-1` `.runner-off`, and dry-run `workers 1`:**

```sh
CELEB_UID="$(/usr/bin/id -u celebrimbor)"
(cd / && sudo /bin/launchctl asuser "$CELEB_UID" /usr/bin/sudo -H -u celebrimbor /usr/bin/env -i \
  HOME=/Users/celebrimbor USER=celebrimbor LOGNAME=celebrimbor \
  PATH=/Users/celebrimbor/.local/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin \
  /bin/sh -eu -c '
    cd "$HOME/channel/bin"
    git fetch -q origin
    git checkout -q --detach origin/main
    git log --oneline -1
    touch "$HOME/Code/builder-1/.runner-off"
    CHANNEL_DRY_RUN=1 sh tools/channel-launchd-studio/install.sh workers 1
  ')
```

- **Seen:** `git log --oneline -1` shows `main`'s tip (`T-47`); then `dry run: the single job com.gofrado.channel-claude-studio would be unloaded first` (if the single job was installed) and `dry run: rooms free; 1 worker(s) would be installed`. *(If `builder-1` still has a process in it or the single job is mid-turn, it prints `FAIL ...` and changes nothing.)*

**B.2. Install Worker 1 (`claude-studio-1`, which automatically unloads the single job and records its reload marker) and check status:**

```sh
CELEB_UID="$(/usr/bin/id -u celebrimbor)"
(cd / && sudo /bin/launchctl asuser "$CELEB_UID" /usr/bin/sudo -H -u celebrimbor /usr/bin/env -i \
  HOME=/Users/celebrimbor USER=celebrimbor LOGNAME=celebrimbor \
  PATH=/Users/celebrimbor/.local/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin \
  /bin/sh -eu -c '
    cd "$HOME/channel/bin"
    sh tools/channel-launchd-studio/install.sh workers 1
    sh tools/channel-launchd-studio/install.sh status
  ')
```

- **Seen from `workers 1`:**
  - `ok` lines for `claude signed in (...)`, `no API key in the environment the poller gets`, `can push gofrado/team (dry run)` (~2–5 s), `can read main of ...` (`app` and `service`), `service Python 3.13...`, three `room clone .../builder-1/{app,service,team}` lines, `/usr/local/gofrado/fetch`, `/usr/local/gofrado/push`, `/usr/local/gofrado/push is T-30's (it takes --ensure-draft-pr)`, and `Xcode ...`.
  - Two `note` lines (`note  team: ...`, `note  product refs watched: ...`), plus `note  busy check sees a claude process of this user now...` if `builder-2..3` or `reviewer*` is working right then — **harmless**: that pre-flight line uses the old single-job probe, whereas `claude-studio-1`'s loaded plist sets `CHANNEL_RUNNER_ROOMS` to `builder-2..reviewer-3` (`T-47` Item 1) and will **not** idle for those five rooms.
  - `unloaded and removed: com.gofrado.channel-claude-studio (no single job beside a worker; uninstall-workers loads it again)` (if the single job was present).
  - ~10–30 s of quiet local cloning (`~/channel/team-1` and `~/channel/sandbox-1/{app,service}-origin` seeded from `~/Code/builder-1`), ending with **`loaded: com.gofrado.channel-claude-studio-1 in user/502 (run again after a restart)`** (or `in gui/502`).
- **Seen from `status`:**
  - `inactive: com.gofrado.channel-claude-studio` (plus up to 3 old lines of `poll-claude.log`),
  - **`active: com.gofrado.channel-claude-studio-1 (builder-1)`**,
  - the four `ok` lines of `/var/db/gofrado-lock` + **`lock folder stands`**.

**Part B — The way back (only if ever needed; unloads Worker 1, automatically reloads `com.gofrado.channel-claude-studio` from the marker, and removes `.runner-off`):**

```sh
CELEB_UID="$(/usr/bin/id -u celebrimbor)"
(cd / && sudo /bin/launchctl asuser "$CELEB_UID" /usr/bin/sudo -H -u celebrimbor /usr/bin/env -i \
  HOME=/Users/celebrimbor USER=celebrimbor LOGNAME=celebrimbor \
  PATH=/Users/celebrimbor/.local/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin \
  /bin/sh -eu -c '
    cd "$HOME/channel/bin"
    sh tools/channel-launchd-studio/install.sh uninstall-workers
    rm -f "$HOME/Code/builder-1/.runner-off"
    sh tools/channel-launchd-studio/install.sh status
  ')
```

