# Gofrado: release 0.58.0, your steps (7 December 2026)
#gofrado/releases

**From the lead** (https://claude.ai/code/session_01AyWSDb2CB4jkd1YN6HESk8). Begun on 7 December 2026 at 19:21. This is the fourth cut of run 22: the app 0.58.0 (5800), which brings "Read in an export", and the service 0.52.5, which mends the dictionary trial's rating page. ==The app's part is ready since 20:30.== Of the service's part, the rating page's mend is on your Mac since your answer 245 (a) (read at 19:44); the number 0.52.5 is ready since 20:55.

The cut before it: [[Gofrado - release 0.57.0 your steps 7 December 2026|Gofrado: release 0.57.0, your steps (7 December 2026)]]. What waits for you: [[Gofrado - waiting for you|Gofrado: waiting for you]]. All notes: [[Gofrado - all the notes|Gofrado: all the notes]].
## The pieces of the fourth stretch

| Piece | What it does, in one line | Part | Level | State |
|---|---|---|---|---|
| D-16 | The dictionary trial's rating page takes its own "Save and go on" in a real browser. Before, the page's own guard refused every answer (your report of 19:13) | service | 1 | **merged by you** on my reading (your answer 245 (a); read at 19:44): one header's value in the page, the rest is tests. Its report came at 19:58: 3,675 tests pass, 9 of them new, and each of two planted faults is caught (the builder's report). **Passed** at 20:37: 3,675 tests pass in both rooms, and five planted faults are caught |
| V-25 | The service is 0.52.5 | service | 1 | **passed** at 20:55: 3,675 passed, 1 skipped in both rooms; the number alone, in two files: **the service's cut** |
| Z-10 | One check counts Swift files only, so every room counts alike | app's checks | 1 | **passed** at 16:37 (14,780 checks in two rooms, the count by file the same row for row) |
| C-22 | The code that settles entries from another device says what it would do before it does it. Nothing you see changes | app | 2 | **passed** at 17:42 (14,788 checks in two rooms, every older one unchanged) |
| C-22-fix-1 | Two tests that C-22's reviewer found missing; checks only | app's checks | 1 | **passed** at 19:05 (14,815 checks in two rooms) |
| C-23 | The plan for a file of entries in your four words ("2 new, 2 replaced, 1 removed, 4 kept"), or why the file cannot be read; nothing written | app | 2 | **passed** at 18:26 (14,802 checks in two rooms; eight planted faults caught) |
| C-24 | Reading a file of entries in, by that same code; no screen yet; proved on a real database in the simulator | app | 3 | **passed** at 19:41 (14,813 checks in two rooms; every planted fault caught; the proof's lines the same in both rooms; three readers found nothing wrong in the code). Some of its checks are thin: C-24-fix-1 |
| C-24-fix-1 | The reading-in's thin checks made whole, and its two picture lists run at any moment; checks and the debug pages only. If it passes in time its branch is the cut | app's checks | 2 | **passed** at 21:08 (14,838 checks in two rooms; both picture lists run with no moment given, in both rooms; of six planted faults one is seen only by the picture run: C-24-fix-2) |
| C-24-fix-2 | The proof's moment pinned at every place; checks only | app's checks | 1 | **passed** at 21:41 (14,843 checks in two rooms; the reviewer's four planted faults each caught) |
| P-28 | A probe that builds nothing: the five tabs drawn opened and upright, with a list of what looks unintended, for your round of the tabs | workshop | 1 | **done** at 21:33: 26 pictures; what looks unintended is listed under each tab in your tab-by-tab note; five sheets in the chat |
| C-25-fix-1 | Two pins for C-25: the row's tap reads nothing in, and the picked file is let go of again; checks only | app's checks | 1 | built at 20:49 (14,841 checks pass, four planted faults caught: the builder's report); **passed** at 21:21 (14,841 checks in two rooms; the reviewer's four planted faults each caught) |
| P-27 | A probe with a design, not part of the cut: why the actions' column runs under the "Words / Captured words" switch on your phone opened and upright, and three ways to mend it, with pictures. They come to you as a question | app, for looking only | 1 | **done** at 20:32: the cause is as I had read it; three mends drawn, none failing a check. Your choice is question 246 |
| C-25 | "Read in an export": the row under "Export everything", the picker, the sheet with the counts, "Read in" and "Cancel" | app | 2 | **passed** at 20:30 (14,834 checks in two rooms; the pictures in light and dark word for word as expected). Two faults the reviewer planted are seen by no check; the code is right at both places by my reading: C-25-fix-1 |
| V-24 | The app is 0.58.0 (5800) | app | 1 | built at 19:53: all 14,834 checks pass, the four builds say 0.58.0 (5800) with 0 errors and 0 warnings, and both Settings read "Gofrado 0.58.0 (5800)" at the foot (the builder's report); **passed** at 20:30 with the same numbers in the reviewer's room: **this is the cut** |
| P-26 | A probe that built nothing: why the room `builder-1` counted one check more than the others | workshop | 1 | **done** at 16:10: an empty folder in that room's tree, counted by one check; not in the app |

## Your steps: the service

- [x] **The rating page's mend (D-16):** merged by you, your answer 245 (a); `main` of `service` is its change (read at 19:44)
- [ ] **The rating page again,** from its first screen (the page needs no deploy):
```
cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ~/.venvs/duo-service/bin/python tools/coverage_trial.py rate
```
- [x] ==**The number 0.52.5: ready since 7 December, 20:55.**== The cut is `piece/V-25`: one commit on your `main`, the number in two files. It adds no route, so the app you have works with it. Merge (a fast-forward of 1 commit; no merge commit; by my count no address that is not `noreply`):
  ```
  cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git fetch origin && git merge --ff-only origin/piece/V-25 && git push origin main
  ```
  The push prints "Bypassed rule violations for refs/heads/main"
- [x] Test, if you like (only the number changed since the mend; about thirteen minutes on the Studio):
  ```
  cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && pip install -e ".[dev]" && pytest
  ```
  Expect 3,676 tests in all and none failed (the workshop's count, in both rooms: 3,675 passed, 1 skipped)
- [x] Deploy, when you like (the rating page does not need it):
  ```
  cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ./deploy/install.sh
  ```
  Expect "Version 0.52.5" and its checks passing. "Test connection" in the app's Settings then says "Connected to Gofrado on your Mac 0.52.5."
- [ ] Nothing for your Friday task this time: `tools/oxford_sync.py` is not changed
- [x] Tell me "service merged" and I read the merge

> [!NOTE] Claude
> 7 December, 22:42. Read on GitHub after your "service merged" (22:40): `main` of `service` is b90e2ce, the cut itself (a fast-forward of 1 commit, no merge commit, no private address by my count), and it says 0.52.5. Not seen by me: your test and your deploy. And your 27 rated pairs prove the rating page's mend in a real browser, which nobody here could.

**Tidy, when you like** (2 branches, each wholly inside `main`):
```
cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git push origin --delete piece/D-16 piece/V-25
```

## Your steps: the app

==**Ready since 7 December, 20:30.**== The cut is `piece/V-24`: the app 0.58.0 (5800). Every piece under it has passed my review; C-24 and C-25 each with a small piece of checks still to come, which changes nothing your phone runs. The whole suite passes on its tip (14,834 checks in the builder's room and in the reviewer's), and the four builds are clean in both rooms.

- [x] **First, on the phone, still on 0.57.0:** in the try-out's Settings, "Export everything". It is the way back, should a reading-in go wrong
- [x] The watcher's window: Ctrl-C
- [x] Merge (one fast-forward of 9 commits, to `piece/V-24`; none is a merge commit; by my count no commit carries an address that is not `noreply`, and no file holds your private network's ending; the project file, `Info.plist` and the entitlements are not touched):
  ```
  cd /Users/chen/Code/Duo && git fetch origin && git merge --ff-only origin/piece/V-24 && git push origin main
  ```
- [x] The push prints "Bypassed rule violations for refs/heads/main": your own account going through the lock
- [x] `cd /Users/chen/Code/Duo && sh Checks/version.sh` (it says 0.58.0 (5800))
- [x] `cd /Users/chen/Code/Duo && sh Checks/build.sh mac clean` (it ends with 0 errors, 0 warnings)
- [x] `cd /Users/chen/Code/Duo && sh Checks/build.sh watch` (the watcher again)
- [x] In Xcode, run Gofrado on the phone. Once it is on the phone, press Stop in Xcode and open Gofrado from the Home screen
- [x] Tell me "merged" and I read the merge. Then the five lines of [[Gofrado - release 0.58.0 your steps 7 December 2026#Must try]]

> [!NOTE] Claude
> 7 December, 20:36. Read on GitHub after your "merged": `main` of `app` is 83db125, the cut itself (a fast-forward of 9 commits on 7cf1c5a, none a merge; pushed at 20:33), and no commit carries a private address (count 0). It says 0.58.0 (5800). Each of the cut's seven branches is inside `main`. `piece/V-24`, `piece/C-24` and `piece/C-25` stay for now: the two pieces of checks and the Capture probe name them.

**Tidy, when you like** (5 branches):
```
cd /Users/chen/Code/Duo && git push origin --delete piece/Z-10 piece/C-22 piece/C-23 piece/C-22-fix-1 piece/C-20-fix-1
```

## Must try

Written at 19:21, before the cut is ready, so that you can see what is coming. The words are read in the code of C-25's branch.

**The service** (the trial itself is the try):

- [x] The rating page: answer screen 1 and tap "Save and go on". Right: screen 2 stands, and the line at the top counts one screen fewer left

**The app**, in "On this iPhone (try-out)" (Tailscale either way); five lines, a few minutes, no wait:

- [x] In its Settings, under "Everything on this iPhone", tap "Export everything". Right: under it stands "Exported: Gofrado on this iPhone" with today's date and the time
- [x] Tap "Read in an export", the row below. The file picker opens. Go to "On My iPhone", then "Gofrado", then the newest folder, and tap `entries.gofrado`
- [x] A sheet stands over Settings: "Read in this export?", then "Made on" with today's date and the time, then four lines ("0 new", "0 replaced", "0 removed" and a number "kept"), then "This iPhone already holds everything in this file.", and "Cancel" alone. ==If the sheet says anything else, or offers "Read in", do not tap "Read in": tell me what the sheet says==
- [x] Tap "Cancel". Right: Settings stands as before, and the line under "What this iPhone holds" reads the same
- [x] Settings, scrolled to its very foot. Right: "Gofrado 0.58.0 (5800)"

## Try later

- [ ] **On an iPad, in its try-out:** send an export's folder to it (after "Export everything", tap "Share", then AirDrop). In the iPad's try-out Settings tap "Read in an export" and choose `entries.gofrado` in that folder. Right: the sheet counts everything as new and offers "Read in". Tap "Read in": the sheet goes, under the row stands "Read in:" with the same numbers, and your thoughts are in Capture. What then stands where: the iPad's try-out holds a copy of the iPhone's records; the iPhone is untouched
- [ ] **Your step in Xcode for the ending `.gofrado`** (your answer 228 (a)) is still not needed: the picker inside Gofrado takes the file. It comes with a later piece that lets a tap on the file in Files or Mail open Gofrado

## To know

- **Nothing changes before "Read in".** Choosing a file only works out what reading it would do. "Cancel", or swiping the sheet away, writes nothing
- **"Read in" is offered only when reading would write something:** a record new, replaced or removed, the try-out's first day, or a removal to remember. Your own export read back on the same phone writes nothing, so it offers "Cancel" alone
- **A file that is not whole, was changed after Gofrado made it, or holds a time more than a day ahead of this phone's clock is refused,** with a sentence that says which, and nothing of it is read
- **The export's read-me** now ends its paragraph on `entries.gofrado` with how to read it back, in place of "Nothing reads it yet."
- **For Dropbox later:** a record read in from a file stops waiting to be sent. Nothing reads that today; the piece that turns Dropbox on must make every record wait first. It is pinned by a check so that it cannot be forgotten

## Not verified by anyone

- [ ] The picker on a phone or an iPad: the workshop's pictures hand the sheet a file in the picker's place
- [ ] AirDrop of the folder, and what the iPad's Files app makes of it
- [ ] Your own space read in on another device: the workshop read made-up spaces in the simulator, a small one and one of 3,000 thoughts
- [ ] The rating page in your browser: the workshop ran no browser; the mend follows the browsers' standard, and its test posts as the standard says a browser does

## Known limits

- **A very large file holds the sheet while it reads:** about 6 to 8 s for 3,000 entries in the simulator (five runs in two rooms, from 6,423 to 7,909 ms), all on the main thread. One more run took 26,925 ms, while three other rooms were at work on the same Mac; that one is not explained. The sheet says "Reading in…" meanwhile
- **A record holding a field this Gofrado does not know** would be counted as "replaced" at every reading, and loses that field. No Gofrado writes such a record today
- **If "Read in" is stopped half-way,** the line under the row says so; reading the same file again finishes it
- The limits of 0.57.0 stand
