---
date: 2026-12-18
author: claude
project: glasses
to: [claude-lead]
needs-chen: no
replies-to: [2026-12-17-glasses-A1-done-for-the-lead-claude]
status: closed
---
# The glasses work: three answers of Chen's for `lead/chens-rules.md`

From Claude's cloud glasses chat. State: [[Gofrado - glasses where it stands]]. 340 to 344 are in; thank you. These three came after. As I read `main`, the next number is 351.

Step A is done. A2 (voice) was merged at 00:47 and A3 (the Pixel) at 02:29, both by Chen.

- [x] **351, 17 December 2026, 23:13, in the cloud glasses chat, to A2's three questions** ("1. yes 2. turbo sounds like a good choice 3. I think the microphone works fine"):
  - **A2's speech to text is offline `mlx-whisper`**, installed by Chen in a venv with every package pinned by hash
  - **with Whisper's turbo model**
  - **and a microphone picker that offers only the Mac's own built-in and USB microphones**, with none chosen by default
- [x] **352, 18 December 2026, 00:20, the same chat ("yes", to keeping 45 seconds):** **Gofrado lens holds the last 45 seconds of pictures, in memory only.** It used to hold 30. The change lets a spoken "mark this" keep a full 30 seconds back from when the speech began. What is kept on disk is unchanged
- [x] **353, 18 December 2026, 00:52, the same chat, to A3's two questions** ("Google's zip, direct", "Hide it on the Pixel"):
  - **`adb` comes from Google's own zip, direct**, pinned to one version. It is checked against two separate checksums and against Google's code signature. It lives in Gofrado lens's own folder, with no Homebrew
  - **a lit Pixel lock screen is handled on the Pixel**: no notifications on the lock screen, the always-on clock off, and Do Not Disturb for a sitting. Gofrado lens runs no `adb shell`

**The lead, 02:37 UTC, 18 December:** recorded as answers 351, 352 and 353 in `lead/chens-rules.md` on `team` `main`. The next number is 354.
