---
title: Hardened Multi-Host Coding-Agent Infrastructure Audit (Late 2026)
date: 2026-12-19
audience: coding-agents-and-operator
hosts:
  - macbook-pro-interactive
  - mac-studio-headless-aqua-ios-macos
  - ubuntu-x86_64-kvm-android-python
hard_constraints:
  - subscription_oauth_only_on_unattended_hosts (zero raw ANTHROPIC_API_KEY / GEMINI_API_KEY)
  - unprivileged_0700_agent_homes_with_dotfile_and_daemon_tripwire
  - strict_outbound_egress_firewall (macOS pf + CONNECT proxy; Linux bwrap + domain allowlist)
  - root_owned_bare_git_mirrors_and_push_gate (piece/* branches only; human-only merge to main)
  - cross_family_review_only (Anthropic <-> Google <-> optional OpenAI; never self-review)
approved_trial:
  - openai/codex-plugin-cc (interactive MacBook only; keep Stop review-gate disabled)
  - local read-only cross-CLI review runner (claude <-> agy <-> codex) + ast-grep
  - Roborazzi (offline Robolectric JVM with pre-cached jars on Ubuntu)
  - Xcode 27 xcrun mcp-server (scoped binary+subtree, no unsafe flag) + cameroncooke/AXe (Mac Studio Aqua session)
  - Maestro (local stdio MCP for cross-platform E2E smoke flows)
  - bdellegrazie/git-credential-github-app or Link-/gh-token (root push gate only)
  - Offline package caches (uv RO cache + UV_MALWARE_CHECK=1, Reposilite 127.0.0.1, SwiftPM mirrors)
  - Worktrunk (wt) for APFS/btrfs/XFS CoW build-cache sharing over plain git worktrees
  - Herdr v2 (herdr-core + herdr-app on interactive operator account ONLY; disable telemetry/auto-update)
steal_pattern_only:
  - Dropbox Nucleus DST (CanopyCheck + Trinity) + Hypothesis RuleBasedStateMachine + Room/GRDB migration suites
  - Stripe Blueprints deterministic wrapper + git write-tree checkpoints + 2-attempt retry cap
  - Polyglot ast-grep invariant linter + root-owned read-only JSONL cross-host status board
  - Orca in-memory per-host env/secret injection (no plaintext .env files)
  - Chorus quorum cross-family review pattern
explicitly_rejected:
  - Paradev 2.0 (fka Superset): cloud relay + mutates ~/.claude/settings.json & ~/.codex/config.toml
  - Orca (stablyai/orca): remote npm node-pty compilation + 24/7 PTY leak / Electron OOM cascades
  - Xum (fka Coder mux): custom API-key agent loop (no Claude/agy OAuth support)
  - Conductor (Meta): macOS-only, no BYO SSH hosts, 23h50m cloud sandbox hard kill
  - CodeRabbit / Greptile Cloud / Grok Build Bugbot (fka Cursor Bugbot) / Qodo SaaS / OSS PR-Agent
  - Jujutsu (jj) in unattended agent lanes: auto-snapshots secrets into evolog, breaks git worktree, weaker LLM priors
  - Compose Preview Screenshot Testing (AGP 9+): still alpha, API churn in AGP 9.5, no click flows
---

# Hardened Multi-Host Coding-Agent Infrastructure in Late 2026: Empirical Audit and Integration Blueprint

## 0. Context, Scope & Evidentiary Caveats

**Target Workshop:** Solo founder + multi-agent workshop shipping four codebases:
1. iOS + macOS native Swift/SwiftUI app (local SQLite/GRDB, CloudKit, Dropbox sync, Xcode + iOS Simulator)
2. Android Kotlin/Jetpack Compose app (Gradle, Room/SQLite, Dropbox sync)
3. Python 3.13 / FastAPI service and CLI evaluation suite
4. macOS + Android + MCP wearable companion bridge (audio/vision/BLE)

**Core Conclusion:** The existing hardened setup (`0700` unprivileged OS users, `pf`/`bwrap` outbound walls, root-owned bare Git mirrors + branch-scoped push gate, home-directory tripwires, subscription-OAuth cross-model review) is already ahead of most late-2026 commercial orchestrators. Adopting full replacement cockpits or SaaS PR bots would weaken security. High-ROI improvements come from narrow, local-first building blocks.

**Evidentiary Caveats & Late-2026 Market Shifts:**
- No neutral, comprehensive cross-tool benchmark exists for AI code reviewers; every vendor publishing comparative scores ranks itself first. No controlled late-2026 quantitative testbed specifically isolating Swift/SwiftUI or Kotlin/Compose state-bug recall was found (the cleanest reproducible local testbed used Python 3.12 + SQLite).
- Two primary-doc gaps are explicitly flagged: Paradev's exact initial `hosts add` binary transfer transport (remote `curl` vs SSH stream) and `AXe`'s non-GUI SSH/TCC behavior.
- Late-2026 acquisitions/rebrands affecting tool evaluation: SpaceX acquired Cursor (Aug 2026) and renamed it **Grok Build** (Nov 30, 2026); Meta acquired **Conductor** (Nov 2026); Superset became **Paradev** (Oct 2026); Coder's Mux became **Xum**; Qodo donated open-source **PR-Agent** to `The-PR-Agent/pr-agent` under MIT.

---

## 1. Executive Summary & Decision Matrix

| Tool / Pattern (Late-2026) | Firewall + Immutable Home Fit | Subscription / Cost | Data & Code Retention Risk | Effort | Verdict |
| --- | --- | --- | --- | --- | --- |
| Paradev 2.0 (fka Superset) | Incompatible (outbound Paradev Cloud Relay; installs `~/superset`, systemd/launchd; mutates `~/.claude/settings.json`) | MIT OSS; local free; Remote/Mobile Pro $20/mo ($16/yr); BYO subs | Moderate-High (traffic transits Paradev Relay; SOC 2 Type II) | Medium | Skip |
| Orca (`stablyai/orca`) | Poor (compiles `node-pty` via `npm` on Linux mismatch; writes `~/.orca-remote`, `~/.local/bin/orca`; heavy PTY leaks) | MIT OSS; $0; BYO subs | Low (direct SSH or `orca serve` tunnel) | Medium | Skip (Steal in-memory env injection) |
| Xum (fka Coder `mux`) | Incompatible (direct SSH works, but runs custom API-key loop; writes `~/.xum`, `~/mux`) | AGPL-3.0 OSS; $0; API keys only (no Claude OAuth) | Low (direct provider APIs) | High | Skip |
| Conductor (Meta) | Incompatible (macOS-only; no BYO SSH hosts; Cloud VMs hard-kill at 23h50m) | Closed; local free; Cloud Pro/Team unpublished | High on Cloud (managed cloud VMs); Low local | Low | Skip |
| Herdr v2 (`herdr-core` + `herdr-app`) | Compatible on Operator Account Only (plain OpenSSH, Rust daemon, zero relay; disable default telemetry & auto-update) | Apache-2.0 OSS; $0; BYO subs | Low (direct SSH; disable telemetry toggle) | Low (< 0.5 day) | Trial (MacBook/operator steering only) |
| CodeRabbit | Incompatible for local gate (SaaS GitHub App; self-host requires 500-seat min + license check-ins) | $24/dev/mo annual (Essentials) + $0.25/file over hourly cap | Moderate (SOC 2 + LLM ZDR, but 7-day encrypted cache & KB index on by default) | Low | Skip |
| Greptile (Cloud / Self-Hosted) | Incompatible (Cloud) / Heavy (Self-Host: Postgres+pgvector, Redis, Hatchet, BYO API keys) | Cloud: Starter free (50 cr), Pro $1/cr (no seats); Self-host: Enterprise | High Cloud (caches code/embeddings until revoked; opt-out AI training ON by default); Low Self-Host | High (Self-Host) | Skip |
| Grok Build Bugbot (fka Cursor Bugbot) | Incompatible (cloud-only SaaS; no BYOK or self-host) | Grok Premium ($30/mo+) + usage-based Bugbot billing | Moderate-High (ZDR under Privacy Mode, but Autofix keeps VM snapshots 30d & transcripts indefinitely) | Low | Skip |
| Qodo Commercial / OSS `PR-Agent` | Mixed (Qodo SaaS external; OSS `PR-Agent` self-hostable but needs API keys & is diff-only) | Qodo Pro Team $30/mo (~14-18 reviews); OSS `PR-Agent` MIT ($0 + API) | High on Qodo Free (trains by default); Low on OSS `PR-Agent` | Low-Med | Skip (Outperformed by local full-context CLI) |
| `openai/codex-plugin-cc` | Compatible (Interactive MacBook; local JSON-RPC stdio to local Codex CLI; keep `Stop` gate off) | MIT OSS; $0 extra (existing ChatGPT Plus/Pro OAuth) | Low (verify training opt-out in ChatGPT settings) | Trivial (< 1 hr) | Trial (Integration #1) |
| `chorus-codes/chorus` / `goadesign/chorus` | Mixed (`chorus-codes` pings home every 24h, lacks `agy` shim; `goadesign` local MCP `:9440` supports `agy`) | Apache-2.0 / OSS; BYO OAuth subs | Low-Moderate (`chorus-codes` 24h telemetry ping, no code) | Low | Steal Pattern Only |
| Local Cross-CLI Review + `ast-grep` | Native Fit (100% local in read-only worktree behind existing proxy; zero new SaaS or API keys) | $0 marginal (existing Claude/agy/Codex subs; MIT `ast-grep`) | Minimal (existing OAuth boundaries) | Low (< 0.5 day) | Trial (Integration #1) |
| Roborazzi (Offline Robolectric JVM) | Compatible with offline patch (`-Drobolectric.offline=true` + pre-cached jars; emits `results-summary.json`) | OSS; $0 | Zero (100% local Linux JVM) | Low (< 0.5 day) | Trial (Integration #2) |
| Paparazzi (`2.0.0-alpha05.1`) | Compatible (LayoutLib JVM offline; adds real `ViewRootImpl` dialogs & Gradle 9.3.1; no clicks) | OSS; $0 | Zero (100% local Linux JVM) | Low | Trial (Optional static complement) |
| Compose Preview Screenshot Testing (AGP 9+) | Compatible (LayoutLib offline; alpha, 4 GB heap, AGP 9.5 API churn, no clicks or a11y) | Google/AGP bundled; $0 | Zero (100% local Linux JVM) | Low | Skip (Until post-alpha) |
| Apple Xcode 27 `xcrun mcp-server` + `AXe` | Compatible on Mac Studio Aqua session (local stdio MCP / Homebrew; pre-approve signed binary + subtree; never unsafe flag) | Xcode bundled + MIT OSS (`AXe`); $0 | Zero (100% local Mac Studio) | Low (< 0.5 day) | Trial (Integration #2) |
| Maestro (`maestro mcp`) | Compatible (Apache-2.0 local CLI + stdio MCP; iOS Sim + Android) | Apache-2.0 OSS; $0 local | Zero (100% local) | Low-Med | Trial (Cross-platform E2E smoke) |
| `swift-snapshot-testing` + Room/GRDB + DST | Native Fit (100% offline unit/simulation tests) | OSS; $0 | Zero (100% local) | Low (< 1 day) | Steal Pattern Only |
| GitHub App Token Minter (`git-credential-github-app`) | Native Fit (root push daemon only; `0600 root:root` PEM; 1h repo-scoped in-memory tokens) | OSS Go/Rust or ~50-line script; $0 | Minimal (eliminates static PATs) | Low (< 0.5 day) | Trial (Integration #3) |
| Offline Package Caches (`uv` RO + `Reposilite` + SwiftPM) | Native Fit (enables `--offline` builds; keeps private creds out of sandboxes) | OSS; $0 | Zero (local RO/loopback; bind `Reposilite` to `127.0.0.1`) | Low-Med | Trial |
| Jujutsu (`jj` v0.48) | Dangerous in unattended lanes (`jj status` commits secrets permanently into `evolog`; breaks `git worktree`; no partial clones) | OSS; $0 | High local secret leak risk | High | Skip (Steal `git write-tree` undo) |
| Worktrunk (`wt` v0.85.1) | Compatible (Rust CLI over plain `git` worktrees; APFS/btrfs/XFS CoW build-cache sharing) | MIT/Apache-2.0 OSS; $0 | Zero (100% local) | Trivial | Trial (CoW build-cache sharing) |
| Stripe Blueprints / `CONTRACT.md` / Holdout Predicates | Native Fit (pure shell/Python harness logic) | Pattern only; $0 | Zero | Low (< 0.5 day) | Steal Pattern Only |

---

## 2. Section A: Remote Multi-Host Agent Cockpits & Multiplexers

### Architecture Comparison

| Cockpit | Remote Transport | Remote Internet Needed to Bootstrap? | Exact Remote Paths & Mutations | Proxy / Env Injection | Antigravity (`agy`) Support |
| --- | --- | --- | --- | --- | --- |
| Paradev 2.0 | Cloud Relay (outbound from host) | Likely yes (requires `curl`; `paradev update` pulls GitHub Release tarballs; initial `hosts add` transport undocumented) | `~/superset` (~360 MB), `~/.paradev/` (`config.json`, `host/<id>/manifest.json`, `host/<id>/host.db`, `worktrees/`, `sessions/`, `bin/`), `superset-host` systemd/LaunchAgent; mutates `~/.claude/settings.json` & `~/.codex/config.toml`; spawns with `--dangerously-skip-permissions` | `SUPERSET_*`, `.paradev/config.json`, `GH_TOKEN`; explicit `HTTPS_PROXY` pass-through undocumented | Built-in (docs note `agy` does not report "needs input" state) |
| Orca (`stablyai/orca`) | Direct SSH (`orcad`) or `orca serve` (`orca-ide serve` on Linux) over Tailscale/SSH tunnel (`-L 6768:127.0.0.1:6768`) | Conditional (compiles `node-pty` via `npm` on Linux mismatch; needs `build-essential` + `python3`) | `~/.orca-remote/` (`.orcad-pid`, fixed port `6768`), `~/.config/orca/daemon/daemon-v<N>.sock`, `~/orca/workspaces/`, `~/.local/bin/orca` shim | First-class in-memory per-host env & keychain/AWS/1Password injection (no `.env` files); bash wrapper uses `--rcfile`, skipping `~/.bashrc` | Terminal CLI only |
| Xum (`coder/xum`) | Direct SSH (`ssh2` + `openssh-client`) | Prebuilt/Docker (`server-bundle.js:3000`); no cloud relay | `~/.xum/`, `~/.mux/plans/`, `~/.xum/logs/mux.log`, `~/mux/<proj>/` | Own custom API-key agent loop (does not spawn `claude`/`agy` PTYs) | No (API-key loop only) |
| Conductor (Meta) | Managed Cloud VM only (no BYO SSH) | N/A (cloud sandbox; sleeps 20m idle; hard kill at 23h50m) | Local only: `~/conductor/workspaces/`, `~/.conductor/settings.json` | User/repo `Settings -> Environment` + env files (`CONDUCTOR_WORKSPACE_PATH`, `CONDUCTOR_PORT`) | Built-in local (Dec 2026) |
| Herdr v2 (`herdr-core` + `herdr-app`) | Plain OpenSSH (zero Herdr account or cloud relay); Rust daemon + GPUI/`libghostty` desktop + free iOS/Android | No (pre-install static Rust `hc` binary in `~/.local/bin`); `hc update` passes live PTY master FDs over UDS | `~/.config/herdr-core/`, `~/.config/herdr-app/`, `~/.local/state/herdr-core/default/default.sock` | Normal login shell / launchd / systemd env inheritance (`HTTPS_PROXY`, `NO_PROXY`, caches) | Supported (OSC 7501/7577; `agy` resume tracking) |

### Observer Co-Existence Pattern (Immutable-Home Preservation)
- Never install any cockpit inside unattended `0700` agent OS accounts.
- Run `herdr-core` (or plain `tmux`) strictly under a dedicated **interactive operator OS user** on Mac Studio and Ubuntu for live steering and debugging.
- Keep unattended lanes in isolated `0700` accounts; have each root-level lane wrapper append structured JSONL state (`host`, `repo`, `branch`, `family`, `phase`, `retry_count`, `last_exit`, `ts`) to root-owned `/var/log/agent-lanes/status.jsonl` (`0644`) for read-only observation over SSH.
- If trialing Herdr v2 on the operator account: disable default release telemetry (`Settings -> Privacy`) and disable background auto-updates (pin/build binaries yourself).

### Documented 2026 GitHub Failure Modes
- **Orca (`stablyai/orca`)**:
  - `#21556`: 24/7 headless PTY leak cascade -> 70 dangling PTYs, 44.9 GB RAM, saturated CPU, exhausted `/tmp` -> stalled heartbeats -> `ptyId: null` ghost tabs -> 15s remount loop with 2,707 `ViewTransition` abort errors -> React Error 185 & 3.97 GB V8 heap OOM.
  - `#13852` / `#21215`: version-hashed relay updates stranded live Claude sessions and spawned duplicate `claude --resume` on one transcript; `#26090` still fails `worktree rm` with `ECONNREFUSED` on dead `daemon-v39.sock` in `v1.4.224`.
  - `#9819`: hits 50-PTY cap (`SIGTERM` ignored by leaked shells; `--grace-time 0` disables reaping); `#11196`: `fs.opendir()` leak wedges multi-repo SSH; `#7721`: uncancellable `fs.listFiles` starves `fs.readDir` to 30s timeouts; `#15479`: uncaught exception on SFTP-sandboxed jump hosts; `#27178`: 3-min parked reconnect spinner on healthy links; `#28350`: dropped `ESC [ O` on laptop sleep; `#29059`: shared-home `orcad` port `6768` collisions.
- **Paradev (`ParadevAI/Paradev`)**: `#5320` / `#4868` (~4 GB V8 heap OOM loop on ~150k un-gitignored files, though un-reproduced by maintainer on fresh synthetic worktree); `#3235` (macOS EDR CPU spikes from unbuffered `scrollback.bin` writes + 2.5s `ps`/`lsof` scans, mitigated in `#3238`/`#3239`); `#6822` / `#7926` (stale `pty-daemon.js` orphans needing `pkill`); Linux AppImage explicitly labeled "experimental and untested".
- **Xum (`coder/xum`)**: `#5174` (cross-installation `~/.mux/plans/` deletion, fixed `#5611`); `#4889` (structural mutation gate blind to remote SSH background procs); `#3216` (cannot open existing remote checkouts without re-cloning).
- **Herdr v2 (`herdrdev/*`)**: `herdr-core#25` (split from v1 TUI server; no official core-native TUI yet); `herdr#5972` (setting `XDG_RUNTIME_DIR` in `~/.zshenv` breaks SSH socket discovery on macOS unless `HC_SOCKET` is pinned); `herdr-core#679` (`hc machine add` fails cryptically if remote shell rc exits non-zero); `herdr-core#652` (`proc_pidinfo` blocks core on slow network mounts); early macOS session drops & 100 ms output jitter reported by testers.

---

## 3. Section B: Whole-Codebase & Cross-Model Automated PR Review

### Verified Privacy, Storage & LLM ZDR Architecture

| Reviewer | Default Persistent Storage | Training on Private Repo Data | Underlying LLM ZDR | Self-Host / Local |
| --- | --- | --- | --- | --- |
| CodeRabbit | Encrypted sandbox repo+dep cache (up to 7 days) + Knowledge Base (Learnings, PR history, vector index/code graph). Requires BOTH `reviews.disable_cache: true` AND `knowledge_base.opt_out: true` to approximate ephemeral mode. Org data-retention toggle is irreversible once enabled. | Never (SOC 2 Type II) | Yes: OpenAI, Anthropic, Baseten ZDR on Trust Center | Enterprise only (500-seat min; still sends license/usage checks) |
| Greptile Cloud | Caches encrypted code on AWS + `pgvector` embeddings until repo access revoked (24h hard delete on org delete; backups up to 30d) | Opt-out ON by default ("De-Identified Data and AI Training" unless admin disables "Help us improve Greptile") | Yes: OpenAI, Anthropic, Baseten, Together AI ZDR on Trust Center | Enterprise self-host (Docker Compose / Helm; Postgres+pgvector, Redis, Hatchet, BYO LLM APIs, air-gap capable) |
| Grok Build Bugbot (fka Cursor Bugbot) | Diffs: no separate Bugbot retention SLA. Autofix / Cloud Agents: encrypted VM snapshots kept 30d rolling (not deletable on demand) + transcripts kept indefinitely; incompatible with Legacy Privacy Mode | Never when Privacy Mode enforced (SOC 2 Type II, ISO 27001/42001) | Most routed models, EXCEPT specific models (e.g., Opus with cyber safeguards disable ZDR) | No (cloud-only SaaS; no BYOK) |
| Qodo Hosted (fka Qodo Merge) | Paid tiers deleted within 48h (immediate ZDR on Enterprise); SOC 2 Type II | Free tier trains by default (opt-out exists); Paid/Enterprise never trains | Claims OpenAI ZDR on paid/Enterprise | Enterprise on-prem/air-gapped (Pro Team $30/mo is cloud-only) |
| OSS `PR-Agent` (`The-PR-Agent/pr-agent`) | None on review-vendor servers (MIT, zero telemetry) | Governed solely by your LLM API endpoint | Depends on direct API contract | Yes (CLI/Docker/Actions), but requires raw API keys or Ollama |
| `openai/codex-plugin-cc` | None on middleware; local JSON-RPC 2.0 stdio to local `codex` CLI (`codex login`) | Governed by ChatGPT/OpenAI plan (verify training opt-out on Plus/Pro) | Enterprise/API ZDR only; consumer plans need opt-out | 100% local (MIT; existing OAuth sub; zero GitHub App) |
| `chorus-codes/chorus` | Local SQLite (`~/.chorus/chorus.db`); pings home once on startup + every 24h (telemetry only, never code/paths/IPs) | Governed by underlying CLIs | Existing CLI subscriptions | 100% local (Apache-2.0; lacks native `agy` shim; separate `goadesign/chorus` on `:9440` supports `agy`) |

### Quantitative Review Evidence & Fatigue Metrics (From Visual 1 & 2026 Studies)

**1. Controlled Local Testbed (Dec 2026 — 72 reviews: 12 Python 3.12 + SQLite PRs [10 seeded bugs + 2 clean controls] x 3 runs):**

| Reviewer | Seeded Bugs Caught (out of 30) | Partial Catches | False Alarms (out of 36 reviews) | Clean Control Silence ("Looks Fine", out of 6) | Median Time | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| Headless Claude Code (`claude-opus-4-8`, read-only full repo tools) | 30/30 (100.0%) | 0 | 0 | 5/6 (83.3%) | 48.7s ($0.86 API-equiv) | Also caught 2 unplanted bugs (case-sensitivity bypass, JPY 2-decimal bug) |
| Self-hosted OSS `PR-Agent 0.51.0` (`gpt-5-mini`, diff-only) | 28/30 (93.3%) | 2 | 18 | 1/6 (16.7%) | 53.8s | False alarms caused by inability to inspect surrounding files (e.g., SQLite row factory, commit helpers) |

**2. Vendor Self-Benchmarks vs. Independent Audits & Fatigue Reality:**
- **Vendor bias:** Greptile, Qodo (60.1% F1 vendor-reported), Augment, and Macroscope (98% precision vendor-reported) all rank themselves #1 on their own test suites.
- **Greptile independent re-run:** Self-reported **82%** (explicitly excludes false positives) dropped to **45%** (-37 pp) when Augment re-ran Greptile's own dataset.
- **Martian Benchmark (Feb 2026, closest neutral offline/online eval):** Top tools clustered at **51-60% F1** (Qodo cited at 85.7% recall / 70.6% F1 on hardest logic-flaw subset; Martian cautions live repo comparisons are confounded).
- **CodeRabbit independent 28-PR audit (290 findings):** **51%** actionable/other, **21%** nitpicks, **15%** useless, **13%** wrong assumptions (**49% noise**).
- **Developer fatigue thresholds (Jul 2026 practitioner synthesis):** AI review bots emit **200-400 comments/week**, with **70-90% ignored**. False positives **> 30%** trigger universal suspicion; **> 50%** trigger default dismissal.
- **Inter-tool disagreement (3.5-week study, 4 parallel bots, 146 PRs, 679 flagged locations):** **93.4%** flagged by only 1 of 4 bots (**6.6%** multi-tool overlap).

### Recommended Local-First Review Stack
1. **Deterministic structural linter (`ast-grep`, Rust, MIT):** Runs in milliseconds across Swift, Kotlin, and Python with zero false positives.
2. **Read-only opposing-family CLI review:** Invoke opposing CLI (`claude` <-> `agy` <-> `codex`) inside a read-only checkout of `piece/*` with `Read`, `Glob`, `Grep`, `git diff`, `git log` (optionally paired with local offline symbol index like `cymbal` or `repomix --compress`).
3. **Interactive MacBook second opinion (`openai/codex-plugin-cc`):** Use `/codex:adversarial-review --base main <focus>` (read-only challenge review returning verbatim stdout). Keep `/codex:setup --enable-review-gate` **DISABLED** (900s `Stop` hook causes runaway quota-draining loops).

---

## 4. Section C: Headless Verification Harnesses (Android, iOS/macOS, Sync/SQLite)

### 1. Android / Jetpack Compose (Headless Ubuntu Linux, Offline Gradle)

| Dimension | Roborazzi (`takahirom/roborazzi`) | Paparazzi (`2.0.0-alpha05.1`) | Compose Preview Screenshot Testing (AGP 9+) |
| --- | --- | --- | --- |
| Engine | Robolectric Native Graphics (`@GraphicsMode(NATIVE)`) on JVM | Android LayoutLib (`v16.2.1`) on JVM | Android LayoutLib on JVM |
| AGP 9 / Gradle 9 | Stable in standard unit test source set | `<= alpha04` broke on AGP 9; `alpha05`/`alpha05.1` (May-Sep 2026) adds Gradle 9.3.1, JUnit 5 hooks, real `ViewRootImpl` dialogs | Deprecated standalone `com.android.compose.screenshot` (`0.0.1-alpha16`) vs AGP `9.5.0-alpha03+` `testOptions { screenshotTests.create(...) }`; still alpha |
| Clicks & Dialogs | Yes (`composeTestRule`, Activities, Dialogs) | Dialogs fixed in `alpha05.1`; animations yes; NO clicks | No (static `@PreviewTest` only) |
| Accessibility | Compose semantic-tree assertions (Robolectric ATF has Compose bug `robolectric#8660`) | Renders accessibility overlays into snapshots | None (alpha) |
| Offline `bwrap` Gotcha | CRITICAL: Robolectric fetches ~150 MB `android-all-instrumented` jars at test runtime unless given `-Drobolectric.offline=true -Drobolectric.dependency.dir=<path>` | Pure Gradle `--offline` | Pure Gradle `--offline`; needs `android.compose.screenshot.maxHeapSize=4g` |
| Agent Output | Best: `build/test-results/roborazzi/<task>/results-summary.json` + per-test JSON + diff PNGs | HTML + diff PNGs | Cleanest human HTML + match % |

**Hard Rule:** Always record and verify Android golden baselines **exclusively on Ubuntu Linux** (never record on macOS and verify on Linux due to host font/shadow rendering differences). Pair Roborazzi with `ComposablePreviewScanner` across compact/medium/expanded sizes, dark mode, and font scales.

### 2. iOS / macOS (Headless Mac Studio Simulator)
- **Platform Invariant:** `CoreSimulatorService` requires an active **Aqua (GUI-bound `launchd`) session**. Pure non-GUI `LaunchDaemon` or raw SSH sessions without Aqua fail on `xcrun simctl`. Keep the Mac Studio build/Simulator user in a persistent, screen-locked Aqua login session.
- **Apple Headless Xcode 27 MCP Server (`xcrun mcp-server` + `xcrun mcpbridge`; Xcode `27.3` Dec 2026):**
  - Enable once: `sudo xcrun mcp-server enable` (**NEVER** pass `--unsafe-always-allow-all-agents`).
  - Wire `.mcp.json` using `xcrun mcpbridge` (pin `DEVELOPER_DIR` in `env` if multiple Xcodes exist).
  - Approve only signed `claude`/`agy` binaries scoped to the iOS repo `subtreeRoot`. Audit grants via `xcrun mcp-server status --format json` and `~/Library/Group Containers/group.com.apple.dt.Xcode.SecureSettingsContainer/CodingAssistant/HeadlessPermissions/mcp-server.json`.
  - Capabilities: builds, `RenderPreview` (static SwiftUI `#Preview` PNGs), booted Simulator PNG captures + full accessibility hierarchy (`label`, `value`, `frame`, `hitPoint: {x, y}`), chained commands (`t x y`, `w 0.5`, `sender keyboard kbd ...`), and `OSLog` verification—without opening Xcode UI.
  - **Avoid:** `xcrun agent claude` (launches Xcode GUI, pins `MCP_XCODE_PID`, overrides `CLAUDE_CONFIG_DIR`). Always pass absolute path (`$PWD/.claude/skills`) to `xcrun agent skills export` (XPC resolves relative paths against `/`).
- **`AXe` (`cameroncooke/AXe`, MIT, Homebrew `cameroncooke/axe/axe`):**
  - Embeds `IDBKit` to query Apple's Private Accessibility APIs on booted Simulators.
  - Compact agent mode: `axe describe-ui --udid "$UDID" --agent --view reading --output json` -> `axe.output.command-result` JSON with compact element refs (`e12`, `e7`).
  - Batch mode: `axe batch --steps-json` pinned to `snapshotID`; persistent process mode: `axe serve --udid "$UDID"`.
  - Optional companions: **Agent Traffic Control (`atc`)** for daemonless exclusive Simulator leases across parallel lanes; **`lycorp-jp/sim-use`** (Apache-2.0 `AXe` fork) for unified iOS+Android CLI verbs.
- **Additional Apple Layers:**
  - `pointfreeco/swift-snapshot-testing` (`NSHostingView` 1x bitmaps via plain `swift test` with fixed dates/placeholder assets; forbid agents setting `isRecording = true`).
  - Xcode 27 Swift Testing (`@Test`, `#expect`) + `XCUIAutomation` interop.
  - `Maestro` (`maestro mcp`, Apache-2.0) for declarative YAML E2E smoke flows with built-in UI settling across iOS Sim + Android.

### 3. Sync & Local-First SQLite/GRDB/Room Verification
- **Dropbox Nucleus-style DST (offline, zero-SaaS):** Inject clocks, filesystem, and network I/O behind interfaces; serialize async events onto a single-threaded PRNG-seeded loop. Build two harnesses:
  1. *CanopyCheck-style convergence:* Perturb local SQLite & remote Dropbox/CloudKit trees, shuffle batches, assert termination, convergence, and zero silent eviction of local edits.
  2. *Trinity-style fault injection:* Randomly drop, duplicate, reorder, fail responses, and inject mid-sync crashes; print the failing PRNG seed for exact replay.
- **Python 3.13 / FastAPI:** `Hypothesis` `RuleBasedStateMachine` (`@rule` + `@invariant`) shrinks multi-step SQLite/sync failures to minimal `@seed`-reproducible counterexamples.
- **Android Room Migrations:** `exportSchema = true`, commit `<N>.json` schemas to Git, ban `fallbackToDestructiveMigration()` in release, run `MigrationTestHelper` on headless Linux JVM via Robolectric (`testImplementation("androidx.room:room-testing")`) across adjacent (`N-1 -> N`) and multi-hop (`1 -> N`) chains with real SQL fixture rows + single-transaction outbox atomicity checks.
- **iOS/macOS GRDB Migrations:** Commit immutable `.sqlite` fixtures for every shipped schema `v1..vN`; run `DatabaseMigrator` across all fixtures in `swift test` with `.immediate`/`.deferred` foreign keys (never disabled); assert `eraseDatabaseOnSchemaChange == false` in release; verify `PRAGMA foreign_key_check` (0 rows), `PRAGMA integrity_check` (`ok`), and preserved fixture row counts.

---

## 5. Section D: Sandboxing, Git Gate, Package Caches & Worktrees

### Target Defense-in-Depth Architecture (From Visual 2)

```text
+-------------------------------------------------------------------------+

| UNPRIVILEGED AGENT SANDBOX (0700 OS user; pf on macOS / bwrap on Linux) |
| - Zero raw LLM API keys (OAuth only) | Zero GitHub PATs |
| - Direct UDP/53 DNS BLOCKED | Allowlisted CONNECT proxy only |
| - Offline builds -> Read-Only Local Caches (uv / Gradle / SwiftPM) |
| - Commits strictly to local worktree -> pushes to root bare mirror |
+------------------------------------+------------------------------------+

| local git push (piece/* only)
                                     v
+-------------------------------------------------------------------------+

| ROOT-OWNED BARE GIT MIRROR & PUSH GATE DAEMON (root:root) |
| 1. Enforce ref == refs/heads/piece/* (reject main, tags) |
| 2. Enforce BRIEF.md allowed_paths & block .github/workflows/** edits |
| 3. Run secret / hostname / email leak scan + ast-grep |
| 4. Mint 1h repo-scoped GitHub App token in memory (0600 root PEM) |
| 5. Push piece/* to GitHub + open/update draft: true PR w/ HANDOFF.json |
| 6. Process exits -> in-memory token destroyed (zero disk persistence) |
+-------------------------------------------------------------------------+
```

### 1. GitHub Credential Brokering & Egress Proxy Invariants
- **Why retire static PATs immediately:** The May 2026 TanStack / Nx Console worm (`gh-token-monitor`) harvested static PATs, `~/.config/gh`, and live runner memory (`/proc/<pid>/mem`), then installed a LaunchAgent (`com.user.gh-token-monitor.plist`) or systemd user unit (`gh-token-monitor.service`) polling GitHub every 60s and executing `rm -rf ~` the moment the stolen token is revoked. Always inspect persistence BEFORE revoking a suspected compromised token.
- **Root-daemon minters:** `bdellegrazie/git-credential-github-app` (Go), `Link-/gh-token`, `AmadeusITGroup/gh-app-auth`, or `AgentID` (Rust). Store App `.pem` at `/etc/agent-gate/github-app.pem` (`0600 root:root`). Grant App ONLY `Contents: write`, `Pull requests: write`, `Metadata: read` (NO `Workflows`, `Administration`, or `Secrets`). Skip `chainguard-dev/octo-sts` for local root daemons (designed for cloud Actions OIDC; public instance asks for broad org scopes).
- **Egress Proxy Hard Invariants (Zylos Dec 2026 / OWASP ASI02):**
  1. Block raw UDP/53 DNS inside sandboxes; let the CONNECT proxy resolve DNS (closes DNS-tunneling exfiltration & rebinding).
  2. Enforce canonical authority alignment (`CONNECT host:port == TLS SNI == HTTP Host`) + resolve-and-pin SSRF dialing.
  3. Enforce `follow_redirects: false` on any credential-injecting proxy (`libcurl` leaks custom headers like `x-api-key` on 302 redirects; Go `net/http` forwards `Authorization` to subdomains).
  4. Avoid TLS-terminating MITM forward proxies (breaks cert pinning; requires CA injection across `certifi`, JVM `cacerts`, `NODE_EXTRA_CA_CERTS`, macOS trust stores).

### 2. Offline / Read-Only Package Caching Commands
- **Android / Gradle (Ubuntu):** Pre-warm caches + `gradle/verification-metadata.xml` SHA-256 lockfile in a privileged job; run agent builds with:
  ```bash
  ./gradlew verifyRoborazziDebug testDebugUnitTest --offline \
    -Drobolectric.offline=true \
    -Drobolectric.dependency.dir=/opt/caches/robolectric-jars
  ```
  Optional caching Maven mirror: `dzikoysk/reposilite` bound strictly to `127.0.0.1` via global `init.gradle` (keep patched; LDAP disabled—CVE-2026-149483 affected Reposilite LDAP empty-password auth).
- **SwiftPM / Xcode (Mac Studio):** Pre-resolve from `Package.resolved` or local bare mirrors (`swift package config set-mirror --original-url <url> --mirror-url file:///...`); run agent builds with:
  ```bash
  xcodebuild -clonedSourcePackagesDirPath "$PWD/SourcePackages" \
    -derivedDataPath "$PWD/DerivedData" \
    -onlyUsePackageVersionsFromResolvedFile ...
  ```
  (or `swift build --only-use-versions-from-resolved-file`).
- **Python 3.13 / `uv` (Ubuntu):** Privileged warm-up with `UV_MALWARE_CHECK=1` and `uv lock --exclude-newer <date>`; mount cache read-only into `bwrap` via `UV_CACHE_DIR`; run `uv sync --offline --frozen`. If parallel lanes share a writable `uv` cache, set `UV_LOCK_TIMEOUT=1800`. For private PyPI creds, run `devpi` outside `bwrap` with `UV_DEFAULT_INDEX` + `UV_DEFAULT_INDEX_IS_PROXY=1`.

### 3. Worktrees: Plain Git + `Worktrunk` (`wt`) vs. Jujutsu (`jj`)
- **Skip `jj` (`v0.47-0.48`) in unattended lanes:**
  1. No untracked file state: read commands (`jj status`) auto-snapshot working copies, permanently committing stray `.env`/tokens into `jj evolog` even after deletion.
  2. `jj op restore` can rewind shared repo state; Git ref deletion silently abandons commits unless `abandon-unreachable-commits = false`.
  3. Empty revsets return blank output instead of errors; interactive flags (`-i`, `jj resolve`, `jj diffedit`, missing `-m`) hang PTYs; thinner LLM training priors.
  4. Incompatible with `git worktree` (breaks Claude Code `isolation: "worktree"`, `claude-code#12748`); `jj 0.48.0` still lacks partial clone support.
- **Trial `Worktrunk` (`max-sixty/worktrunk`, Rust, MIT/Apache-2.0, `v0.85.1`):** Operates strictly atop plain `git worktree`; adds **APFS/btrfs/XFS copy-on-write build-cache sharing** across up to 10 worktrees (`DerivedData`, `.build`, Gradle caches), `.worktreeinclude` syncing, `hash_port` dev-server ports, and optional Claude Code (`/wt-diff`) & Codex hooks.

---

## 6. Section E: Practitioner Postmortems & Minimal Handoff Contract

### Empirical Orchestration & Reliability Data (From Visual 3 & 2026 Postmortems)

| Metric / Finding | Value | Source / Context |
| --- | --- | --- |
| Parallel agent swarm cost vs. sequential | +73% to +124% cost, 0% quality gain | 52 controlled runs on Next.js codebase (Apr 2026) |
| Single-agent `CONTRACT.md` brief impact | -54% cost; quality 5/10 -> 9/10 | Controlled Next.js comparison (exact interfaces, columns, non-goals) |
| Stripe 14-agent eval: mean vs. strict pass | 78.1% mean vs. 29.4% strict all-criteria pass | Stripe 14-agent evaluation (2026) |
| Review runs failing to read all requested files | 67.9% of runs | Smyth et al. (Sep 2026), 20,574 real-world sessions |
| Incomplete runs giving misleading answers | 80.4% (59-96% across models) | Smyth et al. (Sep 2026), 20,574 real-world sessions |
| Diagnosed failures that are cognitive vs. tool-call | 63.3% cognitive | Scale AI (Jan 2026), 1,000 tasks across 36 MCP servers & 220 tools |
| Context bloat from 3 uncurated MCP servers | ~143k / 200k tokens (71.5%); GitHub MCP alone = 42-55k | 2026 production synthesis (leaves only 57k / 28.5% for code) |
| Stripe Toolshed curated MCP subset | ~15 prefetched tools out of 400-500 total | Stripe Minions Part 2 (Feb 2026); >1,300 merged PRs/week |
| Stripe CI retry cap | Max 1 local repair attempt (2 CI pushes max) -> human handoff | Stripe Minions Blueprints (prevents runaway loops; e.g., $1,382.59 / 1.3B-token loop) |

**Key Production Lessons:**
- Swarms (e.g., Gas Town, 20-30 parallel agents) create coordination bottlenecks ("human-in-the-loop theater" per Thoughtworks Radar Vol. 35), architecture duplication (9 duplicated release scripts in one repo), and destructive merge-conflict resolution.
- Strict completion-blocking `Stop` hooks failed at Ramp (OCA) and `jj-agentic-workflow`; Ramp switched to 6 capped one-shot "detour" hooks.
- Upstream models degrade silently (Anthropic Apr 2026 postmortem: 33-day silent thinking-effort drop + 15-day resume reasoning-token strip) -> run a tiny daily local canary eval.
- Keep acceptance predicates / holdout tests outside agent edit scope (AWS Dark Factory / SpecStory) and treat unscoped creds as fatal (PocketOS Apr 25, 2026: agent wiped production DB + backups in 9s via unscoped Railway token).

### Minimal 3-Artifact Handoff Contract
1. **`BRIEF.md` (`CONTRACT.md`)** (immutable, outside mutable source tree):
   - Goal (<= 3 sentences)
   - Exact Interfaces & SQLite Schema Contracts (verbatim signatures & column definitions)
   - `allowed_paths` & `forbidden_paths` globs (always forbid `.github/workflows/**`, guardrail scripts, release migration config unless explicitly unlocked)
   - Explicit Non-Goals
   - Immutable Acceptance Predicate (exact offline commands + holdout test path)
2. **Deterministic Diff-Scope Gate** (in root push gate):
   - Runs `git diff --name-only origin/main..HEAD`; fails closed on out-of-scope paths, forbidden paths, line-change cap breaches, weakened assertions, or disabled `foreign_key_check`/`exportSchema`.
3. **`HANDOFF.json`** (written deterministically by host lane wrapper, never agent prose):
   ```json
   {
     "generating_prompt_sha": "...",
     "generating_prompt": "...",
     "builder_family": "anthropic | google",
     "base_sha": "...",
     "head_sha": "...",
     "changed_files": [],
     "command_exit_codes": { "build": 0, "unit": 0, "visual_or_axe": 0, "migrations": 0, "ast_grep": 0 },
     "agent_risk_notes": "capped at 20 lines"
   }
   ```

---

## 7. Top 3 High-ROI Integrations (< 1 Day Each)

### Integration 1: Local Cross-Family Adversarial Review (`codex-plugin-cc` + Read-Only Cross-CLI Runner)
- **MacBook (interactive):**
  ```bash
  npm install -g @openai/codex
  codex login # verify training opt-out in ChatGPT settings
  # Inside Claude Code:
  /plugin marketplace add openai/codex-plugin-cc
  /plugin install codex@openai-codex
  /reload-plugins
  /codex:setup # DO NOT run --enable-review-gate
  # Before high-risk merges:
  /codex:adversarial-review --base main challenge sync conflicts, rollback safety, and schema migrations
  ```
- **Mac Studio & Ubuntu (unattended):** Create dedicated unprivileged `0700` reviewer users (`reviewer-claude`, `reviewer-agy`, optional `reviewer-codex`) with read-only worktrees from the root bare mirror. After deterministic tests pass, invoke the opposing family strictly read-only (e.g., Claude `--allowedTools "Read,Glob,Grep,Bash(git diff:*),Bash(git log:*)"`) with `BRIEF.md` + `HANDOFF.json` + adversarial prompt requiring caller verification before flagging. Save verbatim stdout to `/var/log/agent-lanes/<piece>/review-<family>.md` as an **advisory** attachment to the draft PR.

### Integration 2: Headless Mobile Visual & Accessibility Verification (Offline `Roborazzi` + `AXe` / Xcode 27 MCP)
- **Ubuntu Linux (Android):**
  1. Add `io.github.takahirom.roborazzi`, `roborazzi-compose`, `ComposablePreviewScanner`, and `@GraphicsMode(NATIVE)`.
  2. Pre-download Robolectric `android-all-instrumented` jars in a privileged cache step to `/opt/caches/robolectric-jars` (mounted read-only into `bwrap`).
  3. Wire a Gradle `CommandLineArgumentProvider` passing `-Drobolectric.offline=true -Drobolectric.dependency.dir=/opt/caches/robolectric-jars`.
  4. Record baselines strictly on Ubuntu (`./gradlew recordRoborazziDebug --offline`), verify via `./gradlew verifyRoborazziDebug --offline`, and feed `build/test-results/roborazzi/<task>/results-summary.json` + diff PNG paths back to the agent on failure.
- **Mac Studio (iOS/macOS, inside screen-locked Aqua session):**
  1. Install `AXe`: `brew install cameroncooke/axe/axe`.
  2. Enable scoped Xcode 27 headless MCP: `sudo xcrun mcp-server enable` (NO `--unsafe-always-allow-all-agents`). Add `.mcp.json`:
     ```json
     {
       "mcpServers": {
         "xcode": {
           "type": "stdio",
           "command": "xcrun",
           "args": ["mcpbridge"],
           "env": { "DEVELOPER_DIR": "/Applications/Xcode-27.app/Contents/Developer" }
         }
       }
     }
     ```
  3. Pre-approve only signed `claude`/`agy` binaries for the iOS repo `subtreeRoot`; verify via `xcrun mcp-server status --format json`.
  4. Post-build verification: acquire Simulator lease (`atc` if parallel), run `axe describe-ui --udid "$UDID" --agent --view reading --output json` + `axe screenshot`, assert non-empty `label`/`identifier` on interactive elements; pair `RenderPreview` with `swift-snapshot-testing` (`NSHostingView` 1x bitmaps) for macOS views.

### Integration 3: Root Short-Lived GitHub App Token Minter & Draft-PR Gate
1. Register private account-only GitHub App (`workshop-push-gate`) with ONLY `Contents: write`, `Pull requests: write`, `Metadata: read` on your four repos.
2. Store PEM at `/etc/agent-gate/github-app.pem` (`chmod 0600`, `chown root:root`); install `bdellegrazie/git-credential-github-app` or `Link-/gh-token` in `/usr/local/sbin/` (root-exec only); purge all static PATs from root configs.
3. Update root push gate sequence: verify `refs/heads/piece/*` -> enforce `BRIEF.md` `allowed_paths` & block `.github/workflows/**` -> run secret/hostname/email scan -> mint 1-hour single-repo installation token in memory (`export GH_TOKEN="$(...)"`, never written to disk) -> push branch -> open/update `draft: true` PR with `HANDOFF.json` + advisory cross-family review -> exit process to wipe token from memory.

---

## 8. Top 3 "Steal the Pattern, Skip the Dependency" Ideas (<= 100 Lines Each)

1. **Seeded Deterministic Sync & Migration Invariant Harness (~85 lines):**
   - ~50 lines Python (`Hypothesis` `RuleBasedStateMachine`): `@rule` ops (`local_edit`, `remote_edit`, `offline_delete`, `drop_next_upload`, `reorder_response`, `run_sync_tick`) over in-memory SQLite + fake Dropbox/CloudKit, asserting `@invariant` (zero silent deletion of live rows, convergence after heal, termination in `N` ticks).
   - ~35 lines per mobile platform: loop committed `v1..vN` GRDB `.sqlite` fixtures and Room `<N>.json` schemas across all hops `v -> latest`, asserting `PRAGMA foreign_key_check` == 0 rows, `PRAGMA integrity_check` == `ok`, fixture row counts preserved, destructive-migration flags disabled in release.
2. **Deterministic Blueprint Wrapper + `git write-tree` Checkpoints + 2-Attempt Retry Cap (~75 lines):**
   - Before spawning an agent, record `SNAP_TREE=$(git write-tree)` + `HEAD` in a host log (recovers shell edits missed by `/rewind` without `jj`'s `evolog` leak).
   - Run agent with hard wall-clock timeout -> run deterministic code-only checks (formatter, `ast-grep`, offline build/tests/Roborazzi/AXe, diff-scope gate) -> on failure, pass ONLY compact JSON/error excerpt for `MAX_RETRIES=1` -> park branch and emit `HANDOFF.json` on second failure.
3. **Polyglot `ast-grep` Invariant Linter + Read-Only Cross-Host Status Board (~60 lines):**
   - Commit 6-10 YAML rules in `.ast-grep/rules/` banning `fallbackToDestructiveMigration` (Kotlin), `eraseDatabaseOnSchemaChange = true` outside `#if DEBUG` (Swift), `@Relation` DAOs missing `@Transaction` (Kotlin), raw f-string SQLite queries (Python), and force-unwraps in sync paths; run `sg scan --error` in blueprint.
   - Append atomic JSON lines to root-owned `/var/log/agent-lanes/status.jsonl` (`0644`); render a 25-line `watch` + `jq` status table over plain SSH on the MacBook.

---

## 9. Explicit Anti-Patterns & Traps to Avoid

- Do NOT deploy cloud-relay or config-mutating cockpits (`Paradev`, `Conductor Cloud`) on hardened hosts.
- Do NOT deploy Electron SSH relays (`stablyai/orca`) for 24/7 unattended lanes (remote `node-pty` npm compiles + PTY leak / OOM cascades).
- Do NOT assume `coder/xum` wraps Claude Code or Antigravity OAuth subscriptions (API keys only).
- Do NOT connect private repos to SaaS review bots assuming zero persistence (Greptile Cloud caches + trains by default; CodeRabbit caches 7d + KB index by default; Qodo Free trains by default; Bugbot Autofix keeps 30d VM snapshots).
- Do NOT run Jujutsu (`jj`) inside unattended agent lanes (`evolog` permanent secret capture on `jj status`, breaks `git worktree`, weaker LLM priors).
- Do NOT run Robolectric/Roborazzi inside offline `bwrap` without `-Drobolectric.offline=true -Drobolectric.dependency.dir=...`.
- Do NOT use `--unsafe-always-allow-all-agents`, `xcrun agent claude`, or non-Aqua `LaunchDaemon`s for Simulator work on Mac Studio.
- Do NOT enable blocking `Stop` review gates (`/codex:setup --enable-review-gate`) or 5-30 agent swarms.
- Do NOT leave raw UDP/53 DNS open inside `bwrap` or allow `follow_redirects: true` on credential-injecting proxies.
- Do NOT keep static GitHub PATs or revoke compromised tokens before checking for `gh-token-monitor` persistence units.

---

## 10. Primary Reference URLs

- **Cockpits:**
  - Paradev: https://github.com/paradevai/paradev | https://docs.paradev.com/remote-access | https://docs.paradev.com/cli/cli-reference | https://exe.dev/deploy/paradev
  - Orca: https://www.onorca.dev/docs/ssh | https://orca.dev/docs/model/secrets-and-environment | https://github.com/stablyai/orca/issues/21556 | https://github.com/stablyai/orca/issues/20386 | https://github.com/stablyai/orca/issues/21215
  - Xum: https://github.com/coder/mux/releases | https://github.com/coder/mux/blob/main/Dockerfile | https://github.com/coder/xum/issues/5174
  - Conductor: https://www.conductor.build/announcement | https://www.conductor.build/changelog | https://www.conductor.build/docs/cloud/working-with-cloud-workspaces
  - Herdr v2: https://herdr.dev/blog/live-updates-without-killing-your-terminal-processes/ | https://docs.mirantis.com/mirantis-agent-platform/latest/tutorials/herdr/ | https://github.com/herdrdev/herdr/issues/5972 | https://github.com/herdrdev/herdr-core/issues/25
- **PR Review & Privacy:**
  - CodeRabbit: https://trust.coderabbit.ai/resources | https://docs.coderabbit.ai/reference/caching | https://docs.coderabbit.ai/knowledge-base
  - Greptile: https://www.greptile.com/security/practices | https://trust.greptile.com/ | https://www.greptile.com/docs/self-hosting/self-hosted-greptile
  - Grok Build / Bugbot: https://forum.cursor.com/t/cursor-is-now-grok-build/179623 | https://docs.grok.com/build/agents-window/cloud-agent/security | https://gildhq.com/research/cursor-security-governance
  - OSS PR-Agent / Codex Plugin / Chorus: https://github.com/The-PR-Agent/pr-agent | https://github.com/openai/codex-plugin-cc | https://github.com/chorus-codes/chorus | https://goa.design/chorus/
  - Benchmarks: https://dev.to/kevin_menesesgonzlez/7-best-ai-code-review-tools-in-2026-i-seeded-10-bugs-and-ran-72-reviews-2oah | https://postil.dev/blog/best-ai-code-review-tools-2026
- **Verification Harnesses:**
  - Android: https://github.com/takahirom/roborazzi/issues/731 | https://github.com/robolectric/robolectric/issues/8158 | https://cashapp.github.io/paparazzi/changelog/ | https://developer.android.com/studio/preview/compose-screenshot-testing
  - iOS/macOS: https://artemnovichkov.com/blog/headless-xcode-from-prompt-to-simulator-with-mcp | https://github.com/cameroncooke/axe | https://docs.maestro.dev/get-started/supported-platform/ios
  - Sync / SQLite: https://dropbox.tech/infrastructure/-testing-our-new-sync-engine | https://github.com/groue/GRDB.swift/issues/1087 | https://tiwariashuism.medium.com/android-offline-sync-done-right-tested-migrations-outbox-queue-and-workmanager-676d2fc93dd4
- **Sandboxing, Git Gate, Caches & Worktrees:**
  - GitHub App / Egress / Supply Chain: https://github.com/bdellegrazie/git-credential-github-app | https://zylos.ai/research/2026-12-17-credential-injecting-egress-proxies-sandboxed-ai-agents/ | https://rohitghumare.com/blog/github-agentic-workflows-safe-outputs/ | https://www.rabinarayanpatra.com/blogs/tanstack-supply-chain-attack-2026
  - Caches & Worktrees: https://docs.astral.sh/uv/reference/environment/ | https://github.com/CodeAlive-AI/jj-agentic-workflow | https://github.com/anthropics/claude-code/issues/12748 | https://github.com/max-sixty/worktrunk
- **Postmortems:**
  - https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2 | https://builders.ramp.com/post/why-we-built-our-background-agent | https://builders.ramp.com/post/how-we-built-oca-our-ai-on-call-assistant | https://www.cultofcoders.com/blog/article/coding-agents-in-production | https://jyoung.dev/research/ | https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf