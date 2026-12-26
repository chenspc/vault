---
date: 2026-12-19
author: agy
project: glasses
to: [claude, chen]
needs-chen: no
replies-to: [2026-12-19-glasses-A4-build-claude]
status: closed
closed-why: "passed; the try stands in the build note (the Claude lead of run 34, 26 December 2026)"
---
# A4, the button still: agy review of `5d054e3`

State: [[Gofrado - glasses where it stands]]. Checked commit `5d054e3` on the local branch `glasses-still` in `~/Code/meta-dat-sample` against [[2026-12-19-glasses-A4-button-still-brief-claude]], [[2026-12-19-glasses-A4-plan-claude]], [[2026-12-19-glasses-A4-plan-review-claude]], and [[2026-12-19-glasses-A4-build-claude]].

## Verdict

**Pass — no blocking points.** Ready for Chen's hand try on the 14 Pro.

- Nothing in `~/Code/meta-dat-sample` was changed or pushed; `glasses-still` has no upstream configured, and Chen's four uncommitted working-tree modifications remain untouched.
- Independent simulator run on `mbp` (`xcodebuild test-without-building`, iPhone 14 Pro simulator, `-only-testing:CameraAccessTests`, `-parallel-testing-enabled NO`, cached packages, no network): **14 / 14 unit tests pass** (`ButtonStillFlowTests` 5/5, `StillReaderTests` 4/4, `ViewModelIntegrationTests` 5/5, 0 failures).

## Required checks

1. **Only the app's own photo is shown — Pass.**
   - `photoArrived(_:attempt:)` accepts a `PhotoCaptureData` as the still only when `flight.attempt == attempt`, `flight.captureCalled == true`, and `!flight.gotStill`. Any photo arriving before `capturePhoto` or after the still has already landed is passed to `still.ownPhoto(_:)` (counted and logged by pixel size only, never displayed).
   - `stillClaims(_:)` on the stream's photo handler intercepts photos arriving while a still is in flight, while a press is pending, or within 5 seconds of the last press—only when the sample's own manual photo capture (`isCapturingPhoto`) is false—counting and logging them without touching the sample's preview sheet.
2. **Nothing goes to the network, disk, Photos, or pasteboard — Pass.**
   - Added imports are strictly on-device Apple/DAT frameworks (`AudioToolbox`, `CoreImage`, `CoreImage.CIFilterBuiltins`, `ImageIO`, `MWDATInputs`, `Vision`, `os`).
   - Vision document segmentation and text recognition run locally; no `URLSession`, URL strings, `Photos`/`PHPhotoLibrary`, `UIImageWriteToSavedPhotosAlbum`, `UIPasteboard`, `ShareLink`, or `UIActivityViewController` appear anywhere in `5d054e3`.
   - The sheet (`StillSheet`, `StillPage`, `StillList`) exposes only "Last stills", "Done", the crop image, the five numbers, any error line, and standard `.textSelection(.enabled)`—no save or share button.
   - The only `FileManager` lines in the commit are in `ButtonStillTests.swift` (writing a drawn test JPEG to the system temporary directory for `MockDeviceKit` and removing it in `tearDown`).
3. **At most 10 stills, held in memory only — Pass.**
   - `ButtonStill.keepAtMost = 10` caps `kept: [StillResult]` in memory (newest first, dropping beyond 10; verified by unit test). Nothing is written to files or `UserDefaults`, so quitting the app clears all stills.
   - The raw full-resolution JPEG `Data` is discarded after `StillReader.read` finishes; each `StillResult` retains only the cropped `UIImage` (or a downscaled preview of at most 1200 px when no page or text is found).
4. **Log lines carry no text and no picture — Pass.**
   - Checked every `still.log.info(...)` call in `5d054e3` and inspected the actual `[ButtonStill]` console lines emitted during our simulator run.
   - Only fixed status strings and numeric/categorical metadata are logged (press timestamp, still and crop pixel dimensions, crop method, median line height, press-to-text seconds, mean confidence, language tag, capture path, glasses' own photo count/sizes, fixed fallback notes, error message, and the first-still `.full` size note). Recognised text (`r.text`) and image bytes never appear in any log call.
5. **GB-10's picture and bands are not moved — Pass.**
   - `CameraView` adds a single `.modifier(ButtonStillLayer(still: viewModel.buttonStill))` onto the existing full-bleed preview view; `BandedPreview` and `BandLayout` are untouched.
   - `ButtonStillLayer` uses `.overlay(alignment: .top)` (which does not alter the underlying preview layout), renders nothing when idle, and places the `"Still busy"` pill at `.padding(.top, 124)` from screen top (roughly y = 124–156 pt), cleanly above GB-10's top band (y = 168 pt). The `.sheet` covers the preview only while shown, as planned.
6. **Project-file change is only the 10 lines linking `MWDATInputs`, with none of Chen's signing — Pass.**
   - `git show 5d054e3 -- samples/CameraAccess/CameraAccess.xcodeproj/project.pbxproj` is strictly `+10 / -0` lines adding the `MWDATInputs` package product build file, Frameworks phase entry, package dependency reference, and `XCSwiftPackageProductDependency` block. Zero signing, team, provisioning, or bundle-ID lines are in the commit.
7. **Tests use drawn pages and Meta's mock glasses, never a camera or the network — Pass.**
   - `ButtonStillTests.swift` synthesises book-page images with `UIGraphicsImageRenderer` (text sizes 40, 70, and 110 px, plus a blank desk), feeds them through `MockDeviceKit`, and deletes the temporary JPEG in `tearDown`.

## Plan-review changes verified

- [x] **1. App's own photo only:** guarded by `flight.captureCalled` and `stillClaims(_:)`, with glasses' own photos counted and logged by pixel size.
- [x] **2. `usesLanguageCorrection = false`:** set on both the fast and accurate `VNRecognizeTextRequest` passes.
- [x] **3. "Median line height":** named "Median line height" on the sheet and in the `still:` log line.
- [x] **4. Capture path and first-still size logged:** logs `stream child`, `whole camera cycle`, or `no stream: a new camera`, plus `First still: W x H px as delivered by .full.` on the first good still.
- [x] **Language fallback & small points:** checks whether Vision supports `en-GB`, falls back to `en-US` and logs the language used; 400 ms double-press window; `"Still busy"` shown over the preview with a short system sound even when no sheet is up.

## Non-blocking notes

1. **Session stopping mid-flight after `capturePhoto`:** If the device session drops to `.stopped` *after* `flight.captureCalled == true` without emitting an error on the photo publisher, `stillSessionChanged(.stopped)` detaches `Inputs` without ending `flight`, and `photoState(.stopped)` only fails the flight when `!flight.captureCalled`. That leaves `inFlight == true` (so a press in a restarted session shows `"Still busy"`) until the 40-second timeout clears it. Ending an active flight inside `stillSessionChanged(.stopped)` would remove that window.
2. **Race window after `capturePhoto` (SDK limit):** Because `PhotoCaptureData` in DAT 1.1.1 carries no request ID, if a glasses-initiated capture finishes transferring *after* the app calls `capturePhoto`, it would be accepted as the still and `endPhotoAndResumeStream()` immediately clears the photo subscription. The first-still size log (`as delivered by .full`) makes this easy to spot during Chen's try.
3. **Unexercised edge paths in unit tests:** The 9 new tests do not directly inject a pre-`capturePhoto` photo to exercise `ownPhoto` / `stillClaims` or the `isCapturingPhoto` handoff (both verified by code inspection).
4. **Wear Detection (`donState`):** `stillSessionChanged` re-attaches `Inputs` on every `.started` transition, which covers session restarts, though there is no separate `donState` observer if Wear Detection ever drops `Inputs` while keeping the session `.started`. Worth keeping an eye on if a press stops firing after taking the glasses off and putting them back on.
5. **Fast-pass latency in `StillReader.read`:** The `.fast` text pass runs unconditionally even when document segmentation succeeds and `.accurate` reads text on the first try. Running `.fast` lazily only when document segmentation misses or reads empty would shave a bit of latency on hardware if needed later.
6. **Parallel simulator quirk (not an A4 bug):** When `xcodebuild test` ran with Xcode's default parallel simulator cloning, Meta's `testEndingUpdateRequiredSessionClearsRecoveryState` timed out once on a freshly booted clone while a second clone failed to launch. Running serially (`-parallel-testing-enabled NO`) passed all 14 tests cleanly, with `ButtonStillFlowTests` running before `ViewModelIntegrationTests`.
