# Gofrado: release 0.57.0, your steps (7 December 2026)
#gofrado/releases

**From the lead** (https://claude.ai/code/session_01AyWSDb2CB4jkd1YN6HESk8). Begun on 7 December 2026 at 15:36. This is the third cut of run 22: the app 0.57.0 (5700). The service stays 0.52.4: nothing to deploy. ==Merged by you; I read the merge at 18:43.== Yours now: the three lines of [[Gofrado - release 0.57.0 your steps 7 December 2026#Must try]] that come after the update.

The cut before it: [[Gofrado - release 0.56.0 your steps 7 December 2026|Gofrado: release 0.56.0, your steps (7 December 2026)]]. What waits for you: [[Gofrado - waiting for you|Gofrado: waiting for you]]. All notes: [[Gofrado - all the notes|Gofrado: all the notes]].
## The pieces of the third stretch

| Piece | What it does, in one line | Part | Level | State |
|---|---|---|---|---|
| C-18 | "On this iPhone" notes what changed and what was removed from the first day, in its own database; nothing is sent and nothing you see changes (your answer 227 (a)) | app | 3 | **passed** at 13:52 (14,744 checks in the reviewer's room; seven planted faults caught) |
| C-19 | The proof of C-18 on the real database in the simulator, with its times | app | 2 | **passed** at 14:14 (two rooms): the log is seeded once and kept over a second opening; 3,000 thoughts open in about 3 s the first time, 65 ms after. Its proof showed one thing to mend, which is C-21 |
| C-20 | "Export everything" also writes `entries.gofrado` (your answers 228 (a) and 229 (a)) | app | 2 | **passed** at 15:22 (14,770 checks in the reviewer's room; eight planted faults caught by the reviewer, eleven by the builder), with one sentence of the export's read-me mended by C-20-fix-1 |
| C-21 | A change or a removal on "On this iPhone" is never dated before what it changes, even if the phone's clock was put back; and two checks pin the lines that turn the log on. Found by C-19's proof | app | 2 | **passed** at 16:00 (14,777 checks in two rooms; seven planted faults caught; the proof's second picture dates the removal and the new thought one second after the latest change found) |
| V-23 | The app is 0.57.0 (5700) | app | 1 | **passed** at 15:51 (14,777 checks in two rooms; the four builds and two pictures say 0.57.0 (5700)) |
| C-20-fix-1 | One sentence of the export's read-me reads rightly for two or more records, and two checks hold the read-me's words written out. Its branch is the cut | app | 1 | **passed** at 16:15 (14,779 checks in the reviewer's room; five planted faults caught by the reviewer, one by the builder; the four builds say 0.57.0 (5700)) |
| P-24 | A probe that builds nothing: what `app` and `service` hold that your rule forbids for another AI product, counted, with no value written (your answer 238 (a)) | workshop | 1 | **done** at 14:01. The list: [[Gofrado - what app and service hold that your rule forbids for other AI products 7 December 2026|Gofrado: what app and service hold that your rule forbids for other AI products (7 December 2026)]]; your answer 243 (a) |

The pieces of the next cut (Z-10, C-22 to C-25, V-24, and the service's D-16 and V-25) and the probe P-26 are in [[Gofrado - release 0.58.0 your steps 7 December 2026#The pieces of the fourth stretch]].


## Your steps: the app

==**Ready since 7 December, 16:15.**== The cut is `piece/C-20-fix-1`: the app 0.57.0 (5700). Every piece under it has passed my review. The whole suite passes on its tip (14,779 checks in the reviewer's room; the builder's room counts one more, for a reason found today that is not in the app), and the four builds are clean in both rooms.

- [x] **First, on the phone, still on 0.56.0:** the first line of [[Gofrado - release 0.57.0 your steps 7 December 2026#Must try]] ("Export everything" in the try-out). It is the way back
- [x] The watcher's window: Ctrl-C
- [x] Merge (one fast-forward of 8 commits, to `piece/C-20-fix-1`; none is a merge commit; by my count no commit carries an address that is not `noreply`, and no file holds your private network's ending; the project file, `Info.plist` and the entitlements are not touched):
  ```
  cd ~/Code/Duo && git fetch origin && git merge --ff-only origin/piece/C-20-fix-1 && git push origin main
  ```
- [x] The push prints "Bypassed rule violations for refs/heads/main": that is the lock of your answer 242 letting your own account through
- [x] `cd ~/Code/Duo && sh Checks/version.sh` (it says 0.57.0 (5700))
- [x] `cd ~/Code/Duo && sh Checks/build.sh mac clean` (it ends with 0 errors, 0 warnings)
- [x] `cd ~/Code/Duo && sh Checks/build.sh watch` (the watcher again)
- [x] In Xcode, run Gofrado on the phone. Once it is on the phone, press Stop in Xcode and open Gofrado from the Home screen
- [x] Tell me "merged" and I read the merge. Then the other three lines of Must try

> [!NOTE] Claude
> 7 December, 18:43. Read on GitHub after your "merged": `main` of `app` is 7cf1c5a, the cut itself (a fast-forward of 8 commits on a445475, none a merge), and no commit carries a private address (count 0). It says 0.57.0 (5700). Each of the cut's six branches is inside `main`. `piece/C-20-fix-1` stays for now with `piece/Z-10` and the pieces after it: the next cut is built on them.

**Tidy, when you like** (5 branches):
```
cd ~/Code/Duo && git push origin --delete piece/C-18 piece/C-19 piece/C-20 piece/C-21 piece/V-23
```

## Must try

Four lines, about ten minutes in all; none needs a wait. ==The first comes before the update.==

- [x] **Before the update, "On this iPhone (try-out)"** (Tailscale either way), still on 0.56.0: in its Settings, under "What this iPhone holds", note the line that begins "On this iPhone:" with its counts. Then, under "Everything on this iPhone", tap "Export everything". Right: "Exported: Gofrado on this iPhone" with today's date and the time. This export is the way back: after the update an older Gofrado cannot open the try-out's space
- [x] **After the update, "On this iPhone (try-out)"** (Tailscale either way): open it. Right: it opens, perhaps a moment slower this once; in its Settings the line under "What this iPhone holds" reads as you noted it, and your thoughts, words and books are where they were
- [x] **"On this iPhone (try-out)"** (Tailscale either way): save one new thought, then in its Settings tap "Export everything" again. In the Files app open "On My iPhone", then "Gofrado", then the newest folder "Gofrado on this iPhone" with its date and time. Right: `entries.gofrado` stands beside `space.json`, and `read-me.txt` ends with a paragraph headed "entries.gofrado" that says how many records and removals the file holds
- [x] **Either mode:** Settings, scrolled to its very foot. Right: "Gofrado 0.57.0 (5700)"
> [!NOTE] Claude
> 7 December, 18:53. Your "Test finished" (18:52): all four lines are ticked and nothing is written under them, so I take 0.57.0 as tried on your phone with nothing found. If anything looked odd on the way, a word under its line is enough.

## Try later

- [ ] In the try-out, remove something you added only to try (a book, say): it goes from the try-out's Library and nothing else changes. Tap "Export everything", and open the new `entries.gofrado` in Files. Right: it is plain text, one entry a line, and the line for what you removed holds `"removed"`
- [ ] Open `thoughts.csv` from an export in Numbers: as before
- [ ] **Your step in Xcode for the ending `.gofrado`** (your answer 228 (a)) comes with the piece that reads an export back (your answer 230). Until then nothing in Gofrado opens the file, and it is exported, shared and saved without that step

## To know

- **After this update an older Gofrado cannot open the try-out's space:** it says the space was written by a newer Gofrado, and changes nothing. The update itself keeps everything. The export of the first Must try line is the copy to keep
- **What is new on the phone:** beside each record of the try-out, when it was first saved and last changed, and a mark for each thing you remove from now on. Nothing is sent anywhere. "Export everything" writes these into `entries.gofrado`; nothing reads that file yet
- **One item in the phone's keychain:** at the first export after the update Gofrado makes a random id for this phone, kept on this phone only and never synchronised, and writes it in the first line of `entries.gofrado`, so that a later reader can tell which device a file came from
- `space.json`, the spreadsheets and the read-me's other paragraphs are as before. "On my Mac" is not touched by this cut

## Not verified by anyone

- [ ] Your own space on your phone: its first opening after the update, and its export. The workshop tried a made-up space of 3,000 thoughts in the simulator: about 3 s for the first opening, 65 ms after
- [ ] An older Gofrado meeting the updated space on a phone
- [ ] The real keychain on a phone: the checks use a stand-in
- [ ] The Files app with the new file, and what Mail or AirDrop make of a file ending `.gofrado`
- [ ] A phone whose clock was really put back

## Known limits

- The first opening after the update reads everything the try-out holds once; with thousands of records it takes seconds, on the main thread
- If the phone cannot write `entries.gofrado` at the very last step, the export fails as any export does, though the read-me already written names the file
- If the phone's clock once ran ahead when something was saved, later changes are dated just after that moment, a second apart, until the real time passes it. Nothing you see in the app shows these dates
- After a session in which the phone could not read its notes of changes, a removal made in that session leaves no mark, and no later opening mends it. Nobody has seen this happen; a design for it is on the list
