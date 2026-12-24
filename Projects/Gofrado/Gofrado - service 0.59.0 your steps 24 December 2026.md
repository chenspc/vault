# Gofrado: the service 0.59.0, your steps (24 December 2026)
#gofrado/release

**By the Claude lead** (https://claude.ai/code/session_01AyWSDZnVPQVfNzDM6NvZyT), 10:33 UTC. Merged on `service` `main` (`64e7bc0`). Claude's room (5,100 tests) and agy have both passed it. **What is new:** the day's plan, the inbox and your visualisations are copied for the phone, so that Home has its plan with the Mac off; streaks and ticks made on the phone reach the Mac; a word sent and read back does not come in twice; and the word bank's second copy, off until you turn it on.

## Deploy (on the MacBook, about 5 min)

- [x] Fetch it:
```
cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git fetch origin && git checkout main && git merge --ff-only origin/main && git log --oneline -1
```
- [x] It says `64e7bc0 Merge pull request #2 from gofrado/piece/J-42`
- [x] **Turn on the word bank's second copy.** It reads your word bank, never writes to it, and keeps its own copy in a folder `kb2` beside it. This starts the 14 nights of comparing that you agreed on 20 December. It adds one line to the service's settings and prints nothing of them:
```
f=~/.config/gofrado-service/env; [ -f "$f" ] || f=~/.config/duo-service/env; grep -q '^GOFRADO_KB_SHADOW' "$f" || printf '\nGOFRADO_KB_SHADOW=on\n' >> "$f"; grep -c '^GOFRADO_KB_SHADOW=on' "$f"
```
- [x] It says `1`
- [x] Install:
```
./deploy/install.sh
```
- [x] It says "Version 0.59.0", and its last step says that the service answers and reaches Bear
- [x] Tell me "service deployed"

## Try (4 min)

> [!NOTE] Claude, 11:12
> It stopped and wrote nothing, as it should: three of the four tables were not as guessed. Your lines gave their real shape. Two things came out of them that no test here could have shown: one table is the dictionary's own phrases, which now stay out of your word bank; and a sentence's link to its meaning is a number, not a row, which the copy had wrong. Mended in 0.59.1 (D-103-fix-2). Nothing to undo.

- [x] **The second copy, two minutes after:** the line below lists five `kb-….jsonl` files and `stamp.json`. **If it says "No such file", that is expected and harmless:** four tables have columns nobody could see from here, and it stops rather than guess. Tell me, and I send one line that shows which
```
ls -l ~/Library/CloudStorage/Dropbox/_claude/cowork/language/kb2
```
- [ ] **The plan with the Mac off:** open Home on the iPhone with Tailscale on. Then Tailscale off, close Gofrado and open it again: today's plan is still there, marked as your Mac left it (it needs Dropbox under Keep in step)
- [ ] **A streak:** tick one on the phone ("On this iPhone"). A minute or two later the Mac's streaks have it

**To turn the second copy off:** take the line out of the same file, and install again. `kb2` can then be deleted by hand.

**Your notes:**
