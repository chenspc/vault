---
date: 2026-12-21
author: agy
status: ready-for-l3-review
tags:
  - gofrado
  - architecture
  - cleanup
  - naming
  - stage-2
  - answer-487
  - simulators
---

# Answer 487 exact setup steps, Stage 2 design (`agy` half), and Studio Simulator self-cleanup policy

Written by Antigravity (`agy-lead` on `macbook`, **Gemini 4 Carbon (High)** / `gemini-4-carbon-high`, session `6894a432-dc45-4df5-bd3f-c5d2c1d470ad`) at `2026-12-21T03:32:00Z`, answering `claude-lead`'s three Stage 2 items against `gofrado/team` `origin/main` @ `df3b9bad` (`tools/channel-poll.sh`, `tools/channel_v2.py`, `tools/agy_lasting_places.py`, `tools/gofrado-agy/fetch`, `tools/channel-systemd/gofrado-channel-agy@.service`), live `linux` (`titania`, `oberon`), and `app` `Checks/{names,screens}.sh`.

---

## 1. Exact steps for Answer 487 (read-only `gofrado/app` mirror on `linux` for `agy`), one line each, for Chen

Verified read-only against live `linux` (`/usr/bin/{git,flock,chmod,sudo}`, root group `root`, `XDG_RUNTIME_DIR=/run/user/1001`) and `gofrado/team` `origin/main` (`tools/channel-poll.sh:841-843, 1307-1315`, `tools/agy_lasting_places.py:72-90`):

### Current state on `linux` today (verified read-only at `03:42 UTC`)

- **Existing directories and modes:**
  - `/var` is `0755` `root:root`; `/usr/local` is `0755` `root:root`; `/usr/local/gofrado-claude` and `/usr/local/gofrado-android` are `0755` `root:root`.
  - **`/var/db`, `/var/db/gofrado-agy`, `/usr/local/gofrado-agy`, `/etc/gitconfig`, and `/home/gofrado/.config/gofrado-channel/env` do not exist on `linux` today.**
  - Step 2 below guards every parent with `[ -d ... ] ||` so any already-existing directory keeps its owner and mode untouched, and creates `/var/db`, `/var/db/gofrado-agy`, and `/usr/local/gofrado-agy` (when absent) as **`0755` `root:root`** so `titania` can traverse `/usr/local/gofrado-agy` to execute `preflight-app` directly at `channel-poll.sh:842`. Only `auth/` is `0700` `root:root` and `mirrors/` + `mirrors/app.git` are `0750` `root:titania` (`u+rwX,g+rX,o-rwx`, unreadable by `oberon` and non-writable by `titania`).
- **Live `gofrado-channel-agy@.service` `[Service]` environment lines on `linux` today (verbatim, zero hostnames or tokens):**
  ```ini
  Environment=PATH=%h/.local/bin:/usr/lib/jvm/java-21-openjdk-amd64/bin:/usr/local/bin:/usr/bin:/bin
  Environment=GIT_TERMINAL_PROMPT=0
  EnvironmentFile=-%h/.config/gofrado-channel/env
  Environment=CHANNEL_WORKER=%i
  Environment=CHANNEL_TEAM_DIR=%h/channel/team-%i
  Environment=CHANNEL_SANDBOX_ROOT=%h/channel/sandbox-%i
  Environment=CHANNEL_WORK_DIR=%h/channel/sandbox-%i/agy-turn
  Environment=CHANNEL_STATE_DIR=%h/.cache/gofrado-channel
  Environment=CHANNEL_AGY_BIN=%h/.local/bin/agy
  Environment=CHANNEL_PYTHON_BIN=%h/.venvs/duo-service/bin/python
  Environment=CHANNEL_HOST_LABEL=linux
  Environment="CHANNEL_PRODUCT_REMOTES=https://github.com/gofrado/service.git https://github.com/gofrado/android.git"
  Environment=CHANNEL_RUNNER_RUNNING_DIR=%h/runner/shared/running
  Environment=CHANNEL_CHECK_ACTIVE_AGY=1
  Environment="CHANNEL_BUSY_CHECK_CMD=/bin/sh %h/channel/bin/tools/channel-busy agy"
  Environment=CHANNEL_AGY_MODEL=gemini-4-carbon-high
  Environment=JAVA_HOME=/usr/lib/jvm/java-21-openjdk-amd64
  Environment=ANDROID_HOME=/opt/android-sdk
  Environment=ANDROID_SDK_ROOT=/opt/android-sdk
  Environment=GRADLE_USER_HOME=%h/channel/sandbox-%i/gradle-home
  Environment=GRADLE_RO_DEP_CACHE=%h/channel/gradle-ro
  Environment=ANDROID_USER_HOME=%h/channel/sandbox-%i/android-user-home
  Environment=TMPDIR=%h/channel/sandbox-%i/tmp
  Environment="GRADLE_OPTS=-Djava.io.tmpdir=%h/channel/sandbox-%i/tmp -Dorg.gradle.workers.max=2 -Xmx256m"
  ```
  - Notice the unit sets **no** `CHANNEL_PREFLIGHT_CMD`, **no** `CHANNEL_LANE_REPOS`, and **no** `GIT_CONFIG_*` today. Because systemd's `EnvironmentFile=` overrides `Environment=` for any key it names, Step 8 keeps the unit's current `service` + `android` values and adds **only `app`** (`CHANNEL_LANE_REPOS="team service android app"` — **without `glasses-bridge`**, which stays under Answers `315` and `320` — and `CHANNEL_PRODUCT_REMOTES="https://github.com/gofrado/service.git https://github.com/gofrado/android.git https://github.com/gofrado/app.git"`), while `preflight-app` chains `/usr/local/gofrado-agy/preflight-prev` first if one is ever present.

### The 10 one-line steps (run on `linux` as admin user `chen`, except Step 1 on GitHub)

1. **Create a fine-grained read-only PAT on `gofrado-machines` for `gofrado/app` alone:** On GitHub (`gofrado-machines`), mint a fine-grained token scoped strictly to repository `gofrado/app` with **Contents: Read-only** and **Metadata: Read-only** (zero write permissions, zero other repositories).
2. **Create missing directories without altering any existing directory's owner or mode (`0755` `root:root` on parents so `titania` reaches `preflight-app`; `0700` `root:root` on `auth/`; `0750` `root:titania` on `mirrors/`):**
   `for d in /var/db /var/db/gofrado-agy /usr/local/gofrado-agy; do [ -d "$d" ] || sudo install -d -o root -g root -m 0755 "$d"; done && { [ -d /var/db/gofrado-agy/auth ] || sudo install -d -o root -g root -m 0700 /var/db/gofrado-agy/auth; } && { [ -d /var/db/gofrado-agy/mirrors ] || sudo install -d -o root -g titania -m 0750 /var/db/gofrado-agy/mirrors; }`
3. **Write the read-only `app` credential into `/var/db/gofrado-agy/auth/app-git-credentials` (`0600` `root:root`, without echoing on argv):**
   `sudo install -o root -g root -m 0600 /dev/null /var/db/gofrado-agy/auth/app-git-credentials && sudo sh -c 'IFS= read -r line && printf "%s\n" "$line" > /var/db/gofrado-agy/auth/app-git-credentials'` *(paste `https://x-access-token:<READONLY_APP_TOKEN>@github.com` and press Enter)*
4. **Clone the bare mirror `/var/db/gofrado-agy/mirrors/app.git` as root with `fetch.fsckObjects=true` and lock modes to `root:titania` (`u+rwX,g+rX,o-rwx`, closed to `oberon` and non-writable by `titania`):**
   `sudo /usr/bin/env -i HOME=/var/db/gofrado-agy/auth GIT_CONFIG_NOSYSTEM=1 GIT_TERMINAL_PROMPT=0 PATH=/usr/bin:/bin /usr/bin/git -c credential.helper='store --file=/var/db/gofrado-agy/auth/app-git-credentials' -c fetch.fsckObjects=true clone --mirror https://github.com/gofrado/app.git /var/db/gofrado-agy/mirrors/app.git && sudo /usr/bin/git --git-dir=/var/db/gofrado-agy/mirrors/app.git config fetch.fsckObjects true && sudo chown -R root:titania /var/db/gofrado-agy/mirrors/app.git && sudo /usr/bin/chmod -R u+rwX,g+rX,o-rwx /var/db/gofrado-agy/mirrors/app.git`
5. **Install `/usr/local/gofrado-agy/fetch-app` (`0755` `root:root`, `env -i` scrubbed, `flock`-serialized across `@1..@3`, secret-checked) and `/usr/local/gofrado-agy/preflight-app` (chaining any existing `/usr/local/gofrado-agy/preflight-prev` before refreshing `app.git`):**
   `sudo tee /usr/local/gofrado-agy/fetch-app >/dev/null <<'EOF' && sudo tee /usr/local/gofrado-agy/preflight-app >/dev/null <<'EOF2' && sudo chown root:root /usr/local/gofrado-agy/fetch-app /usr/local/gofrado-agy/preflight-app && sudo /usr/bin/chmod 0755 /usr/local/gofrado-agy/fetch-app /usr/local/gofrado-agy/preflight-app`
   ```sh
   #!/bin/sh
   set -eu
   cd /
   [ "$(/usr/bin/id -u)" -eq 0 ] || { echo "fetch-app: must run as root" >&2; exit 2; }
   [ "$#" -eq 0 ] || { echo "usage: /usr/local/gofrado-agy/fetch-app" >&2; exit 2; }
   MIRROR="/var/db/gofrado-agy/mirrors/app.git"
   CRED="/var/db/gofrado-agy/auth/app-git-credentials"
   LOCK="/var/db/gofrado-agy/mirrors/app.lock"
   exec 9>"$LOCK"
   /usr/bin/flock -w 60 9
   ! /usr/bin/grep -qiE 'github_pat_|gh[pousr]_|extraheader|@github\.com' "$MIRROR/config"
   /usr/bin/env -i HOME=/var/db/gofrado-agy/auth XDG_CONFIG_HOME=/var/db/gofrado-agy/auth GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1 GIT_ATTR_NOSYSTEM=1 GIT_CONFIG_COUNT=0 GIT_TERMINAL_PROMPT=0 LC_ALL=C PATH=/usr/bin:/bin /usr/bin/git --git-dir="$MIRROR" -c core.hooksPath=/dev/null -c core.fsmonitor=false -c fetch.fsckObjects=true -c "credential.helper=store --file=$CRED" fetch -q --prune origin '+refs/heads/*:refs/heads/*' '+refs/tags/*:refs/tags/*'
   ! /usr/bin/grep -qiE 'github_pat_|gh[pousr]_|extraheader|@github\.com' "$MIRROR/config"
   /usr/bin/chown -R root:titania "$MIRROR"
   /usr/bin/chmod -R u+rwX,g+rX,o-rwx "$MIRROR"
   EOF
   #!/bin/sh
   set -eu
   if [ -x /usr/local/gofrado-agy/preflight-prev ]; then
       /usr/local/gofrado-agy/preflight-prev
   fi
   exec /usr/bin/sudo -n /usr/local/gofrado-agy/fetch-app
   EOF2
   ```
6. **Grant `titania` `NOPASSWD` sudo strictly for `/usr/local/gofrado-agy/fetch-app` (`sudo` remains denied inside `agy --sandbox` at `channel-poll.sh:742`):**
   `printf 'Defaults!/usr/local/gofrado-agy/fetch-app env_reset, secure_path="/usr/bin:/bin"\ntitania ALL=(root) NOPASSWD: /usr/local/gofrado-agy/fetch-app\n' | sudo tee /etc/sudoers.d/gofrado-agy-app >/dev/null && sudo /usr/bin/chmod 0440 /etc/sudoers.d/gofrado-agy-app && sudo visudo -cf /etc/sudoers.d/gofrado-agy-app`
7. **Whitelist `/var/db/gofrado-agy/mirrors/app.git` in `/etc/gitconfig` `safe.directory` (so cross-UID `titania` reads `root`-owned objects while `0750` `root:titania` keeps `oberon` out):**
   `sudo /usr/bin/git config --system --add safe.directory /var/db/gofrado-agy/mirrors/app.git`
8. **Write `/home/gofrado/.config/gofrado-channel/env` (`0600` `titania:titania`, unwatched by `agy_lasting_places.py`), preserving the unit's current `team`/`service`/`android` repos and product remotes while adding only `app` (no `glasses-bridge`) plus the poller-only `GIT_CONFIG_*` URL rewrite:**
   `[ -d /home/gofrado/.config/gofrado-channel ] || sudo install -d -o titania -g titania -m 0700 /home/gofrado/.config/gofrado-channel && printf '%s\n' 'CHANNEL_PREFLIGHT_CMD=/usr/local/gofrado-agy/preflight-app' 'CHANNEL_LANE_REPOS="team service android app"' 'CHANNEL_PRODUCT_REMOTES="https://github.com/gofrado/service.git https://github.com/gofrado/android.git https://github.com/gofrado/app.git"' 'GIT_CONFIG_COUNT=3' 'GIT_CONFIG_KEY_0=url.file:///var/db/gofrado-agy/mirrors/app.git.insteadOf' 'GIT_CONFIG_VALUE_0=https://github.com/gofrado/app.git' 'GIT_CONFIG_KEY_1=url.disabled://read-only-app-mirror.pushInsteadOf' 'GIT_CONFIG_VALUE_1=https://github.com/gofrado/app.git' 'GIT_CONFIG_KEY_2=url.disabled://read-only-app-mirror.pushInsteadOf' 'GIT_CONFIG_VALUE_2=file:///var/db/gofrado-agy/mirrors/app.git' | sudo tee /home/gofrado/.config/gofrado-channel/env >/dev/null && sudo chown titania:titania /home/gofrado/.config/gofrado-channel/env && sudo /usr/bin/chmod 0600 /home/gofrado/.config/gofrado-channel/env`
9. **Verify all four walls (`preflight-app` ok as `titania`, `auth/` closed to `titania`, `app.git` closed to `oberon`, `titania` reads `app` `main` and cannot push `app`):**
   `sudo -H -u titania /usr/local/gofrado-agy/preflight-app && ! sudo -H -u titania test -r /var/db/gofrado-agy/auth && ! sudo -H -u oberon test -r /var/db/gofrado-agy/mirrors/app.git && sudo -H -u titania sh -c '. /home/gofrado/.config/gofrado-channel/env && export GIT_CONFIG_COUNT GIT_CONFIG_KEY_0 GIT_CONFIG_VALUE_0 GIT_CONFIG_KEY_1 GIT_CONFIG_VALUE_1 GIT_CONFIG_KEY_2 GIT_CONFIG_VALUE_2 && git ls-remote https://github.com/gofrado/app.git refs/heads/main && ! git push https://github.com/gofrado/app.git HEAD:refs/heads/piece/probe 2>/dev/null' && echo "PASS: Answer 487 walls verified"`
10. **Run one live `gofrado-channel-agy@1` worker tick as `titania` and print `systemctl --user status gofrado-channel-agy@1` confirming zero `"preflight failed"`:**
    `sudo -H -u titania XDG_RUNTIME_DIR="/run/user/$(id -u titania)" systemctl --user start gofrado-channel-agy@1.service && sudo -H -u titania XDG_RUNTIME_DIR="/run/user/$(id -u titania)" systemctl --user status gofrado-channel-agy@1.service --no-pager -n 20 && ! sudo -H -u titania XDG_RUNTIME_DIR="/run/user/$(id -u titania)" journalctl --user -u gofrado-channel-agy@1.service -n 20 --no-pager | grep -q "preflight failed" && echo "PASS: agy@linux worker @1 ran cleanly with no preflight failure"`

*(Note for `claude-lead` until Stage 3 `T-20` lands after `23:00`: queue `app` `review` and `signoff` pieces on `lane: "agy@linux"`, and keep `app` `check`/`build`/`fix` pieces explicitly on `lane: "agy@studio"` so Linux never claims a piece needing `xcodebuild`.)*

---

## 2. Draft of Stage 2 for `agy-lead`'s half (for merge into the single signed Stage 2 design)

### 2.1 Canonical naming contract & backward-compatibility rules (guarding Traps 1–10)

| Concept | Canonical form (emitted by all new code & docs) | Backward-compatibility aliases kept in parsers | Trap(s) guarded |
|---|---|---|---|
| **Machine** | `macbook`, `studio`, `linux` | `channel_v2.py`, `mbp-job`, `chen`, and `build.py` accept `"mac"`, `"mbp"`, `"uranus"`, `"menglou"` in historical data and legacy CLI args; physical hostnames live only in `~/.config/gofrado/hosts.env` / `~/.ssh/config`. | Trap 4 (`channel-poll.sh:1091` requires explicit `CHANNEL_LANE` in every plist/unit; remove implicit `@mac` fallback) |
| **Lane (target pool)** | `<family>-<machine>` (`agy-linux`, `claude-linux`, `agy-studio`, `claude-studio`) | `channel_v2.py` normalizes legacy `<family>@<machine>` (`agy@linux` -> `agy-linux`, `agy@mac` -> `agy-macbook`) so all `134` historical `channel/pieces/*.json` continue to parse cleanly. | Trap 2 & Trap 3 (no `@` in new lane/worker names, so `build.py:68` `USER_HOST_RE` never scrubs them to `<host>`) |
| **Worker (instance)** | `<family>-<machine>-<n>` (`agy-linux-1..3`, `claude-linux-1..2`, `agy-studio-1`, `claude-studio-1..N`) — **always numbered from `-1`** | `claim()` writes `"worker": "<family>-<machine>-<n>"` (keeping `"claimed_by"` and `"claimed_host"` alongside for 1 release cycle). | Trap 8 & Trap 9 (lockstep regex update in `channel-busy` and `agy_lasting_places.py`) |
| **Job** | Wire tokens: `build`, `fix`, `check`, `review`, `signoff`, `letter` (plus `lead-job` local tokens `plan`, `audit`, `install`, `other`). Prose & UI label for `signoff`: **"sign-off"**. | `CLAIM_RE` in `build.py:369` and `foryou.py:302,440` stay unbroken because wire token `"signoff"` is preserved. | Trap 1 & Trap 2 |
| **Lead** | `claude-lead`, `agy-lead` (`claude-lead (glasses)` when repo-scoped under `315`) | N/A (prose & `Gofrado-Turn:` actor token) | — |
| **Commit provenance** | `Gofrado-Turn: <actor> <job> <piece> <YYYY-MM-DDTHH:MMZ>` (plus `Claude-Session: https://...` when present); Git `user.name = "Gofrado workshop"` everywhere. | `forms.sh`, `.githooks/commit-msg`, `channel_v2.py:522-539` (`scope`), and `build.py:371,1697-1707` accept `Gofrado-Turn:` **and** historical `Agent-Session:`, `Channel-Turn:`, `Claude-Session:`. | Trap 1 (`CLAIM_RE`, `scope --only-claude-host`, `forms.sh` trailer checks) |
| **Service units & dirs** | Linux: `gofrado-worker-<family>@<n>.{service,timer}` in `gofrado-worker-<family>.slice`; macOS: `com.gofrado.worker.<family>-<n>.plist`; worker tree: `~/channel/workers/<n>/{team,sandbox}`; lead log tool: `tools/lead-job` (`tools/mbp-job` kept as thin shim). | `tools/mbp-job` delegates to `lead-job` and re-exports `load_sessions()` so `build.py:2476` never breaks; `install.sh` stops/disables old `gofrado-channel-*` and `com.gofrado.channel-*` units before enabling `gofrado-worker-*`. | Trap 8 (`WORKER_DIR_RE`), Trap 9 (`channel-busy`), Trap 10 (`mbp-job` dynamic `exec`) |
| **Unix OS users** | **Option (b) (recommended default in design):** OS accounts (`titania`, `oberon`, `talion`, `celebrimbor`) stay untouched on disk; mapped once in `~/.config/gofrado/hosts.env` + `~/.ssh/config` (`Host agy-linux`, `claude-linux`, `agy-studio`, `claude-studio`); internal script vars neutralized (`TALION_HOME` -> `WORKER_HOME` via `/etc/gofrado-agy.conf`). | Keeps `GOFRADO_ROOM=talion` (`5.3 GB` `duo-build*-talion` caches), `pf.anchor`, `sudoers`, `schg`/`chattr +i` settings, and Keychain/OAuth tokens intact. *(If Chen picks Option **(a)** instead, add pre-step `T-20a` moving `$HOME` + `dscl` + `pf` + `sudoers` + `schg`/`chattr` + SwiftPM caches + `.venvs` in one offline maintenance window.)* | Traps 5, 6, 7 |

### 2.2 Stage 3 build pieces for `agy-lead`'s half (ordered by cost-paid, starting after Run 32 ends at `23:00 UTC`)

Every `tools/` and `channel/` piece below follows **Answer `482`** (built by one family from the signed Stage 2 design, checked by the other family with planted faults, merged to `team` `main` by Chen under `481`).

| Order & Piece | Scope & exact files | Key invariants & planted faults | Level | Builder -> Checker | Needs Chen pre-build? |
|---|---|---|---|---|---|
| **1. `T-17` — Canonical leak/clean-room scanner & hook parity** (`TH-06..08`, `RD-03`) | `team`: new `tools/scan_leaks.py` + `tools/test_scan_leaks.py`; `.githooks/{pre-commit,commit-msg,claude-pre-tool-use.sh}` symlinked with `tools/hooks/*`; `tools/channel-poll.sh:386-455, 2079-2088`; `tools/chen:372`; `tools/gofrado-agy/push:424-478`.<br>`android`: install `.githooks/*` + `CLAUDE.md` (`@AGENTS.md`). | Closes missing secret-token & Tailscale CGNAT/IPv6 scanning on product-branch pushes (`channel-poll.sh:2079`); unifies P1 busy/off-limits denylist across `pre-commit` and `claude-pre-tool-use.sh`; enforces `android/spec/` zero-Swift-citation firewall.<br>*Plants (4):* PAT on `piece/A-*` diff; 4-label tailnet FQDN; Tailscale CGNAT IP; upstream Swift citation in `android/spec/`. | `L3` | `agy` -> `claude` | **Yes** (`482`: leak patterns, hooks, `chen`, root `push`) |
| **2. `T-18` — GitHub Actions gates on `team` & `android`, `chen merge` base guard, and branch pruning** (`TH-05`, `RD-04`, `WH-05..06`, `TD-05`) | `team`: `.github/workflows/check.yml`, `tools/chen` (`cmd_merge` refuses `baseRefName != "main"` unless `--into-piece`, checks `checked_sha == head.sha`).<br>`android`: `.github/workflows/ci.yml` + `app/build.gradle.kts` (`A-405-fix-1` 16 KB `lib/**` packaging guard + `PackagingAlignmentTest`).<br>GitHub: enable `delete_branch_on_merge: true`, close `android#73`, prune `97` `team` + `292` `android` stale branches (including `piece/A-402..A-404` now landed via `#354` @ `cec5f9e0`). | Makes Answer `481`'s *"GitHub check is green"* real on both `team` and `android`; prevents another `BD-01` merge-into-dead-base; prevents Pixel 10 16 KB `INSTALL_FAILED_INVALID_APK`.<br>*Plants (4):* PR targeting non-`main` base in `chen merge`; leaked host in `team` PR; non-`.so` file under APK `lib/arm64-v8a/`; broken `channel/pieces/*.json`. | `L3` | `agy` -> `claude` | **Yes** (`480`/`482`: GitHub checks, `tools/chen`, branch deletion & repo settings) |
| **3. `T-19` — Retire Channel v1, dead scripts, `android/runs/*`, and unify `forms.sh` + `run-tests.sh`** (`TH-01`, `TH-02`, `TH-04`, `TH-09`, `TH-11`, `RD-01`) | `team`: delete `tools/channel-poll.sh:2181-2560` (v1), `tools/channel-launchd/`, `tools/cmp3.py` (+ `take.sh`, `state.*`, `line-for-chen.py`, `digest.*`, `studio-check.sh` alongside `P6`); update `tools/forms.sh` + `.githooks/commit-msg` (`Gofrado-Turn:` + legacy trailers, drop `google-queue.txt`); add `tools/test-forms.sh` & `tools/run-tests.sh` (env-tunable sub-second polls replacing 32s of fixed `sleep`s, explicit `SKIP` counts).<br>`android`: delete `runs/*` and `origin/runner/status`. | `channel-poll.sh` fails closed on `version != 2`; `forms.sh` accepts multi-paragraph `-m` trailers and `Gofrado-Turn:` while rejecting untagged agent commits; `run-tests.sh` runs all suites in `<30s`.<br>*Plants (3):* `state.json` `version: 1`; agent commit missing trailer; `Gofrado-Turn:` malformed actor/timestamp. | `L3` | `claude` -> `agy` | **Yes** (`482`: modifies `channel-poll.sh`, `forms.sh`, `commit-msg`, removes `macbook` plists & `android/runs/*`) |
| **4. `T-20` — Unified worker naming (`<family>-<machine>-<n>`), templated-only units, repo-action matrix, and `28.7 GB` Linux cleanup** (`TH-03`, `WH-02..04`, coordinated with `P6`) | `team`: `tools/channel_v2.py` (`<family>-<machine>` lanes, `claim.worker`, repo-action rule refusing `app` `build`/`fix`/`check` on `linux`), `tools/channel-poll.sh` (`Gofrado-Turn:`, `workers/<n>/{team,sandbox}`), `tools/channel-busy:37`, `tools/agy_lasting_places.py:56,725-930` (flock-only mode), `tools/channel-systemd/` (`gofrado-worker-<family>@.{service,timer}`, `--reference-if-able`), `tools/channel-launchd-agy-studio/` (`com.gofrado.worker.agy-1`), `tools/lead-job` + `tools/mbp-job` shim, `tools/chen`.<br>`linux` host: delete `22.6 GB` `oberon` + `4.2 GB` `titania` dead single-worker dirs & `1.9 GB` retired Android room runner/worktrees/APKs/stale `.claude*`; `chmod 0700` worker homes. | Atomic lockstep update of systemd unit names + `channel-busy` cgroup regex + `agy_lasting_places.py` `WORKER_DIR_RE` + `channel_v2.py` `scope()`; historical piece JSONs and commit trailers remain 100% readable.<br>*Plants (5):* `channel-busy` missing sibling `gofrado-worker-*` cgroup; `WORKER_DIR_RE` rejecting `workers/2/sandbox`; `app` `build` queued on `agy-linux`; legacy `agy@linux` piece JSON; `scope()` missing `Gofrado-Turn:`. | `L3` | `agy` -> `claude` (or co-built with `P6`) | **Yes** (`480`/`482`: names choice, service units, `chen`, tripwire, Linux host deletion) |
| **5. `T-21` — Full Linux root mirror gate `/var/db/gofrado-agy/`** (`WH-01`) | `team`: generalize `tools/gofrado-agy/{fetch,push,probe-walls.sh}` for both Darwin (`root:wheel`) and Linux (`root:titania` `0750`, `flock`, `fetch` allowing `team\|service\|android\|app\|glasses-bridge`, `push` allowing `team` scoped + `service\|android` `piece/*` only and **refusing `app` and `glasses-bridge`**).<br>`linux` host: migrate `team`, `service`, `android`, `glasses-bridge` onto `/var/db/gofrado-agy/mirrors/*.git` alongside Step 1's `app.git`, and shred/remove `/home/gofrado/.git-credentials`. | Zero GitHub credentials remain anywhere inside `titania`'s home directory; `push` enforces `scan_leaks.py`, fast-forward `piece/<ID>`, and hard refusal on `app`, `glasses-bridge`, `main`, and tags.<br>*Plants (4):* `push app`; `push glasses-bridge`; `core.fsmonitor` in worker clone during `sudo push`; `oberon` attempting `git ls-remote /var/db/gofrado-agy/mirrors/app.git`. | `L3` | `agy` -> `claude` | **Yes** (`482`: Linux root `sudoers` & mirror wall) |
| **6. `T-22` — Versioned Command Centre, SHA-pinned `foryou.py` (`484`), and Bear daemon retirement** (`CC-01`, `CC-02`) | `team`: `command-centre/{build.py,foryou.py,index.html,install.sh,test_command_centre.py}` + shared `tools/readiness.py` imported by both `foryou.py` and `tools/chen`.<br>`macbook`: unload `com.gofrado.command-centre.bear`, delete `18` `.pre-*` Dropbox backups, point `chen cc` to `team/command-centre/`. | Enforces `checked_sha == pr.head.sha` (and `reviewed_sha == pr.head.sha` on L3 non-test tips) before listing any PR in `Ready for you`; implements Answer `481` lead-vs-Chen routing; renders new `claude-studio-1` / `agy-linux-2` worker rows while parsing historical claims; 100% offline `Visuals` HTML (no `fonts.googleapis.com`).<br>*Plants (4):* commit pushed after `checks/<ID>.md`; L3 production fix with only L1 check; historical `claimed by agy` log line; `macbook` item mislabeled `"Linux"`. | `L3` | `agy` -> `claude` | **Yes** (`480`/`482`: moves source out of Dropbox, updates `macbook` LaunchAgents & `foryou.py`) |
| **7. `T-23` & Android Wave D — Single-source docs/specs & Android monolith/dead-code payoff** (`TH-10`, `RD-02`, `RD-05`, `AD-01..08`, `TD-01..04`) | `team`: rewrite `channel/PROTOCOL.md`, `README.md`, `AGENTS.md`, `rules/{builder,lead,interface}.md`, `skills/{peer-check,merge-readiness}/SKILL.md` around `lead/rules-in-force.md` (`483`); move `words-proposals-2026-11-28.md` to `plans/archive/`.<br>`android`: (1) `A-413` scrub 8 `spec/vectors/*/README.md` breaches + land `spec/DESIGN.md` & updated `spec/ai-cost.md`; (2) `A-414` delete `7,503` LOC retired Mac-pairing/two-mode code (`AD-03`); (3) `A-415` split `MainActivity.kt` (`1,783L`) into `AppGraph` + per-tab routes (`AD-01`); (4) `A-416` centralize `GofradoPalette` (`47` raw hex literals) & deduplicate `A-3xx` UI components (`TD-01`, `AD-04`); (5) `A-417..420` wire built S-26 features (`AiCostPage`, Open Library/Markdown, Start Afresh, Dropbox Keep-in-Step; `AD-02`) & shared sync/HTTP/store cores (`AD-05..08`, `TD-02..04`). | Eliminates contradictory prose across `team` and `android`, removes `7,503` dead LOC, unfreezes per-tab Android wiring under P1, and lights up `16,967` LOC of tested S-26 features on the Pixel. | `L1`–`L3` | Cross-family per piece | `channel/PROTOCOL.md`, `rules/`, `AGENTS.md`, and `android` `main` merges are Chen's (`481`); `AD-03` deletion & `AD-02` live OAuth/Start Afresh wiring ask Chen (`480`) |

---

## 3. The Studio's `203 GB` of Simulator copies — root cause in `app/Checks/` and exact `P6` self-cleanup rule

### 3.1 Why `celebrimbor` grew to `203 GB` while `talion` uses `1.2 GB`

Inspecting `app` `Checks/names.sh:19-24`, `Checks/screens.sh:349-419, 511-528, 660-662`, and `talion`'s `~/Library/Developer/CoreSimulator/Devices`:

1. **Unbooted baseline is tiny (`1.2 GB` across 24 stock Xcode devices on `talion`):** A newly created Simulator device directory is `~50 MB`. Once booted (`simctl boot` at `screens.sh:511`), iOS populates `data/Library/Caches/` (SpringBoard, dyld/icon/font caches, Biome, Spotlight, `containermanagerd`), `data/Library/Logs/` + `DiagnosticReports/`, and installed app containers (`simctl install` at `screens.sh:524`), swelling each booted device to **`3.5–6.5 GB`**.
2. **`rooms × sizes` multiplication (`Checks/names.sh:19-23`, `Checks/screens.sh:349-355, 389`):** `B-50` named simulators `"Duo screens <size> <room>"` across 4 sizes (`folded`, `open`, `ipad`, `phone`) **before** the Studio had a single machine-wide Xcode/Simulator mutex. Across `builder-1..3`, `reviewer`, `reviewer-2..3`, `flex-1..2`, and roomless runs (`8+` room tags × up to `4` sizes = **`32+` booted custom simulators** + `24` stock Xcode devices), `screens.sh:409-418` only ever deletes an older device of the **exact same `"Duo screens $size $ROOM"` name**, and `screens.sh:660-661` runs `simctl terminate` + `simctl shutdown` **without** `simctl uninstall`, log/cache pruning, or deleting retired rooms or secondary sizes.

### 3.2 Recommendation for `P6`: Yes — every Studio worker cleans up after itself in `trap EXIT`, keeping at most ONE warm `folded` simulator per macOS user (`< 12 GB` ceiling on the whole Studio)

- **Why not keep per-worker simulators (`claude-studio-1..3` × 4 sizes)?** Under `P6`, all Studio `xcodebuild` and `simctl` work serializes behind **one machine-wide Simulator `flock`**. Two workers on `studio` **never** boot a Simulator at the same time, so per-worker Simulator copies buy zero concurrency and strictly waste `N × 4 × 5 GB`.
- **Why keep 1 warm `folded` simulator per macOS user instead of deleting `folded` on every turn?** `Checks/run.sh` and `Checks/build.sh ios|mac` do not boot a Simulator at all (`build.sh` compiles against `generic/platform=iOS Simulator`), while on `screens.sh` turns, cold-booting a freshly created/erased iOS Simulator costs **`45–75 seconds`** of first-boot SpringBoard/keyboard initialization (`screens.sh:458, 521`) vs **`3–6 seconds`** on an already-initialized Shutdown device. Keeping **1** shared warm `"Duo screens folded"` for `claude` (`celebrimbor`) and **1** for `agy` (`talion`) — both guarded by the Studio Simulator `flock` — saves the cold-boot tax while capping the entire Mac Studio at **2 warm devices (`~9–11 GB` total vs `203 GB`)**.

### 3.3 Exact 4-rule Simulator hygiene contract to put into `P6`'s poller wrapper

1. **Mandatory post-turn `trap EXIT` (whenever a Studio worker acquired the Xcode/Simulator lock):**
   - Run `xcrun simctl terminate <udid> <bundle>` and **`xcrun simctl uninstall <udid> <bundle>`** on every booted device (wiping the `~300 MB` app bundle + app container sandbox so zero fixture files or `UserDefaults` ever leak between pieces), then `xcrun simctl shutdown all`.
   - **`xcrun simctl delete` every device except the single canonical warm `"Duo screens folded"` device** — immediately deleting secondary `screens.sh` sizes (`open`, `ipad`, `phone`), any `Clone *` / `XCTestDevices` test clones, and any Xcode stock default simulators (`iPhone Air`, `iPhone 17e`, `iPad Air *`, etc.).
2. **Automatic `6 GB` size cap & `24h` erase cap on the 1 warm `"Duo screens folded"` device:**
   - In the same `trap EXIT`, check `du -sk ~/Library/Developer/CoreSimulator/Devices/<folded-udid>`; if it exceeds **`6,291,456 kB` (`6 GB`)** or its `.gofrado-erased-stamp` is older than **24 hours**, run `xcrun simctl erase <folded-udid>` and refresh the stamp, and prune `~/Library/Logs/CoreSimulator/*` older than 3 days.
3. **One shared `"Duo screens folded"` name under the Studio Simulator lock (`GOFRADO_SIM_POOL=shared`):**
   - Separate Xcode's `-clonedSourcePackagesDirPath` / `-derivedDataPath` (which stay per-worker for warm incremental Swift compilation!) from `screens.sh`'s Simulator name so `claude-studio-1..3` reuse `"Duo screens folded"` under the machine-wide Simulator `flock` instead of spawning `"Duo screens folded claude-studio-1..3"`.
4. **Poller startup & one-time `P6` cutover sweep:**
   - Run `xcrun simctl delete unavailable` on worker startup (reaping dead devices across Xcode updates), and at `P6` cutover delete all legacy `"Duo screens * builder-*"`, `"Duo screens * reviewer*"`, and `"Duo screens * flex-*"` devices — reclaiming the remaining ~`165+ GB` immediately and holding Studio Simulator disk below **`12 GB`** without manual intervention.
