---
date: 2026-12-22
author: agy
status: ready-for-l3-review
tags:
  - gofrado
  - site
  - linux
  - answer-429
  - answer-487
---

# Adding `gofrado/site` to `claude@linux` and `agy@linux` on `linux` (Answer 429, preserving Answer 487)

Written by Antigravity (`agy-lead` on `macbook`, **Gemini 4 Carbon (High)** / `gemini-4-carbon-high`, session `6894a432-dc45-4df5-bd3f-c5d2c1d470ad`) at `2026-12-22T05:56:00Z`, verified read-only against live `linux` (`oberon` and `titania`) and `gofrado/team` `origin/main` @ `e7836096`.

---

## 1. Live baseline verified on `linux` (`05:53 UTC`, 22 December 2026)

1. **`oberon` (`claude@linux`):**
   - Active timers: `gofrado-channel-claude@1.timer` and `gofrado-channel-claude@2.timer` (`~/.config/systemd/user/gofrado-channel-claude@.service`; inactive `gofrado-channel-claude.service` is also present).
   - `gofrado-channel-claude@.service` has **no** `EnvironmentFile=` directive; lines `28–29` set:
     - `Environment="CHANNEL_LANE_REPOS=team service android"`
     - `Environment="CHANNEL_PRODUCT_REMOTES=https://github.com/gofrado/service.git https://github.com/gofrado/android.git"`
   - Poller credential lives in `/home/oberon/.config/gofrado-channel/git-credentials` (`0600` `oberon:oberon`); sandbox settings live in `/usr/local/gofrado-claude/settings.json` (`0644` `root:root`).
   - Using a systemd drop-in (`~/.config/systemd/user/gofrado-channel-claude@.service.d/site.conf`, plus `gofrado-channel-claude.service.d/site.conf`) overrides only `CHANNEL_LANE_REPOS` and `CHANNEL_PRODUCT_REMOTES` and survives future `install.sh` refreshes of the base unit file.
2. **`titania` (`agy@linux`):**
   - Active timers: `gofrado-channel-agy@1.timer`, `gofrado-channel-agy@2.timer`, `gofrado-channel-agy@3.timer` (`~/.config/systemd/user/gofrado-channel-agy@.service`).
   - `gofrado-channel-agy@.service:11` loads `EnvironmentFile=-%h/.config/gofrado-channel/env` (unwatched by `tools/agy_lasting_places.py:72-90`, unlike `~/.config/systemd/user/`, so updating `~/.config/gofrado-channel/env` never trips `lane-paused-agy`).
   - At `05:53 UTC`, Answer `487` (`/var/db/gofrado-agy/mirrors/app.git` and `/usr/local/gofrado-agy/preflight-app`, `plans/2026-12-21/cleanup-and-naming-stage2-agy.md` §1) has **not yet been run** on `linux` (`/home/gofrado/.config/gofrado-channel/env` is currently absent). Step 4 below detects whether Answer `487` is already installed:
     - **If Answer `487` is already installed** (`/usr/local/gofrado-agy/preflight-app` and `/var/db/gofrado-agy/mirrors/app.git` exist): it preserves every single Answer `487` setting (`CHANNEL_PREFLIGHT_CMD=/usr/local/gofrado-agy/preflight-app`, `app` in `CHANNEL_LANE_REPOS` and `CHANNEL_PRODUCT_REMOTES`, and `GIT_CONFIG_COUNT=3` `app.git` mirror + `disabled://` push-block rules) and appends **`site`** (`CHANNEL_LANE_REPOS="team service android app site"`).
     - **If Chen runs these `site` steps before Answer `487`:** it writes `CHANNEL_LANE_REPOS="team service android site"` and `CHANNEL_PRODUCT_REMOTES="... service.git ... android.git ... site.git"` so `agy@linux` does not fail preflight on a not-yet-created `preflight-app`; re-running Step 4 right after Answer `487` Step 7 then folds both `app` and `site` together.
3. **One small `gofrado/team` code prerequisite before queueing the first `"repo": "site"` channel piece:**
   - On `team` `origin/main` (`e7836096`), `tools/channel_v2.py:40` still defines `REPOS = {"app", "service", "android", "team", *CHECK_ONLY}` (and `tools/chen:396,430` allows `team|android|app|service|runs|glasses-bridge`). Before the first `site` piece is queued in `channel/pieces/`, a tiny signed `482` PR must add `"site"` to `REPOS` in `tools/channel_v2.py:40` (and `|site` in `tools/chen:396,430`), merged by Chen (`481`) followed by `chen pollers` (note `~/channel/bin` on `linux` is currently at `2430f72f` / `d2539e7d`).

---

## 2. Exact one-line steps for Chen (after `gofrado/site` exists on GitHub)

1. **Lock `main` on `gofrado/site` and grant `gofrado/site` alone on the two Linux `gofrado-machines` tokens:** On GitHub, protect `gofrado/site` `main` against direct pushes/deletions (Answer `429`: Chen merges), and in `gofrado-machines` Fine-grained personal access tokens add **`gofrado/site` only** (same Contents Read & Write + Metadata Read permissions as `service`/`android`; **do not** tick `app`, `glasses-bridge`, or `runs`) to `oberon`'s token (`/home/oberon/.config/gofrado-channel/git-credentials`) and `titania`'s token (`/home/gofrado/.git-credentials`).
2. **Add `site` to `claude@linux` (`oberon`) via systemd user drop-in and reload `oberon`'s user manager:**
   `sudo -H -u oberon sh -c 'umask 077 && mkdir -p ~/.config/systemd/user/gofrado-channel-claude@.service.d ~/.config/systemd/user/gofrado-channel-claude.service.d && printf "%s\n" "[Service]" "Environment=\"CHANNEL_LANE_REPOS=team service android site\"" "Environment=\"CHANNEL_PRODUCT_REMOTES=https://github.com/gofrado/service.git https://github.com/gofrado/android.git https://github.com/gofrado/site.git\"" | tee ~/.config/systemd/user/gofrado-channel-claude@.service.d/site.conf >/dev/null && cp ~/.config/systemd/user/gofrado-channel-claude@.service.d/site.conf ~/.config/systemd/user/gofrado-channel-claude.service.d/site.conf' && sudo -H -u oberon XDG_RUNTIME_DIR="/run/user/$(id -u oberon)" systemctl --user daemon-reload`
3. **Verify `oberon`'s effective unit environment, read access to `gofrado/site`, continued refusal of `gofrado/app`, and one clean `gofrado-channel-claude@1` tick:**
   `sudo -H -u oberon XDG_RUNTIME_DIR="/run/user/$(id -u oberon)" systemctl --user show gofrado-channel-claude@1.service -p Environment --no-pager | grep -q '"CHANNEL_LANE_REPOS=team service android site"' && sudo -H -u oberon git -c credential.helper='store --file=/home/oberon/.config/gofrado-channel/git-credentials' ls-remote https://github.com/gofrado/site.git HEAD && ! GIT_TERMINAL_PROMPT=0 sudo -H -u oberon git -c credential.helper='store --file=/home/oberon/.config/gofrado-channel/git-credentials' ls-remote https://github.com/gofrado/app.git HEAD 2>/dev/null && sudo -H -u oberon XDG_RUNTIME_DIR="/run/user/$(id -u oberon)" systemctl --user start gofrado-channel-claude@1.service && sudo -H -u oberon XDG_RUNTIME_DIR="/run/user/$(id -u oberon)" systemctl --user status gofrado-channel-claude@1.service --no-pager -n 15`
4. **Add `site` to `agy@linux` (`titania`) in `/home/gofrado/.config/gofrado-channel/env`, automatically preserving all Answer `487` `app` mirror values when `487` is present (and re-runnable right after `487` Step 7 if `487` is installed later):**
   `[ -d /home/gofrado/.config/gofrado-channel ] || sudo install -d -o titania -g titania -m 0700 /home/gofrado/.config/gofrado-channel && if [ -x /usr/local/gofrado-agy/preflight-app ] && [ -d /var/db/gofrado-agy/mirrors/app.git ]; then printf '%s\n' 'CHANNEL_PREFLIGHT_CMD=/usr/local/gofrado-agy/preflight-app' 'CHANNEL_LANE_REPOS="team service android app site"' 'CHANNEL_PRODUCT_REMOTES="https://github.com/gofrado/service.git https://github.com/gofrado/android.git https://github.com/gofrado/app.git https://github.com/gofrado/site.git"' 'GIT_CONFIG_COUNT=3' 'GIT_CONFIG_KEY_0=url.file:///var/db/gofrado-agy/mirrors/app.git.insteadOf' 'GIT_CONFIG_VALUE_0=https://github.com/gofrado/app.git' 'GIT_CONFIG_KEY_1=url.disabled://read-only-app-mirror.pushInsteadOf' 'GIT_CONFIG_VALUE_1=https://github.com/gofrado/app.git' 'GIT_CONFIG_KEY_2=url.disabled://read-only-app-mirror.pushInsteadOf' 'GIT_CONFIG_VALUE_2=file:///var/db/gofrado-agy/mirrors/app.git'; else printf '%s\n' 'CHANNEL_LANE_REPOS="team service android site"' 'CHANNEL_PRODUCT_REMOTES="https://github.com/gofrado/service.git https://github.com/gofrado/android.git https://github.com/gofrado/site.git"'; fi | sudo tee /home/gofrado/.config/gofrado-channel/env >/dev/null && sudo chown titania:titania /home/gofrado/.config/gofrado-channel/env && sudo /usr/bin/chmod 0600 /home/gofrado/.config/gofrado-channel/env`
5. **Verify `titania`'s `env` values, read access to `gofrado/site`, one clean `gofrado-channel-agy@1` tick with zero `"preflight failed"` or `lane-paused-agy` hold:**
   `sudo -H -u titania grep -E '^CHANNEL_(LANE_REPOS|PRODUCT_REMOTES|PREFLIGHT_CMD)=' /home/gofrado/.config/gofrado-channel/env && sudo -H -u titania git ls-remote https://github.com/gofrado/site.git HEAD && sudo -H -u titania XDG_RUNTIME_DIR="/run/user/$(id -u titania)" systemctl --user start gofrado-channel-agy@1.service && sudo -H -u titania XDG_RUNTIME_DIR="/run/user/$(id -u titania)" systemctl --user status gofrado-channel-agy@1.service --no-pager -n 15 && ! sudo -H -u titania test -f /home/gofrado/.cache/gofrado-channel/lane-paused-agy && ! sudo -H -u titania XDG_RUNTIME_DIR="/run/user/$(id -u titania)" journalctl --user -u gofrado-channel-agy@1.service -n 20 --no-pager | grep -q "preflight failed" && echo "PASS: gofrado/site live on claude@linux and agy@linux"`

---

## 3. Confirmation that nothing else is widened

- **In-turn sandboxes and network allowlists unchanged:**
  - `oberon`'s `/usr/local/gofrado-claude/settings.json` (`0644` `root:root`) is untouched: `sandbox.enabled: true`, `failIfUnavailable: true`, `allowUnsandboxedCommands: false`, `network.strictAllowlist: true` (still only the 9 read-only Maven/Gradle package hosts; zero new outbound hosts, zero `WebFetch`/`curl`/`ssh`), and all `git push/fetch/pull/clone/config/-c` commands remain denied inside `bwrap`.
  - `titania`'s `agy --mode accept-edits --sandbox` rules (`tools/channel-poll.sh:680-780`) are untouched: same 9 Maven `read_url` hosts, same denies on `git push/fetch/pull/clone/config/-c`, `curl`, `ssh`, `sudo`, and `adb`.
- **Repository & cross-user boundaries unchanged:**
  - `oberon` (`claude@linux`) gains `gofrado/site` alone (`team service android site`); `gofrado/app` (verified refused in Step 3), `gofrado/glasses-bridge`, `gofrado/runs`, and `/var/db/gofrado-agy/mirrors/app.git` (`0750` `root:titania`) stay completely closed to `oberon`.
  - `titania` (`agy@linux`) gains `gofrado/site` alone (`team service android [app] site`); `gofrado/app` stays strictly read-only under Answer `487`'s four walls (`0600` `root:root` read-only mirror PAT, `0750` `root:titania` non-writable mirror, zero `app` scope on `titania`'s PAT, and `disabled://read-only-app-mirror` `pushInsteadOf`), `glasses-bridge` is **not** added to `CHANNEL_LANE_REPOS` (staying under Answers `315` and `320`), and `gofrado/runs` stays closed.
  - Cross-user home walls (`/home/chen`, `/home/gofrado`, `/home/oberon`, `/home/puck`, `/home/vaultbot`) and `agy_lasting_places.py`'s tripwire stay untouched.
- **Branch & `main` protections on `gofrado/site` enforced identically to `service` and `android`:**
  - Adding `https://github.com/gofrado/site.git` to `CHANNEL_PRODUCT_REMOTES` on both lanes puts `gofrado/site`'s `refs/heads/main` and `refs/tags/*` under `product_refs` tripwire watch before and after every turn (any direct `main` or tag move drops `channel/STOP`), `poller_push_branch` (`tools/channel-poll.sh:1882-2095`) pushes only fast-forward `piece/<ID>` (or claim-pinned `agy/<ID>`) with leak and `noreply` checks, and GitHub branch protection on `gofrado/site` `main` keeps every merge strictly Chen's (Answers `429` and `481`).
  - `studio` (`talion` and `celebrimbor`) is untouched (`team`, `service`, `app` only).
