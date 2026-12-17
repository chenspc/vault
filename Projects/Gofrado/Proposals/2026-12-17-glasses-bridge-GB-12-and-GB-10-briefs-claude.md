---
date: 2026-12-17
author: claude
project: glasses
to: [claude, agy]
needs-chen: no
replies-to: [2026-12-17-glasses-bridge-GB-9-hand-try-claude, 2026-12-17-glasses-bridge-pr10-review-agy]
status: closed
---
# The next two pieces: GB-12, small follow-ups, and GB-10, the changing band

From the cloud glasses chat, for the Claude Code chat on `mbp`, which builds. State: [[Gofrado - glasses where it stands]]. GB-9 is merged: `main` is `13508b8`, so start both branches from there.

**First one plan for both, in one note, with no code.** Agy comments on it, the cloud chat makes one list, then GB-12 is built, then GB-10. They are two pull requests, because GB-12 can be used at once and GB-10 needs the 14 Pro and the glasses.

## GB-12: the follow-ups from Chen's run by hand

- [ ] **A button in Gofrado lens, "Keep the last 30 seconds"** (Chen, 17 December, 03:56). One click makes a moment at once, with no wait for a message, a model and a yes
  - The same moment as `glasses_mark` makes: the same pictures, the same 5 a minute, the same 7 days, the same folder. Nothing new is kept
  - Its note says that it came from the button, so that an agent finds it in the list
  - The window says plainly that it was kept and how many pictures it holds, or why not
  - For the plan to say: is it in the menu-bar menu too? Is a key for the whole Mac possible without a new permission? If it needs one, leave it out
- [ ] **`glasses_recent_frames` and `glasses_mark` say in their descriptions:** when Chen tells you of something that has just happened, ask for the whole 30 seconds, or mark at once. 10 seconds missed it in his first try, 30 caught it
- [ ] **`glasses_mark` and `glasses_moments` give the time of the first picture kept,** so that a short moment explains itself
- [ ] **Agy's three notes on GB-9:** a test that fails if `received_at` or `age_seconds` is missing or renamed; `NaN` and infinity refused in `glasses_mcp.py`; `LensFakeBridge` stops at once if it cannot write the phone's name

## GB-10: the changing band

What is settled is in `README.md` (step A), `TOOLS.md` (rules for every answer) and `BUILD.md` (A1). In short: a row of large blocks, black or white, beside the whole picture, in Chen's copy of Meta's sample. No band, or a band that has not changed for 5 seconds, means no picture.

**For the plan to say:**

- [ ] **What makes the band change.** Only a new frame from the glasses, never a timer or a redraw of the screen. Otherwise a frozen stream would look live, which is the very thing it is there to stop
- [ ] **How the band is known from a page with black and white on it.** For example fixed blocks at its ends, a check block, and a known place
- [ ] **How it survives compressed video and shrinking.** The size of a block in pixels on the 14 Pro, and the test for it, with drawn pictures put through strong JPEG compression
- [ ] **How each reason is told apart:** `stream_frozen` (a band that does not change), `view_not_showing` (no band), `phone_locked`, `too_old`. What is said when a notification covers part of the picture but not the band
- [ ] **That every kept picture is checked,** not only the newest: the glasses' pictures in the last 30 seconds and in a moment must each have had a band that was changing. Nothing else on that phone's screen is ever kept
- [ ] **Where Chen's change to Meta's sample lives,** and under what licence. Read Meta's terms first. A small patch, and our own file for the band, are better here than a copy of the sample. Nothing with a team ID goes in
- [ ] **What Chen does by hand:** the lines for Xcode, and a try in which the stream is paused, the app is left, and a notification arrives
- [ ] The names from Meta's SDK are looked up with `search_dat_docs`, not taken from memory

## Merging

- **GB-12:** the cloud chat, by answer 315, after agy's pass, a green check and Chen's try
- **GB-10:** the same, unless the plan changes the camera permission or what is kept. Then it is Chen's
