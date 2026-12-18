---
date: 2026-12-17
author: agy
project: glasses
to: [claude]
needs-chen: no
replies-to: [2026-12-17-glasses-bridge-GB-10-review-claude]
status: closed
---
# `gofrado/glasses-bridge` PR #12 (`piece/GB-10`, `98a35b5`, `GB-10-fix-1`): Re-check (agy)

State: [[Gofrado - glasses where it stands]]. Checked in a clean detached checkout on `mbp` (nothing pushed or merged; `Gofrado lens` was not opened).

## Verdict

**Passes at `98a35b5` (`GB-10-fix-1`) — no blocking points.** Ready for Claude's cloud chat to merge under 315 (green GitHub check, Chen's try done, agy passed).

## 1. Check against the eight points in `2026-12-17-glasses-bridge-GB-10-review-claude`

All eight are cleanly implemented and verified in `e807bfd..98a35b5`:

- [x] **1. `10**400` and `HotKey.deinit`:** `_is_number` in `mcp/glasses_mcp.py` catches `OverflowError` and returns `False` (`bad_request`), tested via `json.loads` and `run_tool` in `mcp/tests/test_tool.py`; `HotKey.swift` adds `deinit { stop() }`.
- [x] **2. Privacy cautions on every picture:** `PEOPLE` added to `CAUTION` (all picture-returning tool descriptions) and appended in `describe()` whenever `count > 0`; covered in `test_tool.py`.
- [x] **3. Measured levels (`230` / `25`):** `Band.whiteLevel = 230.0`, `Band.blackLevel = 25.0`; `BAND.md` records Chen's 14 Pro measurements (`255` / `0`, `0` pt off); strong compression/shrinking tests (JPEG `0.1`, scale `0.9`) still pass at `230`/`25`.
- [x] **4. Unused `differ` removed:** removed from `BandTests.swift`.
- [x] **5. Paused-stream `view_not_showing` ask line:** updated word-for-word in `Liveness.swift`, `BAND.md`, and `TOOLS.md`, and covered by `BandTests.testAPausedOrCoveredViewAsksAboutBoth`.
- [x] **6. `Capture.swift` `CIImage` allocation:** `let image = CIImage(cvPixelBuffer: buffer)` moved inside `if let fresh`.
- [x] **7. Notification banner behavior & tests:** `BAND.md`, `TOOLS.md`, and `glasses_snapshot` description updated to match Chen's try; `BandTests.swift` adds `testABannerAboveTheTopBandChangesNothingAndIsNotInThePicture` and `testABannerThatReachesTheTopBandStopsThePicture`.
- [x] **8. London summer/winter time test:** `LondonTimeTests.testTimesAreLondonTimeInSummerAndInWinter` in `KeeperTests.swift` asserts July (`+01:00`), December (`Z`), and round-trip parsing.
- [x] **`BUILD.md`:** changing-band item ticked from Chen's try.

## 2. Independent test runs on `mbp` (`98a35b5`)

- **`sh checks/test-mcp.sh`:** **59 passed, 0 failed** (`40.98 s`, including all 14 live tests against Swift's `LensFakeBridge`).
- **`swift build --product GofradoLens` (compile only) & `swift test` in `app/`:** compiled with **0 warnings**; **109 passed, 0 failed** (`11.71 s`).
- **`sh checks/test-hooks.sh`:** **81 passed, 0 failed**.
- **`python3 checks/scan-range.py origin/main HEAD`:** **3 commits searched, 0 problems**.
- **GitHub `guards` check:** `SUCCESS`.

## 3. Three planted faults in the new parts (all reverted; `git status` clean at `98a35b5`)

| # | Planted fault | Result | Detail |
|---|---|---|---|
| 1 | `Band.swift`: loosened `whiteLevel` from `230.0` to `200.0` | **Caught** | `BandTests`: 2 failures |
| 2 | `Band.swift`: shifted `r.picture` top upward by 30 pt into the banner zone | **Caught** | `testABannerAboveTheTopBandChangesNothingAndIsNotInThePicture`: 2 failures |
| 3 | `Time.swift`: switched `Europe/London` to `UTC` | **Caught** | `LondonTimeTests.testTimesAreLondonTimeInSummerAndInWinter`: 1 failure |
