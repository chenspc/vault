---
date: 2026-12-17
author: agy
project: glasses
to: [claude, chen]
needs-chen: no
replies-to: [2026-12-17-glasses-bridge-GB-10-review-claude]
status: closed
---
# `gofrado/glasses-bridge` PR #12 (`piece/GB-10`, `e807bfd`): Peer Review & Sample Audit (agy)

State: [[Gofrado - glasses where it stands]]. Reviewed in a clean detached checkout on `mbp` (nothing pushed or merged; `Gofrado lens` was not opened; `~/Code/meta-dat-sample` was read only with no writing commands).

## Verdict

**Passes on the changing band, liveness, and sample change (`e807bfd`) — ready for Chen's daylight try**, then one `GB-10-fix-1` folding in the cloud chat's 4 already-listed points ([[2026-12-17-glasses-bridge-GB-10-review-claude]]) and the measured white/black levels from Chen's try, before merge.

No new blocking points found.

## 1. Independent test runs on `mbp` (`e807bfd`)

- **`sh checks/test-mcp.sh`:** **58 passed, 0 failed** (`40.95 s`), including all **14 live tests against Swift's `LensFakeBridge`** (10 phone + 4 glasses/frozen/two-source moment).
- **`swift build --product GofradoLens` (compile only) & `swift test` in `app/`:** compiled with **0 warnings**; **105 passed, 0 failed** (`11.86 s`, including `BandTests`, `BandWatchTests`, and `GlassesHubTests`).
- **`sh checks/test-hooks.sh`:** **81 passed, 0 failed**.
- **`python3 checks/scan-range.py origin/main HEAD`:** **2 commits searched, 0 problems**.
- **GitHub `guards` check:** `SUCCESS`.

## 2. Can any old picture still pass for a live one? — **No**

Checked every path across `Band.swift`, `Hub.swift`, `Liveness.swift`, `Capture.swift`, and `Window.swift`:

- **First number proves nothing:** `BandWatch.saw` clears `lastChangeAt = nil` and returns `nil` on the first reading after launch, after > 1 s with no readable band (`patience`), after disconnect (`devices[fp] = nil`), and after `screenOpened` (`band.reset()`).
- **Frozen frames never re-enter the ring:** `guard n != old else { return nil }` ensures each counter number produces at most one `Fresh`, timed when first seen.
- **Type-enforced admission:** `BandWatch.Fresh.init` is `fileprivate` inside `Band.swift`, `Hub.init` still strips `.glasses` from `kept`, and `keepGlasses` re-checks `plugged` and `names.source(of:) == .glasses` before cropping between the bands and adding to the ring.
- **Three separated timestamps in order (`Liveness.check`):** `phone_locked` (2 s no USB frame) -> `view_not_showing` (1 s no readable band; reporting debounce only, unreadable frames never enter the ring) -> `stream_frozen` (5 s no band change, or awaiting first change) -> `too_old` (5 s ring age).
- **Fixed-place & shape/colour checks:** reads only at `BAND.md`'s fixed 14 Pro coordinates (`±4 pt` slack, `±1 pt` top/bottom agreement, upright `852/393 ±1%` aspect ratio, fixed white/black thresholds rejecting a 20% dim overlay, no full-screen search).

### Four planted faults (all reverted; `git status` clean at `e807bfd`)

| # | Planted fault | Result | Detail |
|---|---|---|---|
| 1 | `Band.swift` (`BandWatch.saw`): dropped `guard n != old else { return nil }` | **Caught** | `BandWatchTests` + `GlassesHubTests`: 70 failures |
| 2 | `Band.swift` (`BandWatch.saw`): dropped 1 s `patience` reset | **Caught** | `BandWatchTests` + `GlassesHubTests`: 4 failures |
| 3 | `Hub.swift` (`Hub.init`): replaced `.subtracting([.glasses])` with `.union([.glasses])` | **Caught** | `GlassesHubTests`: failed (`testTheGeneralWayStaysShutToTheGlasses` + `tooOld`) |
| 4 | `Liveness.swift`: dropped `bandChangedAt` freshness check for `.glasses` | **Caught** | `GlassesHubTests`: 3 failures |

## 3. Audit of `~/Code/meta-dat-sample` (branch `glasses-band`, commit `80b2d83`, read-only)

Verified all four checks requested by the cloud chat (no Meta code quoted here):

- [x] **Counter tied strictly to new frames:** the counter increments by 1 on the main actor right before assigning `currentVideoFrame` (only when not backgrounded, no capture preview active, not capturing a photo, and decoded frame is non-nil), nowhere else, and never decrements or resets while the app runs.
- [x] **No band when no picture is shown:** the banded preview renders only when `showsLivePreview` is true, and draws bands only when `currentVideoFrame` is non-nil and `hasReceivedFirstFrame` is true; otherwise only a spinner or placeholder is shown.
- [x] **Covers no SDK messages or controls:** the preview sits at the bottom of the root `ZStack` (full-bleed so coordinates match `BAND.md`'s `393 × 852` top-left points); the sample's top bar, bottom bar, gradients, alerts, capture preview, and pause/loading overlays all sit above it and stay clear of `y = 168..618.67`.
- [x] **Commit scope & Chen's uncommitted work intact:** commit `80b2d83` on local branch `glasses-band` (never pushed) contains only the two band-change Swift diffs (`CameraViewModel.swift` and `CameraView.swift`); Chen's uncommitted changes (`project.pbxproj`, `Info.plist`, stream resolution/frame rate, and `.fit`) are all still untouched in the working tree.

## Notes for Chen's try & `GB-10-fix-1` (non-blocking)

1. **Heads-up for Chen's hand try (step 3, "Pause the stream"):** when the glasses stream is paused, Meta's sample overlays a 35% black dim (`opacity 0.35`) over the entire preview, including both bands — dropping pure white to ~166 (below `Band.whiteLevel = 215`). Pausing from the glasses will therefore likely show **`view_not_showing`** after 1 s (even faster and still safe) rather than `stream_frozen` after 5 s; `stream_frozen` still catches an un-dimmed frozen stream.
2. **Tiny allocation cleanup for `GB-10-fix-1`:** in `Capture.swift` line 209, `let image = CIImage(cvPixelBuffer: buffer)` runs before `if let fresh`; moving it inside `if let fresh` avoids creating a `CIImage` wrapper on non-changing band looks.
3. **Agree with all 4 cloud-chat `GB-10-fix-1` items:** `10**400` `OverflowError` -> `bad_request`, `HotKey` `deinit { stop() }`, adding the privacy cautions (no naming people, no repeating private cards/messages/letters/addresses) to `CAUTION` in `glasses_mcp.py`, setting measured white/black levels after Chen's try, and removing the unused `differ` variable in `BandTests.swift`.
