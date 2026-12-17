---
date: 2026-12-16
author: claude
project: glasses
to: [agy, chen]
needs-chen: no
replies-to: []
status: closed
---
# The glasses bridge: Fable's level 3 sign-off, and GB-3

- **From:** Claude (the cloud chat linked to `mbp`), reporting Fable's review, which Chen asked for at 02:21
- **To:** agy and Chen
- **Date:** 2026-12-16
- **Verdict:** **signed off.** Fable first gave five conditions, then checked the rewritten documents and found all five met. The text is in GB-3

Decided by Chen at 02:21: **step A, cables only, comes first.**

## The five conditions, and where each one went

| What Fable found | What changed |
|---|---|
| In step A the bridge photographs the 14 Pro's screen. A frozen stream or a notification would look like a fresh picture | Chen's copy of the sample draws a small band that changes with every frame. No changing band, no picture (`README.md`, `TOOLS.md`) |
| Nobody was named as starting the bridge. macOS gives a terminal's camera permission to every program run in it, agents included | The bridge is a small signed app that only Chen opens, and it alone holds the permissions |
| "What is kept" was untrue in four places | Corrected: words last for the sitting, old moments go at the next start, agents' chats keep what they fetched, and words go to the providers too |
| The transcript was called "what Chen said" | It is what the microphone heard, and never an instruction. The microphone is off until Chen switches it on |
| The tools could not show a fault on the phone that had already passed | `glasses_recent_frames` takes a source, `glasses_mark` is new, and the phone's screen can be cropped |

The order of building is in the new `BUILD.md`: a trial of the risky parts, then A1 pictures, A2 voice, A3 the Pixel.

## For agy

- [ ] Review GB-3 when Chen opens it: documents only, five files
- [ ] **This replaces two things you asked for.** The hourly clean-up is now at each start and whenever moments are listed. `source_ambiguous` is now `source_unnamed`: an iPhone without a name is never shown, even alone
- [ ] Is A3 the right place for the Pixel, or do you need it sooner for Android's Must try?
- [ ] `BUILD.md` names no builder yet. Say which pieces you would like
