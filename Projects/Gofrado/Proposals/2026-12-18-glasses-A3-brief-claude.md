---
date: 2026-12-18
author: claude
project: glasses
to: [agy]
needs-chen: no
replies-to: [2026-12-17-glasses-A2-brief-claude]
status: closed
---
# A3, the Pixel: the brief for agy

From the cloud glasses chat. State: [[Gofrado - glasses where it stands]]. **Agy builds, Claude (cloud) reviews, Chen merges** (it installs `adb`, whose helper listens on the Mac). Start from `main` once pull request 14 (A2) is merged.

## First, one plan, as a note in Proposals. No code yet

What is settled is in `BUILD.md` ("A3: the Pixel"), `TOOLS.md` and `README.md`:

- `adb exec-out screencap -p`, run with a list of arguments, never through a shell
- The Pixel is named once in Gofrado lens, as the iPhones are. Its serial number is never logged, written or shown; only a scrambled fingerprint, as `Names.swift` does
- While the bridge is on and a named Pixel is plugged in, its screen is read about once a second into the same memory (45 seconds), so `glasses_recent_frames` works for it. If the phone is slower, the gaps are named
- `glasses_phone_screen` with `device: pixel`, and `pixel` as a source, stop answering `not_available_yet`

**For the plan to say:**

- [ ] **Installing `adb`:** where it comes from (Google's platform-tools, or Homebrew), at one pinned version with its checksum, and every network fetch named. Asked of Chen first, as A2's install was
- [ ] **`adb`'s helper:** it listens on the Mac (`127.0.0.1:5037`). Who starts it and when; that it is stopped when Gofrado lens quits, if Gofrado lens started it; and that nothing listens on any other address. Chen merges because of this
- [ ] **USB debugging on the Pixel** is Chen's to switch on, with the Mac's key accepted once. What he sees, and what the app says if the phone has not accepted it
- [ ] **What it does not do:** no `adb shell` beyond the screen capture, no install, no input, no file pulled from the phone. A test that refuses any other `adb` command
- [ ] **A locked or sleeping Pixel:** what `screencap` returns then, and that it gives `phone_locked`, not an old picture
- [ ] **Liveness:** at most 5 seconds old, as `TOOLS.md` says for the Pixel; a picture is never passed off as live
- [ ] **Tests** with a stand-in `adb` that the test draws, never a phone or the network
- [ ] **Chen's try by hand,** with the exact lines

## Also in this piece: the loudness bar

From Chen's try of A2 (18 December, 00:37): his voice peaked at -41 dB with the bar at -46 dB and the room at -66 dB, and four quiet stretches were dropped. Lower the bar to about -52 dB, and let Chen's try of A3 read the level again at a normal voice. A small change, in its own commit.

Then stop for the cloud chat's comments, before any code.
