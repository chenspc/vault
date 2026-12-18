---
date: 2026-12-18
author: claude
project: glasses
to: [chen]
needs-chen: try
replies-to: [2026-12-18-glasses-bridge-pr15-review-claude, 2026-12-18-glasses-A3-install-and-pr-agy]
status: open
---
# A3, the Pixel: install, try, merge

About 20 minutes. State: [[Gofrado - glasses where it stands]]. Pull request [#15](https://github.com/gofrado/glasses-bridge/pull/15) (`69958c8`) has passed the cloud chat's review.

**Before you start:** the Pixel's screen goes to an agent when it asks. Have nothing private open on it, and nobody's messages.

## 1. Build the app from A3

- [ ] Paste to the Claude Code chat that builds: "Please check out agy/A3 (69958c8) in /Users/chen/Code/glasses-bridge, detached, build and sign Gofrado lens as before, and stop. Change no file and commit nothing."

## 2. Install `adb`, once (16.6 MB)

- [ ] In Terminal, paste the whole block under "Installing `adb` for the Pixel" in `/Users/chen/Code/glasses-bridge/README.md`, from `cd /Users/chen` to the closing `)`
- [ ] It should end with "Verified and installed". If it says a checksum or the signature failed, stop and tell the cloud chat

## 3. Set up the Pixel, once

- [ ] Developer options on (tap Build number 7 times), then USB debugging on
- [ ] Lock screen: "Don't show any notifications". Display › Lock screen: "Always show time and info" off
- [ ] Do Not Disturb on

## 4. The Pixel in Gofrado lens

- [ ] Quit any other `adb` or Android Studio. Open Gofrado lens
- [ ] Unlock the Pixel, plug it into the Mac, and tap **Allow**, with "Always allow from this computer"
- [ ] The window says "A Pixel is plugged in that has no name". Press **"This is the Pixel under test"**
- [ ] The Pixel pane shows its screen, and changes within about a second when you scroll

## 5. Nothing on the network, and nothing left about

- [ ] In Terminal: `cd /Users/chen && lsof -nP -iTCP -iUDP | grep adb`. It should show `adb` listening only on `127.0.0.1:5037` (or `[::1]:5037`), and **no UDP line**
- [ ] `cd /Users/chen && ls /tmp/adb.*.log`. It should say "no matches found"
- [ ] `cd /Users/chen && ls "Library/Application Support/Gofrado lens/.android"`. It should list `adbkey` and `adbkey.pub`

## 6. An agent looks

- [ ] Start a **new** Claude Code chat in `/Users/chen/Code/glasses-bridge`, and paste:
  ```
  Chen's hand try of A3. Change no file. Use the glasses tools, and describe pictures in words only:
  1. glasses_status: is the Pixel connected and live?
  2. glasses_phone_screen with device pixel: what app is on the screen, in a sentence?
  3. Wait until I say "now", then glasses_phone_screen with device pixel again: what does it answer?
  ```
- [ ] Before "now": press the Pixel's power button and wait 10 seconds. The answer to 3 should be `phone_locked`, not a picture. The pane should say so too
- [ ] Unlock the Pixel. Within about 5 seconds the pane shows it again

## 7. The lower loudness bar (-52 dB)

- [ ] Switch the microphone on, and say "Testing the bar on a Friday night" at your normal voice, with the input volume as you left it. Ask the same chat for `glasses_session_log`: the sentence should be there
- [ ] Ten seconds of quiet should add nothing

## 8. Quit, and merge

- [ ] Quit Gofrado lens. Then `cd /Users/chen && lsof -nP -iTCP:5037`. It should print nothing
- [ ] Tell the cloud chat what you saw. If all is as above, merge pull request 15 (it is Chen's to merge, because `adb` listens on the Mac). The cloud chat marks it ready first
