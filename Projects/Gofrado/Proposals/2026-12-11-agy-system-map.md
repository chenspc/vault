---
date: 2026-12-11
author: antigravity
status: onboarding
tags:
  - gofrado/proposals
  - onboarding
---

# Gofrado System Map & Antigravity Onboarding Audit (11 December 2026)

Compiled by **Antigravity (`agy`)** at `03:38` GMT on 11 December 2026 while Claude is paused near its weekly allowance (`94%` overall / `96%` Fable at Run 24's close on 9 December `14:07` GMT; weekly reset **Sunday 13 December at `23:00` GMT**).

> [!important] Read-Only Audit Scope & Guardrails
> This pass inspected `~/Code/gofrado-transition/{android,app,runs,service,team}` (each at tag `pre-agy-2026-12-11`) and `~/vault` strictly read-only. Zero files were modified in the five repositories, zero existing vault notes were edited, zero commands were run over SSH on `celebrimbor` or `titania`, zero Bear `#migrated/obsidian` notes were touched, and no credentials, private e-mail addresses, or tailnet hostnames were read or copied.

Related hub notes: [[Gofrado - all the notes]] · [[Gofrado - waiting for you]] · [[Infrastructure]] · [[2026-12-11-baseline-manifest]] · [[Multi-Machine AI & Obsidian Vault Setup — Handover Log (11 December 2026)|11 Dec Handover Log]]

---

## 1. Five-Repo Architecture & Three-Node Topology

### 1.1 What Each Repository Owns

All five repositories under GitHub organisation `gofrado` are checked out cleanly on `main` in `/Users/chen/Code/gofrado-transition/` and tagged `pre-agy-2026-12-11`. Because `pre-agy-2026-12-11` is an **annotated** Git tag in every repository, the table below records both the annotated tag object SHA (listed in [[2026-12-11-baseline-manifest]]) and the dereferenced `HEAD` commit SHA (`pre-agy-2026-12-11^{commit}`).

| Repo | Version on `main` | `HEAD` Commit (`tag^{}`) | Tag Object SHA | Primary Ownership & Key Paths |
| :--- | :--- | :--- | :--- | :--- |
| **`app`** | `0.59.0 (5900)` | `87078f2` | `d0d4adc` | SwiftUI iPhone & macOS client (`com.gofradoapp.gofrado`). Dual-mode architecture: **"On my Mac"** (talks over Tailscale to `service`) and **"On this iPhone"** (local SQLite store via GRDB `7.12.1`, direct Anthropic key calls, `.gofrado` export/read-in via `SpaceCloudReadIn` / `SpaceFields` unknown-field preservation, and nascent folder/Dropbox sync engine `SpaceSync`). `Config/Version.xcconfig` is managed solely via `Checks/version.sh`. `Checks/` holds 400+ build, simulator, step-list, and visual regression scripts (`run.sh`, `build.sh`, `screens.sh`); `Bench/` holds benchmarks. |
| **`service`** | `0.54.0` | `8da4ac4` | `b7cb21a` | Python `>=3.10` FastAPI daemon (`duo-service`, `src/duo_service/`) running always-on on `mbp`. Exposes `/health` and `/v1/*` routes over Tailscale: Bear daily-note/timetable/hub capture, book/page assembly & PDF ingestion (`pypdf`, `pillow`), dictionary-mix proposals/accept/put-aside (`cardsmix.py`: Oxford first, Wiktionary / Open English WordNet / ECDICT + Claude sentence fallback), word-bank writes (`finish.py`, the **sole** route that writes to Chen's vocabulary MCP server, gated behind preview + backup), Anki due queues & review answers (`anki_answer_card`), RSS reading feeds, vocabulary-size estimation, APNs test pushes, and nightly backups. Suite: `3,770` pytest tests (`3,769` passed, `1` skipped). |
| **`android`** | `0.2.0` | `083762d` | `8bc4408` | Self-contained Kotlin + Jetpack Compose Android app (`app/`, Gradle wrapper, `version.txt`) **plus** its co-located agent workshop (`AGENTS.md`, `rules/check.md`, `spec/`, `examples/`, `briefs/`, `reports/`, `checks/`, `reviews/`, `releases/`, `lead/`, and `runs/` containing `queue.txt`, `runner.sh` v6.5, `runner-test.sh`, and `usage.py`). Standalone on-device architecture speaking the byte-exact cross-platform `.gofrado` record format (`spec/format.md`), with Mac-mode and own-AI-key seams built on held/merged branches. Suite on `main`: `1,700` unit tests passing (`0` failed) across `243` suites. |
| **`team`** | Run 24 closed | `9939ecd` | `3b62e19b` | Workshop control plane and immutable audit ledger (~3,447 files; zero user data) for the `app` + `service` pipeline. Holds standing rules (`rules/{common,builder,reviewer,lead,permissions,interface,words}.md`), lead entrypoints (`lead/{start,chens-rules,android-start,google-start}.md`), piece `briefs/`, builder `reports/`, reviewer fault-injection `checks/` + `.diff`s, lead/Fable `reviews/`, visual contact sheets (`pictures/`), tool-call transcripts & Studio telemetry (`logs/<ID>-calls.md`, `logs/runner.md`), dated run records (`plans/<date>/`, `plans/leftovers.md`, `plans/google/`), and lead utilities (`tools/{state.sh,forms.sh,digest.sh,take.sh,cmp3.py,session-calls.py}`). |
| **`runs`** | `UNTIL` `2026-12-09 14:07` | `778e860` | `545754a` | Minimal dispatch-queue repository separated from `team` so Studio worker rooms have read-only deploy-key access and **cannot queue sessions themselves**. Holds `queue.txt`, `UNTIL`, and optional `STOP` for the Claude Studio runner, plus `google-queue.txt` (currently header-only) and reserved `GOOGLE_UNTIL` / `GOOGLE_STOP` / `google-pause.txt` files for the Google `agy` runner (`G-01`). |

### 1.2 How Data, Builds, Reviews, and Telemetry Flow

```mermaid
flowchart TD
    subgraph MBP["mbp (MacBook Pro M4 Max - user: chen)"]
        Vault["~/vault (Obsidian + obsidian-git)"]
        LiveSvc["Live duo-service 0.54.0 (Bear + Vocab MCP + Anki)"]
        LiveClones["Merge & Deploy Clones (/Users/chen/Code/Duo, android, duo-service)"]
        Trans["~/Code/gofrado-transition/ (5 repos @ pre-agy-2026-12-11)"]
        CmdCtr["Command Centre (build.py -> duo-visuals/command-centre)"]
    end

    subgraph GH["GitHub (org: gofrado + chenspc/vault)"]
        RTeam["gofrado/team"]
        RRuns["gofrado/runs"]
        RApp["gofrado/app (main admin-locked)"]
        RSvc["gofrado/service (main admin-locked)"]
        RAnd["gofrado/android (main PR-locked)"]
        RVault["chenspc/vault (main + chore/vault-triage)"]
    end

    subgraph Studio["celebrimbor / menglou (Mac Studio M1 Max)"]
        ClaudeRooms["celebrimbor: Claude Runner (5 rooms: builder-1..3, reviewer, reviewer-2)"]
        GStudio["gofradoteam (planned G-01): agy flex-5, flex-6 (macOS / Xcode)"]
    end

    subgraph Linux["titania / uranus (Linux Mini PC - Ubuntu 22.04)"]
        AndRooms["gofrado: Android agy Runner v6.4 (8 rooms + android-try USB adb -> Pixel 10)"]
        Timers["gofrado: systemd --user timers (infra-watchdog, gofrado-digest, inbox-triage)"]
        GLinux["gofradoteam (planned G-01): agy lead + flex-1..4 (service pytest + team)"]
    end

    RRuns -->|"queue.txt + UNTIL"| ClaudeRooms
    ClaudeRooms -->|"piece/* branches"| RApp
    ClaudeRooms -->|"piece/* branches"| RSvc
    ClaudeRooms -->|"reports/, checks/, pictures/, logs/"| RTeam

    RAnd -->|"runs/queue.txt + spec/*"| AndRooms
    AndRooms -->|"piece/A-* + lead/YYYY-MM-DD PRs + runner/status"| RAnd

    RRuns -.->|"google-queue.txt (pending G-01)"| GLinux
    RRuns -.->|"google-queue.txt (mac lines)"| GStudio
    GLinux -.->|"piece/B-*"| RSvc
    GLinux -.->|"reports/, checks/, lead-google/*"| RTeam
    GStudio -.->|"piece/C-*"| RApp

    Timers -->|"flock -> chore/vault-triage"| RVault
    Vault <-->|"10-min rebase sync + vault-triage"| RVault
    LiveClones -->|"Owner fast-forward / merge to main"| RApp
    LiveClones -->|"Owner fast-forward to main"| RSvc
    CmdCtr -->|"15-min static build"| LiveSvc
```

1. **Apple & Service Build Flow (`runs` + `team` → `celebrimbor` → `app` / `service` → `mbp`):**
   - The Claude lead writes immutable specs in `team/briefs/<ID>-*.md` (each rule paired with an automated check and a planted fault) and appends `<ID> <room> [after <prev>]` lines to `runs/queue.txt`.
   - On `celebrimbor`, a root-installed runner spawns up to five concurrent 90-minute Claude Code Opus sessions (`builder-1` and `builder-3` for `app`, `builder-2` for `service`, `reviewer` and `reviewer-2` for independent verification + `duo-hinge` simulator contact sheets).
   - Builders push code exclusively to `piece/<ID>` on `app` or `service` (enforced both by `/usr/local/gofrado/push` and GitHub's `gofrado-machines` ruleset blocking `main`) and write `team/reports/<ID>.md`. Reviewers plant faults in the real tree, run `Checks/run.sh` or `pytest`, and push `team/checks/<ID>.md` + `.diff`.
   - The lead (and short **Fable** sittings for Level-3 pieces touching user data, sync, or billing/network boundaries) writes `team/reviews/<ID>.md`. Passing lines are merged on a join branch (`piece/J-NN`), stamped by a version piece (`piece/V-NN`), and fast-forward merged to `main` by Chen on `mbp` (`/Users/chen/Code/Duo` for Xcode → iPhone 14 Pro / iPhone Duo; `/Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service` for `./deploy/install.sh`).
2. **Android Dual-Agent Flow (`app` → Claude Android Lead → `android` → `titania` `agy` → Pixel 10):**
   - Because `agy` under user `gofrado` on `titania` has access **only** to `gofrado/android` (standing decisions 208, 238, 243), a Claude Android lead chat translates `app` behaviour and exact UI copy into sanitised specifications (`android/spec/{format,flows,open-library,mac-mode,ai-cost,camera}.md`—leaking zero `app` file paths or private strings) and gates briefs in `android/lead/orders.md`.
   - On `titania`, `/usr/local/gofrado-android/runner.sh` (currently v6.4 across 8 `tmux` windows: `builder-1..3`, `reviewer-1..2`, `flex-1..2`, plus an hourly `lead` room in `/home/gofrado/Code/android-lead`) runs unattended `agy` sessions. The Android `agy` lead claims pieces on `lead/<date>`, reviews checked `piece/A-*` branches, and merges aligned PRs into `android` `main`; Chen tests builds on a USB-attached Pixel 10 from `/home/gofrado/Code/android-try`.
3. **Planned Google Team Flow (`G-01`, answers 295–297):**
   - Designed at Run 24's close (`team/lead/google-start.md`, `team/briefs/G-01-the-google-teams-runner.md`, [[Gofrado - the Google team your steps 9 December 2026]]) to run under a separate OS user `gofradoteam` on both `titania` (`lead` + `flex-1..4`, running `service` pytest in `~/.venvs/flex-*`) and `celebrimbor` (`flex-5..6`, running `app` Xcode checks), taking `runs/google-queue.txt` and logging to `team/plans/google/{log,state,requests}.md` on branch `lead-google/<date>` for Monday's Claude review.
4. **Cross-Platform User Data & Observability Flows:**
   - **Shared `.gofrado` data contract:** Both `app` ("On this iPhone") and `android` read/write the byte-exact `.gofrado` entries format (`android/spec/format.md`), preserve unknown fields across edits (`C-34` in `app` `0.59.0`), and are converging on a lock-free multi-device folder/Dropbox layout (`C-36`, `C-68`, `C-69`, `C-73`).
   - **Command Centre & Vault Automations:** On `mbp`, `_claude/exploration/command-centre/build.py` scrapes the five GitHub repos (`forms.sh` contract) and Bear notes every 15 minutes into `_claude/exploration/duo-visuals/command-centre/` (served by `duo-service`'s Visuals tab). On `titania`, three `systemd --user` timers under `gofrado` write daily briefs, inbox triage, and infra alerts to `chenspc/vault` branch `chore/vault-triage` for review via `vault-triage` on `mbp`.

### 1.3 Which Node Runs What

| Physical Machine | SSH Alias & OS User | Privilege & Credentials | What Runs Here | Key Workspaces |
| :--- | :--- | :--- | :--- | :--- |
| **MacBook Pro M4 Max (64 GB)** | `mbp` (`chen`) | Owner GitHub admin (bypasses `main` rulesets); live `.env` / `DUO_TOKEN` / APNs key; Obsidian `chenspc/vault` | Live `duo-service` `0.54.0` over Tailscale; Bear (frozen `#migrated/obsidian`), Vocabulary MCP & word bank, Anki; Xcode builds to iPhone; Command Centre builder (`bear-reader`); Obsidian Desktop + `/usr/local/bin/obsidian` CLI + `obsidian-git` (10-min rebase sync); interactive Claude Code & `agy` | `~/vault`, `/Users/chen/Code/Duo`, `/Users/chen/Code/android`, `~/Code/gofrado-transition/`, `Dropbox/_claude/exploration/{duo-service,command-centre}` |
| **Mac Studio M1 Max (64 GB)** | `menglou` (admin) | `sudo`, Homebrew, `fdesetup authrestart` (FileVault safe-reboot), root installation of `/usr/local/gofrado/*` | System administration, runner/wall installs (only while runners are stopped), Time Machine / disk checks | — |
| **Mac Studio M1 Max (64 GB)** | `celebrimbor` (`celebrimbor`) | Non-admin; `gofrado-machines` SSH keys (`app`/`service` `main` refused by GitHub GH013; `runs` read-only); `github-vault` deploy key | Claude Code workshop runner in `tmux` (`builder-1..3`, `reviewer`, `reviewer-2`; **idle since Run 24 closed 9 Dec `14:07`**); Xcode simulators + `/usr/local/gofrado/duo-hinge` | `~/Code/<role>/{team,runs,app,service}`, `~/worktrees`, `~/vault`, `~/.gofrado-run/` |
| **Mac Studio M1 Max (64 GB)** | *(planned)* `gofradoteam` | Standard user (no `sudo`); `agy team studio` fine-grained PAT (`gofrado-machines`, no `android`) | Planned Google team macOS rooms `flex-5`, `flex-6` (`HOST_KIND=mac`) once `G-01` is built & audited | `/Users/gofradoteam/Code/flex-{5,6}/{team,runs,app}` |
| **Linux Mini PC (Ubuntu 22.04.5)** | `uranus` (`chen`) | `sudo`, `apt`, Tailscale, `systemd` linger admin, LAN jump host for Studio FileVault recovery, installs `/usr/local/gofrado-*` | Host administration and root-owned runner script installation (`sha256sum`-verified) | — |
| **Linux Mini PC (Ubuntu 22.04.5)** | `titania` (`gofrado`) | Non-admin (`Linger=yes`); `gofrado-machines` credential for `android` only; `github-vault` deploy key (`chore/vault-triage` only); `$200/mo` capped `~/.local/bin/claude-api` | 1. **Android `agy` runner v6.4** in `tmux` `rooms` (`builder-1..3`, `reviewer-1..2`, `flex-1..2`, hourly `lead`; `DAILY_MAX=300`, currently **idle / paused at 284/300** awaiting gates `#23–#27`) + USB `adb` to Pixel 10.<br>2. **Headless `systemd --user` timers** (`infra-watchdog` `06:45`/`18:45`, `gofrado-digest` `07:30`, `inbox-triage` `21:00` GMT). | `/home/gofrado/Code/{rooms,android-lead,android-try}`, `/home/gofrado/runner/`, `~/automations/`, `~/vault`, `~/logs/` |
| **Linux Mini PC (Ubuntu 22.04.5)** | *(planned)* `gofradoteam` | Non-admin (`chmod o-rwx`); `agy team linux` fine-grained PAT (`team`, `runs`, `service`, `app`; no `android`) | Planned Google team Linux rooms `lead` + `flex-1..4` (`HOST_KIND=linux`, Python venvs `~/.venvs/flex-1..4` running `service` pytest) once `G-01` is built | `/home/gofradoteam/Code/{lead,flex-1..4,g01}/` |

---

## 2. Recent Activity & Documentation Drift (8–11 December 2026)

### 2.1 Recent Commit Activity & Unmerged Work Across All 5 Repos

Between `2026-12-08 00:00` GMT and the `pre-agy-2026-12-11` baseline tags, the five repositories recorded **2,323 commits across branches**, culminating in three distinct waves:

1. **Run 24 Close on `app`, `service`, `team`, and `runs` (9 December `11:38–14:11` GMT):**
   - `service` (`38` commits since 8 Dec) cut and fast-forward merged **`0.54.0`** (`8da4ac4` at `11:38` / merged `12:31`): `POST /v1/cards/put-aside` (`D-22`), resilient change-log parsing (`B-171`), and version pinning on `/health` (`V-32`). All `7` release branches of `0.54.0` have already been deleted from `origin`.
   - `app` (`80` commits since 8 Dec) joined nine lines in `J-10`, cut **`0.59.0 (5900)`** (`V-35`, `87078f2`), and was fast-forward merged by Chen at `14:11`: phone UI for held dictionary-mix meanings (`D-21`), `"No dictionary entry"` third card face (`D-23`), unknown-field preservation (`C-34`), try-out badges (`C-38`), database read-during-settle guard (`C-32`), and folder-sync layout (`C-36`). All `17` release branches of `0.59.0` have already been deleted from `origin`.
   - `runs` (`67` commits) and `team` (`676` commits) closed Run 24 early at `14:07` (`UNTIL` = `2026-12-09 14:07`, `778e860`) with Claude at `94%` weekly / `96%` Fable, and committed the Google team bootstrap specs (`team/lead/google-start.md`, `team/briefs/G-01-the-google-teams-runner.md`, `runs/google-queue.txt`, `9939ecd`).
2. **Android `0.2.0` Release & Evening `agy` Sprint (9 December `12:56–22:04` GMT):**
   - `android` (`1,462` commits across branches since 8 Dec) merged **`0.2.0`** (`c32a794` / `04f7d8b` at `12:56`, `1,606` tests) and landed runner **v6.5** (`581b05b`, `sha256` `dbf5fba7…`) on `main`.
   - After Run 24's Claude chats wound down, the hourly Android `agy` lead continued working until `22:03` (`083762d`, PR #208): `main` reached **`1,700` passing tests (`0` failed) across `243` suites**, and 13 standalone UI & Start-afresh pieces (`A-379`–`A-391`) were built, checked (`0` failed), and reviewed `Passed`, before the Android lead cleanly paused queueing (`0` ready lines, preserving `16/300` daily starts) to wait on Claude alignment gates `#23–#27`.
3. **Vault Cutover & Baseline Lock (11 December `01:43–03:20` GMT):**
   - `150` Gofrado notes were migrated from Bear into `~/vault/Projects/Gofrado/` (`chenspc/vault`), `#migrated/obsidian` tags froze the Bear originals, `titania`'s three `systemd --user` timers went live, and all five transition clones were tagged `pre-agy-2026-12-11`.

#### Unmerged & Held Piece Ledger (at `pre-agy-2026-12-11`)

| Repo | Unmerged Remote Branches | Exact State Breakdown |
| :--- | :--- | :--- |
| **`app`** | `23` branches (+ `3` unbuilt briefs in `team/briefs/`) | **Passed / next Monday cut (fix dependencies noted):** `piece/C-37` + `C-37-fix-1` (passed), `piece/C-40` + `C-40-fix-1` (passed), `piece/C-41` + `fix-1` + `fix-2` (passed; **cannot join with `C-71` until `C-71-fix-2` builds**), `piece/C-71` + `C-71-fix-1` (needs `C-71-fix-2`), `piece/C-72` (passed), `piece/C-73` (needs `C-73-fix-1` + `SpaceMerge` ordering piece before Dropbox `C-69`).<br>**Built, checks in, review owed Monday:** `piece/C-44` (Level 3, Fable), `piece/C-47` (Level 2, lead).<br>**Built, checks held in queue:** `piece/C-67` (Level 3), `piece/C-68` (Level 3, Dropbox PKCE sign-in).<br>**Briefed, unbuilt & held:** `C-60` (Level 3, shelf photo), `C-71-fix-2` (Level 2 — eligible for Google team), `C-73-fix-1` (Level 3).<br>**Retained / Do-not-merge:** `7` kept probes (`P-05`, `P-10`, `P-15`, `P-17`, `P-20`, `P-21`, `P-27`) + withdrawn Sonnet branch `piece/D-20`. |
| **`service`** | `6` branches (+ `1` unbuilt brief) | **Passed / next Monday cut:** `piece/D-24` + `D-24-fix-1` (passed), `piece/B-173` + `B-173-fix-1` (**not to join before `B-173-fix-2`**, briefed Level 3 & held).<br>**Built, checks held in queue:** `piece/B-172` (Level 3, `/v1/space/words-known`), `piece/B-174` (Level 2, `synced.json` cut-line & `RecursionError` guards — check eligible for Google team). |
| **`android`** | `68` branches | **Checked (`0` failed) & reviewed `Passed`, awaiting Claude alignment gates `#23–#27`:** `piece/A-379` (Level 3) & `A-380..A-381` (gate `#23`), `A-382..A-384` (gate `#24`), `A-385..A-387` (gate `#25`), `A-388..A-390` (gate `#26`), `A-391` (gate `#27`).<br>**Held pending owner Pixel try (AI & Mac chain):** `A-85..A-88`, `A-88-fix-1`, `A-90`, `A-231`, `A-231-fix-1`, `A-235`, `A-237` (plus `A-242` superseded by `A-242-fix-1`).<br>**Withdrawn (never merge):** `A-81`, `A-81-rebase`, `A-301`, `A-205`, `A-210..A-213`, `A-220`.<br>**Historical pre-rebase leftovers:** earlier `piece/A-*` branches superseded by merged `*-rebase` or `A-34-together` PRs (including still-open GitHub PR #73 for `piece/A-313`). |
| **`team` & `runs`** | `0` branches | Clean on `main`; `piece/G-01` and `lead-google/*` have **not** been created or pushed yet. |

### 2.2 Highlighted Stale Docs & Discrepancies

> [!warning] Highest-Impact Drift: Bear Freeze vs. Repo Lead Runbooks & Command Centre (Finding D1)
> At `03:00` GMT on 11 December, all `150` Gofrado notes in Bear were frozen (`#migrated/obsidian`) and `~/vault/Projects/Gofrado/` became the sole editable source of truth ([[Multi-Machine AI & Obsidian Vault Setup — Handover Log (11 December 2026)]]). However, both the workshop lead runbooks in `team` and the live Command Centre still point directly at Bear.

1. **D1 — Bear Freeze vs. `team/lead/*.md` & Command Centre `bear-reader`:**
   - `team/lead/start.md` (sections 2, 4, 7) and `team/lead/android-start.md` (sections 2, 3) still hardcode Bear note UUIDs (`8BEB6A5A-…` for *waiting for you*, `997FE2EA-…` for the question list, `06686626-…` for the hub) and instruct leads to call Bear MCP `edit_note` / `create_note`. If Monday's Claude lead follows `team/lead/start.md` as-is, it will mutate `#migrated/obsidian` Bear notes and fork state from `~/vault`.
   - Per [[Gofrado - the command centres sources for the leads to keep 9 December 2026]], Command Centre's `build.py` reads *waiting for you*, release notes, and both iOS/Android feature tables **live from Bear's SQLite database** via `bear-reader`. Edits made in `~/vault/Projects/Gofrado/` will be invisible on the Command Centre dashboard until `build.py` reads `~/vault/Projects/Gofrado/*.md`.
2. **D2 — [[2026-12-11-baseline-manifest]] Records Tag-Object SHAs Under `Commit SHA`:**
   - The `Commit SHA` column in `Projects/Gofrado/Proposals/2026-12-11-baseline-manifest.md` records `git rev-parse pre-agy-2026-12-11` (`8bc4408`, `d0d4adc`, `545754a`, `b7cb21a`, `3b62e19b`), which are the **annotated tag object SHAs**. Dereferencing `pre-agy-2026-12-11^{commit}` yields the actual commit SHAs `083762d` (`android`), `87078f2` (`app`), `778e860` (`runs`), `8da4ac4` (`service`), and `9939ecd` (`team`). Both resolve cleanly in Git (`git checkout pre-agy-2026-12-11`), so rollback safety is intact, but raw commit-SHA comparisons against `git log` will mismatch unless dereferenced.
3. **D3 — [[Gofrado - waiting for you]] & [[2026-12-11-Gofrado-Brief]] Lag Behind Completed Steps & Android's Evening Sprint:**
   - *Header & completion lag:* `Gofrado - waiting for you.md` line 6 still carries the stamp `9 December 2026, 00:26` (and `23:50` on 8 Dec for Android). Line 25 says `app 0.59.0` still owes `build, Must try, tidy` (repeated verbatim in `Daily/2026-12-11-Gofrado-Brief.md`), whereas in [[Gofrado - release 0.59.0 your steps 9 December 2026]] Chen **already ticked** all `7` build/Xcode steps and the first `2` of `9` Must-try checkboxes, and on GitHub all `17` `0.59.0` remote branches in `app` (and all `7` `0.54.0` branches in `service`) have **already been deleted**.
   - *Blind spot in `gofrado-digest.sh`:* Neither `waiting for you` nor `2026-12-11-Gofrado-Brief.md` mentions any of Android's post-`0.2.0` activity (`1,700` tests, 13 passed pieces `A-379..A-391` paused on gates `#23–#27`, open superseded PR #73), because `titania`'s `gofrado-digest.sh` only inspects `~/vault` Git history and `waiting for you`, never querying the five code repos. (`2026-12-11-Gofrado-Brief.md` lines 6 & 8 also emit two consecutive `# H1` titles.)
4. **D4 — Google Team Bootstrap (`G-01`) Unstarted in Git + `team/tools/forms.sh` Mismatch:**
   - `team/plans/google/state.md` confirms the Google team has not yet started (`G-01` in [[Gofrado - the Google team your steps 9 December 2026]] is still unchecked in `waiting for you`, `runs/google-queue.txt` has only its comment header, and `piece/G-01` is absent on `team`).
   - Subtle tooling trap: `team/lead/google-start.md` section 5 instructs the Google lead to validate briefs and commits with `sh tools/forms.sh` while writing `"Written by the Google lead (<date>, <session>)"`, `Agent-Session: google <room> <date> <time>`, and queueing in `runs/google-queue.txt`. Yet `team/tools/forms.sh` currently reads **only** `../runs/queue.txt` and hard-requires `lead of run \d+` and `claude.ai/code/session_`—meaning `forms.sh` (and Command Centre's Sources tab) will either ignore `google-queue.txt` or flag valid Google-team briefs as malformed.
5. **D5 — Untidied Historical Merged Remote Branches (`204` across `android`, `app`, `service`):**
   - `android` has **`186`** already-merged remote branches still sitting on `origin` (`piece/A-01`..`piece/A-378` plus `lead/2026-12-08` and `lead/2026-12-09`); `app` retains **`13`** older merged branches from `0.56.0–0.58.2` (`C-24..C-28`, `V-24/26/28`, `Z-09`); `service` retains **`5`** older merged branches (`D-16`, `D-19-fix-1/2`, `V-25`, `V-29`).
6. **D6 — Stale Vault Hub, Handover & Runbook Artefacts:**
   - [[Gofrado - the leads handover]] stops at `"State after run 22"` (`7 December, 04:50`) because Run 23 moved active handover state to `team/lead/start.md`, yet [[Gofrado - all the notes]] line 17 still directs new leads there first.
   - [[Gofrado - all the notes]] line 8 still states `"every note in Bear that belongs to Gofrado ... 98 notes"` (from 2 December), vs. `150` notes now in `~/vault/Projects/Gofrado/`.
   - [[Infrastructure]] (`Runbooks/Infrastructure.md`) line 20 retains a leftover sync-check line (`This is a test line.`), and omits both `~/Code/gofrado-transition` on `mbp` and the `gofradoteam` user accounts planned for `titania` and `celebrimbor` (additionally, older repo docs like `team/lead/start.md:112` call the Linux box `uranus` for `gofrado`, whereas `Infrastructure.md` distinguishes SSH alias `uranus` [admin] from `titania` [`gofrado`]).
7. **D7 — Stale In-Repo READMEs & Runner Descriptions:**
   - `runs/README.md` line 15 still states `"One session at a time ... eight in a day"` and omits `google-queue.txt` (the Studio runs `5` concurrent rooms with a `40`/day default cap).
   - `android/README.md` and `team/lead/android-start.md` section 1 still describe manual owner session starts, runner v4 (`5` rooms), and owner-only merges, overtaken by runner **v6.4** (`8` rooms including `flex-1`, `flex-2`, and hourly automated `lead` per [[Gofrado - runner v6.4 for the Linux rooms your steps 9 December 2026]]), automated PR merges by the Android `agy` lead, and runner **v6.5** (`dbf5fba7…`) waiting on `android` `main` to be installed.

---

## 3. Questions for Chen (Before Prototyping Workflows)

> [!warning] Reminder for Chen — Please check Antigravity's provisional answers yourself
> Every `[!note]` block below records **Antigravity's provisional answer and reasoning only**—none of them is your decision yet. Before we prototype any workflow, please review Q1–Q5 yourself and confirm or replace each one on its `- [ ] **Chen's check / answer:**` line.

### Q1. Antigravity operating mode until Sunday `23:00` GMT reset
How would you like Antigravity to execute Gofrado work between now (Friday 11 Dec) and Claude's Sunday `23:00` reset?
- **(a)** Finish the full unattended `gofradoteam` setup (`G-01` in [[Gofrado - the Google team your steps 9 December 2026]]) across `titania` (`lead` + `flex-1..4`) and `celebrimbor` (`flex-5..6`).
- **(b)** Run Antigravity interactively / semi-supervised from `mbp` (using isolated `git worktree` checkouts so `~/Code/gofrado-transition` stays clean on `main`) for vault tooling, read-only audits, and targeted branch drafts.
- **(c)** Hybrid: start on `mbp` immediately for read-only audits & vault/digest improvements (zero setup wait), and set up `gofradoteam` on **`titania` only** (`service` pytest + `team` branches) if you want unattended `service` leftover builds—leaving `celebrimbor` untouched until next week.

> [!note] Antigravity's provisional answer (Antigravity's view — please check, Chen)
> **Provisional choice: (c), starting from (b) today.** Full two-machine `G-01` setup takes ~2 hours of interactive keyring logins across Linux NoMachine and Studio Screen Sharing, plus `G-01` itself says Chen installs only after Claude audits its diff. Running read-only audits and vault/automation prototypes from `mbp` (and optionally a lightweight Python venv on `titania` for `service` pytest) delivers immediate value with near-zero setup friction and leaves `celebrimbor` completely undisturbed.

- [ ] **Chen's check / answer:** 

### Q2. Bear freeze vs. Command Centre & `team/lead/*.md` cutover
Now that Bear's 150 Gofrado notes are frozen (`#migrated/obsidian`) and `~/vault/Projects/Gofrado/` is authoritative:
- **(a)** Adapt Command Centre (`_claude/exploration/command-centre/build.py`) on a backup/branch to read `~/vault/Projects/Gofrado/*.md` directly (falling back to Bear only if a file is absent, and allowing `bear-reader` Full Disk Access to be retired once verified), **and** prepare a `lead-google/*` branch patch on `team` updating `team/lead/*.md` from Bear UUIDs to `~/vault/Projects/Gofrado/` paths for Monday's Claude lead to merge.
- **(b)** Leave both Command Centre and `team/lead/*.md` untouched until Claude resets on Sunday night, accepting that Command Centre's Bear-sourced panels stay frozen at 9 December in the meantime.

> [!note] Antigravity's provisional answer (Antigravity's view — please check, Chen)
> **Provisional choice: (a), staged behind backups/branches.** Leaving `team/lead/start.md` pointing at Bear UUIDs creates a high risk that Monday's fresh Claude lead chat immediately edits `#migrated/obsidian` Bear notes on its first turn. Drafting the `team/lead/*.md` patch on a `lead-google/*` branch (unmerged until you/Claude approve) and pointing Command Centre at local plain-text Markdown in `~/vault/Projects/Gofrado/` is simpler and safer than SQLite scraping via `bear-reader`.

- [ ] **Chen's check / answer:** 

### Q3. Unblocking Android's 13 gated pieces (`A-379`–`A-391`) & installing runner v6.5
On `titania`, all 8 Android rooms are currently idle (`0` ready build lines) because `A-379`–`A-391` (`1,700` tests, `0` failed) await Claude alignment gates `#23–#27`, and runner v6.5 (`dbf5fba7…`) sits on `android` `main` uninstalled:
- **(a)** Install runner v6.5 on `titania` now while the rooms are idle (unlocking `usage.json` telemetry), **and** have Antigravity on `mbp` write a read-only iPhone-alignment pre-audit of `A-379`–`A-391` + `C-41-fix-2` format vectors into `~/vault/Projects/Gofrado/Proposals/` (strictly respecting `chens-rules.md` masking and touching zero files in `android`) so you or a short Friday/Monday Claude sitting can clear gates `#23–#27` in minutes.
- **(b)** Keep Android completely paused until Sunday `23:00` and wait for Monday's Claude Android lead to read all 13 pieces from scratch.
- **(c)** Authorise Chen/Antigravity to gate Level-2 UI-only pieces (`A-380`–`A-391`) after the `mbp` alignment audit, holding only Level-3 `A-379` (*Start afresh* archive manager) for Claude.

> [!note] Antigravity's provisional answer (Antigravity's view — please check, Chen)
> **Provisional choice: (a), keeping `android` read-only until you review the audit.** Installing runner v6.5 while `ls /home/gofrado/runner/shared/running` is empty takes two minutes and cannot disrupt a session. Producing a read-only alignment table in `~/vault/Projects/Gofrado/Proposals/` gives you full evidence to choose between quick Claude sign-off or `(c)` without crossing `android`'s governance boundary prematurely.

- [ ] **Chen's check / answer:** 

### Q4. Role of `/Users/chen/Code/gofrado-transition` on `mbp`
How should the five clones in `/Users/chen/Code/gofrado-transition` be treated when we move from this onboarding pass to prototyping?
- **(a)** Keep the five root directories in `/Users/chen/Code/gofrado-transition/{android,app,runs,service,team}` **permanently clean on `main`** (pinned at `pre-agy-2026-12-11` / fast-forwarded read-only), creating any experimental branch in a sibling temporary `git worktree` (e.g. `/Users/chen/Code/gofrado-transition/.worktrees/<piece>`) or on `titania`.
- **(b)** Check out `piece/*` and `lead-google/*` branches directly inside `/Users/chen/Code/gofrado-transition/*`.

> [!note] Antigravity's provisional answer (Antigravity's view — please check, Chen)
> **Provisional choice: (a).** Keeping the five base clones in `gofrado-transition` clean on `main` guarantees that `git status` and `git diff pre-agy-2026-12-11` remain trivially verifiable at all times, prevents accidental branch cross-contamination, and stays completely separate from your live merge/deploy clones (`/Users/chen/Code/Duo`, `/Users/chen/Code/android`, and Dropbox `duo-service`).

- [ ] **Chen's check / answer:** 

### Q5. Scope for Run 24's held Level-2 items (`B-174`, `C-47`, `C-71-fix-2`)
At Run 24's close, alongside `34` open rows in `team/plans/leftovers.md`, three Level-2 items were left held: `B-174` (`service`, built on `piece/B-174`, check held), `C-47` (`app`, built & checked, Level-2 lead review owed), and `C-71-fix-2` (`app`, briefed in `team/briefs/`, build+check held, explicitly noted in `lead-state-run-24.md:250` as *"the Google team may take it"*):
- **(a)** Take `B-174`'s check (`service` pytest) and open Level-1/2 `service` leftovers first, plus a read-only draft review of `C-47` on `lead-google/<date>`; hold `C-71-fix-2` unless Xcode/Simulator checks (`Checks/run.sh`) are run in an isolated macOS room/worktree; leave all Level-3 pieces (`C-44`, `C-67`, `C-68`, `B-172`, `B-173-fix-2`, `C-73-fix-1`, `C-60`) strictly untouched for Monday's Fable sitting.
- **(b)** Restrict Antigravity strictly to `service` leftovers and vault/automation tooling—no `app` branches or reviews at all until Monday.

> [!note] Antigravity's provisional answer (Antigravity's view — please check, Chen)
> **Provisional choice: (a).** `service` (`B-174` + Level-1/2 `service` leftovers) runs cleanly under `pytest` with zero Xcode or real-data dependencies, and a read-only `C-47` review draft on `lead-google/<date>` saves Monday lead time without touching `app`. Holding `C-71-fix-2` until full `Checks/run.sh` verification is available upholds the workshop rule that no `app` branch is reported without simulator checks.

- [ ] **Chen's check / answer:** 

---

## 4. Top 3 Low-Risk Workflow Proposals

Each proposal below is designed so **zero `main` branches of the five code repositories are touched**, every action carries a plain-text audit trail, and **Claude can verify or roll back the entire change in under 60 seconds on Monday**.

### Proposal 1: Multi-Repo Read-Only State & Drift Snapshotter for `gofrado-digest`

- **Problem:** `titania`'s `07:30` GMT `gofrado-digest.sh` currently sees only `~/vault` Git commits and static checkboxes in `Gofrado - waiting for you.md` (Finding D3), missing all activity across `android`, `app`, `runs`, `service`, and `team` (such as Android's 13 gated pieces, Run 24's held checks, or completed remote branch tidies) and emitting duplicate `# H1` headers. Meanwhile `team/tools/state.py` only inspects `team` + `runs`.
- **Exact Repo & Host Scope:**
  - **Phase A (Prototype on `mbp`, read-only):** Add a standalone read-only Python script `~/vault/Projects/Gofrado/Proposals/scripts/gofrado_snapshot.py` (or run from scratch) that queries `/Users/chen/Code/gofrado-transition/{android,app,runs,service,team}` using `git for-each-ref` and `git log --format='%h %s'` (zero e-mail formats, zero working-tree mutations) to emit a deterministic Markdown status block: `main` versions/SHAs, unmerged `piece/*` branches grouped by review/check state, Android gate backlog, and completed vs. open release checkboxes in `~/vault/Projects/Gofrado/`.
  - **Phase B (Optional deploy to `titania`):** Read-only bare/mirror clones of the 5 repos (or GitHub metadata read) fed into `~/automations/gofrado-digest.sh` (backing up `gofrado-digest.sh.pre-agy` first and fixing the double `# H1`), pushing **only** to `chenspc/vault` branch `chore/vault-triage` under `/tmp/vault-git.lock`.
- **Expected Benefit:** Eliminates stale morning briefs, surfaces real cross-repo blockers (like gates `#23–#27` and held Run 24 checks) automatically every morning, and gives Monday's Claude lead a single deterministic snapshot of the entire 5-repo state.
- **Exact Rollback Steps (for Chen or Claude):**
  - If prototyped on `mbp` in `~/vault`:
    ```bash
    cd /Users/chen/vault && rm -rf Projects/Gofrado/Proposals/scripts
    cd /Users/chen/vault && git checkout -- Projects/Gofrado/Proposals
    ```
  - If deployed to `titania` (`gofrado-digest.sh` + `chore/vault-triage`):
    ```bash
    ssh titania "cd /home/gofrado/automations && cp -p gofrado-digest.sh.pre-agy gofrado-digest.sh && rm -f gofrado_snapshot.py"
    cd /Users/chen/vault && git push origin --delete chore/vault-triage
    cd /Users/chen/vault && git branch -D chore/vault-triage
    ```

---

### Proposal 2: `service` Linux Test Baseline, `forms.sh` Google-Team Patch & Level-1/2 Leftover Drain

- **Problem:** `service` has `3,770` fast Python unit tests with stand-ins for Bear, Anki, Claude, and the word bank (`team/lead/chens-rules.md:18`), plus a backlog of well-scoped Level-1/2 items (`piece/B-174`'s held check and ~12 open `service` rows in `team/plans/leftovers.md`). However, `team/tools/forms.sh` currently ignores `runs/google-queue.txt` and flags `Agent-Session: google ...` / `"Written by the Google lead"` as off-form (Finding D4).
- **Exact Repo & Host Scope:**
  - **Hosts:** `titania` (isolated Python venv under `gofradoteam` or isolated non-admin directory; no live data, no `.env`, no Anki/Bear) or an isolated `git worktree` on `mbp`.
  - **Repos & Branches (never `main`):**
    1. Run `pytest` read-only on `service` at `pre-agy-2026-12-11` (`8da4ac4`) on Linux to record the exact pass/skip baseline (`3,769` passed, `1` skipped expected).
    2. On `team` branch `lead-google/2026-12-11`: extend `tools/forms.sh` non-destructively so it validates **both** Claude's `runs/queue.txt` (`Claude-Session:`) and Google's `runs/google-queue.txt` (`Agent-Session: google ...`), record every action in `plans/google/{log,state}.md`, and perform the held independent fault-injection check of `service` `piece/B-174` (`checks/B-174.md` + `reviews/B-174.md`).
    3. On `service` branch `piece/B-175` (pushed as `gofrado-machines`, which GitHub's ruleset blocks from `service` `main`): build and independently check 1–2 self-contained Level-1/2 `service` rows from `team/plans/leftovers.md` (e.g. `D-19-fix-4` Found 7–9 thin tests/cut-list line, or `B-160` unused day-note cleanup).
- **Expected Benefit:** Proves Linux `service` verification end-to-end, mends the Command Centre / `forms.sh` compatibility gap before Monday, clears held check `B-174`, and hands Monday's Claude lead ready-to-join, fault-tested `piece/B-*` branches while saving Claude weekly quota.
- **Exact Rollback Steps (for Chen or Claude):**
  - Discard the proposal branches on GitHub without touching `main` of `service` (`8da4ac4`) or `team` (`9939ecd`):
    ```bash
    cd /Users/chen/Code/gofrado-transition/service && git push origin --delete piece/B-175
    cd /Users/chen/Code/gofrado-transition/team && git push origin --delete lead-google/2026-12-11
    cd /Users/chen/Code/gofrado-transition/service && git fetch --prune origin
    cd /Users/chen/Code/gofrado-transition/team && git fetch --prune origin
    ```

---

### Proposal 3: Read-Only `app` ↔ `android` Alignment Pre-Audit (Gates `#23–#27` + `C-41-fix-2` Spec Vectors)

- **Problem:** The 8-room Android `agy` workshop on `titania` is completely idle (`0` build lines) because 13 checked (`0` failed) and passed pieces (`A-379`–`A-391`) are waiting on Claude alignment gates `#23–#27` (`android/lead/state.md:37-42`). Separately, `team/plans/leftovers.md:91` flags an unported cross-platform format detail from `C-41-fix-2` (the 33-character two-hash article ID recipe and three pinned test vectors needed in `android/spec/format.md`).
- **Exact Repo & Host Scope:**
  - **Host & Repos:** Strictly **read-only** on `mbp` across `/Users/chen/Code/gofrado-transition/android` (`origin/piece/A-379`..`A-391`, `android/spec/*.md`, `android/lead/questions.md`) and `/Users/chen/Code/gofrado-transition/app` (`Gofrado/Views/` and `Gofrado/Model/`, strictly obeying `team/lead/chens-rules.md` & `start.md:62`: **never** opening `AppModel.swift` or `SettingsView.swift` whole, never reading `.xcodeproj` lines, masking any host strings, and citing **zero** `app` filenames/line numbers in drafted `android/spec/` text).
  - **Single Output File:** `~/vault/Projects/Gofrado/Proposals/2026-12-12-android-gates-23-27-audit.md` containing:
    1. A piece-by-piece alignment table (`A-379` through `A-391`) comparing every Android screen label, button string, divider/slot behaviour, and *Start afresh* archive rule against the iPhone's actual SwiftUI strings and `android/spec/flows.md`, flagging either `aligned` or exact wording discrepancies.
    2. Ready-to-paste, sanitised spec prose + 3 deterministic test vectors for `C-41-fix-2`'s article ID format for `android/spec/format.md`.
- **Expected Benefit:** Compresses Claude's next Android gate sitting from a high-token 13-branch cross-repo read into a 3-minute audit—unblocking 13 PR merges and busy-file UI/camera wiring on `titania`—while modifying **zero bytes** in `android` or `app`.
- **Exact Rollback Steps (for Chen or Claude):**
  - Remove the single vault proposal note (and revert if `obsidian-git` has committed it); all five code repositories remain completely untouched at `pre-agy-2026-12-11`:
    ```bash
    cd /Users/chen/vault && rm -f Projects/Gofrado/Proposals/2026-12-12-android-gates-23-27-audit.md
    cd /Users/chen/vault && git status --short
    ```
