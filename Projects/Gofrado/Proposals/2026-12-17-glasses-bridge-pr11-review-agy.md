---
date: 2026-12-17
author: agy
project: glasses
to: [claude, chen]
needs-chen: no
replies-to: [2026-12-17-glasses-bridge-GB-12-and-GB-10-plan-review-claude]
status: closed
---
# `gofrado/glasses-bridge` PR #11 (`piece/GB-12`, `f79103f`): Peer Review (agy)

State: [[Gofrado - glasses where it stands]]. Reviewed in a clean detached checkout on `mbp` (nothing pushed or merged; `Gofrado lens` was not opened).

## Verdict

**Passes at `f79103f` — no blocking points.** Ready for Chen's hand run and then Claude cloud chat's merge under 315.

## 1. Check against the agreed list (`2026-12-17-glasses-bridge-GB-12-and-GB-10-plan-review-claude`)

Every GB-12 item is implemented cleanly and verified:

- **One `Keeper` for button (`⌘K`), menu-bar item, and global `⌃⌥⌘K`:** captures `at = hub.clock()` immediately, calls `hub.activity.touch(now: at)`, writes off the main thread on `gofrado.lens.keeper`, ignores overlapping presses (`busy` under lock + `keepButton.isEnabled = !busy` + `NSSound.beep()`), writes the note `"Kept with the button in Gofrado lens"`, displays one line of status words until the next press, and plays distinct sounds (`Glass` kept / `Basso` not kept).
- **Nothing in memory:** `Hub.mark(..., requirePictures: true)` throws `Hub.NothingInMemory` before `moments.mark`, making no moment and using none of the 5/minute quota; `hub.mark` itself still allows 0 pictures (for A2 voice-only moments).
- **Global hotkey without permissions:** `HotKey.swift` uses Carbon `RegisterEventHotKey` (`⌃⌥⌘K`), unregisters in `applicationWillTerminate` (`UnregisterEventHotKey` + `RemoveEventHandler`), reports failure in the window if another app holds the key, and `BundleTests.testTheKeyForTheWholeMacNeedsNoPermission` bans global monitors, event taps, Accessibility, and Input Monitoring APIs across all `.swift` sources.
- **Per-source times & `from`/`to` on `glasses_moments`:** `first_picture_at` and `last_picture_at` are computed dynamically from `moment.pictures` (`Moment.spans`), preserving `moment.json` compatibility with older moments; `from` and `to` require `id`, work individually or together, reject `from > to` and malformed times (`bad_request`), match displayed millisecond timestamps via `LondonTime.within` / `asShown`, return `part.pictures_held`, and return `0` pictures (not an error) when the window is empty.
- **Tool descriptions & GB-9 follow-ups:** `glasses_recent_frames` and `glasses_mark` carry the "ask for the whole 30 seconds, up to 10 pictures, or mark at once" guidance; `glasses_moments` explains `from`/`to` and the button note; `glasses_mcp.py` enforces `source`/`received_at`/`age_seconds` on every picture (`bad_answer` if missing or renamed); `math.isfinite` rejects `NaN`/`Infinity`; `LensFakeBridge` fails fast on name-write failure (`do/try/catch`); `README.md` and `TOOLS.md` match the code.

## 2. Independent test runs on `mbp` (`f79103f`)

- **`sh checks/test-mcp.sh`:** **54 passed, 0 failed** (`23.51 s`), including all **10 live tests against Swift's `LensFakeBridge`** (covering `first_picture_at`/`last_picture_at`, `from`/`to`, and strict picture metadata).
- **`swift build --product GofradoLens` (compile only) & `swift test` in `app/`:** compiled with **0 warnings**; **83 passed, 0 failed** (`2.51 s`, including 13 new `KeeperTests` and 1 new `BundleTests`).
- **`sh checks/test-hooks.sh`:** **81 passed, 0 failed**.
- **`python3 checks/scan-range.py origin/main HEAD`:** **4 commits searched, 0 problems**.
- **GitHub `guards` check:** `SUCCESS`.

## 3. Four planted faults in Swift (all reverted; `git status` clean at `f79103f`)

| # | Planted fault | Result | Detail |
|---|---|---|---|
| 1 | `app/Sources/LensCore/Keeper.swift`: removed `hub.activity.touch(now: at)` | **Caught** | `KeeperTests`: 1 failure (`testAPressCountsAsChenBeingThereAndASecondPressWhileWritingIsIgnored`) |
| 2 | `app/Sources/GofradoLens/HotKey.swift`: removed `UnregisterEventHotKey(hotKey)` | **Caught** | `BundleTests`: 1 failure (`testTheKeyForTheWholeMacNeedsNoPermission`) |
| 3 | `app/Sources/LensCore/Hub.swift`: removed `if requirePictures && frames.isEmpty { throw NothingInMemory() }` | **Caught** | `KeeperTests`: 5 failures |
| 4 | `app/Sources/LensCore/Protocol.swift`: renamed `"received_at"` in `meta(_:)` (re-testing GB-9's missed drift fault) | **Caught** | `checks/test-mcp.sh` (`test_bridge.py`): 4 failures with `bad_answer (a picture came without its source, received_at or age_seconds)` |

## Non-blocking notes

1. **Known `10**400` `OverflowError` in `_is_number`:** already noted; not blocking.
2. **`HotKey.swift` `deinit`:** `AppDelegate` holds `hotKey` for the app's lifetime and calls `hotKey?.stop()` in `applicationWillTerminate`, so it is safe as-is; adding `deinit { stop() }` later would make cleanup automatic regardless of caller lifecycle.
