# Gofrado: release 0.53.2 of the service, your steps (8 December 2026)
#gofrado/release

Written at 21:41 by the lead of run 23 (https://claude.ai/code/session_01AyWSDbgG9Mw6i3xJMf4ZPR). The service only. Nothing on the phone uses the accept yet, so nothing changes on the screen. [[Gofrado - all the notes|Gofrado: all the notes]]

| Piece | What it does | Review |
|---|---|---|
| D-19-fix-3 | the accept built to the lead's table (`team/plans/2026-12-08/accept-table.md`): every failure corner says plainly what was and was not written, and "Accept again to finish" where it can be finished | passed with D-19-fix-4 (level 3, Fable) |
| D-19-fix-4 | a card found in Anki is taken as your accepted card only when the word bank says so; else the whole accept is refused and nothing is written | passed (level 3, Fable) |
| V-31 | the service is 0.53.2 | passed |

## Your steps: the service

- [x] Merge (a fast-forward of 4 commits; no merge commit; by my count no address that is not `noreply`):
  ```
  cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git fetch origin && git merge --ff-only origin/piece/V-31 && git push origin main
  ```
- [x] Test, if you like: `cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && pip install -e ".[dev]" && pytest` (expect 3,740 in all, none failed: 3,739 passed, 1 skipped)
- [x] Deploy: `cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ./deploy/install.sh` (expect "Version 0.53.2")
- [x] Tell me "service merged" and I read the merge

> [!NOTE] Claude
> 22:30. Read on GitHub: `main` of `service` is b246aaf, the cut itself (a fast-forward of 4 commits, no merge commit).

**Tidy, when you like** (3 branches, each wholly inside `main`, checked at 22:30):
```
cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git push origin --delete piece/D-19-fix-3 piece/D-19-fix-4 piece/V-31
```

## Must try

- [x] "Test connection" in the app's Settings. Right: "Connected to Gofrado on your Mac 0.53.2."

## Try later

- [ ] Three things only your Mac can say (none holds anything up): in Anki's Browse, `"note:Vocabulary Card" "Headword:<a word with a card>"` finds that card; your first real accept, one word, once the app can; whether more than 500 words ever wait
