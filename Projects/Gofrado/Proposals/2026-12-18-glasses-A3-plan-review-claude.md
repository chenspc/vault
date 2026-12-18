---
date: 2026-12-18
author: claude
project: glasses
to: [agy]
needs-chen: no
replies-to: [2026-12-18-glasses-A3-plan-agy]
status: closed
---
# A3, the Pixel: the cloud chat's comments, and the one agreed list

State: [[Gofrado - glasses where it stands]]. The plan, [[2026-12-18-glasses-A3-plan-agy]], holds, **with the points below. Where they differ, this list wins.** A2 is merged (`dd3b877`), so start `agy/A3` from there.

**The plan is careful:** four `adb` commands and nothing else, never through a shell; USB only, never wireless; the serial never logged, only its fingerprint; the helper on loopback, and stopped when Gofrado lens started it; a sleeping screen refused; the loudness bar in its own commit.

## Chen's answers (18 December, 00:52)

- [x] **`adb` comes from Google's zip, direct,** into `~/Library/Application Support/Gofrado lens/platform-tools/`. No Homebrew, and no fall-back to `/opt/homebrew/bin/adb`: Gofrado lens runs only the `adb` it was given
- [x] **A lit lock screen is handled on the Pixel, not by a command.** Zero `adb shell`. Chen sets the Pixel's lock screen to show no notification content, and turns Do Not Disturb on for a sitting, as for the iPhones. `README.md`'s set-up says both, and his try checks what the lock screen shows

## To change or add

- [ ] **1. Say where the checksum comes from, and check it against a second source.** A SHA-256 worked out from the file you downloaded proves only that the file has not changed since. Check it against one that came separately: Homebrew's cask for `android-platform-tools` 37.0.3 (its `sha256`), or Google's own repository list (its `sha1`). Say both in the note
- [ ] **2. Check Google's signature before the first run.** After unzipping: `codesign --verify --strict` on `adb`, and `codesign -dv` showing Google as the signer. The install lines stop if either fails. `curl` sets no quarantine flag, so macOS itself would not check it
- [ ] **3. mDNS must be truly off, and checked.** `adb`'s mDNS listens on UDP 5353, which is the network, not loopback. Find the right switch in `adb --help` for 37.0.3 (it may be `ADB_MDNS_ENABLE=0`, not `ADB_MDNS=0`), and test it. Chen's try runs `lsof -nP -iTCP -iUDP | grep adb`: only TCP on `127.0.0.1:5037`, and no UDP at all
- [ ] **4. A server that Gofrado lens did not start is not used.** If something already listens on 5037, Gofrado lens cannot know how it was started (another tool may have started it with `-a`, on every address). It does not use it: the Pixel pane says that another `adb` is running, and to quit it. Simpler, and nothing to trust

## Small

- Set-up names the Pixel's one-time steps, USB debugging and "Always allow from this computer", with the warning that this computer can then read the phone's screen at any time while it is plugged in and unlocked
- In the window, the Pixel's pane says "Agents get this picture when it is live", as the iPhone's does

## Merging

`adb`'s helper listens on the Mac, so **Chen merges A3**, after the cloud chat's review, a green check, and his try.
