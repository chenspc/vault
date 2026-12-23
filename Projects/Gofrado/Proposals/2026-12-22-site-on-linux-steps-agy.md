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
  - answer-495
---

# Adding `gofrado/site` to `claude@linux` and `agy@linux` on `linux` (Answer 429, preserving Answer 487)

Written by Antigravity (`agy-lead` on `macbook`, **Gemini 4 Carbon (High)** / `gemini-4-carbon-high`, session `6894a432-dc45-4df5-bd3f-c5d2c1d470ad`) at `2026-12-22T05:56:00Z` and amended at `2026-12-22T13:42:00Z` per `claude-lead` review on PR `#90`, verified read-only against live `linux` (`oberon` and `titania`) and `gofrado/team` `origin/main` @ `464817b7`.

---

## 1. Live baseline & `CHANNEL_LANE_REPOS` narrowing check (`linux`, 22 December 2026)

1. **`oberon` (`claude@linux`) — what `CHANNEL_LANE_REPOS` holds today and why nothing is skipped:**
   - Active timers: `gofrado-channel-claude@1.timer` and `gofrado-channel-claude@2.timer` (`~/.config/systemd/user/gofrado-channel-claude@.service`; inactive `gofrado-channel-claude.service` is also present).
   - **Value before Step 2:** `CHANNEL_LANE_REPOS` is **not unset** on `oberon`; `gofrado-channel-claude@.service` lines `28–29` already set an explicit list:
     - `Environment="CHANNEL_LANE_REPOS=team service android"`
     - `Environment="CHANNEL_PRODUCT_REMOTES=https://github.com/gofrado/service.git https://github.com/gofrado/android.git"`
   - **Could any piece for `glasses-bridge`, `runs`, or `app` be routed to `claude@linux` and skipped by `"team service android site"`? No — zero pieces skipped:**
     - `app`: closed to `oberon` by T-9 (`channel/PROTOCOL.md:149`; `oberon`'s PAT has zero `app` access, and `app` channel pieces never route to `claude@linux`).
     - `glasses-bridge`: locked by `tools/channel_v2.py:38, 118` (`CHECK_ONLY = {"glasses-bridge": "agy@linux"}`) to `agy@linux` `check` pieces only (`claude@linux` is refused by schema).
     - `runs`: not in `tools/channel_v2.py:40` `REPOS` at all (never a channel piece repository).
   - Therefore, setting `CHANNEL_LANE_REPOS="team service android site"` in `oberon`'s systemd drop-in (`~/.config/systemd/user/gofrado-channel-claude@.service.d/site.conf` and `gofrado-channel-claude.service.d/site.conf`, already applied on `oberon` at `05:56 UTC`) widens the existing list by `site` alone, skips nothing, and survives future `install.sh` refreshes of the base unit file.

2. **`titania` (`agy@linux`) — what `CHANNEL_LANE_REPOS` holds today and keeping `T-4` `glasses-bridge` checks unskipped:**
   - Active timers: `gofrado-channel-agy@1.timer`, `gofrado-channel-agy@2.timer`, `gofrado-channel-agy@3.timer` (`~/.config/systemd/user/gofrado-channel-agy@.service`).
   - `gofrado-channel-agy@.service:11` loads `EnvironmentFile=-%h/.config/gofrado-channel/env` (unwatched by `tools/agy_lasting_places.py:72-90`, unlike `~/.config/systemd/user/`, so updating `~/.config/gofrado-channel/env` never trips `lane-paused-agy`).
   - **Value before Step 4:** `CHANNEL_LANE_REPOS` is **unset** in `gofrado-channel-agy@.service` today (`/home/gofrado/.config/gofrado-channel/env` is currently absent; when `CHANNEL_LANE_REPOS` is unset/empty, `tools/channel_v2.py:159` applies no repo filter).
   - **Check across `glasses-bridge`, `runs`, and `app` when moving `titania` to an explicit `CHANNEL_LANE_REPOS` list:**
     - **`glasses-bridge` (added to `titania`'s `CHANNEL_LANE_REPOS` so `T-4` checks are not skipped):** Under `T-4` (`tools/channel_v2.py:38, 118`, `CHECK_ONLY = {"glasses-bridge": "agy@linux"}`), `glasses-bridge` check pieces route specifically to `agy@linux` (and `titania` already has read access to `https://github.com/gofrado/glasses-bridge.git` today). Moving `titania` from unset `CHANNEL_LANE_REPOS` to an explicit list without `glasses-bridge` **would** cause `agy@linux` to skip `T-4` `glasses-bridge` checks. Step 4 therefore includes `glasses-bridge` in `titania`'s `CHANNEL_LANE_REPOS` (while keeping `glasses-bridge` **out** of `CHANNEL_PRODUCT_REMOTES` and **out** of Step 1's write-token grants, preserving Answers `315` and `320` unchanged).
     - **`app`:** Closed on `agy@linux` until Answer `487`'s read-only mirror (`/var/db/gofrado-agy/mirrors/app.git` + `/usr/local/gofrado-agy/preflight-app`) is installed (until then `app` reviews run on `agy@studio`). Step 4 automatically includes `app` (`"team service android app glasses-bridge site"`) when `487` is present and omits `app` (`"team service android glasses-bridge site"`) if run before `487`, and is idempotent when re-run right after `487` Step 7.
     - **`runs`:** Not in `tools/channel_v2.py:40` `REPOS` (never a channel piece repository), so zero `runs` pieces exist to skip.

3. **`gofrado/team` code prerequisite (Answer `495` / `T-17`):**
   - Answer `495` approved adding `"site"` to `REPOS` in `tools/channel_v2.py:40` and `|site` in `tools/chen:396, 430` (currently building as `T-17` on `claude@linux`). Once `T-17` passes its check and Chen merges it + runs `chen pollers`, `"repo": "site"` pieces can be queued immediately.

---

## 2. Exact one-line steps for Chen (after `gofrado/site` exists on GitHub)

1. **Lock `main` on `gofrado/site` and grant `gofrado/site` alone on the two Linux `gofrado-machines` tokens:** On GitHub, protect `gofrado/site` `main` against direct pushes/deletions (Answer `429`: Chen merges), and in `gofrado-machines` Fine-grained personal access tokens add **`gofrado/site` only** (same Contents Read & Write + Metadata Read permissions as `service`/`android`; **do not** tick `app`, `glasses-bridge`, or `runs`) to `oberon`'s token (`/home/oberon/.config/gofrado-channel/git-credentials`) and `titania`'s token (`/home/gofrado/.git-credentials`).
2. **Add `site` to `claude@linux` (`oberon`) via systemd user drop-in and reload `oberon`'s user manager *(already run on `oberon` at `05:56 UTC`; safe/idempotent to re-run)*:**
   `sudo -H -u oberon sh -c 'umask 077 && mkdir -p ~/.config/systemd/user/gofrado-channel-claude@.service.d ~/.config/systemd/user/gofrado-channel-claude.service.d && printf "%s\n" "[Service]" "Environment=\"CHANNEL_LANE_REPOS=team service android site\"" "Environment=\"CHANNEL_PRODUCT_REMOTES=https://github.com/gofrado/service.git https://github.com/gofrado/android.git https://github.com/gofrado/site.git\"" | tee ~/.config/systemd/user/gofrado-channel-claude@.service.d/site.conf >/dev/null && cp ~/.config/systemd/user/gofrado-channel-claude@.service.d/site.conf ~/.config/systemd/user/gofrado-channel-claude.service.d/site.conf' && sudo -H -u oberon XDG_RUNTIME_DIR="/run/user/$(id -u oberon)" systemctl --user daemon-reload`
3. **Non-blocking check of `oberon`'s effective unit environment, access to `gofrado/site`, continued refusal of `gofrado/app`, and zero `"preflight failed"` lines after `gofrado-channel-claude@1.timer`'s next tick *(never calls `systemctl --user start`, which would block on a running `Type=oneshot` turn)*:**
   `sudo -H -u oberon XDG_RUNTIME_DIR="/run/user/$(id -u oberon)" systemctl --user show gofrado-channel-claude@1.service -p Environment --no-pager | grep -q '"CHANNEL_LANE_REPOS=team service android site"' && sudo -H -u oberon git -c credential.helper='store --file=/home/oberon/.config/gofrado-channel/git-credentials' ls-remote https://github.com/gofrado/site.git HEAD && ! GIT_TERMINAL_PROMPT=0 sudo -H -u oberon git -c credential.helper='store --file=/home/oberon/.config/gofrado-channel/git-credentials' ls-remote https://github.com/gofrado/app.git HEAD 2>/dev/null && [ "$(sudo -H -u oberon XDG_RUNTIME_DIR="/run/user/$(id -u oberon)" journalctl --user -u gofrado-channel-claude@1.service -n 20 --no-pager | grep -c 'preflight failed' || true)" = "0" ] && echo "PASS: oberon site access and preflight clean"`
4. **Add `site` to `agy@linux` (`titania`) in `/home/gofrado/.config/gofrado-channel/env`, preserving `T-4`'s `glasses-bridge` check routing and all Answer `487` `app` mirror values when `487` is present *(re-runnable right after `487` Step 7 if `487` is installed later)*:**
   `[ -d /home/gofrado/.config/gofrado-channel ] || sudo install -d -o titania -g titania -m 0700 /home/gofrado/.config/gofrado-channel && if [ -x /usr/local/gofrado-agy/preflight-app ] && [ -d /var/db/gofrado-agy/mirrors/app.git ]; then printf '%s\n' 'CHANNEL_PREFLIGHT_CMD=/usr/local/gofrado-agy/preflight-app' 'CHANNEL_LANE_REPOS="team service android app glasses-bridge site"' 'CHANNEL_PRODUCT_REMOTES="https://github.com/gofrado/service.git https://github.com/gofrado/android.git https://github.com/gofrado/app.git https://github.com/gofrado/site.git"' 'GIT_CONFIG_COUNT=3' 'GIT_CONFIG_KEY_0=url.file:///var/db/gofrado-agy/mirrors/app.git.insteadOf' 'GIT_CONFIG_VALUE_0=https://github.com/gofrado/app.git' 'GIT_CONFIG_KEY_1=url.disabled://read-only-app-mirror.pushInsteadOf' 'GIT_CONFIG_VALUE_1=https://github.com/gofrado/app.git' 'GIT_CONFIG_KEY_2=url.disabled://read-only-app-mirror.pushInsteadOf' 'GIT_CONFIG_VALUE_2=file:///var/db/gofrado-agy/mirrors/app.git'; else printf '%s\n' 'CHANNEL_LANE_REPOS="team service android glasses-bridge site"' 'CHANNEL_PRODUCT_REMOTES="https://github.com/gofrado/service.git https://github.com/gofrado/android.git https://github.com/gofrado/site.git"'; fi | sudo tee /home/gofrado/.config/gofrado-channel/env >/dev/null && sudo chown titania:titania /home/gofrado/.config/gofrado-channel/env && sudo /usr/bin/chmod 0600 /home/gofrado/.config/gofrado-channel/env`
5. **Non-blocking check of `titania`'s `env` values, access to `gofrado/site`, and zero `"preflight failed"` or `lane-paused-agy` hold after `gofrado-channel-agy@1.timer`'s next tick *(never calls `systemctl --user start`)*:**
   `sudo -H -u titania grep -E '^CHANNEL_(LANE_REPOS|PRODUCT_REMOTES|PREFLIGHT_CMD)=' /home/gofrado/.config/gofrado-channel/env && sudo -H -u titania git ls-remote https://github.com/gofrado/site.git HEAD && [ "$(sudo -H -u titania XDG_RUNTIME_DIR="/run/user/$(id -u titania)" journalctl --user -u gofrado-channel-agy@1.service -n 20 --no-pager | grep -c 'preflight failed' || true)" = "0" ] && ! sudo -H -u titania test -f /home/gofrado/.cache/gofrado-channel/lane-paused-agy && echo "PASS: gofrado/site live on claude@linux and agy@linux"`

---

## 3. Confirmation that nothing else is widened

- **In-turn sandboxes and network allowlists unchanged:**
  - `oberon`'s `/usr/local/gofrado-claude/settings.json` (`0644` `root:root`) is untouched: `sandbox.enabled: true`, `failIfUnavailable: true`, `allowUnsandboxedCommands: false`, `network.strictAllowlist: true` (still only the 9 read-only Maven/Gradle package hosts; zero new outbound hosts, zero `WebFetch`/`curl`/`ssh`), and all `git push/fetch/pull/clone/config/-c` commands remain denied inside `bwrap`.
  - `titania`'s `agy --mode accept-edits --sandbox` rules (`tools/channel-poll.sh:680-780`) are untouched: same 9 Maven `read_url` hosts, same denies on `git push/fetch/pull/clone/config/-c`, `curl`, `ssh`, `sudo`, and `adb`.
- **Repository & cross-user boundaries unchanged:**
  - `oberon` (`claude@linux`) widens `CHANNEL_LANE_REPOS` from `"team service android"` to `"team service android site"` (`site` alone; zero pieces skipped); `gofrado/app` (verified refused in Step 3), `gofrado/glasses-bridge`, `gofrado/runs`, and `/var/db/gofrado-agy/mirrors/app.git` (`0750` `root:titania`) stay completely closed to `oberon`.
  - `titania` (`agy@linux`) moves from unset `CHANNEL_LANE_REPOS` to `"team service android [app] glasses-bridge site"`, gaining `gofrado/site` alone while keeping `T-4`'s read-only `glasses-bridge` check routing intact (with `glasses-bridge` excluded from `CHANNEL_PRODUCT_REMOTES` and write tokens under Answers `315` and `320`); `gofrado/app` stays strictly read-only under Answer `487`'s four walls, and `gofrado/runs` stays closed.
  - Cross-user home walls (`/home/chen`, `/home/gofrado`, `/home/oberon`, `/home/puck`, `/home/vaultbot`) and `agy_lasting_places.py`'s tripwire stay untouched.
- **Branch & `main` protections on `gofrado/site` enforced identically to `service` and `android`:**
  - Adding `https://github.com/gofrado/site.git` to `CHANNEL_PRODUCT_REMOTES` on both lanes puts `gofrado/site`'s `refs/heads/main` and `refs/tags/*` under `product_refs` tripwire watch before and after every turn (any direct `main` or tag move drops `channel/STOP`), `poller_push_branch` (`tools/channel-poll.sh:1882-2095`) pushes only fast-forward `piece/<ID>` (or claim-pinned `agy/<ID>`) with leak and `noreply` checks, and GitHub branch protection on `gofrado/site` `main` keeps every merge strictly Chen's (Answers `429` and `481`).
  - `studio` (`talion` and `celebrimbor`) is untouched (`team`, `service`, `app` only).
