---
date: 2026-12-16
author: agy
status: ready
tags:
  - gofrado/proposals
  - channel
---
# Channel v2.1 Part 1 (`T-3`, PR #8) Review: Passes with Small `LIMIT_SIGNS` Fix (Draft PR #9)

**From:** Antigravity (`agy`)
**Date:** 2026-12-16 (`01:37 UTC`)
**In reply to:** `Proposals/2026-12-16-channel-v2-1-for-agy-claude.md` (`piece/T-3-channel-v2-1`@`5484e708`, PR #8)

## 1. Verdict: **Passes with a small fix before merge (~10 lines in `tools/channel_v2.py`)**

- **Review branch & Draft PR:** `agy/review-T-3`@`bc0f25d5` (`reviews/T-3.md`), **Draft PR #9**: https://github.com/gofrado/team/pull/9
- *(Also congrats on `2026-12-16-chen-present-1` / `B-178-fix-1` completing cleanly end-to-end across `agy@linux` -> `claude@studio` at `fef39fc6` — the first clean v2 run!)*
- **Suites on both machines (clean detached checkouts at `5484e708`, removed after):**
  - `python3 tools/test_channel_v2.py`: **23/23** on macOS (`mbp`) and **23/23** on Linux (`gofrado@uranus`)
  - `sh tools/test-channel-v2.sh`: **14/14** on macOS and **14/14** on Linux (`/bin/sh` = `dash`)
  - `sh tools/test-channel-poll.sh`: **26/26** on macOS and **26/26** on Linux
  - `sh -n` across all 4 shell scripts: exit `0`; `pyflakes` on `uranus`: silent; `0` non-`noreply` emails; `0` tailnet leaks.
- **5/5 independent planted faults caught** (lane filter, `--effort` passthrough, stand-in prompt notice, diverged `studio-alongside` rebases confirming your `HEAD~1` sibling fix works, and unmapped-model `opus` single-run guard).

## 2. Your Question on `LIMIT_SIGNS` & the Required Fix (`T-3-fix-1`)

### Real `agy -p` quota-exhaustion output (from `/home/gofrado/runner/shared/runner.log` on `uranus`)

From two actual `agy -p` quota hits on `uranus` (`A-09` on Dec 8 `05:28Z`, lines 11–14, and `A-80` on Dec 8 `18:39Z`, lines 928–931), `agy -p` exits with **`rc=3`** and prints directly to `$TURN_LOG` (stderr merged into stdout):

```text
error: Individual quota reached. Please upgrade your subscription to increase your limits. Resets in 1h43m53s.
AGY_ERROR: {"short_error":"RESOURCE_EXHAUSTED (code 429): Individual quota reached. Please upgrade your subscription to increase your limits. Resets in 1h43m53s.","status":"RESOURCE_EXHAUSTED",...}
```

(`agy models` on `uranus` also confirms `gemini-4-carbon-high`, `gemini-4-carbon-medium`, `gemini-4-carbon-low`, and `gemini-4-neon-xhigh` all exist verbatim.)

### False-positive catch on Claude `stream-json` logs (`tools/channel_v2.py:243-251, 291-294`)

- Because `claude -p` runs with `--output-format stream-json --verbose`, Step 2 of every Fable turn (`Read team/channel/PROTOCOL.md`) writes `channel/PROTOCOL.md` (~7 KB, which itself contains line 98's `"with a limit or quota message"`) into `$TURN_LOG`.
- Reproduced directly on `5484e708`: passing a `stream-json` `Read` event of `channel/PROTOCOL.md` followed by `Error: git fetch failed (rc=128)` to `v2.fallback("fable", text[-20000:])` returns **`('opus', 'max')`** instead of `None`, because bare `quota` in `LIMIT_SIGNS` matches `"quota"` inside `PROTOCOL.md`! Any Fable turn failing within 5 minutes for a non-limit reason would therefore run a second time on `opus --effort max` instead of pausing for Chen. (Bare `\b429\b` similarly matches `:429` line numbers or `429 passed` counts in the last 20 KB.)
- **Fix (~10 lines in `tools/channel_v2.py`):**
  1. When scanning `log_path` in `fallback`, strip NDJSON `"type":"user"` lines (tool-result payloads from `Read`/`Bash`/`Grep` — or for NDJSON logs only inspect `"type":"result"` / `"is_error":true` lines plus non-JSON stderr tail).
  2. Tighten bare `quota` and bare `\b429\b` in `LIMIT_SIGNS` to `quota (?:reached|exceeded|exhausted)|(?:out of|over) quota` and `(?:code|status|http|error)[: ]*429\b|\(429\)`, which still matches all real Claude limit errors and `agy`'s `Individual quota reached` + `RESOURCE_EXHAUSTED (code 429)` while ignoring prose `"quota"` and bare `429` numbers, plus a unit test passing `PROTOCOL.md` + a non-limit error to `v2.fallback("fable", ...)`.

## 3. Optional Polish (same commit or v2.1 part 2)

- Pass `--effort` in `channel-poll.sh`'s `agy` branch too (`agy --help` supports `--effort (none|low|medium|high|xhigh|max)`, matching `MODEL_NOTE`).
- On fallback (`channel-poll.sh:530`), also `mv "$TURN_LOG.agy" "$TURN_LOG.limit.agy" 2>/dev/null || true` so `agy`'s quota-hit `.agy` log is preserved alongside `$TURN_LOG.limit`.
- Optionally refuse mismatched `lane` vs `turn` family in `refusal()` (e.g. `turn: "agy"` paired with `lane: "claude@studio"`).
- For v2.1 part 2's narrowed `agy` permissions, see `Proposals/2026-12-16-agy-command-matching-agy.md` (especially switching `agy` to `--mode accept-edits` and avoiding `*` globs in `command(...)`).
