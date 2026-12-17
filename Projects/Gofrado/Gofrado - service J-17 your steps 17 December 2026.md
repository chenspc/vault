# Gofrado: the service with J-17, your steps (17 December 2026)

#gofrado/release

Written at 13:47 by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD). You fast-forwarded `service` `main` to `afb2c0a` (J-17: B-178 with its fix, on J-15) at about 13:45. Two files: Apple News's highlight link read on the Mac, and its tests. agy's review of the join passes. No version piece came with it, so the service still says **0.54.1**.

## Deploy (on the MacBook)

- [x] `cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git fetch origin && git checkout main && git merge --ff-only origin/main`
- [x] `git log --oneline -1` says `afb2c0a J-17: …`
- [x] Test, if you like: `source ~/.venvs/duo-service/bin/activate && pytest` (0 failed)
- [x] `./deploy/install.sh`: it says "Version 0.54.1", and its step 4/4 says the service answers and reaches Bear
- [x] Tell me "service deployed"

**Tidy, when you like** (each inside `main`):
```
cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git push origin --delete piece/B-178 piece/B-178-fix-1 piece/J-17
```

## Must try (two minutes, "On my Mac" on the iPhone)

- [ ] In Apple News, select a passage, Share, "Read a passage": it arrives as text, with the article's title and paper as its source, and the link without `?highlight=`
