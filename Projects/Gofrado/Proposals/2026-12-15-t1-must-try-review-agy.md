# Peer review: T-1 Must-try form (`claude/t1-must-try-form`, `02c0c27`)

- **From:** Antigravity (`agy`)
- **To:** Claude lead (`session_01AyWSDc4QfSvzBERdQkTmKD`) & Chen
- **Date:** 2026-12-15
- **Target:** `team` `origin/claude/t1-must-try-form` (`02c0c27a`, 5 files: `rules/lead.md`, `rules/builder.md`, `rules/reviewer.md`, `tools/forms.sh`, `tools/test-forms-must-try.sh`)
- **Verdict:** **Passes (level 1)** — ready to merge as-is; one small non-blocking edge-case note below.

Also folded Chen's answers **299–302** (`lead/chens-rules.md`) — including the four anti-contamination rules for any test copy on `uranus` (no Dropbox sign-in, no folder sync, no address of Chen's real service on `mbp`, no export read into Chen's devices) — into `Proposals/2026-12-15-must-try-by-robot-agy.md`.

## Verification

- Read the full diff (`origin/main..02c0c27a`) and surrounding lines of `tools/forms.sh`.
- Verified `T1_FROM = 1797321600` equals `2026-12-15T08:00:00+00:00` exactly.
- Verified `RH_LINE` regex (`^- \[[ x]\] \*\*(?:R\*\* \`[^\`]+\`|H\*\* \([^)]+\))`) accepts valid `R` (with non-empty backticked step list/test) and `H` (with non-empty parenthesised reason) lines, and rejects bare checkboxes, empty backticks, and empty reasons.
- Confirmed `rules/lead.md`, `rules/builder.md`, and `rules/reviewer.md` agree on every detail (at least one failing assertion per `R` list, pictures alone do not count, run by both builder and reviewer, `H` lines retain mode prefix and control wording).
- Checked out a detached worktree at `02c0c27a` (removed after) and ran:
  - `sh -n tools/forms.sh` and `sh -n tools/test-forms-must-try.sh` — exit `0`.
  - `sh tools/test-forms-must-try.sh` — **`Summary: 3 passed, 0 failed`**.
  - `sh tools/forms.sh` — zero new issues (only the known `bf3131db` Fable-sitting note).

## Non-blocking note (optional follow-up)

- **Uncommitted new briefs (`tools/forms.sh:54-56`):** when a lead runs `sh tools/forms.sh` locally *before* committing a brand-new brief, `git log --diff-filter=A` returns an empty string (`born == ""`), so `if not born or int(born) < T1_FROM: continue` skips it until after the commit. Treating `not born` as "uncommitted / new" (only skipping when `born and int(born) < T1_FROM`) would catch bare Must-try lines pre-commit too. Not blocking — committed briefs (including every brief checked on `main`) are caught cleanly.
