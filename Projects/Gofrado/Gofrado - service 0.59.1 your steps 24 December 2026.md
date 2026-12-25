# Gofrado: the service 0.59.1, your steps
#gofrado/release

**By the Claude lead** (https://claude.ai/code/session_01AyWSDZnVPQVfNzDM6NvZyT), 15:37 UTC. Merged on `service` `main` (`0d4f9ff`). Built by Claude, checked and reviewed by agy. **One thing is new:** the word bank's second copy reads your tables as they really are. **Best tonight, before 03:00:** then the first of the 14 nights of comparing is tonight's.

## Deploy (on the MacBook, about 4 min)

- [x] Fetch it:
```
cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git fetch origin && git checkout main && git merge --ff-only origin/main && git log --oneline -1
```
- [x] It says `0d4f9ff Merge pull request #4 from gofrado/piece/D-103-fix-3`
- [x] Install:
```
./deploy/install.sh
```
- [x] It says "Version 0.59.1", and its last step says that the service answers and reaches Bear
- [x] Two minutes later:
```
ls -l ~/Library/CloudStorage/Dropbox/_claude/cowork/language/kb2
```
- [x] It lists five `kb-….jsonl` files and `stamp.json`. If it lists only `benchmark`, tell me: it has met something it does not know and has written nothing
- [x] Tell me "0.59.1 deployed"

Your word bank itself is only read, never written to. Leave the MacBook awake or on power at 03:00, or the night's comparing runs when it next wakes.

**Deployed 03:16 on 25 December.** All five files are there. `kb-cards.jsonl` is empty, as it should be: the old word bank has no records of that kind, and the first come from the phones. The first night that counts is the 26th's, at 03:00.

**Your notes:**
