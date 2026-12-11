# Gofrado: release 0.56.0, your steps (7 December 2026)
#gofrado/releases

**From the lead** (https://claude.ai/code/session_01AyWSDd9qcg2MvuhismCRya). Begun on 7 December 2026 at 06:15, while you slept. This is the second cut of run 22, which you extended to 23:00 (your words of 05:08 and 05:12): the app 0.56.0 (5600) and the service 0.52.4. ==It is not ready: your steps come this evening, when every piece has passed and the two lines are joined.== Nothing here needs you before then.

The cut before it: [[Gofrado - release 0.55.0 your steps 6 December 2026|Gofrado: release 0.55.0, your steps (6 December 2026)]] (five of its six Must try lines are still open). What waits for you: [[Gofrado - waiting for you|Gofrado: waiting for you]]. All notes: [[Gofrado - all the notes|Gofrado: all the notes]].

## The pieces of the second stretch

| Piece | What it does, in one line | Part | Level | State |
|---|---|---|---|---|
| B-166 | Friday's sync of "Our Oxford" reads its two files the way the service does, and refuses in words, never with a crash | service | 3 | **passed** at 06:13 |
| C-13 | Groundwork for iCloud: one count made true, five more checks | app, line B | 2 | **passed** at 06:13 |
| N-54 | Closing "Add a book", opening the barcode's scanner or choosing a row starts no look-up | app, line A | 3 | **held** at 07:01: after the return key, a box entered within the second is sent as far as it is typed. My brief's design, not the builder's slip. Everything else in it checked out in two rooms |
| N-54-fix-1 | A box entered stops the waiting look-up; "None of these" asks nothing again | app, line A | 3 | **passed** at 09:16 (seven planted faults caught). With it N-54 goes into the cut. One ask can be lost on a rare road (a title typed, a barcode read, then "None of these"); nothing more is sent |
| B-167 | A damaged bookcases file is set aside once, and both requests are told the truth, when two meet | service | 3 | **passed** at 07:01 (3,639 tests in two rooms; nine planted faults caught) |
| C-14 | Code that reads and writes a file of entries; used by nothing yet | app, line B | 2 | **held** at 07:13: built as asked and right by two rooms, its ten example files byte for byte the Android repository's (compared by me); but two older checks refuse the new file by its name, so the suite fails at its tip. My brief's fault |
| C-14-fix-1 | Two older checks learn the new file; the reader refuses a mark that carries a body | app, line B | 2 | **passed** at 08:02 (14,178 checks in two rooms; six planted faults caught). With it C-14 goes into the cut |
| B-168 | The service's sweep: no file path in two errors shown on the phone, files set aside listed in number order, truer words in two rare cases, tests | service | 2 | **passed** at 08:32 (3,658 tests in two rooms; twenty planted faults caught) |
| C-15 | Checks that pin what the app's encoder and its trimming really do, for the format both apps must share | app, line B | 1 | **passed** at 09:17 (14,330 checks in two rooms): every belief of the Android specification held, and the order of fields is plain byte order |
| C-16 | Checks that pin what a missing value writes and what is read back, kind by kind, for the same format; no code of the app | app, line B | 1 | built 09:49 (14,483 checks): the iPhone app reads a missing value in both forms, in every kind; three kinds write it as `null` and the rest leave it out. **Passed** at 11:01 (two rooms; six planted faults caught) |
| C-17 | Checks that pin what becomes of a field the app does not know (one the Android app might add): in a file, and when a copy is taken from the other side and sent back; no code of the app | app, line B | 1 | **passed** at 11:13 (14,563 checks in two rooms; eight planted faults caught), and in this cut. What it found: a field the iPhone app does not know is dropped from the phone's own store at once, and stays on the other side until the phone next changes that record; then it is gone everywhere. Nothing of yours is touched today: it matters once the Android app writes the same records |
| B-170 | Friday's sync passes over a line of the app's changes that it cannot read, and says so in its plan (your answer 224 (a)) | service | 3 | **passed** at 11:52 (3,666 tests in two rooms; eight planted faults caught). With no such line in your file the plan reads exactly as before |
| Z-08 | The workshop's own tools: five mends (a list can count what was asked of Open Library; made-up names in one fixture; three more) | app, line B | 1 | **passed** at 09:17 (14,361 checks in two rooms; seven planted faults caught). Its first use found what 0.55.0 does at "Cancel": see under "To know about 0.55.0" below |
| B-169 | The sample day's note in the service's tests takes the same made-up names | service | 1 | **held** at 09:21: done as asked, but a third test also asserts one of the old names, so one test fails. My brief's fault: I had not searched |
| B-169-fix-1 | That one test takes the made-up name; three lines no test held are now asserted | service | 1 | **passed** at 10:12 (3,658 tests in two rooms; four planted faults caught). With it B-169 goes into the cut |
| N-55 | Small mends in the shared streak card, Home's row and the word card | app, line A | 3 | **passed** at 08:31 (eleven planted faults caught; its code is right by two readings). Two gaps in its own checks and one missing picture go into N-55-fix-1 |
| N-55-fix-1 | Checks that pin where Home's ring button stands, and a picture of Home's Exercise row in "On my Mac"; no code of the app | app, line A | 2 | **passed** at 10:11 (seven planted faults caught). Its picture shows Home in "On my Mac" with "Count it from the Exercise ring" under the Exercise row's dots and no red line |
| J-09 | The app's two lines joined | app | 3 | **passed** at 12:46 (two rooms): one merge, both lines whole. On the joined app "Cancel" in "Add a book" asks Open Library nothing (the list that failed on 0.55.0 passes) |
| V-21, V-22 | The app is 0.56.0 (5600); the service is 0.52.4 | both | 1 | both **passed** (V-22 at 12:03, V-21 at 12:46) |
| Z-09 | One of the workshop's own checks, written before the join, fails on the joined app; this makes it say what is true now. One file of checks; its branch is the app's cut | app | 1 | **passed** at 12:46: all 14,734 checks pass on it in two rooms. The app's steps are ready |

The pieces of the next cut (C-18 to C-21, V-23, C-20-fix-1) and the probe P-24 are in [[Gofrado - release 0.57.0 your steps 7 December 2026#The pieces of the third stretch]].


## To know about 0.55.0, the cut on your phone now

- **"Cancel" in "Add a book" sends a typed title to Open Library,** when "Find books in Open Library" is on. Seen at 08:44 by Z-08's new list, in two rooms: with a made-up title typed and "Cancel" tapped, Open Library's stand-in was asked twice for that title. It is how 0.55.0 was built: a box that is left starts a look-up, and closing the sheet leaves the box. Nothing else is sent, and nothing with the switch off. **N-54, in this cut, stops it;** the join runs the same list on the joined code, where it must pass

## Your steps: the service

==**Ready since 7 December, 12:03.**== The cut is `piece/V-22`: B-166, B-167, B-168, B-169 with its fix, and B-170, all passed. It adds no route, so the app you have works with it, and it does not wait for the app's part.

- [x] Merge (one fast-forward of 10 commits, to `piece/V-22`; none is a merge commit; by my count no commit carries an address that is not `noreply`):
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git fetch origin && git merge --ff-only origin/piece/V-22 && git push origin main
  ```
- [x] Test:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && pip install -e ".[dev]" && pytest
  ```
  Expect 3,667 tests in all and none failed (the workshop's count, by both sessions: 3,666 passed, 1 skipped). The Studio takes about thirteen minutes
- [x] Deploy:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ./deploy/install.sh
  ```
  Expect "Version 0.52.4" and its checks passing
- [x] The copy your Friday task runs (your answer 225 (a)). First keep the old one beside it, then copy the new one:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration && cp duo-visuals/_sync/oxford_sync.py duo-visuals/_sync/oxford_sync.py.before-0.52.4
  ```
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration && cp duo-service/tools/oxford_sync.py duo-visuals/_sync/oxford_sync.py
  ```
  Nothing runs the kept file: its name does not end in `.py`. The next sync is Friday 11 December
- [x] Yours to decide, in your task's own instructions (`duo-visuals/_sync/our-oxford.md`, which I do not read): the plan can now hold a line `SKIP line N: unreadable (…)`. If the instructions do not already tell the run to pass the plan's `SKIP` lines on to you, this sentence does it: "In your report, repeat every line of the plan that begins with SKIP, word for word."
> Not sure what is required of me here. But I’ve pasted the line below. 
```
**5. Plan.** Run `python3 _sync/oxford_sync.py plan`. It prints a summary line. It prints `SKIP` lines for changes not to write: a later change on the live page wins, and nothing outside the app's own data is written. Each `BATCH k through=N ops=M` line is followed by a line holding a JSON array of writes. The last line is `END through=N`. A `REFUSED:` line means the export is wrong: go back to step 2.
```

> [!NOTE] Claude
> **The lead, 7 December, 12:48:** Thank you, that is what I needed to see. Nothing is broken, and nothing is required for the sync to work. The one thing at stake is whether the Friday run **tells you** when it passed over a cut line.
> - Your step 5 says what a `SKIP` line is ("a later change on the live page wins"), which was the only kind until today. It does not know the new kind, and it does not say to report it.
> - If you want to be told, add this sentence at the end of step 5 in `_sync/our-oxford.md` (your file, your choice): **A line `SKIP line N: unreadable (…)` means that line N of the app's changes was cut short on the Mac and was passed over: say so in your report, with its number.**
> - If you leave it, the sync still works; such a line would only show in the plan's own output. I do not know what your later steps tell the run to report: I have seen only this one.

- [x] Tell me "service merged" and I read the merge
> [!NOTE] Claude
> **The lead, 7 December, 12:48. The service's merge is read, and it is right** (I saw it on GitHub just before your word of 12:47).
> - GitHub's `main` of the service is the cut, `piece/V-22` (4e74ad7), and its version line says 0.52.4
> - From the old `main` (8ed2f8e): 10 commits, none a merge, none with an address that is not `noreply`
> - **Not seen by me: your test run, your deploy and the two copy lines** (all ticked by you). "Test connection" in the first Must try line shows the deploy: it should say 0.52.4

- [x] Tidy the service's branches (any time now; nothing waits for it):
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git push origin --delete piece/B-166 piece/B-167 piece/B-168 piece/B-169 piece/B-169-fix-1 piece/B-170 piece/V-22
  ```
  7 branches, each wholly inside `main` (checked one by one at 12:47, after your merge was read). Afterwards GitHub's service holds `main` alone, and nothing is lost

## Your steps: the app

==**Ready since 7 December, 12:47.**== The cut is `piece/Z-09`: the app 0.56.0 (5600). Every piece under it has passed my review, and so have the join, the version piece and the one-file mend above it. The whole suite passes on its tip in two rooms (14,734 checks in each), and the four builds are clean in both. The service's part is already merged by you.

- [x] The watcher's window: Ctrl-C
- [x] Merge (one fast-forward of 20 commits, to `piece/Z-09`; one of the 20 is a merge commit, where the run's two lines were joined; by my count no commit carries an address that is not `noreply`, and no file holds your private network's ending):
  ```
  cd ~/Code/Duo && git fetch origin && git merge --ff-only origin/piece/Z-09 && git push origin main
  ```
- [x] `cd ~/Code/Duo && sh Checks/version.sh` (it says 0.56.0 (5600))
- [x] `cd ~/Code/Duo && sh Checks/build.sh mac clean` (it ends with 0 errors, 0 warnings)
- [x] `cd ~/Code/Duo && sh Checks/build.sh watch` (the watcher again)
- [x] In Xcode, run Gofrado on the phone. Once it is on the phone, press Stop in Xcode and open Gofrado from the Home screen
- [x] Tell me "merged" and I read the merge. Then the three lines of [[Gofrado - release 0.56.0 your steps 7 December 2026#Must try]]

> [!NOTE] Claude
> 7 December, 13:27. Read on GitHub, without waiting for your word: `main` is a445475, the cut itself (a fast-forward, 20 commits on 53d7f82), and no commit carries a private address (count 0). Each of the fourteen branches of this cut is inside `main`. `piece/Z-09` stays for now: the next cut's pieces and their reviewers name it as their base. The six probes, C-18 and C-19 stay too.

**Tidy, when you like** (13 branches):
```
cd ~/Code/Duo && git push origin --delete piece/C-13 piece/C-14 piece/C-14-fix-1 piece/C-15 piece/C-16 piece/C-17 piece/J-09 piece/N-54 piece/N-54-fix-1 piece/N-55 piece/N-55-fix-1 piece/V-21 piece/Z-08
```

## Must try

Written at 11:02, before the cut is ready, so that you can see what is coming. Three lines, about five minutes in all; none needs a wait. They come after both parts are merged, your Mac runs 0.52.4 and the phone has 0.56.0.

- [x] **"On my Mac"** (your Mac in reach, Tailscale on): the cog, "Settings", scrolled to its very foot. Right: "Gofrado 0.56.0 (5600)". Then tap "Test connection". Right: "Connected to Gofrado on your Mac 0.52.4."
- [x] **"On my Mac"** (Tailscale on), with "Count Exercise from the Exercise ring" on in Settings, as you have it: look at Home's Exercise row and at the word of the day. Right: no button "Count it from the Exercise ring" and no red line under the Exercise row; the day's word is bold in its sentence; Review looks as before. (The workshop has no screen with your ring on in this mode; only your phone shows it.)
- [x] **"On this iPhone (try-out)"** (Tailscale either way): in the space's Settings turn "Exercise from your ring" off (the 0.55.0 line turned it on). Look at Home. Right: under the Exercise row's dots stands "Count it from the Exercise ring", and the sentence "Turn on Exercise from your ring in Settings." is gone. Then open Review and tap "Count it from the Exercise ring" on the Exercise card. Right: the button goes, and without leaving Review the card's year shows your ring's days from before the last two weeks

## Try later

- [ ] **"On this iPhone (try-out)"** (Tailscale either way), with "Find books in Open Library" on: in "Add a book" type a title in "Title" and press the keyboard's return key, then wait. Right: the rows come by themselves about a second later; tapping "Author" instead gives them at once
- [ ] **The same sheet:** type a title, press return, and tap into "Author" at once. Right: no rows come until you leave "Author"
- [ ] **The same sheet:** type a title and tap "Author". Tap the first row, then tap "Author" and "Title" again. Right: the rows stay as they were, and no spinner comes
- [ ] **The same sheet:** type a title, then tap "Scan the barcode" and scan a book's barcode. Right: that book's rows, with "Sent to Open Library: the barcode's number." under them
- [ ] **"On my Mac"** (Tailscale on), on a device where "Count Exercise from the Exercise ring" is off and Health is there (an iPad that keeps Health): Home's Exercise row shows "Count it from the Exercise ring". Tapping it does what that switch does
- [ ] **Either mode, with VoiceOver:** on Review each streak's title is a heading; on Home a ticked row says "Today counts", the dots say "N of the last 7 days", and "Word of the day" is a heading

## What changed that you did not ask for

- **N-54:** in "Add a book", pressing the keyboard's return key in "Title" or "Author" starts the look-up about a second later than before. Tapping from one box to the other looks up at once, as now
- **B-166:** nothing changes for your Friday task until the copy of the tool in `duo-visuals/_sync/` is replaced: your questions 224 and 225
- **N-55, in "On my Mac":** with the ring off, on an iPhone or an iPad that has Health, Home's Exercise row shows "Count it from the Exercise ring"; it does what Review's button and the Settings switch do. A ring problem (Health gave nothing or refused; the Mac's service too old for the ring) now also shows in red on Home's Exercise row. Where the word of the day stands both alone and inside a longer word in its sentence, the bold is on the one that stands alone
- **B-168, four sentences the phone can show, each in a rare error case:** a bookcases file that cannot be read is named without its place on your Mac; a backup that failed gives the kind of error, not the path; a bookcases file set aside no longer speaks of "the one there now" when none is there; the hourly backup no longer says today's backup was not made when it was

## Not verified by anyone

Written at 11:02 from the pieces' reviews; the join's and the version pieces' lines come with the cut.

- **"Add a book" (N-54 and its fix):** on a real phone and the real Open Library, that nothing is sent at "Cancel", when the scanner opens, or while a box is entered within the second. In the workshop the first is seen by a list only once the two lines are joined; the others rest on compiled rules and two readings of the code. Also not tried: the order in which a box loses the focus and a button acts; a slow swipe; the sheet closed and opened again within the second
- **The ring's button (N-55 and its fix):** Health asked on a real phone, and the button greyed while it asks; a ring problem shown on Home (no workshop screen makes one); VoiceOver heard; a device without Health; the Mac app, beyond being built; Home in "On my Mac" with the ring on (your second Must try line)
- **The service (B-166 to B-168):** your real files; a real permission error on your Mac; the Friday task itself
- **The format's checks (C-14 to C-17):** a real iPhone (they run on the workshop's Mac); iCloud itself (the other side is made up, in memory)
- **The join:** nothing on a phone; every list ran in the workshop's simulator, with made-up books and a stand-in for Open Library

## Known limits

- **"Add a book":** after a barcode is read and "None of these" is tapped, leaving a box does not look the typed title up by itself; "Look up in Open Library" does. Nothing more is sent
- **The workshop cannot yet try the one-second rule in a running app:** a tap takes about two seconds in its simulator
- **Your Friday task runs its own copy of the sync's tool:** B-166 changes nothing for it until that copy is replaced (your question 225)
- **The file of entries (C-14) is used by nothing yet:** the export and Dropbox wait for your answers 227 to 231
- **A field the iPhone app does not know is dropped** (C-17's finding, above): to be mended before the Android app writes a kind the iPhone also writes
- **The Studio's disk:** about 55 GB free at 10:43, by the rooms' own readings