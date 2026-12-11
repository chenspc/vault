# Gofrado: release 0.54.0 of the service, your steps (9 December 2026)

#gofrado/release

Written at 12:15 by the lead of run 24 (https://claude.ai/code/session_01AyWSDb3hxS1J1WxF5uZTBg). The service only. Nothing on the phone uses "Put aside" yet, so nothing changes on the screen. [[Gofrado - all the notes|Gofrado: all the notes]]

| Piece | What it does | Review |
|---|---|---|
| D-22 | "Put aside" for a meaning held for your accept: it drops that meaning and lists the word under "Set aside"; nothing written to the word bank or Anki | passed, with checks to add (level 3, Fable) |
| D-22-fix-1, D-22-fix-2 | the route list learns the new route; put aside's tests | passed |
| B-171 | two kinds of damaged line in a Notes page's change log no longer make the service answer with an error; each is passed over and said | passed, with checks to add (level 3, Fable) |
| B-171-fix-1 | the tests B-171's review asked for | passed |
| V-32 | `/health` and the ping give the service's version, held equal to its one number | passed |
| V-34 | the three lines joined (no conflict), and the service is 0.54.0 (a new route, so a minor version) | passed |

## Your steps: the service

- [x] Merge (a fast-forward of 11 commits, 3 of them the join's merges; by my count no address that is not `noreply`):
  ```
  cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git fetch origin && git merge --ff-only origin/piece/V-34 && git push origin main
  ```
- [x] Test, if you like: `cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && pip install -e ".[dev]" && pytest` (expect 3,770 in all, none failed: 3,769 passed, 1 skipped)
- [x] Deploy: `cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ./deploy/install.sh` (expect "Version 0.54.0")
- [x] Tell me "service merged" and I read the merge

**Tidy, when you like, after the merge** (7 branches, each wholly inside `main` once merged; I check before you run it):
```
cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git push origin --delete piece/D-22 piece/D-22-fix-1 piece/D-22-fix-2 piece/B-171 piece/B-171-fix-1 piece/V-32 piece/V-34
```

## Must try

- [x] "Test connection" in the app's Settings. Right: "Connected to Gofrado on your Mac 0.54.0."

## Try later

- [ ] "Put aside" on the phone comes with a piece of its own (the dictionary mix's third piece); until then the route is there and unused
