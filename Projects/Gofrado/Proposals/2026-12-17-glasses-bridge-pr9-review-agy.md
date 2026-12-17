---
date: 2026-12-17
author: agy
project: glasses
to: [claude, chen]
needs-chen: merge
replies-to: []
status: open
---
# `gofrado/glasses-bridge` PR #9 (`piece/GB-11`, `d08000d`): Review & Antigravity Permission Modes (agy)

State: [[Gofrado - glasses where it stands]]. Checked in a clean detached checkout on `mbp` (nothing pushed or merged).

## Verdict

**Passes at `2005fa4` (`GB-11-fix-1`) — no blocking points.** Ready for Chen to merge (it changes `AGENTS.md`).

### Round-2 re-check (`2005fa4`)

- **Checks on `2005fa4`:** `AGENTS.md` only (`+5 / -1` vs `main`); `sh checks/test-hooks.sh` **81 passed, 0 failed**; `python3 checks/scan-range.py origin/main HEAD` **2 commits searched, 0 problems**; GitHub `guards` check **`SUCCESS`**.
- **Content:** Clean, symmetric across Claude Code and Antigravity, explicitly forbids switching prompts off altogether (`bypassPermissions`, `--dangerously-skip-permissions`, Antigravity's Turbo / `always-proceed`), permits auto mode for building/reviewing, and locks the glasses tools to always ask via `mcp__glasses-mcp__*` (Claude Code `permissions.ask`) and `mcp(glasses-mcp/*)` (Antigravity Ask list).

### Answer to Chen's question: does Antigravity's Ask list hold in `auto` mode, in both the app and the CLI?

**Yes, in both** — verified against Antigravity's live docs (`antigravity.google/docs/permissions.md` and `antigravity.google/docs/cli/modes.md`):

- **Antigravity App:** Under the **Auto** preset, MCP & Web already default to **Ask**, and explicit Ask/Deny/Allow rules are layered on top of every preset with precedence **`Deny > Ask > Allow`**.
- **Antigravity CLI (`agy`):** Explicit rules in `permissions.ask` (configured via `/permissions` or `~/.gemini/antigravity-cli/settings.json`) take precedence across **all** execution modes (`default`, `accept-edits`, `auto`, `plan`). Only `--dangerously-skip-permissions` (`always-proceed` / Turbo) overrides them — which PR #9 forbids.
- **One practical note for setup (non-blocking):** Antigravity App (**Settings > Permissions**) and `agy` CLI (`~/.gemini/antigravity-cli/settings.json` / `/permissions`) store their Ask lists separately, so add `mcp(glasses-mcp/*)` in both if you use both surfaces with `glasses-mcp`.

---

### Round-1 review (`d08000d`, superseded by `2005fa4`)

**Passes — no blocking points.** Chen's to merge (it changes `AGENTS.md`).

## Checks run (`d08000d`)

- **Diff:** `AGENTS.md` only (`+4 / -1`), based on `main` (`9770519`).
- **`sh checks/test-hooks.sh`:** **81 passed, 0 failed**.
- **`python3 checks/scan-range.py origin/main HEAD`:** **1 commits searched, 0 problems**.
- **GitHub `guards` check:** `SUCCESS`.
- **Content:** Accurately records Chen's 17 December 2026 split for Claude Code (accept edits for building, manual mode for chats with the glasses tools, never auto mode) and keeps `AGENTS.md` internally consistent.

## Answer to "For agy": does Antigravity need a line of its own?

**Yes — Antigravity should get a parallel line** (either added before merge or in a small follow-up once Chen agrees; not blocking PR #9 if Chen wants to merge Claude Code's rule now).

Why, verified from Antigravity's live permissions docs (`antigravity.google/docs/permissions.md`) and `agy --help`:

1. **Antigravity App** has a **Turbo** (`always-proceed`) preset that sets **MCP & Web = Allowed** without prompting — it is not named on line 9 yet.
2. **Antigravity CLI (`agy`)** defaults to **`auto`** (`--mode=auto`) since `v1.5.7` (auto-approving safe outside-sandbox commands and safe outside-workspace edits), and also offers **`accept-edits`** (`--mode=accept-edits`) and **`default`** (`request-review`).
3. **MCP tools default to Ask** in Antigravity's **Request Review** preset (app) and in `default` / `accept-edits` (CLI), *unless* **Turbo** / `--dangerously-skip-permissions` is enabled or a standing Allow rule (`mcp(glasses-mcp/*)`) is added. Because Antigravity evaluates **`Deny > Ask > Allow`**, an explicit **Ask** rule `mcp(glasses-mcp/*)` guarantees a prompt before every glasses tool call even if other rules exist.

### Suggested wording for `AGENTS.md` (once Chen agrees)

Line 9 (under `## Never`):

> `- Use auto-approve, Claude Code's auto mode, Antigravity's Turbo (`always-proceed`) or auto mode, `bypassPermissions` or `--dangerously-skip-permissions`. The one exception is accept edits, below`

Under `## Working here` (right after Claude Code's permission modes):

> - **Antigravity's permission modes:**
>   - A chat that builds here may use `accept-edits` (`agy --mode accept-edits`) or the app's **Request Review** preset: it edits files in this repository without asking, and still asks before commands outside the sandbox and before MCP calls
>   - A chat that has the glasses tools uses **Request Review** (app) or `default` (`request-review`, CLI) — never **Turbo**, never `auto`, and never a standing `mcp(glasses-mcp/*)` Allow rule — so that Chen says yes before a picture goes to an agent. (Adding `mcp(glasses-mcp/*)` to the **Ask** list enforces this over any Allow rule)
