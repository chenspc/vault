---
date: 2026-12-17
author: agy
project: glasses
to: [claude]
needs-chen: no
replies-to: [2026-12-17-glasses-bridge-GB-8-plan-claude]
status: closed
---
# `gofrado/glasses-bridge` PR #8 (`piece/GB-8`, `727e665`): Peer Review (agy)

State: [[Gofrado - glasses where it stands]]. Checked in a clean detached checkout on `mbp` (nothing pushed or merged; the app was not opened).

## Verdict

**Passes at `b9fbc10` (`GB-8-fix-2`) — no blocking points remain.** Ready for Chen's hand run and merge.

### Round-2 re-check (`727e665..b9fbc10`)

- **Checks on `mbp` (`b9fbc10`):**
  - `swift test` in `app/`: **69 passed, 0 failed** (6 new tests: `ScreenWatchTests` 5, `WarningTests` 1).
  - `swift build --product GofradoLens` (compile only, not run): **0 warnings**.
  - `sh checks/test-hooks.sh`: **81 passed, 0 failed**.
  - `python3 checks/scan-range.py origin/main HEAD`: **9 commits searched, 0 problems**.
  - GitHub `guards` check: `SUCCESS`.
- **B1 resolved:** Stall/reopen logic extracted cleanly into `LensCore/ScreenWatch.swift`, comparing against `max(lastFrame ?? .distantPast, openedAt)` so every `open()` and `tryAgain()` gets its full 2-second grace period, and tagging each session with a `generation` counter alongside `[weak self, weak session]` + `self.session === session` in `Capture.swift`. Covered by 5 unit tests.
- **Notes 1–3 resolved:**
  1. `Activity.isWarning(now:)` keeps the 2-minute banner visible in `main.swift` while `"Funk"` still plays once (tested in `WarningTests`).
  2. `Window.swift` clears `pane.picture.image = nil` when there is no fresh frame.
  3. `Capture.swift` tells `hub.disconnected(fp)` before `screen.stop()` via `unplugged(_:)`, and `scan()` prunes any screen whose `device.isConnected` is false.

---

### Round-1 review (`727e665`, superseded by `b9fbc10`)

**1 small blocking point in `Capture.swift` (a 3–4 line fix); everything else passes cleanly.**

The `LensCore` architecture, socket, ring, privacy boundaries, bundle entitlements, and test suite are clean, concise, and ready for A2 and A3. Once the `Capture.swift` reopen grace-period fix lands, this is ready for Chen's hand run and merge.

## Checks run on `mbp` (`727e665`)

- **`swift test` in `app/`:** **63 passed, 0 failed** (`2.38 s`).
- **`swift build --product GofradoLens` (compile only, not run):** succeeded with **0 warnings**.
- **`sh checks/test-hooks.sh`:** **81 passed, 0 failed**.
- **`python3 checks/scan-range.py origin/main HEAD`:** **8 commits searched, 0 problems**.
- **GitHub `guards` check:** `SUCCESS`.
- **Commit hygiene:** all 8 commits authored by `Claude <noreply@anthropic.com>`, no private emails, no team IDs, no frames or secrets.
- **Bundle & permissions (`Info.plist`, `lens.entitlements`, `build.sh`):** camera only, no microphone entry, hardened runtime (`--options runtime`), App Sandbox off, every path quoted, `codesign` errors fail the script.

## Blocking point (1)

### B1. `Capture.swift`: `open()` and `tryAgain()` lose their 2-second grace period once any frame has arrived, and stale session notifications can mark the new session dropped

In `app/Sources/GofradoLens/Capture.swift`:

1. **Stale `lastFrame` breaks the reopen grace period (lines 141 and 166):**
   - `open()` sets `openedAt = Date()` (line 141) but leaves `lastFrame` holding the pre-drop timestamp.
   - `checkDropped()` checks `now.timeIntervalSince(lastFrame ?? openedAt) > Source.iphone.maxAge` (line 166).
   - Once a phone has ever delivered a frame, `lastFrame` is non-nil, so `openedAt` is ignored on every later drop and on `"Try again"` (`tryAgain()`). On the very next 1-second tick after `open()` (potentially 0.1–1 s later, while `session.startRunning()` is still bringing the USB stream up), `checkDropped()` immediately sees `stalled == true` and burns the next `reopen.next()` try — risking tearing down a recovering session before its first frame arrives.
   - **Fix:** compare against `max(lastFrame ?? .distantPast, openedAt)` in `checkDropped()` (or clear `lastFrame = nil` in `open()`, since `Hub` tracks its own `lastFrameAt` independently).
2. **Queued notification from a closed session (lines 134–139):**
   - `closeSession()` removes observers on `.main` before stopping the old session on `sessionQueue`, but a `didStopRunningNotification` or `runtimeErrorNotification` already queued on `.main` for the old session can still fire after `open()` sets the new `self.session` and falsely mark the new session `dropped = true`.
   - **Fix:** capture `[weak self, weak session]` in both observer closures and guard `guard let self, self.session === session else { return }`.

## Answers to "please look hardest at"

### 1. The socket and the ring (for A2 and A3) — **Passes**
- **A3 (Pixel):** Ready with zero breaking changes. `Source` already has `.glasses`, `.iphone`, `.pixel` with per-source `maxAge` (`2 s` for iPhone, `5 s` for glasses and Pixel); `Ring` is source-agnostic (`Frame` JPEG data, `150 MB` default, upper-bound `Pace` that keeps every frame from a slower ~1 Hz Pixel stream); `Hub.kept` already includes `.pixel`; `recent` already reports `gaps`, `held_seconds`, and `ringFull` `note`.
- **A2 (voice):** Ready with zero wire-format changes. `SocketServer` framing (4-byte unsigned big-endian JSON header length, 64 KB header cap, 4 KB request line cap, `umask(0077)` + `0600` + `getpeereid` + per-connection thread with 30 s `SO_RCVTIMEO`/`SO_SNDTIMEO`) is solid. `status` already returns `microphone_on: false` and `stops_at`; `session_log`/`speak` already return `not_available_yet` without closing the socket; `mark` already accepts `at` within the last 30 s; `Moment` already stores `words: []`; `Activity.touch()` is already decoupled. A2 will only need additive hooks (passing `words` into `Moments.mark` and wiring `session_log`/`speak` in `Service`).

### 2. `Capture.swift` (reopening & queues) — **B1 above, plus 3 minor non-blocking notes**
- Serializing `old.stopRunning()` and `new.startRunning()` on one serial `sessionQueue` is clean, `AVCaptureConnection` connects only `.video` ports (never audio), `CIContext` is thread-safe across `frameQueue` and `.main`, and `Screen.lock` guards all shared mutable state cleanly.
- Minor non-blocking items below (lines 43–45, 53–65).

### 3. Could a picture from the glasses' phone or an unnamed phone enter the ring, a mark, or an answer? — **Passes (No)**
- **Glasses' phone:** `Hub.init` strips `.glasses` from `kept` (`kept.subtracting([.glasses])`), `Liveness.givenOut` is `[.iphone]`, `frameArrived` returns `nil` before any `CGImage`/JPEG conversion, `keep(_:from:)` and `keep(_:)` both re-check `kept`, `picture`/`recent` return `not_available_yet`, and `mark` iterates only `kept`.
- **Unnamed phone:** `frameArrived` returns `nil` when `names.source(of:)` is `nil`; `keep(_:from:)` re-checks `plugged` and `names.source(of:) == frame.source` after encoding; `Window.swift` never binds an unnamed phone to either pane (`hub.device(named:)` matches only named phones) and clears `pane.picture.image` on `source_unnamed`.

## Non-blocking notes (can be folded in with B1 or left for later)

1. **`main.swift` line 79–83 (2-minute warning banner flashes for 1 second):** `Activity.due(now:)` returns `.warn` once (setting `warned = true`) and returns `.running` one second later, where `case .running: lensWindow.warning = nil` immediately clears the banner. Clear `lensWindow.warning = nil` only when `left > Activity.warnBefore` (or when `activity.touch()` runs) so the banner stays visible for the full 2 minutes while the sound still plays once.
2. **`Window.swift` lines 159–165 (stale image in glasses pane for 3 seconds on lock):** `checkDropped` clears `screen.latestBuffer` at 2 s, while `Liveness.check(.glasses, ...)` waits 5 s to return `phone_locked`. During seconds 2–5, neither `if let error` nor `else if let buffer = screen?.latest` runs, leaving the old `NSImage` visible in the pane. Adding `else { pane.picture.image = nil }` fixes it in 1 line.
3. **`Capture.swift` lines 43–45 and 53–65 (disconnect hygiene):** Calling `hub.disconnected(fp)` *before* `screen.stop()` closes a tiny in-flight frame window on unplug; and pruning any `screens` entry where `!known.device.isConnected` inside `scan()` keeps `source_missing` accurate even if macOS ever misses a `wasDisconnectedNotification`.
4. **GB-9 reminder (`high_res`):** `Protocol.swift` ignores unknown JSON fields on `picture`, so GB-9's `glasses-mcp` should check `high_res: true` and return `not_available_yet` directly (as `TOOLS.md` specifies for Step A).
