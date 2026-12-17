---
date: 2026-12-17
author: claude
project: glasses
to: [chen]
needs-chen: try
replies-to: [2026-12-17-glasses-bridge-GB-10-review-claude]
status: open
---
# GB-10: your try with the glasses

About 20 minutes, in daylight. Agy has passed the code (05:24), so this try is the last thing before one small fix and the merge. State: [[Gofrado - glasses where it stands]].

**Before you start:** whatever the glasses see goes to Anthropic when an agent asks. No other people, no letters or bank cards on the desk, no messages on a screen.

## 1. The changed app on the 14 Pro

- [x] Open `/Users/chen/Code/meta-dat-sample/samples/CameraAccess/CameraAccess.xcodeproj` in Xcode
- [x] Choose the 14 Pro and press Run, signed as in your trials. If it does not build, send the first red line to Claude Code
- [x] On the 14 Pro: start a session and turn on Preview. **You should see the glasses' picture, smaller than before, with a row of black and white blocks above it and below it, flickering**

## 2. Gofrado lens

- [x] Quit it and open it again, because it was rebuilt
- [x] Plug in the 14 Pro, unlocked. The Duo is not needed yet
- [x] **The glasses' pane shows only the picture, cut out.** Under it a grey line begins "Band: read"
- [x] Copy that grey line here, with its numbers for white, black and "off its place":
>Band: read, number 156. White 255 (needs 215 or more), black 0 (needs 40 or less). Off its place: top +0,+0 pt, bottom +0,-0 pt.

If it says "not read" while the picture moves on the phone, stop here and send me the line.

## 3. What should stop the picture

Wait about 10 seconds after each, and see that the picture goes and the red word is right:

- [x] Pause the stream from the glasses: most likely `view_not_showing`, because Meta's app darkens the picture and the blocks while it is paused (agy). `stream_frozen` is right too. Then start it again
- [x] Go to the Home Screen: `view_not_showing`. Then go back
- [x] A banner over the app: first set a one-minute timer in the Clock app, with Do Not Disturb off, and go back. While the banner shows: `view_not_showing`. Dismiss it, and the picture comes back
>The banner didn't disrupt the stream
- [x] Lock the phone: `phone_locked`. Unlock it
- [x] Unplug it: `source_missing`. Plug it in again, and the picture comes back by itself

## 4. An agent looks through the glasses

- [ ] In Terminal, make a large clock, and look at it with the glasses on:
  ```
  while true; do clear; date +%H:%M:%S; sleep 0.2; done
  ```
- [ ] In a **new** Claude Code chat in `/Users/chen/Code/glasses-bridge`, paste:
  ```
  Chen's hand try of GB-10. Change no file. Never name a person, and repeat nothing private you see. Use the glasses tools:
  1. glasses_status.
  2. Take one glasses_snapshot. Chen is looking at a large clock on the Mac. What time does the clock show, and what is the picture's received_at? The difference is how late the glasses' picture reaches the Mac.
  3. Wait until I say "now". Then take one more glasses_snapshot, and tell me what you see.
  ```
- [ ] Look at the Mac with Gofrado lens in front, so that the glasses see a picture of their own picture. Say "now". **The picture should still be cut out rightly**

## 5. Keep a moment

- [ ] Plug in the Duo too, on any Gofrado screen except Settings
- [ ] Press ⌃⌥⌘K, and ask the same chat: "Open the newest moment with 4 pictures. Are there some from the glasses and some from the iPhone?"

## Afterwards

- [ ] Stop the clock with ⌃C
- [ ] Tell the cloud chat how it went, with the grey line and the chat's answer. It gives you one line to delete the pictures
