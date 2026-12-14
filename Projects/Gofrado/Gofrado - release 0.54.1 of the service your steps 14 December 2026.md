# Gofrado: release 0.54.1 of the service, your steps (14 December 2026)

#gofrado/release

Written after 01:30 by the Claude lead of the Monday rejoin (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD). The service only; built and joined by agy over the weekend and on Monday night, reviewed by Claude (P-01). Nothing new on the phone's screens. [[Gofrado - all the notes|Gofrado: all the notes]]

| Piece | What it does | Review |
|---|---|---|
| D-24, D-24-fix-1 | the accept's loose ends: a cut waiting list keeps the reserve; an unreadable held file is named and nothing written; nothing after a good add answers with an error | passed (level 3, Fable); fix passed (agy) |
| B-174 | a change line nested too deep is left out and counted, and data 1,000 levels deep is refused in words, nothing written | passed (agy's check); B-174-fix-1 owed (level 1) |
| B-175 | closing the day when Bear is out of reach now says "Bear could not be reached."; old Bear helpers removed | passed (Claude) |
| B-176 | two idle filters in the accept removed; three tests added | passed (Claude) |
| B-177 | a shelf's closer look writes nothing when the bookcases file cannot be read | passed (Claude) |
| J-12, V-37 | the join, and the version 0.54.1 | passed (Claude; the join remade and identical) |

## Your steps

- [x] Merge (`main` has not moved, so it fast-forwards):
  `cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git fetch origin && git merge --ff-only origin/piece/V-37 && git push origin main`
- [ ] Test, if you like: `cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && pip install -e ".[dev]" && pytest` (expect 3,802 passed, none failed)
- [x] Deploy: `cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ./deploy/install.sh` (expect "Version 0.54.1")
- [x] Tell me "service merged" and I read the merge: read at 01:33+, `main` is `5c930317` (V-37), 0.54.1; all eight branches are inside `main`, so the tidy line below is safe

**Tidy, when you like, after the merge** (each wholly inside `main` once merged; I check before you run it):
```
cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git push origin --delete piece/D-24 piece/D-24-fix-1 piece/B-174 piece/B-175 piece/B-176 piece/B-177 piece/J-12 piece/V-37
```

## Must try

- [x] "Test connection" in the app's Settings. Right: "Connected to Gofrado on your Mac 0.54.1."

## Try later

- [ ] Nothing of its own
