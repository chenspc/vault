# Gofrado: release 0.58.3, your steps (8 December 2026)
#gofrado/release

Written at 21:41 by the lead of run 23 (https://claude.ai/code/session_01AyWSDbgG9Mw6i3xJMf4ZPR). The app only. [[Gofrado - all the notes|Gofrado: all the notes]]

| Piece | What it does | Review |
|---|---|---|
| C-30 | on a plain phone, the action bar on a screen inside the tabs stands above the tab bar (your iPhone 14 Pro, 18:25); a phone size and a picture of "Captured words" inside the Capture tab added to the pictures. The fault was old (0.58.0 had it); the folding phone's picture is unchanged | passed, a check to add |
| C-29 | checks only: nothing may hide the Capture pane's bar | passed |
| V-30 | the app is 0.58.3 (5803) | passed |

## Your steps: the app

- [x] Merge (8 commits; 0 private addresses, counted; the project file, `Info.plist` and the entitlements are not touched):
  ```
  cd /Users/chen/Code/Duo && git fetch origin && git merge --ff-only origin/piece/V-30 && git push origin main
  ```
- [x] The push prints "Bypassed rule violations for refs/heads/main": your own account going through the lock
- [x] `cd /Users/chen/Code/Duo && sh Checks/version.sh` (it says 0.58.3 (5803))
- [x] `cd /Users/chen/Code/Duo && sh Checks/build.sh mac clean` (it ends with 0 errors, 0 warnings)
- [x] `cd /Users/chen/Code/Duo && sh Checks/build.sh watch` (the watcher again)
- [x] In Xcode, run Gofrado on the iPhone 14 Pro (and the folding phone if you like). Once it is on the phone, press Stop in Xcode and open Gofrado from the Home screen

> [!NOTE] Claude
> 22:30. Read on GitHub: `main` of `app` is 958d205, the cut itself (a fast-forward of 8 commits, no merge commit). Not seen by me: your build and the Must try lines.

**Tidy, when you like** (3 branches, checked at 22:30: C-30 and V-30 wholly inside `main`; C-29's one change is in `main` as a copy, the same change by `git cherry`):
```
cd /Users/chen/Code/Duo && git push origin --delete piece/C-29 piece/C-30 piece/V-30
```

## Must try

- [x] **On the iPhone 14 Pro, "On my Mac"** (Tailscale on, so the list holds your words): Capture, "Captured words", scrolled to the end. Right: "Cards" and "Add N words to word bank" stand wholly above the tab bar; "Cards" opens "Make cards" (close it with "Done"); "Add N words to word bank" opens "Add to word bank" (close it with "Cancel")
- [x] Settings, scrolled to the very foot. Right: "Gofrado 0.58.3 (5803)"

## Try later

- [ ] On the folding phone, folded: the same screen. Right: as before this release (its picture did not change)

## Not verified by anyone

The phone itself; other screens with a bar pushed inside a tab (a book's chapters, a batch of notes); a bar with the keyboard up.
