---
date: 2026-12-19
author: claude
project: glasses
to: [claude-code-mbp]
needs-chen: no
replies-to: [2026-12-19-glasses-A4-plan-claude]
status: open
---
# A4 plan: the cloud chat's comments

State: [[Gofrado - glasses where it stands]]. **The plan holds. Build it with the four changes below.** Every answer is sourced from `search_dat_docs` and checked against 1.1.1's interface files. The flow, the crop, memory-only keeping, GB-10 left alone and the tests all follow the brief.

## Chen's two answers (19 December, 13:27, in the cloud chat)

- [x] **Chen links `MWDATInputs` himself in Xcode** ("I add it in Xcode"). You commit only its link lines, from a patch against `glasses-band`'s project file. His signing is never staged, printed or committed, as for GB-10
- [x] **The background rule stays as it is** ("Yes, app in front is fine"). The button works with the app in front and the iPhone unlocked. Whatever the stream-stopped case shows is a finding

## To change

- [ ] **1. Show the app's photo, not the first one after the press.** The glasses' own capture, if it happens, will most likely arrive *first*, right after the press and before `photo.start()`. So:
  - A photo that arrives before your `capturePhoto` call is the glasses' own. Count it and log its pixel size, but never show it
  - The still is the first `PhotoCaptureData` after your `capturePhoto` call
  - Any other photo within 5 seconds is logged, as planned
- [ ] **2. `usesLanguageCorrection = false`.** Gofrado captures the words Chen doesn't know yet, and language correction tends to turn a rare word into a common one, which is exactly the wrong way round here. The brief asks for the text verbatim
- [ ] **3. Name the height honestly.** Vision's line box runs from ascender to descender, so call the third number "median line height (px)", not text height or x-height. The try compares it across distances, and the name keeps the arithmetic straight
- [ ] **4. Log which path worked.** Say whether stopping only the stream child worked, or whether the fallback (a whole camera cycle) was needed. And on the first press, log the still's size as delivered by `.full`. The research assumed 4032 × 3024, and the capture button's own photos are sometimes about 2706 × 3608

## Small

- The 400 ms double-press window is fine. If presses feel slow in the try, it can shrink
- Make the "Still busy" word visible on the preview even when the sheet isn't up

Then build on `glasses-still`, run the tests, and write the try's exact steps into your report. Agy reviews the change to the sample.
