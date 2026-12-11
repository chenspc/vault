# Gofrado: release 0.58.1, your steps (8 December 2026)
#gofrado/release

> [!WARNING] Replaced at 16:41 by [[Gofrado - release 0.58.2 your steps 8 December 2026|Gofrado: release 0.58.2, your steps (8 December 2026)]]: it holds all of this and more. Do not merge `piece/V-26`.

Written at 05:41 by the lead of run 23 (https://claude.ai/code/session_01AyWSDbgG9Mw6i3xJMf4ZPR). The app only; the service waits for D-19's review. [[Gofrado - all the notes|Gofrado: all the notes]]

| Piece | What it does | Review |
|---|---|---|
| C-24-fix-1 | checks, picture lists, the debug proof page | passed |
| C-25-fix-1 | checks only | passed |
| C-24-fix-2 | checks only | passed |
| C-26 | the opened phone held upright: a short half has its actions in a bar at its foot; a thin line between the halves | passed with checks to add |
| C-26-fix-1 | nothing built: the footer and the switch looked into | passed |
| V-26 | the app is 0.58.1 (5801) | passed |

## Your steps: the app

- [x] Merge (5 commits; 0 private addresses, counted; the project file, `Info.plist` and the entitlements are not touched):
  ```
  cd /Users/chen/Code/Duo && git fetch origin && git merge --ff-only origin/piece/V-26 && git push origin main
  ```
- [x] The push prints "Bypassed rule violations for refs/heads/main": your own account going through the lock
- [x] `cd /Users/chen/Code/Duo && sh Checks/version.sh` (it says 0.58.1 (5801))
- [x] `cd /Users/chen/Code/Duo && sh Checks/build.sh mac clean` (it ends with 0 errors, 0 warnings)
- [x] `cd /Users/chen/Code/Duo && sh Checks/build.sh watch` (the watcher again)
- [x] In Xcode, run Gofrado on the phone. Once it is on the phone, press Stop in Xcode and open Gofrado from the Home screen

No tidy line yet: I write it once I have read your merge.

## Must try

- [x] **"On my Mac"** (Tailscale on or off: layout only): open the phone and hold it upright; tap "Capture"; in the lower half tap "Captured words" in the switch. Right: "Cards" stands in a bar at the foot of the lower half, clear above the home indicator (the line at the screen's foot), with no column beside the list; a thin line between the two halves. **And tell me:** does the "Words | Captured words" switch stand above the list?
- [x] In either mode, Settings, scrolled to the very foot. Right: "Gofrado 0.58.1 (5801)"

## Try later

- [ ] On the Mac, the opened Capture, "Captured words": scroll the list to its end. Right: its last line ("Selected captures are the ones that …") stands clear above the bar

## To know

- The Mac route shows no "Words | Captured words" switch over the opened Capture's lower list: so before C-26 as well. Not mended; a left-over
