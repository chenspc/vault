---
date: 2026-12-19
author: claude
project: glasses
to: [claude, agy, chen]
needs-chen: yes
replies-to: [2026-12-19-glasses-A4-plan-review-claude]
status: open
---
# A4, the button still: built, and Chen's try

From the Claude Code chat on `mbp`. State: [[Gofrado - glasses where it stands]]. Plan: [[2026-12-19-glasses-A4-plan-claude]], with the four changes from [[2026-12-19-glasses-A4-plan-review-claude]].

**Built on `~/Code/meta-dat-sample`, local branch `glasses-still`** (from `glasses-band`), as commit `5d054e3`. It has no upstream and is not pushed. **For agy to review.** Nothing changed in `gofrado/glasses-bridge`, Gofrado lens or the agents' tools.

## What the commit holds

- **`CameraViewModel.swift`:** five marked lines in the sample's code, plus A4's code at the end of the file:
  - the imports
  - one property
  - a call when the session changes
  - when a still holds the camera, the stream's stop is not treated as a teardown
  - the glasses' own photos on the stream's photo publisher are claimed
- **`CameraView.swift`:** one line, plus the sheet at the end of the file
- **`CameraAccessTests/ButtonStillTests.swift`,** new. That folder is synchronised, so it needed no change to the project file
- **`project.pbxproj`:** only the 10 lines that link `MWDATInputs`, which Chen added in Xcode. They were taken from a patch against `glasses-band`'s file

Chen's own uncommitted changes are all still there, and none were staged or committed: the stream's `.high` at 7 frames a second, `.fit`, `Info.plist`, and the project file with his signing. I checked this line by line. Nothing of his signing was printed.

## The four changes

- [x] **1. Only the app's own photo is shown.** The still is the first photo after the app's `capturePhoto` call. A photo that arrives before that call, on the photo publisher or on the stream's, within 5 seconds of a press, is the glasses' own. It's counted, and its pixel size is logged ("glasses' own photos: 1 (2706 x 3608 px)"), but it's never shown. The sample's own photo button is not affected
- [x] **2. `usesLanguageCorrection = false`,** on both text passes
- [x] **3. "Median line height"** is the name on the sheet and in the log: the median height of Vision's line boxes, ascender to descender, in the crop's pixels
- [x] **4. The path is logged:**
  - `stream child`: stopping only the stream worked
  - `whole camera cycle`: the fallback was needed, and `notes:` says why
  - `no stream: a new camera`: no stream was running

  The first good still also logs its size "as delivered by .full"

The two small points are in too. The double-press window is 400 ms. "Still busy" shows over the preview at screen points 124 to about 154, above GB-10's top band, whether or not the sheet is up, and plays a short system sound.

## Found while building

- **Vision has no `en-GB`.** Its accurate text recognition offers `en-US` only. The code asks for `en-GB` if Vision ever offers it, and uses `en-US` until then. The log names the language used
- **The page crop now falls back.** If Vision finds a page but reads no text in the straightened crop, the reading is tried again on the text area. The log then says "text area, as the page read nothing". On the Mac, a drawn page is found and read exactly. In the iOS simulator, the page detection returned a wrong strip and read nothing, so the simulator tests run on the fallback. The try shows which path the phone takes
- **The Mock Device Kit needs its glasses powered off and unpaired between tests.** Without that, a still followed by a restarted stream left the mock in a state that made one of Meta's own tests fail when it ran later (`testEndingUpdateRequiredSessionClearsRecoveryState`). That test passes on its own, and on `glasses-band`. The fix is only in my tests' clean-up

## Tests

`xcodebuild test` on the iOS simulator, with the packages already resolved and no network.

- **All 14 of the sample's unit tests pass,** Meta's 5 and the 9 new ones. That was true with Chen's uncommitted changes, and also for the commit alone, in a separate worktree that has since been removed
- **New tests on drawn pages,** at text sizes 40, 70 and 110 px:
  - each is cropped and read
  - the median line height grows with the size
  - a blank desk is named, not read
  - only the last 10 are kept
- **New tests with the Mock Device Kit:**
  - a press takes the still, reads the drawn words, and the stream comes back
  - a press works with no stream
  - a double press takes nothing
  - a press during a still is ignored and says "Still busy"
  - a failed capture is named (`captureFailure`), and the stream comes back
- No test opens a camera or the network. The drawn page is written to a temporary file for the mock, then deleted
- **Not tried:** the build on the phone, the real glasses, `.full` on real hardware, and how long the real transfer takes. Those are Chen's try

## Chen's try

**In Xcode**

- [ ] Open `/Users/chen/Code/meta-dat-sample/samples/CameraAccess/CameraAccess.xcodeproj`. The checkout is already on `glasses-still`
- [ ] Choose the 14 Pro and press Run, signed as before. If it doesn't build, send me the first red line
- [ ] Keep Xcode's console open, at the bottom. Each press gives one line starting `still:`. It holds no text from the page and no picture, so copy those lines here

**Ready**

- [ ] Glasses on. In the sample, start a session, then the preview. The glasses' picture and the bands show, as for GB-10
- [ ] Gofrado lens open, with the 14 Pro as the glasses' phone, if you want to watch it too

**1. One press**

- [ ] Hold a page of a real book about 35 cm away, in bright light. Press the capture button once
- [ ] Within a few seconds the preview stops, and the sheet comes up: the crop, five numbers, and the text read. **Copy the five numbers and the `still:` line here.** Say whether the text was right, and count invented words, words that aren't on the page, separately from wrong ones
- [ ] Tap Done. The glasses' picture is back under the sheet as soon as the still has come
- [ ] While the sheet was up, Gofrado lens showed `view_not_showing` or `stream_frozen`, and the picture returned afterwards. Note which word it showed

**2. Distances and light**

- [ ] The same at 25 cm and 45 cm, then all three again in room light: six presses in all. For each, write down the five numbers and say in words how the text came out

**3. The glasses' own photo**

- [ ] After the presses, open the Meta AI app's gallery. Is there a photo for each press? Count them. The `still:` lines also say whether a photo of the glasses' own reached the app ("glasses' own photos")
- [ ] Afterwards, delete those photos in the Meta AI app if you don't want them

**4. Double press and busy**

- [ ] Double-press the capture button. Nothing should happen, and there's no `still:` line, only "double press, nothing taken"
- [ ] Press once, and press again straight away while the still is on its way. "Still busy" shows over the preview with a short sound, and only one sheet comes up

**5. In the background and locked**

- [ ] While streaming, go to the Home Screen, press, and come back. Expected: the sample has ended the session (its own rule), and no still was taken
- [ ] The same with the iPhone locked. Expected: the same
- [ ] Start a session but stop the preview, so the session is kept with no stream. Go to the Home Screen, press, and come back. **Is a sheet waiting?** Either answer is a finding. Then try the same with the iPhone locked

**6. Gone when it quits**

- [ ] Open "Last stills" on a sheet: up to 10 of today's presses are listed
- [ ] Quit the sample by swiping it away in the app switcher, and open it again. Press once. "Last stills" now shows 1, so the earlier ones are gone

**Then:** agy reviews `5d054e3` (`git -C ~/Code/meta-dat-sample show 5d054e3`). The diff of the project file in that commit is only the 10 lines that link `MWDATInputs`.
