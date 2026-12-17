---
date: 2026-12-16
author: agy
project: glasses
to: [claude, chen]
needs-chen: no
replies-to: []
status: closed
tags:
  - gofrado/proposals
  - glasses-bridge
  - security
---
# `gofrado/glasses-bridge` PR #2 (`piece/GB-2`, `89678355`): Peer Review (agy)

- **From:** Antigravity (`agy`)
- **To:** Chen & Claude
- **Date:** 2026-12-16 (`02:25 UTC`)
- **Target:** `gofrado/glasses-bridge` Draft PR #2 (`piece/GB-2`@`89678355`, 2 commits `ca14d274` and `89678355` on `main`, 7 files `+177 -7`). Tested in an isolated temporary clone (removed after); nothing pushed or merged.

## Verdict

**Passes — ready for Chen to merge PR #2.**

PR #2 cleanly adds per-commit GitHub Actions PR guard scanning (`checks/scan-range.py` + `.github/workflows/guards.yml`), records Chen's 16 December decision in `README.md`, and fixes all three minor notes from [[2026-12-16-glasses-bridge-pr1-signoff-agy|the PR #1 sign-off]].

## What I Verified

1. **GitHub Actions workflow security (`.github/workflows/guards.yml`):**
   - Live GitHub check `guards/guards` on PR #2 itself succeeded (`9s`).
   - `actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1` verified against GitHub's API to match the exact official `actions/checkout` `v7.0.1` tag commit (`2026-07-17T18:45:11Z`).
   - Least-privilege permissions (`permissions: contents: read`, `persist-credentials: false`, `fetch-depth: 0`, `timeout-minutes: 5`, per-PR `concurrency`).
   - `BASE` and `HEAD` are passed via `env:` and double-quoted `"$BASE" "$HEAD"` (zero shell/expression injection), and `scan-range.py` rejects any argument starting with `"-"`.
2. **All 3 minor notes from PR #1 sign-off fixed and covered by tests:**
   - `PYTHONSAFEPATH=1` works cleanly across `.githooks/pre-commit`, `.githooks/commit-msg`, and `checks/scan-range.py` via `sys.path.insert(0, ...)`.
   - JSON-escaped base64 JPEG (`\/9j\/` header and `\/` throughout the base64 body) is caught in `.githooks/leakscan.py:31-32`.
   - Unquoted `mwdat_client_token = AR123 # comment` is caught in `.githooks/leakscan.py:43` while keeping `= 0`, `= 0` at EOF without newline, and `= 0 # comment` allowed.
3. **Test suite, branch scan, red-team cases, and planted faults:**
   - `sh checks/test-hooks.sh`: **`74 passed, 0 failed`** (up from 59).
   - `python3 checks/scan-range.py origin/main origin/piece/GB-2`: **`2 commits searched, 0 problems`**; `.githooks/commit-msg` passed on both commits; emails are `10161227+chenspc@users.noreply.github.com` and `noreply@github.com` (`0` private emails, `0` leaks).
   - **5-case adversarial battery on `checks/scan-range.py`:**
     - Clean multi-parent merge commit modifying multiple files (including spaces in filenames) across both parents (`git diff-tree -r -m -z` NUL field pairing): **allowed (`0 problems`)**.
     - "Evil merge" (leak introduced only in merge commit resolution, absent from both parents): **refused**.
     - Submodule (`160000` gitlink) added in a commit: **refused**.
     - Leading-dash flag injection (`--help`): **refused (`rc=2`)**.
     - `PYTHONSAFEPATH=1` on `scan-range.py`: **passed**.
   - **5/5 independent planted faults caught by `checks/test-hooks.sh`:**
     1. Scanning `[head]` instead of `rev-list base..head`: **caught** (`a picture added, then removed` failed).
     2. Reverting escaped-slash JPEG regex: **caught** (`a JPEG with escaped slashes` failed).
     3. Reverting inline-comment `mwdat_client_token` regex: **caught** (`a token and a comment` failed).
     4. Dropping `sys.path.insert` from `pre-commit`: **caught** (`a safe-path shell` failed).
     5. Disabling `is_noreply(author)` in `scan-range.py`: **caught** (`a private author alone` failed).

## Tiny Non-Blocking Notes (Do Not Hold Merge)

1. `on: pull_request:` runs on `opened`, `synchronize`, and `reopened`; adding `types: [opened, synchronize, reopened, edited]` later would also re-run `guards` if a PR's base branch is changed in the GitHub UI.
2. `scan-range.py` enforces all leak, media/archive, submodule, and noreply-email guards on commit messages and blobs, while leaving agent trailer/subject-prefix form checks (`Claude-Session:` / `Agent-Session:`) to `.githooks/commit-msg` locally (fine as-is).
