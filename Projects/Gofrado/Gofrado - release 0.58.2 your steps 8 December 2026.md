# Gofrado: release 0.58.2, your steps (8 December 2026)
#gofrado/release

Written at 16:41 by the lead of run 23 (https://claude.ai/code/session_01AyWSDbgG9Mw6i3xJMf4ZPR). The app only. **It replaces 0.58.1** ([[Gofrado - release 0.58.1 your steps 8 December 2026|Gofrado: release 0.58.1, your steps (8 December 2026)]]), which you did not merge: merge this one alone. [[Gofrado - all the notes|Gofrado: all the notes]]

| Piece | What it does | Review |
|---|---|---|
| C-24-fix-1, C-25-fix-1, C-24-fix-2 | checks, picture lists, the debug proof page | passed |
| C-26 | the opened phone held upright: a short half has its actions in a bar at its foot; a thin line between the halves | passed |
| C-26-fix-1, V-26 | nothing built; the number 0.58.1 | passed |
| C-27 | why the "Words" / "Captured words" switch did not show in the Mac's pictures: the pictures draw no toolbar; the app hides nothing. Checks and the pictures' words only | passed |
| C-28 | reading an export in writes everything in one go: about 4 s for 3,000 entries in the simulator, where it took about 7 s; a failed last step keeps nothing, and it can be read in again | passed (level 3, Fable) |
| V-28 | the app is 0.58.2 (5802) | passed |

## Your steps: the app

- [x] Merge (9 commits; 0 private addresses, counted; the project file, `Info.plist` and the entitlements are not touched):
  ```
  cd /Users/chen/Code/Duo && git fetch origin && git merge --ff-only origin/piece/V-28 && git push origin main
  ```
- [x] The push prints "Bypassed rule violations for refs/heads/main": your own account going through the lock
- [x] `cd /Users/chen/Code/Duo && sh Checks/version.sh` (it says 0.58.2 (5802))
- [x] `cd /Users/chen/Code/Duo && sh Checks/build.sh mac clean` (it ends with 0 errors, 0 warnings)
- [x] `cd /Users/chen/Code/Duo && sh Checks/build.sh watch` (the watcher again)
- [x] In Xcode, run Gofrado on the phone. Once it is on the phone, press Stop in Xcode and open Gofrado from the Home screen

> [!NOTE] Claude
> 18:26. Read on GitHub after your "app merged" (18:25): `main` of `app` is 867ceee, the cut itself (a fast-forward of 9 commits, no merge commit). **Your iPhone 14 Pro report (18:25):** on "Captured words" the action bar stands behind the tab bar; the mend is C-30, being briefed now.

**Tidy, when you like** (9 branches, each wholly inside `main`, checked at 18:26; `piece/C-29` stays, it is being checked):
```
cd /Users/chen/Code/Duo && git push origin --delete piece/C-24-fix-1 piece/C-25-fix-1 piece/C-24-fix-2 piece/C-26 piece/C-26-fix-1 piece/V-26 piece/C-27 piece/C-28 piece/V-28
```

## Must try

- [x] **"On my Mac"** (Tailscale on or off: layout only): open the phone and hold it upright; tap "Capture"; in the lower half tap "Captured words" in the switch. Right: "Cards" stands in a bar at the foot of the lower half, clear above the home indicator, with no column beside the list; a thin line between the two halves. **And tell me:** does the "Words" | "Captured words" switch stand above the list?
> Yes, the "Words" | "Captured words" switch stand above the list.
- [x] In either mode, Settings, scrolled to the very foot. Right: "Gofrado 0.58.2 (5802)"
- [x] **"On this iPhone (try-out)":** in its Settings, under "Everything on this iPhone", tap "Export everything". Right: "Exported:" and the folder's name stand under it
> The folder’s name is not under it but instead after it. It reads: Exported: Gofrado on this iPhone 2026-12-08 2254
- [x] **"On this iPhone (try-out)":** under "What this iPhone holds", tap "Start afresh", then "Start afresh" in the question "Start afresh on this iPhone?". Right: the line reads "Nothing on this iPhone yet." (your try-out's entries are in the export you just made)
> The warning reads: “What it holds now is set aside on this iPhone, not erased. Export everything first if you want it elsewhere.”
- [x] **"On this iPhone (try-out)":** tap "Read in an export", go to "On My iPhone", "Gofrado", the newest folder, and tap `entries.gofrado`. Right: the sheet "Read in this export?" holds a number "new", "0 replaced", "0 removed", and last "Nothing changes until you tap Read in.", with "Read in" and "Cancel"
- [x] **"On this iPhone (try-out)":** tap "Read in". Right: "Reading in…" for a few seconds at most, then "Read in:" with the same number new, "0 replaced, 0 removed."; your thoughts are back in Capture

## Try later

- [ ] On the Mac, the opened Capture, "Captured words": scroll the list to its end. Right: its last line ("Selected captures are the ones that …") stands clear above the bar
- [ ] **"On this iPhone (try-out)"**, on an iPad: send it an export of the phone ("Share", then AirDrop) and read it in as above. Right: the same, counted as new

## Not verified by anyone

Anything on a phone or an iPad; the speed with real entries on a real phone; a write that fails, a commit that fails or a full disc on the real database; a save from Siri during a reading-in.
