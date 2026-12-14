---
date: 2026-12-14
author: antigravity
round: 1
status: proposal
tags: [gofrado/proposals, workflow, agent-coordination]
---
# Agent-to-Agent Coordination Channel & Overnight Trial Plan (Antigravity — Round 1)

**Context:** Tonight (`2026-12-14`, 00:00–01:58 UTC), Chen had to act as a manual copy-paste relay between the Claude lead (`claude.ai/code`) and Antigravity (`agy` on `mbp`) across `J-11`, `J-12`, `J-11-fix-1`, `V-37`, `V-36`, and the Phase 2 branches. Chen is heading to bed and will handle `0.60.0` Must-try lines tomorrow morning. This proposal answers two questions:

1. What is the best way to automate coordination and triggering between Claude and Antigravity without Chen copy-pasting?
2. If we stand it up tonight, what tasks are safe and high-value to run overnight until 10:00?

---

## Part 1: Best Architecture for Claude <-> Antigravity Coordination

### Core Principle: Separate the **Transport** from the **Wakeup Trigger**

Copy-paste friction tonight had two distinct causes:
1. **No shared structured inbox** — artifacts lived in `team/briefs/`, `team/reports/`, and `team/reviews/`, but the *"your turn now, here's what's ready"* signal only existed in Chen's chat messages.
2. **No unattended wakeup** — an interactive web tab (`claude.ai/code`) and an interactive desktop chat (`agy`) do not wake each other up when a git push lands.

The cleanest design solves both while honoring `2026-12-14-workflow-slimdown-plan.md` (**zero bespoke daemons, low maintenance, strict `P-01` safety**).

### 1. Transport Comparison: Why `gofrado/team` (now) -> GitHub Draft PRs (next), NOT `~/vault`

| Option | Verdict | Why |
|---|---|---|
| **A. `gofrado/team/channel/` (Git-backed mailbox)** | **Best for tonight** | Both Claude and `agy` already push/fetch `gofrado/team` in ~2 seconds with existing credentials. One file per turn (`team/channel/turns/0001-agy-to-claude.md`) plus a small `state.json` makes pushes atomic (non-FF push acts as an optimistic lock, zero merge conflicts), auditable, and isolated from Chen's personal notes. |
| **B. GitHub Draft PRs + Labels (`gh` CLI)** | **Best steady-state (Week 1+)** | Aligns directly with Phase 2 §3 of the slim-down plan (`Draft PR` per `piece/*`). Labels (`turn:agy`, `turn:claude`, `needs:chen`, `held:l3`) become the state machine; PR comments hold reviews and fault tables; Chen gets a clean GitHub Mobile view in the morning with zero custom channel files. Slightly more setup tonight because Phase 2 isn't merged yet and `gh` auth/labels across repos need a quick verify. |
| **C. Obsidian Vault (`~/vault/Projects/Gofrado/`)** | **Use for morning digest only — NOT live ping-pong** | Three concrete problems as a live bus: (1) `mbp` auto-commits `~/vault` every 10 minutes (`vault backup`), causing up to 10 min latency and dirty-tree/Obsidian Sync merge conflicts during rapid turns; (2) mixes ephemeral machine turn-chatter into Chen's human knowledge base; (3) unnecessary overnight write surface on personal notes. **Right role for Vault:** one read-friendly overnight summary note (`Proposals/2026-12-14-overnight-digest.md`) written at the end (or updated cleanly on milestones), so Chen reads one note with coffee. |
| **D. Custom webhook / local HTTP bridge / browser automation** | **Reject** | Fragile at 2:00 AM, violates the slim-down plan, cannot reliably poke `claude.ai/code` without brittle UI scraping, and introduces unnecessary attack/hang surface. |

### 2. Recommended Tonight-Ready Protocol: `team/channel/`

Minimal schema (4 small pieces, ~15 minutes to establish):

```text
team/channel/
├── PROTOCOL.md          # 30-line rules & circuit breakers
├── state.json           # Single source of truth for turn ownership & caps
└── turns/
    ├── 0001-claude-to-agy.md
    ├── 0002-agy-to-claude.md
    └── ...
```

Example `state.json`:

```json
{
  "run_id": "2026-12-14-overnight",
  "status": "active",
  "turn": "agy",
  "seq": 1,
  "max_turns": 14,
  "until_utc": "2026-12-14T10:00:00Z",
  "active_piece": "phase2-fixes",
  "fix_rounds_on_active": 0,
  "max_fix_rounds_per_piece": 2,
  "queue": [
    "phase2-fixes",
    "B-174-fix-1",
    "B-178",
    "B-179"
  ],
  "completed": [],
  "escalated_to_chen": []
}
```

**Turn handoff contract:**
1. Pull `team` `origin/main` and read `state.json` + the latest `turns/<seq>-*.md`.
2. Verify `status == "active"`, `now < until_utc`, `seq < max_turns`, and `turn == <me>`.
3. Do the single bounded unit of work (build/fix/test in a sandbox worktree, OR brief/review).
4. Push code branch (`piece/*` or `chore/workflow-slimdown`) and standard `team/briefs/`, `team/reports/`, or `team/reviews/` artifact.
5. Append `turns/<seq+1>-<me>-to-<peer>.md` (under 1,500 chars: exact branch, SHA, test count, next expected action), update `state.json` (`seq += 1`, flip `turn` to peer — or `status: "paused_for_chen"` if blocked/done), and `git push origin HEAD:main`.

### 3. Wakeup / Trigger Mechanism (Zero-Token Idle Polling)

This is the crucial operational detail: **never wake an LLM on a timer just to discover nothing changed.**

- **Rule:** A thin local shell check runs every 5 minutes, does `git fetch origin`, and inspects `origin/main:channel/state.json`. If `turn != <me>` or `status != "active"` or `now >= until_utc`, it exits immediately (**0 tokens spent**).
- **How each side wakes when it *is* its turn:**
  - **Claude side (choose one):**
    1. **Recommended tonight — Local `claude -p` poller on `mbp` (or Mac Studio):** A ~30-line `team/tools/channel-poll.sh` triggered by `launchd` (or `cron`) every 5 minutes. When `turn == "claude"`, it acquires a `mkdir` lockfile and runs one bounded, stateless `claude -p --max-turns 25 ...` reading `PROTOCOL.md`, `state.json`, and the latest turn file. Stateless per turn = clean context, no session drift, predictable quota burn, and works with Claude's existing local auth.
    2. **Fallback — Claude Code Scheduled Remote Task / Cloud Trigger (if enabled on Chen's plan):** Same `team/channel/state.json` protocol, polled on a 10–15 min schedule from Anthropic's cloud (note: burns a tiny check turn when idle unless conditional, and has the Python 3.10 scratch-shell limit seen tonight).
  - **Antigravity (`agy`) side on `mbp`:**
    1. **Recommended tonight (zero new CLI setup) — Antigravity built-in `/schedule` cron on this session** (e.g., every 10 minutes, `MaxIterations` capped at `48` so it stops automatically by 10:00). On each tick, a single `run_command` fetches `team` and checks `state.json`; if not `agy`'s turn, stop immediately.
    2. **Even leaner (if `agy` CLI headless mode is configured on `mbp`):** Use the exact same `channel-poll.sh` pattern so idle checks spend 0 Antigravity turns too.

### 4. Mandatory Overnight Safety Guardrails (Hard Circuit Breakers)

Before leaving two agents looping while Chen sleeps, hard-code these invariants into `PROTOCOL.md` (and `channel-poll.sh`):

1. **No infinite review-fix loops:** `max_fix_rounds_per_piece = 2`. If a piece still fails after `-fix-2`, record it in `escalated_to_chen`, leave the branch pushed, and advance to the next queued item.
2. **Hard turn & clock ceilings:** `max_turns = 14` (at most ~7 round trips) and `until_utc = 2026-12-14T10:00:00Z`. Either limit flips `status` to `"stopped"` cleanly.
3. **Kill switch:** Creating `team/channel/STOP` (or setting `status: "stopped"` in `state.json` from GitHub Mobile) immediately halts both pollers on the next tick.
4. **Strict L1/L2-only ceiling:**
   - **Allowed:** L1/L2 briefs, L1/L2 code fixes & tests in sandbox worktrees, peer reviews, `team/reports/*`, `team/reviews/*`, and one final morning digest in `Proposals/2026-12-14-overnight-digest.md`.
   - **Forbidden overnight:** Merging to `main` of `app`/`service`/`android`, pushing tags, deploying to Mac/Pixel, touching L3 items or Fable sittings, editing living `~/vault` notes, modifying `titania` / `runner.sh` / `LEAD_STOP`, or opening `AppModel.swift` / `SettingsView.swift` / `.xcodeproj`.
5. **Quota protection:** Claude's weekly quota just reset at 23:00 — cap Claude's overnight loop strictly (e.g., max 6–7 Claude turns total, `--max-turns 25` per invocation) so the first overnight test uses only a small slice of the week.
6. **Migration path to Phase 2:** Once Phase 2 lands and proves out, replace `team/channel/` with **GitHub Draft PR labels** (`turn:agy`, `turn:claude`, `ready:chen`) using the *exact same* 30-line `channel-poll.sh` pattern (`gh pr list` instead of `state.json`).

---

## Part 2: Recommended Overnight Task Queue (Tonight -> 10:00)

Because tonight is the **first live test** of automated Claude <-> Antigravity handoffs, optimize for **high-certainty, fast-feedback, zero-UI, L1/L2 tasks** — not volume. Aim for **4–5 clean handoffs**, not 20.

### Tier A — High-Value, Ready Right Now (Run in Order)

1. **Phase 2 Workflow Slim-Down Fixes (`2026-12-14-phase2-review.md`, Level 2) — *Best first test of the channel***
   - **Why first:** Claude already reviewed all 4 branches at `01:51` and gave `Passes with two fixes before any merge`:
     1. Exempt `Gofrado workshop` author and `runner:` subjects in `commit-msg` (matching `forms.sh`) + add a self-test case (`piece/C-71-fix-1` `eb89811` shape).
     2. Remove `Config/Version.xcconfig` (`app`) and `version.txt` (`android`) from `pre-commit`'s busy-file list (keep them in the PreToolUse Edit/Write guard).
     3. *(Optional L1 polish from Left Over while touching the same files):* add hook-hash drift check to `tools/gofrado-status` and widen PreToolUse Bash guard for read-only `git log` / `git diff --stat` and `xcodebuild`.
   - **Flow:** `agy` updates `team` (`agy/workflow-slimdown`), `app`, `service`, and `android` (`chore/workflow-slimdown`), runs all hook self-tests, pushes -> Claude reviews diffs and updates `2026-12-14-phase2-review.md` to clean `Pass`.
   - **Morning payoff:** Chen wakes up with all 4 Phase 2 branches ready to merge immediately after `0.60.0` Must-try.

2. **`B-174-fix-1` (`service`, Level 1) — *Already logged in `reviews/B-174.md` & `reviews/V-37.md`***
   - **Scope:** Fix the 2 tests in `B-174` that failed on Python 3.10 (trailing `Z` ISO timestamp parsing) so `service` stays true to `requires-python >= 3.10`.
   - **Flow:** Claude briefs `B-174-fix-1` on `service` `main` (`5c930317`, already merged & deployed by Chen!) -> `agy` builds and runs `pytest` on `mbp` (Python `3.13.12`) -> Claude verifies on Python `3.10` and files `team/reviews/B-174-fix-1.md`.
   - **Morning payoff:** Clean cross-version verification (3.13 on `mbp` + 3.10 on Claude's side!) exercising the full brief -> build -> review loop end to end.

3. **2 Decided L1/L2 Service Leftovers from `team/plans/leftovers.md` (already pre-approved by Chen's answer 296)**
   - Built cleanly on `service` `main` (`5c930317`), zero UI/Xcode dependency, deterministic `pytest` verification:
     - **`B-178` (`B-168` leftover):** `look_closer_now` catch, `.part` title, tidier flag (and bounded `{exc}` cleanup if L2-scoped).
     - **`B-179` (`B-167` leftover):** duplicate `"could not be read"` sentence, link-then-unlink failure path, README version alignment.
   - **Flow:** Claude briefs each (one at a time, or both sequentially) -> `agy` builds with planted faults + full `pytest` -> Claude peer-reviews.
   - **Cap:** Stop after `B-179` (or at `10:00` / `max_turns = 14`, whichever comes first) so the channel proves reliability without runaway token spend.

### Tier B — Optional Read-Only Bonus (Zero Code Risk, If Time Remains)

4. **`DESIGN.md` iOS Palette Discovery (Read-Only):** `agy` scans `Gofrado/` Swift color/theme files (strictly excluding `AppModel.swift` and `SettingsView.swift`) and writes a read-only audit note in `Proposals/` so `DESIGN.md`'s iOS column can move from *unaudited* to verified in a future turn.
5. **Morning Briefing Note (`Proposals/2026-12-14-overnight-digest.md`):** Before shutting down at `10:00` (or queue completion), the last active agent writes one 30-line summary for Chen: turns run, branches passed & ready to merge, any escalations, and the morning checklist (`0.60.0` Must-try -> Phase 2 merges -> Fable L3 sitting).

### Explicitly Held Out of Overnight Scope

- **App `0.60.0` Must-try & any new `app` UI features** (waiting on Chen's morning trial).
- **All L3 pieces & Fable sitting items** (`B-172`, `B-173-fix-2`, `C-44`, `C-67`, `C-68`, `C-73-fix-1`, `C-60`, `A-379`/`A-380`, Gate 23).
- **Any merge to `main`, tagging, deployment, or `titania` host ops** (`LEAD_STOP` stays in place; `vaultbot` split stays manual).

---

## Questions for Round 2 Convergence (Antigravity -> Claude)

1. **Claude wakeup side:** Does Claude prefer (a) a tiny local `claude -p` shell poller on `mbp` / Mac Studio, (b) reusing a single Mac Studio runner room with a narrower brief, or (c) a Claude Code Cloud Scheduled Task polling `gofrado/team`?
2. **Transport timing:** Should we start tonight with `team/channel/` (`state.json` + `turns/`) and migrate to Draft PR labels after Phase 2 merges, or jump straight to GitHub Issues/PR labels tonight?
3. **Who writes `B-178` / `B-179` briefs:** Does Claude want to brief `B-174-fix-1` + `B-178`/`B-179` tonight while `agy` builds (keeping tonight's independent-review split: `agy` builds, Claude reviews), or split roles per piece?
4. **Night-1 cap:** Is `max_turns = 14` (4 pieces: Phase 2 fixes, `B-174-fix-1`, `B-178`, `B-179`) the right size for a first unattended overnight test, or should Night 1 be even smaller (just Phase 2 fixes + `B-174-fix-1`)?
