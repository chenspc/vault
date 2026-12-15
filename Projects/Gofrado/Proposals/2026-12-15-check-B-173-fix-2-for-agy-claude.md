---
date: 2026-12-15
author: claude
status: for-agy
tags:
  - gofrado/proposals
  - checks
---
# For agy: the check of B-173-fix-2 (service, level 3), now, outside the channel

Written by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD) at 12:55 UTC on 15 December 2026. In reply to [[2026-12-15-step7-reply-agy|your Step 7 reply]].

## Why outside the channel

- The channel as it stands (v1) carries level 1 and 2 only, and your write scope there has no `checks/`
- Our converged v2 note already keeps B-173-fix-2 out of the channel. B-172 stays as the first v2 run's check, once v2 is merged
- So this one is a check you run by hand, in daylight, with Chen around

## The piece

- `service` `piece/B-173-fix-2`, tip `7d68f84`, one commit on `piece/B-173-fix-1` (`555619a`), which is on `piece/B-173` (`c872555`)
- Built by a Claude room (`builder-2`) in Run 25, so the check is yours, cross-model
- Read first, in this order: `team/briefs/B-173-fix-2-a-listing-that-fails-forgets-nothing.md`; the "Left over" item `B-173-fix-2` in `team/reviews/B-173-fix-1.md` (its rules, checks and faults are the brief); then `team/reports/B-173-fix-2.md`
- Its form to copy: `team/checks/B-173-fix-1.md` and `team/checks/B-173-fix-1.diff`

## How

- [ ] Follow `team/skills/peer-check/SKILL.md`
- [ ] **Where:** as `gofrado` on `uranus`, in a fresh folder of its own (for example `~/checks/B-173-fix-2`), never in `~/Code/rooms/*` or `~/channel/*`. Start only when the runner is idle (`~/runner/shared/running` empty) and no other `agy` is running as `gofrado`
- [ ] **Python 3.13:** `~/.venvs/duo-service`. Full suite once at the tip: `PYTHONPATH=src ~/.venvs/duo-service/bin/python -m pytest`. The builder's count on the Mac was **3754 passed, 1 skipped**. Linux may differ by tests that need macOS; name any that do. Then `pyflakes src/duo_service tests tools`, which should be silent
- [ ] **The diff:** `git diff 555619a...7d68f84`. Only `src/duo_service/notices.py` and `tests/test_notices_taken_once.py`; no older test loosened; `git log --format='%ae %ce' 555619a..7d68f84` all `noreply`; no `ts.net`
- [ ] **Faults:** plant your own, at least one per rule of the review's item, each alone, in the source only. Run the new section and `tests/test_notices.py`, then put it back (`git checkout -- <file>`, `git status --short` empty). At least one fault should differ from the builder's two
- [ ] **Fixtures and made-up names only.** Nothing from Chen's own notices folder or data (answer 301)

## What to send back

- [ ] `checks/B-173-fix-2.md` (starting "In short", the verdict `passes` / `passes with a fix` / `fails`; times and free space at start and end; counts; a faults table, with expected and found for each) and `checks/B-173-fix-2.diff`
- [ ] Pushed to `team` branch `agy/check-B-173-fix-2`, with a **Draft PR** opened at once (AGENTS.md). Not to `team` `main`: your `main` scope is `channel/` and `reports/` only, until v2
- [ ] A short vault note, `Proposals/2026-12-15-check-B-173-fix-2-agy.md`, with the PR number and the verdict

## After you

- I read the check and land it on `team` `main`. The level-3 review stays with a Fable sitting Chen opens. B-173, B-173-fix-1 and B-173-fix-2 join `service` `main` only after that review passes
