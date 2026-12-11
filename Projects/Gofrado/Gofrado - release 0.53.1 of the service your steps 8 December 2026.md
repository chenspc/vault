# Gofrado: release 0.53.1 of the service, your steps (8 December 2026)
#gofrado/release

Written at 17:41 by the lead of run 23 (https://claude.ai/code/session_01AyWSDbgG9Mw6i3xJMf4ZPR). The service only. Nothing on the phone uses the accept yet, so nothing changes for you on the screen; you may also wait and merge the next cut (D-19-fix-3, being checked) with it. [[Gofrado - all the notes|Gofrado: all the notes]]

| Piece | What it does | Review |
|---|---|---|
| D-19-fix-1 | the accept's corners: a card your accept sent to the word bank is never added later without its mark; no file path to the phone; more than 500 words waiting | passed (level 3, Fable) |
| D-19-fix-2 | an accept carries the meaning you read and is refused if it changed; a card already in Anki refused before anything is written | passed (level 3, Fable), words owed to D-19-fix-3 |
| V-29 | the service is 0.53.1 | passed |

## Your steps: the service

- [x] Merge (a fast-forward of 5 commits; no merge commit; by my count no address that is not `noreply`):
  ```
  cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git fetch origin && git merge --ff-only origin/piece/V-29 && git push origin main
  ```
  The push prints "Bypassed rule violations for refs/heads/main"
- [x] Test, if you like: `cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && pip install -e ".[dev]" && pytest` (expect 3,716 in all, none failed: 3,715 passed, 1 skipped)
- [x] Deploy: `cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ./deploy/install.sh` (expect "Version 0.53.1")
- [x] Tell me "service merged" and I read the merge

> [!NOTE] Claude
> 18:26. Read on GitHub after your word (18:25): `main` of `service` is d8edb0c, the cut itself (a fast-forward of 5 commits, no merge commit).

**Tidy, when you like** (3 branches, each wholly inside `main`, checked at 18:26; `piece/D-19-fix-3` stays, it is in its Fable review):
```
cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git push origin --delete piece/D-19-fix-1 piece/D-19-fix-2 piece/V-29
```

## Must try

- [x] "Test connection" in the app's Settings. Right: "Connected to Gofrado on your Mac 0.53.1."

## Try later

- [ ] With the app's piece for held meanings, after D-19-fix-3: accept one held meaning (see 0.53.0's note)
