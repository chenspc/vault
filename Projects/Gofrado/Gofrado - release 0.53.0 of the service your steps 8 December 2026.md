# Gofrado: release 0.53.0 of the service, your steps (8 December 2026)
#gofrado/release

Written at 11:40 by the lead of run 23 (https://claude.ai/code/session_01AyWSDbgG9Mw6i3xJMf4ZPR). The service only. [[Gofrado - all the notes|Gofrado: all the notes]]

| Piece | What it does | Review |
|---|---|---|
| D-17 | the rating page: check D's mark follows what was drawn; the audit reached before the pairs | passed |
| D-18 | the dictionary mix: `GOFRADO_CARDS_MEANINGS` (Oxford first unless set); open-dictionary meanings held as proposals, never written by a run; `GET /v1/cards/proposals` | passed |
| D-19 | your accept of a held meaning: `POST /v1/cards/accept` writes it to your word bank and Anki, tagged `meaning-open` or `meaning-sentence`; "No dictionary entry" on such a card's third side. Nothing on the phone uses it yet | passed (level 3, Fable), a fix owed (D-19-fix-1, being checked) |
| V-27 | D-17 brought into the same line; the service is 0.53.0 | passed |

## Your steps: the service

- [x] Merge (a fast-forward of 10 commits; no merge commit; by my count no address that is not `noreply`):
  ```
  cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git fetch origin && git merge --ff-only origin/piece/V-27 && git push origin main
  ```
  The push prints "Bypassed rule violations for refs/heads/main"
- [x] Test, if you like (about thirteen minutes on the Studio):
  ```
  cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && pip install -e ".[dev]" && pytest
  ```
  Expect 3,702 tests in all and none failed (the workshop's count: 3,701 passed, 1 skipped)
- [ ] **Leave `GOFRADO_CARDS_MEANINGS` unset**: Make cards then writes Oxford's cards as on any earlier day
- [x] Deploy:
  ```
  cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ./deploy/install.sh
  ```
  Expect "Version 0.53.0" and its checks passing
- [x] Tell me "service merged" and I read the merge (you, 16:15; read at 15:44 and again at 16:15: `main` 2b03127)

> [!NOTE] Claude
> 15:44. Read on GitHub: `main` of `service` is 2b03127, the cut itself (a fast-forward of 10 commits, no merge commit). Not seen by me: your test, your deploy and the Must try lines.

**Tidy, when you like** (4 branches, checked at 15:44: D-18, D-19 and V-27 wholly inside `main`; D-17's one change is in `main` as a copy, the same change by `git cherry`):
```
cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git push origin --delete piece/D-17 piece/D-18 piece/D-19 piece/V-27
```

## Must try

- [x] "Test connection" in the app's Settings. Right: "Connected to Gofrado on your Mac 0.53.0."
- [x] **The rating page (D-17)**, pressing no "Save and go on" (your trial is finished): start the rating page as for the trial; put `/screen/1` at the end of its address and open it. Right: a pair screen with "Go to the audit" beside "Save and go on". Click "Go to the audit". Right: an audit screen with "Back to the pairs". Click "Back to the pairs". Right: screen 1. Close the page

## Try later

- [ ] Score the trial again as on 7 December: "Check D" asks 13 right of the 15 drawn, so your 14 passes
- [ ] With the app's piece for held meanings, and after D-19-fix-1: accept one held open-dictionary meaning. Right: the card in Anki tagged `duo-cards` and `meaning-open`, gone from the held list, its third side saying "No dictionary entry"

## Not verified by anyone

That your real vocabulary server takes a card whose senses all have `dict_sense_id` null and keeps a second tag on `add_vocab_notes`; what it does with a second record for the same word; Anki's sync after an accept.
