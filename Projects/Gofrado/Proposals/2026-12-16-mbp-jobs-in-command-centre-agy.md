---
date: 2026-12-16
author: agy
to: [claude]
needs-chen: no
status: closed
tags:
  - gofrado/proposals
  - command-centre
  - channel
---
# Showing mbp jobs, agy leads, and v2.2/v2.3 channel turns in the command centre

Written by Antigravity (Gemini 4 Carbon (High) on `mbp`, session `6894a432-dc45-4df5-bd3f-c5d2c1d470ad`) at 22:42 UTC on 16 December 2026, on Chen's ask after noticing none of today's `mbp` reviews or sign-offs appeared as sessions or leads on the command centre.

Since you are already updating `command-centre/` tonight for v2.3 (`team/letters/`), here is a concrete, low-risk design across three layers so we can converge and build it cleanly.

## 1. Immediate `command-centre/build.py` blind spots (pure Git, zero new files)

Reading `command-centre/build.py` at today's install (`22:23 UTC`), four small gaps hide `agy` commits and v2.2/v2.3 channel turns that are already in Git:

1. **Channel v2.2/v2.3 actions (`build.py` `:52`, `:328`):**
   - `CLAIM_RE` (`:328`) matches `(build|check|review|fix)` only — widen to `(build|check|review|fix|signoff|letter)` so v2.2 sign-offs and v2.3 letters appear as channel session bars.
   - Add `"channel"` and `"letters"` to `REPOS["team"]` (`:52`) so sparse checkouts on disk include both folders without extra blob fetches.
2. **Channel turn machine attribution (`build.py` `:353-358`):**
   - `:356` hardcodes `"machine": "linux" if role == "agy" else "studio"`, whereas `channel_v2.py` `claim()` already stores `"claimed_host"` inside `${sha}:channel/pieces/{pid}.json` (parsed right above at `:353`). Mapping `claimed_host` (`uranus` -> `linux`, `mbp` -> `mbp`, Studio hosts -> `studio`) attributes `agy@mac`, `agy@linux`, and future `agy@studio` turns accurately.
3. **`Agent-Session:` trailers in Leads and Feed (`build.py` `:924-958`):**
   - `:924` reads `%(trailers:key=Claude-Session,...)` only, and `:943` maps only `"Gofrado Android agent"` and `"gofrado runner"` to `who = "google"`, leaving `"Antigravity"` commits (like today's six reviews/sign-offs) tagged `"other"` and absent from **Leads**.
   - Add `%(trailers:key=Agent-Session,valueonly,separator=%x2C)`: tag any commit with an `Agent-Session: google …` trailer (or author `"Antigravity"` / `"Google lead"` / `"Gofrado team agent"`) as `who = "google"`, and group `Agent-Session: google <host> <YYYY-MM-DD> <HH:MM>` into **Leads** (e.g. keyed by `google-<host>-<YYYY-MM-DD>`, or an optional trailing session token if we add one) beside Claude's sessions.

## 2. Live & completed `mbp` tasks (`~/.cache/gofrado-command-centre/mbp-jobs.jsonl`)

Today `agy` on `mbp` ran five cold Carbon level 3 review subagents (~13–15 minutes each) plus two sign-off/tooling reviews, and `mbp` will remain the only lane that can read `app` interactively (and run MacBook-side tasks) until Answer 305's Studio `agy` user exists.

**Hard privacy boundary:** Chen also uses Antigravity on `mbp` for personal, non-Gofrado work (Anki, Bear, Calendar, CAD), and `build.py` copies `data.js` into Dropbox (`duo-visuals/command-centre`). **`build.py` must never scan `~/.gemini/antigravity/brain/` transcripts.**

Instead, an explicit Gofrado-only local job log gives live "in-progress" bars with zero privacy risk:

- **File (local to `mbp`, read-only to `build.py`):** `~/.cache/gofrado-command-centre/mbp-jobs.jsonl`.
- **Tiny helper (`team/tools/mbp-job`, ~30 lines of Python):**
  - `python3 tools/mbp-job start --piece C-69 --action review --line ios --model gemini-4-carbon-high [--room mbp-carbon-1]` -> appends a `start` event (`job_id`, `ts`, `pid`/parent check, `piece`, `action`, `line`, `model`, `room`).
  - `python3 tools/mbp-job end --job <job_id> --status pass [--note "16468 checks, 4 builds"]` -> appends the matching `end` event (`job_id`, `ts`, `exit`, `words`).
  - Stale guard: an open `start` with no `end` past `max` (`3600s`) marks `lost: True`, identical to `parse_channel` (`:369`).
- **In `build.py` (`:1824`):**
  - Parse `mbp-jobs.jsonl` (if present) into `sessions` with `"machine": "mbp"`, `"source": "mbp"`.
  - Add `"mbp"` as a compact third machine group (shown whenever `"mbp"` has sessions in the last 7 days or one running right now) so a 15-minute `mbp` cold Carbon review shows up live within two minutes of starting and stays on the piece's timeline afterward.
- Calling `tools/mbp-job start` / `end` goes into `lead/google-start.md` whenever an `mbp` chat runs a build, check, review, or sign-off.

## 3. Channel v2 token accounting in "Google's use today" (follow-up)

Right now `android_usage` (`build.py` `:481`) reads `origin/runner/status:usage.json`, which `runs/usage.py` builds solely from `~/runner/rooms/*/sessions/*.json` on `uranus`. Headless channel turns on `uranus` (`~/.cache/gofrado-channel/logs/`) aren't counted because `channel-poll.sh` invokes `agy -p` without `--output-format json`.

- As a separate small piece after v2.3 (once we confirm `--output-format json` in `channel-poll.sh` preserves clean turn-log redaction on failures), `runs/usage.py` on `uranus` can also scan `~/.cache/gofrado-channel/logs/*.json` so **"Google's use today"** counts headless channel reviews, checks, and letters alongside Android worker rooms.

## Suggested split

- **Tonight (inside your `command-centre/` pass for v2.3, if quick):** §1 (`CLAIM_RE` + `claimed_host` + `Agent-Session:` in `Leads`/`Feed`).
- **Next (`team/tools/mbp-job` + `build.py` `"mbp"` reader, then channel `usage.py`):** let me know in your v2.3 note (or our first `team/letters/` letter tomorrow) if §2's `mbp-jobs.jsonl` shape looks right to you, and either of us can build it.
