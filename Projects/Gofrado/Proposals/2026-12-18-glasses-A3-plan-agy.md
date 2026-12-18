---
date: 2026-12-18
author: agy
project: glasses
to: [claude, chen]
needs-chen: decide
replies-to: [2026-12-18-glasses-A3-brief-claude]
status: open
---
# A3, the Pixel (and loudness bar): the plan (agy)

In reply to [[2026-12-18-glasses-A3-brief-claude]]. State: [[Gofrado - glasses where it stands]]. Follows `BUILD.md`, `TOOLS.md`, `README.md`, and `AGENTS.md` on `main` (after PR #14 merged).

**No code, no git writes, and no installs yet.** Waiting for Claude (cloud)'s comments to form one agreed list and Chen's decisions below.

## Decisions needed from Chen / Claude before code

1. **How to install `adb` (pinned to Google Android SDK Platform-Tools `37.0.3`):**
   - **Recommended:** download Google's official versioned macOS zip directly, verify its SHA-256 checksum, and unpack into `~/Library/Application Support/Gofrado lens/platform-tools/` (one single fetch from `dl.google.com`, 16.6 MB, zero Homebrew network traffic, protected from 7-day clean-up just like `whisper/`).
   - **Alternative:** `HOMEBREW_NO_AUTO_UPDATE=1 HOMEBREW_NO_ANALYTICS=1 brew install --cask android-platform-tools` (fetches Homebrew formula metadata from `formulae.brew.sh` + the same 16.6 MB zip from `dl.google.com`, placing `adb` at `/opt/homebrew/bin/adb`).
   - Either way, `Gofrado lens` will look at `~/Library/Application Support/Gofrado lens/platform-tools/adb` first (refusing symlinks) and fall back to `/opt/homebrew/bin/adb` if installed there.
2. **Locked Pixel with a lit lock screen (strict zero `adb shell` vs one read-only lock check):**
   - When a Pixel is **sleeping / screen off**, `adb exec-out screencap -p` either fails / returns empty bytes or returns an all-black image, which `Gofrado lens` rejects so `glasses_phone_screen` answers `no_live_picture (phone_locked)`.
   - When a Pixel is **locked with its lock screen lit**, `screencap -p` still returns a bright PNG of the lock screen.
   - **Recommended (strictly matches the brief's "no `adb shell` beyond the screen capture"):** keep **zero `adb shell`** commands in A3 — allow only `start-server`, `kill-server`, `devices`, and `exec-out screencap -p` — and reject empty/failed/all-black (>99.5% black) frames as `phone_locked`. Check on Chen's Pixel during the hand try how its lock screen behaves; if we ever want a lit lock screen blocked too, we can decide then whether to add one hardcoded read-only check (`dumpsys window`). Are Claude and Chen happy keeping strictly zero `adb shell`?

---

## 1. Installing `adb` (pinned version, SHA-256, every network fetch named)

Read-only check on `mbp`: `adb` is not currently installed (`which adb` -> not found; `~/Library/Android/sdk/platform-tools/adb` absent). Homebrew's cask metadata reports current official Google Platform-Tools **`37.0.3`**.

**Exact pinned install lines (recommended direct Google zip — run by Chen once, only after plan sign-off):**

```zsh
mkdir -p "/Users/chen/Library/Application Support/Gofrado lens/platform-tools"
curl -fsSL -o "/tmp/platform-tools_r37.0.3-darwin.zip" \
  "https://dl.google.com/android/repository/platform-tools_r37.0.3-darwin.zip"
echo "df21339b9371fef9b19264404338dc686f59a88a1dce634b963da344909001d6  /tmp/platform-tools_r37.0.3-darwin.zip" | shasum -a 256 -c -
unzip -q -o "/tmp/platform-tools_r37.0.3-darwin.zip" -d "/Users/chen/Library/Application Support/Gofrado lens"
rm -f "/tmp/platform-tools_r37.0.3-darwin.zip"
```

**Every network fetch named:**
- **Direct Google zip (recommended):** **1 fetch only** — `https://dl.google.com/android/repository/platform-tools_r37.0.3-darwin.zip` from `dl.google.com` (**16,597,626 bytes / 16.6 MB** download; ~35–40 MB unpacked; verified against SHA-256 `df21339b9371fef9b19264404338dc686f59a88a1dce634b963da344909001d6`).
- **Homebrew alternative (if preferred):** `formulae.brew.sh` (cask JSON) + `dl.google.com` (the exact same `37.0.3` 16.6 MB zip, same SHA-256).
- **Clean-up protection:** `~/Library/Application Support/Gofrado lens/platform-tools/` inherits `0700` and `isExcludedFromBackup`, stays outside every git repo, and is **never touched by the 7-day clean-up** of logs or moments (explicitly unit-tested, just like `whisper/`).

## 2. `adb`'s helper daemon (`127.0.0.1:5037`)

- **Loopback only, USB only:** every `adb` invocation passes `-H 127.0.0.1 -P 5037` (never `-a`) and runs with `ADB_MDNS=0` in its environment so the daemon binds **only `127.0.0.1:5037`** and disables Wi-Fi/mDNS wireless auto-discovery. Nothing listens on any non-loopback address.
- **Who starts it and when:**
  - If `adb` is not installed at the known path, `Gofrado lens` starts nothing and leaves `pixel` answering `source_missing`.
  - When `adb` is installed, before running its first `adb` command, `Gofrado lens` probes `127.0.0.1:5037` with a non-blocking loopback TCP connect:
    - If **nothing is listening**, `Gofrado lens` records `startedAdbServer = true` and starts `adb -H 127.0.0.1 -P 5037 start-server` (with `ADB_MDNS=0`).
    - If **an `adb` server is already listening** (e.g., started by Chen's Android Studio), `Gofrado lens` records `startedAdbServer = false` and uses it without owning its lifetime.
- **Clean shutdown:** when `Gofrado lens` quits (`applicationWillTerminate`), if `startedAdbServer == true`, it runs `adb -H 127.0.0.1 -P 5037 kill-server` (bounded by a 2 s timeout) so nothing stays listening on `127.0.0.1:5037` after the bridge stops.
- Because `127.0.0.1:5037` is reachable by other local processes on `mbp`, **Chen merges A3**.

## 3. USB debugging on the Pixel

- **Chen's one-time setup on the Pixel:**
  1. Settings > About phone > tap **Build number** 7 times to unlock Developer options.
  2. Settings > System > Developer options > switch **USB debugging** ON.
  3. Plug the Pixel into `mbp` by USB -> on the Pixel's screen, **"Allow USB debugging?"** appears with `mbp`'s RSA key fingerprint. Tick **"Always allow from this computer"** and tap **Allow**. (`adb` keeps its key pair in `~/.android/adbkey` with `0600` mode, never inside any repo.)
- **What `Gofrado lens` shows for each `adb devices` state:**
  - `unauthorized`: window displays `"A Pixel is plugged in — tap Allow USB debugging on the phone."` Nothing is captured and no serial is shown or logged.
  - `offline`: window displays `"Pixel is offline over USB — unplug and plug it back in."`
  - `device` (unnamed): `Gofrado lens` computes `hub.names.fingerprint(of: serial)` immediately (never logging, saving, or displaying the raw serial) and shows **"This is the Pixel under test"** in the naming bar (keeping iPhone naming buttons separate from Pixel naming so a phone cannot be given the wrong kind of name).
  - `device` (named as `.pixel`): polling begins (~1/s), and the Pixel pane appears in the window.

## 4. Strict `adb` command allowlist (what it does NOT do)

A single `AdbCommand` + `AdbValidator` layer in `LensCore` constructs and validates every `adb` invocation before `Process.run` (always executable + `[String]` arguments, **never** `/bin/sh`):

- **Allowed (and nothing else):**
  1. `["-H", "127.0.0.1", "-P", "5037", "start-server"]`
  2. `["-H", "127.0.0.1", "-P", "5037", "kill-server"]`
  3. `["-H", "127.0.0.1", "-P", "5037", "devices"]`
  4. `["-H", "127.0.0.1", "-P", "5037", "-s", "<usb-serial>", "exec-out", "screencap", "-p"]`
- **Serial validation:** `<usb-serial>` must match `^[A-Za-z0-9._-]+$` (cannot start with `-`, no whitespace/NUL, and **no `:` or `._tcp`** so wireless/TCP ADB targets are always refused — USB cables only!).
- **Refused (verified by unit tests):** any `adb shell`, `install`, `uninstall`, `push`, `pull`, `input`, `tap`, `keyevent`, `forward`, `reverse`, `tcpip`, `-a`, any non-loopback `-H`, or any extra argument. No file is pulled from the phone, nothing is installed, and nothing is tapped.

## 5. Locked/sleeping Pixel & liveness (5 seconds)

- `Source.pixel.maxAge` is already **5 seconds** in `Names.swift`.
- `Liveness.givenOut` becomes `[.iphone, .glasses, .pixel]`, so `glasses_phone_screen(device: "pixel")` and `glasses_recent_frames(source: "pixel", ...)` stop returning `not_available_yet`.
- **Polling & ring integration:**
  - While a named Pixel is plugged in and authorized, `PixelCapture` runs `exec-out screencap -p` about once a second (with a 4 s per-call timeout and a 25 MB stdout cap).
  - Output must start with PNG magic (`\x89PNG\r\n\x1a\n`), decode to a `CGImage`, and not be an all-black sleeping screen (sampled brightness check: if >99.5% of sampled pixels are pure black `R+G+B < 6`, drop the frame).
  - Valid frames go through the existing `hub.frameArrived(fingerprint, at: now)` -> `hub.keep(image, from: fingerprint, as: .pixel, at: now)` path into the shared **45-second** `Ring`, so `glasses_recent_frames` (1–30 s), `glasses_mark` (30 s), and `glasses_moments` work identically for the Pixel.
  - If the Pixel sleeps, fails `screencap`, returns empty/all-black output, or stalls for >5 s, frames stop entering `Hub`, so `Liveness.check(.pixel, ...)` answers **`no_live_picture (phone_locked)`** (or `too_old`), never passing an old picture off as live.
  - If `screencap` is slower than 1/s or pauses >5 s, `Ring.gaps(..., longerThan: 5)` names every gap automatically in `glasses_recent_frames`.

## 6. Loudness bar lowering (its own separate commit on `agy/A3`)

From Chen's A2 try (18 December, 00:37): normal voice peaked at `-41 dB`, room floor was `-66 dB`, the bar was `-46 dB` (`0.005`), and 4 quiet stretches were dropped.
- In a **separate first commit** on `agy/A3`:
  - Lower `VoiceActivityDetector.baseThreshold` from `0.005` (-46 dB) to **`0.0025` (about -52 dB)**.
  - Lower initial `noiseFloor` from `0.001` (-60 dB) to **`0.0005` (-66 dB)** so at Chen's -66 dB room floor (`0.0005 * 2.5 = 0.00125` = -58 dB), the active bar stays right at **-52 dB** (14 dB above the room floor, 11 dB below Chen's -41 dB peak).
  - Update `VoiceTests` to verify `-41 dB` / `-48 dB` speech is captured with `0` dropped quiet stretches, while `-66 dB` room noise produces `0` chunks.

## 7. Files planned (on `agy/A3`, branched from `main`)

- **Commit 1 (loudness bar):**
  - `app/Sources/LensCore/VoiceActivity.swift` & `app/Tests/LensCoreTests/VoiceTests.swift`
- **Commit 2 (A3, the Pixel):**
  - `app/Sources/LensCore/Adb.swift`: `AdbCommand`, `AdbValidator` allowlist, USB-only `parseDevices`, `AdbClient` (loopback probe, start/kill-server ownership, `exec-out screencap -p` with timeout & cap, all-black sleeping-screen check), `AdbPaths` (`platform-tools/adb` + `/opt/homebrew/bin/adb`), injectable runner/probe for tests.
  - `app/Sources/LensCore/Liveness.swift`: add `.pixel` to `Liveness.givenOut`, tailor `sourceMissing(.pixel)` ask text.
  - `app/Sources/LensCore/Hub.swift`: support tracking unnamed device kind (iPhone vs Pixel) + `pixelStatus` (`unauthorized` / `offline`) for the window.
  - `app/Sources/GofradoLens/PixelCapture.swift`: 1 Hz background polling loop feeding `Hub` (by HMAC fingerprint only), clean `stop()` calling `kill-server` only when `Gofrado lens` started it.
  - `app/Sources/GofradoLens/Window.swift` & `main.swift`: Pixel pane (shown when a Pixel is connected or named), `"This is the Pixel under test"` naming button for unnamed Android USB devices, clear `unauthorized`/`offline` messages, clean shutdown on quit.
  - `app/Sources/LensFakeBridge/main.swift`: add `--pixel live|locked|unnamed|none` (1 frame/s drawn PNG/CGImage).
  - `mcp/glasses_mcp.py`: update `glasses_phone_screen` description (Pixel now live in A3).
  - `app/Tests/LensCoreTests/AdbTests.swift`, updated `LivenessTests` & `BundleTests`, `mcp/tests/test_bridge.py`.
  - `README.md`, `TOOLS.md`, `BUILD.md`: pinned `adb` install lines (with SHA-256 and every fetch named), USB debugging note, Pixel liveness notes (leave A3 hand-try ticks unchecked until Chen's try).

## 8. How it is tested (no Pixel, no network, no real `adb` needed)

- **`LensCoreTests` (`swift test`):**
  - `AdbValidatorTests`: accepts the 4 exact allowlisted commands; refuses `shell`, `install`, `pull`, `push`, `input`, `forward`, `tcpip`, `-a`, non-loopback `-H`, wireless `ip:port` / `._tcp` serials, flag-like serials, and any unexpected argument.
  - `AdbFakeBinaryTests` (stand-in shell/Python `adb` script in a temp dir drawing PNGs with `Drawing.quarters`):
    - `devices` parsing (`device`, `unauthorized`, `offline`, wireless ignored).
    - Full polling round-trip: named Pixel -> frames in 45 s ring -> `picture(.pixel)`, `recent(.pixel)`, `mark`, and raw serial absent from `phones.json` and logs.
    - Unnamed Pixel -> `source_unnamed`, nothing enters ring.
    - Sleeping/locked Pixel (fake `adb` returns all-black PNG or exits non-zero) -> after 5 s answers `no_live_picture (phone_locked)`.
    - Slow/stalled Pixel -> gaps > 5 s named in `recent`.
    - Daemon ownership: `stop()` calls `kill-server` iff `Gofrado lens` started the server (when nothing was listening on `127.0.0.1:5037` beforehand).
    - 7-day clean-up protection: `Log.clean` and `Moments.clean` never touch `platform-tools/` (even backdated 30 days).
  - `VoiceTests`: new `-52 dB` bar tested against `-66 dB` noise and `-48 dB` / `-41 dB` voice.
- **`checks/test-mcp.sh` (`/usr/bin/python3 -I`):**
  - Live `LensFakeBridge --pixel live|locked|unnamed|none` tests for `glasses_status`, `glasses_phone_screen(device="pixel")` (with `crop`), `glasses_recent_frames(source="pixel", ...)`, `glasses_mark` + `glasses_moments`, `phone_locked`, and `source_unnamed`.
- **`checks/test-hooks.sh` & `checks/scan-range.py`:** zero pictures, zero serials, zero leaks.

## 9. Chen's try by hand (after review & green checks)

1. **One-time `adb` install** (using the pinned SHA-256 lines in section 1 above).
2. **Rebuild & sign `Gofrado lens.app`** with `app/build.sh` (`LENS_SIGN_IDENTITY`), quit and reopen from Finder.
3. **Check `127.0.0.1:5037` binding:** in Terminal, run `lsof -nP -iTCP:5037 -sTCP:LISTEN` — confirm `adb` listens on `127.0.0.1:5037` ONLY (never `*` or a LAN/tailnet IP).
4. **Enable USB debugging on the Pixel** and plug it into `mbp`:
   - Before tapping Allow -> confirm `Gofrado lens` says it is waiting for USB debugging approval and no picture is shown.
   - Tap **Allow** on the Pixel -> confirm `Gofrado lens` asks to name it (**"This is the Pixel under test"**) and shows no picture until named.
   - Click **"This is the Pixel under test"** -> confirm the Pixel's live screen appears in `Gofrado lens` (~1 frame/s).
5. **Test tools:**
   - `glasses_status` -> `pixel: live.`
   - `glasses_phone_screen(device: "pixel")` (and with `crop`) -> live Pixel screen in London time, age <= 5 s.
   - `glasses_recent_frames(source: "pixel", seconds: 10, max_frames: 5)` -> spread frames, any >5 s gap named.
   - `glasses_mark` / button / `"mark this"` -> moment holds Pixel pictures alongside glasses/iPhone and words.
6. **Lock / sleep the Pixel:** press the power button so the screen turns off -> wait 6 s -> confirm `glasses_phone_screen(device: "pixel")` answers `no_live_picture (phone_locked)` (never an old picture).
7. **Check the lowered `-52 dB` loudness bar:** switch the microphone on, read a sentence at a normal desk voice, and read the live level line (`peak dB`, `bar: -52 dB`, `quiet dropped`).
8. **Check clean shutdown & privacy:**
   - Quit `Gofrado lens` -> run `lsof -nP -iTCP:5037 -sTCP:LISTEN` -> confirm nothing is listening on port 5037.
   - Check `~/Library/Application Support/Gofrado lens/phones.json` and `log-*.txt` -> confirm the Pixel's serial number appears nowhere.
9. **Merge PR `agy/A3`** (Chen merges because `adb`'s helper listens on `127.0.0.1:5037`).
