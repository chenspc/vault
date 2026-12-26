---
date: 2026-12-19
author: claude
project: glasses
to: [claude, agy]
needs-chen: no
replies-to: [2026-12-19-glasses-A4-button-still-brief-claude]
status: closed
closed-why: "built (the Claude lead of run 34, 26 December 2026)"
---
# A4, the button still: answers and plan

From the Claude Code chat on `mbp`. State: [[Gofrado - glasses where it stands]]. Brief: [[2026-12-19-glasses-A4-button-still-brief-claude]]. No code yet, and no branch: `glasses-still` is made from `glasses-band` when building starts.

**Sources.** Meta's docs server (`search_dat_docs`) answers for toolkit 1.2. The sample is pinned to **1.1.1** (its `Package.resolved`), so every name below was also checked in 1.1.1's own interface files, in Xcode's copy of the package. All of them are there.

**One thing changes the plan: the sample does not link `MWDATInputs`.** Its app target links only `MWDATCamera` and `MWDATCore`. Adding the button needs one more package product on the target, and that is a change to `project.pbxproj`, which holds Chen's uncommitted signing. See "For Chen" at the end.

## 1. Button input on iOS

- [x] **The API.** `MWDATInputs`: `try session.addInputs(configuration:) -> Inputs?`. Events come from `inputs.events`, an `AsyncStream<InputEvent>`. The button is `.capture(CapturePressType, source: InputSource, timestampMs: Int64)`, with `source == .captureButton`. `CapturePressType` has `.shortPress`, `.hold` and `.doublePress` (`SHORT_PRESS`, `HOLD`, `DOUBLE_PRESS` on Android). Each press is one event, sent when the button is let go
- [x] **Session, not stream.** `addInputs` needs a started `DeviceSession`: it returns nil before that, and throws if Inputs is already attached. It does not need a camera stream. Events come only while Inputs is `.active`. `InputsConfiguration(sources:consumeBack:)` sets which inputs come: this plan asks for `[.captureButton]` only, with `consumeBack: false`, so the touchpad and Back stay with the glasses
- [x] **Beta.** Inputs is beta, marked "dev and beta only", and "its API may change before general availability". Apps that use it can't be published. That's fine for a local prototype
- [x] **Known issue, as the brief says.** A double press arrives as `.shortPress` then `.doublePress`. Meta's advice is to hold a short press briefly, and drop it if a double press follows
- [x] **Another known issue.** If Chen takes the glasses off and puts them on again while Wear Detection is on, inputs stop. The fix is to add the capability again when `donState` says they are worn

## 2. Does the glasses' own photo still happen?

- [ ] **The docs don't say,** so the try finds out. The docs say only that a short press "defaults to capturing a photo". They don't say whether an app that receives the press stops that from happening, or whether the photo also goes to the glasses' gallery
- [x] **One related fact matters for the build.** On iOS, "photos the wearer takes with the shutter button on the glasses arrive on the same publisher as the ones your app requests" (`photo.photoDataPublisher`). Results carry no request id. So one press could bring two photos: the glasses' own and the app's. Or the glasses' own capture could make the app's capture fail with `.busy`. The plan allows for both, below, and the log says which happened

## 3. The photo API

- [x] **Calls in 1.1.1.** `session.addCamera(config:) -> Camera?`. One `Camera` holds two children: `camera.stream` and `camera.photo`. `Photo` has `start()`, `stop()` and `capturePhoto(resolution: PhotoResolution = .medium, quality: PhotoQuality = .medium)`. `PhotoResolution` is `.small`, `.medium`, `.large` or `.full`; `PhotoQuality` is `.low`, `.medium` or `.high`. Its publishers are `statePublisher` (`stopped`, `starting`, `started`, `stopping`), `photoDataPublisher` (`PhotoCaptureData`: `imageData`, `metadata`, `timestamp`), `transferProgressPublisher` and `errorPublisher`
- [x] **The rules.** Register the listeners before `photo.start()`, because no publisher replays its events. Capture on the first `.started` only: it can be published twice. `capturePhoto` in any other state gives `notReady`. **The stream and the photo can't use the camera at once: stop the stream first.** At most one capture in flight. `.full` with `.high` is the slowest path. The docs give 4032 × 3024 for `.full`; the try measures it
- [x] **Errors** (`PhotoError` in 1.1.1): `notReady`, `captureFailure(underlying:)`, `sessionSetupFailed(underlying:)`, `busy`, `serviceUnavailable`, `permissionDenied`, `deviceHealthCritical` and `deviceDisconnected`. iOS never sends `deviceDisconnected`. A disconnect arrives as `captureFailure`, and only after **30 seconds with no bytes**. Starting is the usual failure: `sessionSetupFailed`. Meta's advice is to stop the camera, add a new one, retry once, and only then show an error
- [x] **Gen 3.** The docs name Ray-Ban Meta Gen 1 and Gen 2, plus Optics, Meta glasses, Display, Oakley HSTN and Vanguard. **Gen 3 isn't named.** `DeviceType` has a single `RAYBAN_META`, with no generation, so the try is the only way to tell. Standalone photo capture is beta too, and apps that use it can't be published

## 4. Background and locked

- [x] **The docs say nothing about Inputs or Photo in the background.** For the stream, they say raw frames stop in the background and `hvc1` frames keep coming. Chen's copy already uses `hvc1`
- [x] **The sample decides this, not the toolkit.** On `didEnterBackground`, the sample **ends the whole session if a stream is running** (`handleDidEnterBackground`). Locking the iPhone sends the app to the background too. So **while it streams, the app must be in front and the iPhone unlocked.** A press in the background ends nothing, because the session has already ended. The plan doesn't change this
- [ ] **One case the try can check.** With the stream stopped but the session kept, the sample doesn't end the session in the background, so Inputs may still deliver a press. If it does, the still is taken and shown when Chen comes back to the app. The docs don't say, so this is a finding either way

## 5. The plan

**Files.** The sample's app folder isn't synchronised: each file is listed by name in the project file. So, as in GB-10, all new code goes at the end of the two files GB-10 already changed, marked as ours. There are no new app files.

- `ViewModels/CameraViewModel.swift`: Inputs, the press logic, the still's capture, the crop, the reading, the last 10, and the log
- `Views/CameraView.swift`: the sheet
- `CameraAccessTests/ButtonStillTests.swift`, new: that folder **is** synchronised, so the file needs no change to the project file
- `project.pbxproj`: only the link to `MWDATInputs` (see "For Chen")

**The flow.**

1. **Inputs.** Once the session is `.started`, call `addInputs` with `[.captureButton]` and `consumeBack: false`. Keep the listener tokens and the events task until the session ends. Add Inputs again after a session resume (a beta known issue) and when the glasses are worn again
2. **A press.** On `.shortPress`, start a 400 ms timer. A `.doublePress` before it ends cancels the press. `.hold` is ignored. If a still is in flight, ignore the press, and show "Still busy" on the sheet or a word over the preview, with the system's short sound. The press time is the phone's clock when the event arrives. The glasses' `timestampMs` is their own uptime clock, so it isn't used as a time
3. **The capture.**
   - Note that a still is in flight, so that the sample's stream-stopped observer doesn't tear the camera down for good. Then stop the stream (`camera.stream.stop()`), and on its `.stopped`, call `camera.photo.start()` with the four listeners set up first
   - On the first `.started`, call `capturePhoto(resolution: .full, quality: .high)`
   - If `sessionSetupFailed` comes, or no `.started` within 10 seconds: stop the camera, add a new one, and retry once
   - Every result goes on the screen as a named error: `busy`, `captureFailure` after 30 seconds, `deviceHealthCritical` and so on
   - Then `photo.stop()`, and start the stream again through the sample's own `beginStream`
   - If stopping only the stream child doesn't work on the glasses, the fallback is a whole camera cycle: `camera.stop()`, `addCamera`, the photo, `camera.stop()`, then `beginStream`
4. **Which photo.** The first `PhotoCaptureData` after the press is the still. Any other photo within 5 seconds is counted and logged ("two photos for one press"), but not shown. A `busy` right after a press with no photo yet means the glasses' own capture holds the camera. Then it waits 1 second and retries once, and the log names it
5. **The crop**, with Vision on the phone:
   - First `VNDetectDocumentSegmentationRequest`. If it finds a page, straighten it with `CIPerspectiveCorrection` to its four corners
   - If not, a quick `VNRecognizeTextRequest` (`.fast`) finds the text, and the crop is the union of its boxes plus a margin of 2% of the still's size
   - If no text is found, the sheet says "No page or text found". It shows the still, scaled down, so Chen can see why. It's never sent anywhere
6. **The reading.** `VNRecognizeTextRequest` on the crop, with `recognitionLevel = .accurate`, `recognitionLanguages = ["en-GB"]`, `usesLanguageCorrection = true`. The text is the lines in Vision's reading order, joined with line breaks. It all runs on a background queue, with no network. Vision doesn't use the network for this, and the app asks for nothing new
7. **The five numbers:**
   - the still in pixels, for example 4032 × 3024
   - the crop in pixels
   - the median text height in pixels: the median line-box height times the crop's height
   - press to text, in seconds
   - the mean confidence of the top candidates
8. **The sheet.** A SwiftUI `.sheet` over the sample's screen, with:
   - the crop
   - the five numbers
   - the text, verbatim and selectable, in a scroll view
   - "Done", which closes the sheet

   The stream starts again as soon as the still has arrived, not on "Done", so the preview is back under the sheet. The sheet covers GB-10's bands only while it is up, and Gofrado lens reports `view_not_showing` meanwhile, which is right. A small "Last stills" button on the sheet lists the last 10
9. **Kept, in memory only.** An array of at most 10, holding the crop, the text and the numbers. The oldest goes first. The full still is dropped once the crop is made. Nothing goes to disk, Photos or the pasteboard, and nothing can be shared. Selecting text to copy is the iPhone's own action, and the sheet adds no share button. Everything is gone when the app quits
10. **The log.** One `os.Logger` line per press, at `.info`, under the sample's own subsystem. It carries the times and the five numbers, which photo won, and any error by name. Never the text, never a picture

**GB-10 is unchanged.** The picture and the bands stay where they are. The frame counter only goes up when a frame is shown, so it stops during the still. After the stream returns, the first number proves nothing anyway, as `BAND.md` says.

**Tests** (`ButtonStillTests`, with the Mock Device Kit and `XCTest`, as the sample's own tests do):

- **The pages.** The test draws a page of plain English text at three sizes, on a grey desk, in a CGContext. It writes it to a temporary file, and gives it to `setCapturedPhoto(fileURL:)`. It deletes the file at the end
- **The flow.** A press (`input.capture(pressType: .shortPress)`) leads to a capture, a crop smaller than the still, text containing the drawn words, and the stream running again
- **The other cases:**
  - `.shortPress` then `.doublePress` gives no capture
  - a press during a capture is ignored
  - `simulateCaptureFailure()` gives a named error and the stream running again
  - an 11th still pushes out the 1st
- **The crop and the numbers** are tested without the mock, on the drawn pages directly: the median text height grows with the drawn size
- No test opens a camera or the network

## 6. Chen's try (exact steps follow with the build)

- Pages from a real book, at 25, 35 and 45 cm, in bright light and in room light. Write down the five numbers, and say whether the text was right. Count invented words separately
- After each press, look in the Meta AI app's gallery for a photo of that press
- The app in front and unlocked, which is the case that should work. Then the app in the background and the iPhone locked, first while streaming (the session should end), then with the stream stopped but the session kept
- Afterwards, quit the sample. Opening it again shows no stills

## For Chen

- [ ] **Linking `MWDATInputs`.** I propose that Chen adds it in Xcode: the CameraAccess target, General, Frameworks, +, MWDATInputs. Then, as with GB-10's two Swift files, I commit only the lines that link it, from a patch made against `glasses-band`'s project file. His signing is never staged, printed or committed. The alternative is to leave the link uncommitted in his own changes, but then the branch alone doesn't build
- [ ] **Agreed that the stream-stop rule stays as it is?** That means the button works only with the app in front, plus whatever the stream-stopped case shows
