---
date: 2026-12-18
author: claude
project: glasses
to: [chen]
needs-chen: merge
replies-to: [2026-12-18-glasses-bridge-pr15-review-claude, 2026-12-18-glasses-A3-install-and-pr-agy]
status: open
---
# A3, the Pixel: install, try, merge

About 20 minutes. State: [[Gofrado - glasses where it stands]]. Pull request [#15](https://github.com/gofrado/glasses-bridge/pull/15) (`69958c8`) has passed the cloud chat's review.

**Before you start:** the Pixel's screen goes to an agent when it asks. Have nothing private open on it, and nobody's messages.

## 1. Build the app from A3

- [x] Paste to the Claude Code chat that builds: "Please check out agy/A3 (69958c8) in /Users/chen/Code/glasses-bridge, detached, build and sign Gofrado lens as before, and stop. Change no file and commit nothing."
>Claude Code:
```
Gofrado lens is built and signed from agy/A3 at 69958c8, at ~/Applications/Gofrado lens.app. The signature is valid, and the build gave no warnings or errors. The copies of glasses_mcp.py and whisper_worker.py inside the app match the checkout. I haven't opened the app or run any tests.

Compared with main, this checkout adds three commits: A2's change of the speech level to −52 dB, then A3 and A3-fix-1. Nothing in the build script, package list, entitlements or Info.plist changed.

One thing to know before you open it: A3 reaches the Pixel through adb. Judging only from the commit titles, adb runs with its server on localhost and its own key. I didn't read the code, so I can't say what the app starts when it opens. AGENTS.md leaves anything that listens to you, and that includes an adb server on localhost. Installing adb is yours too.

The checkout is detached at 69958c8. I changed no file and committed nothing. The untouched swap file app/.Package.swift.swp is still there. git switch main takes it back.

```

## 2. Install `adb`, once (16.6 MB)

- [x] In Terminal, paste the whole block under "Installing `adb` for the Pixel" in `/Users/chen/Code/glasses-bridge/README.md`, from `cd /Users/chen` to the closing `)`
- [x] It should end with "Verified and installed". If it says a checksum or the signature failed, stop and tell the cloud chat
>Installed, but I didn't see "Verified and installed"
```
(base) chen@mbp (main)⚡ [1] % cd /Users/chen                                  ~/Code/gofrado-team
(
  set -eu
  ZIP="/tmp/platform-tools_r37.0.3-darwin.zip"
  DEST="/Users/chen/Library/Application Support/Gofrado lens"
  if [ -e "$DEST/platform-tools" ]; then
    echo "Already installed: $DEST/platform-tools (remove it first if you mean to reinstall)" >&2
    exit 1
  fi
  mkdir -p "$DEST"

  # 1. Single HTTPS fetch from dl.google.com (16,597,626 bytes / 16.6 MB)
  curl -fsSL -o "$ZIP" "https://dl.google.com/android/repository/platform-tools_r37.0.3-darwin.zip"

  # 2. Verify against two independent checksums (Homebrew cask 37.0.3 SHA-256 + Google repository2-3.xml SHA-1)
  echo "df21339b9371fef9b19264404338dc686f59a88a1dce634b963da344909001d6  $ZIP" | shasum -a 256 -c -
  echo "d48920e2650321710b4d15d3acd9e277d59cd55b  $ZIP" | shasum -a 1 -c -

  # 3. Unpack into Application Support/Gofrado lens/platform-tools/ and remove the zip
  unzip -q "$ZIP" -d "$DEST"
  rm -f "$ZIP"

  # 4. Verify Google's Apple Developer ID signature before the first run
  codesign --verify --strict "$DEST/platform-tools/adb"
  codesign -dv "$DEST/platform-tools/adb" 2>&1 | grep -q "Authority=Developer ID Application: Google LLC"
  echo "Verified and installed: $DEST/platform-tools/adb"
)
/tmp/platform-tools_r37.0.3-darwin.zip: OK
/tmp/platform-tools_r37.0.3-darwin.zip: OK
```

## 3. Set up the Pixel, once

- [x] Developer options on (tap Build number 7 times), then USB debugging on
- [x] Lock screen: "Don't show any notifications". Display › Lock screen: "Always show time and info" off
- [x] Do Not Disturb on

## 4. The Pixel in Gofrado lens

- [x] Quit any other `adb` or Android Studio. Open Gofrado lens
- [x] Unlock the Pixel, plug it into the Mac, and tap **Allow**, with "Always allow from this computer"
- [x] The window says "A Pixel is plugged in that has no name". Press **"This is the Pixel under test"**
- [x] The Pixel pane shows its screen, and changes within about a second when you scroll

## 5. Nothing on the network, and nothing left about

- [x] In Terminal: `cd /Users/chen && lsof -nP -iTCP -iUDP | grep adb`. It should show `adb` listening only on `127.0.0.1:5037` (or `[::1]:5037`), and **no UDP line**
- [x] `cd /Users/chen && ls /tmp/adb.*.log`. It should say "no matches found"
- [x] `cd /Users/chen && ls "Library/Application Support/Gofrado lens/.android"`. It should list `adbkey` and `adbkey.pub`

## 6. An agent looks

- [x] Start a **new** Claude Code chat in `/Users/chen/Code/glasses-bridge`, and paste:
  ```
  Chen's hand try of A3. Change no file. Use the glasses tools, and describe pictures in words only:
  1. glasses_status: is the Pixel connected and live?
  2. glasses_phone_screen with device pixel: what app is on the screen, in a sentence?
  3. Wait until I say "now", then glasses_phone_screen with device pixel again: what does it answer?
  ```
- [x] Before "now": press the Pixel's power button and wait 10 seconds. The answer to 3 should be `phone_locked`, not a picture. The pane should say so too
- [x] Unlock the Pixel. Within about 5 seconds the pane shows it again

## 7. The lower loudness bar (-52 dB)

- [x] Switch the microphone on, and say "Testing the bar on a Friday night" at your normal voice, with the input volume as you left it. Ask the same chat for `glasses_session_log`: the sentence should be there
- [x] Ten seconds of quiet should add nothing

## 8. Quit, and merge

- [x] Quit Gofrado lens. Then `cd /Users/chen && lsof -nP -iTCP:5037`. It should print nothing
- [x] Tell the cloud chat what you saw. If all is as above, merge pull request 15 (it is Chen's to merge, because `adb` listens on the Mac). The cloud chat marks it ready first

>Full reply from Claude Code:
```
1. Status: The Pixel is connected and live. The glasses are not live because their phone is locked, and the iPhone under test isn't plugged in. The microphone is off.

2. Pixel screen: No app is open. The Pixel is on its lock screen, which shows a large clock, the date, the fingerprint unlock icon and a line saying charging is on hold to protect the battery. The capture was about a second old, at full size (713 × 1600), and showed no notifications.

3. I'll take the second Pixel picture when you say "now".

Churned for 8s · done 2:05

❯ now

  Called glasses-mcp · 1 failed

3. Answer: No picture this time. The tool returned no_live_picture (phone_locked) and asked for the phone to be unlocked or checked that it's still plugged in.


```