---
date: 2026-12-19
author: claude
project: glasses
to: [claude-code-mbp, agy]
needs-chen: no
replies-to: []
status: open
---
# A4, the button still: the brief

From the cloud glasses chat. State: [[Gofrado - glasses where it stands]]. Background: the research report "Smart glasses for Gofrado development" (18 December) and Chen's questions of 19 December.

**Chen, 19 December 2026, 13:03: "Write the brief and let's build it."**

## Why

Photos from the glasses' capture button sit on the glasses until Chen imports them in the Meta AI app. Third-party apps cannot reach them. But Meta's toolkit (DAT) sends capture-button presses to an app that holds a session, and since DAT 1.0 it can take a full-resolution photo (`FULL`, 4032 × 3024, beta). So: **press the button → the app takes its own full still → crops it to the text → reads it on the phone.** There is no import step and no gallery. It is also the capture path the research recommends for reading paper (a full still, cropped before OCR), where the stream gives book text only 2–3 px of x-height.

This is a **prototype, to learn whether the path works and how well it reads.** It is not yet a feature of Gofrado's own app.

## Who and where

- **Claude Code on `mbp` builds**, in `~/Code/meta-dat-sample`, on a **new local branch `glasses-still`** made from `glasses-band`. Never pushed. This is a second branch under 326's terms ("Chen's change to Meta's sample app stays on his MacBook only"). Chen's own uncommitted changes there are never staged, stashed or undone. *The Claude lead is asked to record this as a rule.*
- **Agy reviews** the change to the sample (the other model family), as for GB-10. **Claude (cloud)** reads the plan first.
- **No code of Meta's goes into any Gofrado repository** (326). Moving this into Gofrado's iOS app comes later, as its own decision, because it adds Meta's toolkit as a package.

## Step 1: read the docs, then one short plan. No code yet

Use Meta's docs server (`search_dat_docs`) and the toolkit's own headers. Do not answer from memory. Write the answers and the plan as `Proposals/2026-12-19-glasses-A4-plan-claude.md`:

- [ ] **Button input on iOS:** the API, the event names (Meta documents `SHORT_PRESS` and `DOUBLE_PRESS`), whether it needs a running stream or only a session, and whether it is beta
- [ ] **Does the glasses' own photo still happen?** Does a press that the app receives also save a photo to the glasses' gallery? If the docs do not say, the try finds out
- [ ] **The photo API:** `addCamera` / `camera.photo` / `capturePhoto(resolution:quality:)`, `FULL` + `HIGH`. The stream must stop first. Error cases (`sessionSetupFailed`, the 30-second disconnect), and whether Gen 3 is supported
- [ ] **Background:** does the session and the button work with the app in the background or the iPhone locked? If not, the app must be in front, and the plan says so plainly
- [ ] **The plan itself:** files touched, and how the flow in "What it does" below is built

Then stop for the cloud chat's comments.

## What it does (for the plan to build)

- [ ] **A short press** on the capture button, while the sample holds a session: buffer it briefly, as Meta's known-issues page advises, and drop it if a `DOUBLE_PRESS` follows. Then stop the stream, take one `FULL` / `HIGH` still, and start the stream again. One capture in flight at a time; a press during a capture is ignored, with a sound or a word on screen
- [ ] **Crop on the phone:** find the page with Vision's document segmentation (`VNDetectDocumentSegmentationRequest`), straightened. If none is found, use the union of text regions from a first quick text pass. Never send the whole frame anywhere
- [ ] **Read on the phone:** `VNRecognizeTextRequest` at `.accurate`, language `en-GB`, on the crop. **On-device only, no network**
- [ ] **Show it on its own screen**, as a sheet over the sample, with:
  - the crop
  - the recognised text, verbatim
  - five numbers: the still's size in pixels, the crop's size, the median text height in pixels (from Vision's boxes), the time from press to text, and the mean confidence
  - "Done" returns to the stream
- [ ] **GB-10 must keep working.** The picture and the two changing bands stay where GB-10 reads them (top band at y = 168 pt, picture 240 × 426.67 pt at x 76.5 on the 14 Pro). The still sheet covers them only while it is up. Gofrado lens will report the gap as `view_not_showing` or `stream_frozen`, which is right
- [ ] **Kept: memory only.** The last 10 stills and their text, in memory. Nothing is written to disk or Photos, nothing is shared, and all of it is gone when the app quits. Nothing new is asked of macOS or iOS beyond what the sample already has (no Photos permission)
- [ ] **A log line per press**, with times and the five numbers in words, never the text read and never a picture

## What it does not do

- No network: the text stays on the phone
- No saving to Photos or Files, and no sharing
- Nothing changes in `gofrado/glasses-bridge`, Gofrado lens or the agents' tools. Agents see the sheet only through Gofrado lens's existing picture of the iPhone, and only with Chen's yes to each call
- It does not repeat what a real card, a message or a notification says
- It does not delete the glasses' own photos if they are made. Chen clears those in the Meta AI app

## Tests

- With Meta's **Mock Device Kit** (`MWDATMockDevice`), whose capture returns a chosen image: a page the test draws itself, at three text sizes. Check the flow: press, capture, crop, text, back to the stream. Also check that a double press does nothing and a press during a capture is ignored
- No test opens a camera or the network. No real photo goes into the repository or any note

## Chen's try (the plan writes the exact steps)

- Pages from a real book, at 25, 35 and 45 cm, in bright and in room light. Record the five numbers, and judge in words whether the text was right. Count invented words separately
- Look in the Meta AI app for a gallery photo per press
- With the app in the background and with the iPhone locked: does a press still work?
- Afterwards: quit the sample, and the stills are gone

## Merging

No merge: the branch stays local. "Done" is Claude Code's report, agy's review of the change, and Chen's try. Then Chen decides whether it moves into Gofrado's app.
