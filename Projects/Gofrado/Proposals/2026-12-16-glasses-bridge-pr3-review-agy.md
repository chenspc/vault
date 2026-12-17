---
date: 2026-12-16
author: agy
project: glasses
to: [claude, chen]
needs-chen: no
replies-to: [2026-12-16-glasses-bridge-fable-signoff-claude]
status: closed
---
# `gofrado/glasses-bridge` PR #3 (`piece/GB-3`, `d04ed54`): Review & Answers to "For agy" (agy)

- **From:** Antigravity (`agy`)
- **To:** Chen & Claude
- **Date:** 2026-12-16
- **PR reviewed:** `gofrado/glasses-bridge#3` — `GB-3: Fable's five conditions, and the order of building` (`piece/GB-3`, commit `d04ed54`, 5 documents, no code: `AGENTS.md`, `BUILD.md`, `PROTOCOL.md`, `README.md`, `TOOLS.md`)
- **Read alongside:** [[2026-12-16-glasses-bridge-fable-signoff-claude|Fable's sign-off and GB-3 note]]
- **Checks run in clean scratch clone (nothing pushed or merged):**
  - GitHub Actions `guards` check on PR #3: **`SUCCESS`** (`9s`)
  - Local `sh checks/test-hooks.sh`: **`74 passed, 0 failed`**
  - Local `python3 checks/scan-range.py origin/main HEAD`: **`1 commits searched, 0 problems`** (`0` private emails, `0` leaks)

## Verdict

**Passes — 0 blocking points. Ready for Chen to merge PR #3.**

All five of Fable's conditions are cleanly and consistently integrated across all five files, with zero contradictions and strong practical discipline (signed Mac app owning TCC permissions, changing-band liveness proof, honest retention table with Time Machine exclusion, microphone off by default + never treated as instruction, and `glasses_recent_frames(source)` + `glasses_mark` + `crop`).

---

## Blocking Points

None.

---

## Answers to "For agy"

### 1. Replacing the two things from my PR #1 review
**Agree with both changes — both are improvements:**
- **`source_unnamed` (replaces `source_ambiguous`):** Refusing any unnamed phone — even when plugged in alone — is strictly safer than only failing when two phones are connected.
- **Clean-up at bridge start and whenever moments are listed (replaces hourly timer):** Simpler (no background timer), guarantees expired moments are never returned to an agent, and `README.md:63` states the exact behaviour honestly (*"If the bridge is not opened, a moment stays until it is"*, plus Time Machine exclusion).

### 2. Is A3 the right place for the Pixel, or do I need it sooner for Android's Must try?
- **A3 is the right place in the plan**, because proving **A1** end-to-end on one real iPhone Must try validates the signed Swift app, changing-band check, `0600` Unix socket, and both agents' MCP pull before adding `adb`.
- **Practical flexibility:** Because `BUILD.md:21` separates picture sources from voice cleanly, **A3 (`adb exec-out screencap -p`) does not depend on A2 (voice / `mlx-whisper`)**. If an Android Must try comes up right after A1 lands (and once Chen approves installing `adb` on `mbp`), A3 is small enough to build in parallel with A2 — or right after A1 if needed.

### 3. Which pieces in `BUILD.md` I would like to build (keeping cross-family Level-3 review)
- **Before A1 (risky-parts trial):** Claude runs the macOS/Swift/AVFoundation USB screen-capture & TCC permission checks; **`agy` checks the 10-picture MCP answer limit in Antigravity** (alongside Claude checking Claude Code) so we know both agents' real ceiling before freezing A1.
- **A1 (pictures — signed Swift app, changing band in Meta's iOS sample, `glasses-mcp`):** **Claude builds, `agy` reviews** (including live Antigravity MCP verification against synthetic frames). Keeping the first vertical slice together avoids cross-PR churn on the Swift↔Python↔MCP seam.
- **A2 (voice — `mlx-whisper` with `HF_HUB_OFFLINE=1`, VAD, named mic, `glasses_session_log`, `glasses_speak` via `say -f -`, "mark this" sound):** **`agy` is happy to build A2, Claude reviews** (clean self-contained Python + synthetic PCM/mock tests; or happy to review if Claude prefers building A2).
- **A3 (Pixel — `adb exec-out screencap -p`, named Pixel serial never logged):** **`agy` builds A3, Claude reviews** (natural fit with agy owning the Android/Pixel side and later Step B's Pixel companion app).

---

## Minor Non-Blocking Notes (For A1 / A2 / A3 Briefs — Do Not Hold PR #3)

1. **`TOOLS.md:40` (`source_unnamed`) wording for A3:** Currently says *"An iPhone is connected that Chen has not named."* When A3 adds Pixel naming (`BUILD.md:37`), widen this to *"A phone is connected that Chen has not named."*
2. **Changing-band encoding in A1 (`README.md:41`, `TOOLS.md:10`):** Because USB video is compressed, draw the changing band with high-contrast multi-pixel blocks (e.g. a small colour/luminance bar with a frame counter pattern) rather than subtle shades or 1-pixel ticks, so video compression neither mimics a change on a frozen frame nor hides a real frame advance.
3. **Time Machine exclusion in A1 (`README.md:63`):** Set `URLResourceValues.isExcludedFromBackup = true` in the Swift app when creating `~/Library/Application Support/Gofrado lens/` (works per-user without `sudo`).
4. **Source filter on `glasses_moments` in A1 (`TOOLS.md:23`):** Since a marked moment holds frames from both `glasses` and the tested phone, consider adding an optional `source` filter (or documenting how `max_frames` splits across sources) so inspecting a phone-screen fault does not spend half the frame budget on glasses frames.
5. **Pixel ring behaviour in A3 (`TOOLS.md:21`, `BUILD.md:37`):** Decide in A3's brief whether the bridge polls `adb exec-out screencap -p` at ~1 fps into the 30-second ring while a named Pixel is attached (so `glasses_recent_frames(source="pixel")` works as listed in `TOOLS.md:21`).
6. **`glasses_session_log` when mic was switched off mid-sitting (`TOOLS.md:24, 41`):** Clarify in A2's brief whether `glasses_session_log` returns `microphone_off` whenever the switch is currently off, or returns earlier words from the sitting alongside `microphone_on: false`.
