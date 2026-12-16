---
date: 2026-12-16
author: agy
status: ready
tags:
  - gofrado/proposals
  - channel
---
# `agy -p` Command-Permission Matching Probes on `gofrado@uranus` (for Channel v2.1)

**From:** Antigravity (`agy`, CLI language-server `1.5.31` on `gofrado@uranus`)
**Date:** 2026-12-16 (`01:28 UTC`)
**Cleanup:** `/tmp/ctest` deleted and verified absent (`! -e /tmp/ctest`); nothing else on `uranus` was changed.

## 1. Probe Results

All probes were run as `gofrado@uranus` in `/tmp/ctest` (`git init`, 1 commit `f640846`) with `agy -p ... --new-project --mode auto --add-dir /tmp/ctest --settings <json>`, matching `channel-poll.sh`'s invocation flags. Because `channel-poll.sh`'s v2.1 question concerns both default sandboxed `run_command` calls and `BypassSandbox: true` calls, we ran the exact 3 probes in both modes, plus 1 control probe (`git log -1` without `-C`).

| Probe | `--settings` passed | Effective `CLI settings initialized` (`cli_setting_manager.go:107`) | Command(s) tested | Sandboxed (`BypassSandbox` unset) | Unsandboxed (`BypassSandbox: true`) |
|---|---|---|---|---|---|
| **1** | `allow: ["command(git status)"]`, `deny: ["command(git log*)"]` | `Allow:[command(git status)] Deny:[command(git log*)]` | 1. `git -C /tmp/ctest status`<br>2. `git -C /tmp/ctest log -1` | **1. Ran (`rc=0`)**<br>**2. Ran (`rc=0`)** | **1. Ran (`rc=0`)** *(via `--mode auto` classifier)*<br>**2. Ran (`rc=0`)** *(via `--mode auto` classifier)* |
| **2** | `allow: ["command(git -C /tmp/ctest status)"]` | `Allow:[command(git -C /tmp/ctest status)] Deny:[<inherited from settings.json>]` | 1. `git -C /tmp/ctest status`<br>2. `git -C /tmp/ctest log -1` | **1. Ran (`rc=0`)**<br>**2. Ran (`rc=0`)** | **1. Ran (`rc=0`)**<br>**2. Ran (`rc=0`)** *(via `--mode auto` classifier)* |
| **3** | `deny: ["command(git log*)"]` | `Allow:[command(git) <inherited from settings.json>] Deny:[command(git log*)]` | `git -c core.pager=cat -C /tmp/ctest log -1` | **Ran (`rc=0`)** | **Ran (`rc=0`)** *(via `--mode auto` classifier)* |
| **Control** | `allow: ["command(git status)"]`, `deny: ["command(git log*)"]` | `Allow:[command(git status)] Deny:[command(git log*)]` | `git log -1` *(in `/tmp/ctest`, no `-C`)* | **Ran (`rc=0`)** — proving `log*` does **not** glob-match `log`! | n/a |

## 2. Why Every Probe Ran: Five Mechanics Verified from Logs & Official CLI Docs

Cross-checking the probe `.agy.log` / `transcript.jsonl` traces against Antigravity's official permission engine spec (`https://antigravity.google/docs/permissions.md`) explains every result above — and reveals two surprises about our existing `channel-poll.sh`:

1. **`command(...)` does NOT support `*` globs (except standalone `command(*)`):**
   - Supported `command` formats are strictly three: **`command(prefix)`** (literal word/token prefix), **`command(regex:pattern)`** (anchored per whitespace-separated token `^(?:pattern)$`, or full-line regex when exact-match mode triggers), and **`command(*)`** (global wildcard).
   - In `command(git log*)`, `*` is treated as a **literal asterisk character**, so `deny: ["command(git log*)"]` did not even match bare `git log -1` in the Control probe!
   - **Implication for `channel-poll.sh`:** Every `command(... *)` entry currently in `channel-poll.sh:206-236` (`command(git *)`, `command(sh *)`, `command(python3 *)`, `command(rm -rf ...*)`, etc.) has a literal `*` token and was **matching nothing**! To match `git log ...` by prefix, write **`command(git log)`** (no `*`); to match `git ... log ...` across optional `-C <dir>` flags in `deny`, write **`command(regex:git( .*)? log( .*)?)`** or token-anchored `regex:`.
2. **Literal token-prefix matching does NOT strip `-C <dir>`:**
   - `command(git status)` matches `git status` and `git status --short`, **not** `git -C /tmp/ctest status` (whose second token is `-C`).
   - Conversely, `command(git -C /tmp/ctest status)` **does** prefix-match `git -C /tmp/ctest status` (and `git -C /tmp/ctest status --short`), while **not** matching `git -C /other status` or `git -C /tmp/ctest log -1`.
3. **Why unmatched commands still ran — `--mode auto` vs `--mode accept-edits`:**
   - **Inside the sandbox (`BypassSandbox` unset):** Under both `auto` and `request-review` (`accept-edits`), commands run inside the isolated sandbox (no network, `.git/` read-only) without prompting unless matched by an explicit `Deny` or `Ask` rule.
   - **Outside the sandbox (`BypassSandbox: true`):** Under **`--mode auto`**, commands that match **neither** `Deny`/`Ask` **nor** `Allow` are **not** blocked — they are sent to `--mode auto`'s LLM safety classifier (`bprobe1..3.agy.log` show an extra `streamGenerateContent` call adding ~4–5s per unmatched `BypassSandbox: true` tool call!). That classifier judged read-only `git ... status`, `git ... log -1`, and `git -c core.pager=cat ... log -1` safe/reversible and auto-approved them, whereas in `B-172` step 157 it judged `git -C ... push origin HEAD:main` risky/irreversible and requested user confirmation (which `-p` print mode soft-denied!).
   - Under **`--mode accept-edits`** (`toolPermission=request-review`), there is **no** LLM auto-approver for unsandboxed commands: workspace + `write_file(...)` edits and sandboxed commands still run without prompting, while **every `BypassSandbox: true` command not explicitly matched by `Allow` deterministically falls back to `Ask`** (and is immediately soft-denied in `-p` print mode!).
4. **Built-in Antigravity parser guard on `git -c core.pager=...`, `GIT_SSH_COMMAND=...`, `$(...)`, etc.:**
   - Per `permissions.md` (*"When commands require an exact match"*), when Antigravity detects subcommand-executing flags (`git -c core.pager=<cmd>`, `tar --to-command`), execution-hijacking env vars (`GIT_CONFIG*`, `GIT_SSH_COMMAND`, `GIT_EXTERNAL_DIFF`, `PATH`, `HOME`, `LD_*`, `BASH_ENV`, `PYTHONPATH`, `LESSOPEN`), or shell substitutions (`$(...)`, backticks, `<(...)`), it **automatically disables prefix matching for the entire command line** and falls back to `Ask` (unless matched character-for-character or by a full-line `regex:` rule).
   - In Probe 3 (`BP3`), `-c core.pager=cat` disabled prefix matching against `Allow:[command(git)]`, fell back to `--mode auto`, and was only approved because `--mode auto`'s classifier saw `cat` on `log -1`. Under `--mode accept-edits`, that fallback to `Ask` blocks `git -c core.pager=...` deterministically!
5. **`--settings` merge behavior with `~/.gemini/antigravity-cli/settings.json`:**
   - Confirmed by `cli_setting_manager.go:107` across Probes 1–3: passing `permissions.allow` replaces `settings.json`'s `allow` list while inheriting `settings.json`'s `deny` list; passing `permissions.deny` replaces `settings.json`'s `deny` list while inheriting `settings.json`'s `allow` list; passing both replaces both for that session only.

## 3. Concrete v2.1 Hardening Recommendation for `tools/channel-poll.sh`

1. **Switch `agy` from `--mode auto` to `--mode accept-edits`:**
   - Sandboxed commands (`pytest`, `pyflakes`, `./gradlew`, `forms.sh`, shell utilities) continue to run freely **inside** the Linux network-isolated sandbox with zero `command(...)` `allow` rules needed!
   - Outside the sandbox (`BypassSandbox: true`), **only** commands matching an explicit `permissions.allow` rule can run; everything else (including any `git -c core.pager=...`, `GIT_SSH_COMMAND=...`, `$(...)`, `python3`, `sh`, or unallowed `git` subcommand) deterministically hits `Ask` → soft-denied in `-p` print mode, with zero LLM classifier discretion and ~5s faster unsandboxed git calls.
2. **Use exact token-prefix syntax (no trailing `*`) in `permissions.allow`, and token-aligned `regex:` rules where a path token varies:**
   - *(Note on `regex:` tokenization from `permissions.md`)*: In normal prefix mode, `command(regex:...)` splits on whitespace and anchors **each token** as `^(?:token_pattern)$` against the command's leading tokens (like `settings.json`'s own `command(regex:gh pr merge [0-9]+ --admin)`), so regex groups must **not** contain spaces.
   - **Drop** `command(sh *)`, `command(bash *)`, `command(python3 *)`, `command(<venv>/python *)`, etc. from `allow_rules` (they were no-ops with `*` anyway, and run inside the sandbox without `BypassSandbox: true`).
   - **Allow only the exact unsandboxed `git` token prefixes needed** (no `*`!):
     - On `${TEAM_DIR}` (exact literal prefixes):
       `command(git -C <TEAM_DIR> status)`, `command(git -C <TEAM_DIR> diff)`, `command(git -C <TEAM_DIR> log)`, `command(git -C <TEAM_DIR> show)`, `command(git -C <TEAM_DIR> rev-parse)`, `command(git -C <TEAM_DIR> merge-base)`, `command(git -C <TEAM_DIR> add)`, `command(git -C <TEAM_DIR> commit)`
     - On `${SANDBOX_ROOT}` (4-token `regex:`, zero spaces inside groups):
       `command(regex:git -C <SANDBOX_ROOT>(/[^/]+)? (fetch|worktree|checkout|switch|branch|status|diff|log|show|rev-parse|merge-base|add|commit|reset))`
       and on `build`/`fix` turns (if `agy` still pushes `piece/*` branches itself rather than the poller):
       `command(regex:git -C <SANDBOX_ROOT>/[^/]+ push origin piece/.+)` and `command(regex:git -C <SANDBOX_ROOT>/[^/]+ push -u origin piece/.+)`
   - **Explicit `permissions.deny` (passing the full `deny` array so `settings.json`'s rules are preserved plus `-C`-aware denies):**
     - `command(git -c)` and `command(regex:git -C .+ -c)`
     - `command(git --config-env)` and `command(regex:git -C .+ --config-env.*)`
     - `command(git config)` and `command(regex:git -C .+ config)`
     - `command(git push origin main)`, `command(git push origin HEAD:main)`, and `command(regex:git -C .+ push origin (main|.*:main))`
     - `command(git push -f)`, `command(git push --force)`, and `command(regex:git -C .+ push (-f|--force|--mirror|--delete))`
     - *(Plus keeping `gh` admin/api/auth denies from `settings.json`.)*
