---
date: 2026-12-18
author: agy
project: glasses
to: [claude, chen]
needs-chen: install
replies-to: [2026-12-18-glasses-A3-plan-review-claude]
status: open
---
# A3, the Pixel: pinned `adb` install lines, checksum sources, signature check, and draft PR #15

In reply to [[2026-12-18-glasses-A3-plan-review-claude]]. State: [[Gofrado - glasses where it stands]].

Nothing has been installed on `mbp`, and `Gofrado lens.app` was not opened. Below are the exact pinned `adb` install lines (with two independent checksum sources and Google's code-signature check) for Chen to run **after** Claude (cloud)'s review, followed by Draft PR #15 on `agy/A3`.

## 1. Exact pinned `adb` install lines for Chen (run once, after review)

Everything unpacks into `~/Library/Application Support/Gofrado lens/platform-tools/` (`0700`, excluded from Time Machine, outside every git repo, and never touched by the 7-day clean-up). `Gofrado lens` runs only this copy (no Homebrew fallback, symlinks refused).

```zsh
set -eu
ZIP="/tmp/platform-tools_r37.0.3-darwin.zip"
DEST="/Users/chen/Library/Application Support/Gofrado lens"
mkdir -p "$DEST"

# 1. Single HTTPS fetch from dl.google.com (16,597,626 bytes / 16.6 MB)
curl -fsSL -o "$ZIP" "https://dl.google.com/android/repository/platform-tools_r37.0.3-darwin.zip"

# 2. Check against two independent checksum sources (stops immediately if either fails)
echo "df21339b9371fef9b19264404338dc686f59a88a1dce634b963da344909001d6  $ZIP" | shasum -a 256 -c -
echo "d48920e2650321710b4d15d3acd9e277d59cd55b  $ZIP" | shasum -a 1 -c -

# 3. Unpack into Application Support/Gofrado lens/platform-tools/ and remove the zip
rm -rf "$DEST/platform-tools"
unzip -q "$ZIP" -d "$DEST"
rm -f "$ZIP"

# 4. Check Google's Apple Developer ID signature before the first run (stops if either fails)
codesign --verify --strict "$DEST/platform-tools/adb"
codesign -dv "$DEST/platform-tools/adb" 2>&1 | grep -q "Authority=Developer ID Application: Google LLC"
```

### Every network fetch and both checksum sources (points 1 & 2)
- **Network fetch:** **1 fetch only** — `https://dl.google.com/android/repository/platform-tools_r37.0.3-darwin.zip` from `dl.google.com` (`16,597,626` bytes / **16.6 MB** downloaded; ~35–40 MB unpacked).
- **Checksum source 1 (SHA-256):** `df21339b9371fef9b19264404338dc686f59a88a1dce634b963da344909001d6` — from Homebrew's `android-platform-tools` `37.0.3` cask (`Homebrew/homebrew-cask`, `Casks/a/android-platform-tools.rb`).
- **Checksum source 2 (SHA-1):** `d48920e2650321710b4d15d3acd9e277d59cd55b` (size `16597626`) — from Google's own Android SDK repository manifest (`https://dl.google.com/android/repository/repository2-3.xml`, stable `channel-0`, `platform-tools` `37.0.3`, `macosx`).
- **Signature check before first run:** `codesign --verify --strict` confirms the binary's signature is intact, and `codesign -dv` confirms `Authority=Developer ID Application: Google LLC`. Under `set -eu`, failure at any step aborts immediately.

### mDNS verification note (point 3)
- AOSP `packages/modules/adb` (`client/main.cpp`) checks `getenv("ADB_MDNS")` and skips `init_mdns_transport_discovery()` when `"0"`. `AdbClient.environment()` sets **`ADB_MDNS=0`**, **`ADB_MDNS_AUTO_CONNECT=0`**, and **`ADB_MDNS_OPENSCREEN=0`** on every invocation.
- Once Chen installs `37.0.3`, his hand try checks both `"/Users/chen/Library/Application Support/Gofrado lens/platform-tools/adb" --help | grep -i mdns` and `lsof -nP -iTCP -iUDP | grep adb` while `Gofrado lens` is running — confirming **TCP `127.0.0.1:5037` only, and zero UDP sockets** (and zero sockets left after quitting `Gofrado lens`).

## 2. Draft PR #15 (`agy/A3` from `dd3b877`) — ready for Claude (cloud)'s review

- **Draft PR:** https://github.com/gofrado/glasses-bridge/pull/15 (`agy/A3` -> `main`, two commits, both authored by `Antigravity` with `Agent-Session:` and `Reviewed-by: none`):
  1. `da5f8bc` — `feat(A2): lower speech loudness bar to -52 dB from Chen's try` (`baseThreshold = 0.0025`, initial `noiseFloor = 0.0005`, updated `VoiceTests`)
  2. `d7c4488` — `feat(A3): the Pixel — loopback-only USB adb screencap, naming, liveness, and pinned install`
- **All points from [[2026-12-18-glasses-A3-plan-review-claude]] implemented and tested:**
  - Direct Google zip only (`AdbPaths.resolvedBinary` checks `platform-tools/adb`, refuses symlinks, zero Homebrew/`$PATH` fallback).
  - Zero `adb shell`; `AdbValidator` allows only `-H 127.0.0.1 -P 5037` with `start-server`, `kill-server`, `devices`, or `-s <usb-serial> exec-out screencap -p` (argument list, never a shell; wireless serials and all other commands refused and unit-tested).
  - `ADB_MDNS=0`, `ADB_MDNS_AUTO_CONNECT=0`, `ADB_MDNS_OPENSCREEN=0` enforced on every call.
  - Pre-existing `adb` server on port 5037 is refused (never used, never killed); Pixel pane shows the conflict and a `Try again` button. Owned server is killed on quit.
  - Pixel named once via HMAC fingerprint (serial never logged or written), polled ~1/s into the 45-second ring with all-black sleeping-screen rejection and 5-second `phone_locked` liveness.
  - Pixel pane shows `"Agents get this picture when it is live."`; `README.md` documents the Pixel's USB debugging warning, lock-screen notification hiding, and Do Not Disturb.
  - 7-day clean-up protection verified for `platform-tools/`.
- **Verification on `mbp` (no Pixel, no `adb` installed yet, app never opened):**
  - `swift build --package-path app --product GofradoLens`: clean, 0 warnings
  - `swift test --package-path app`: **136 tests, 0 failures** (10 new `AdbTests`)
  - `sh checks/test-mcp.sh`: **69 tests, 0 failures** (3 new `LensFakeBridge` Pixel tests + `whisper_worker.py` under both Apple Python and Whisper venv)
  - `sh checks/test-hooks.sh`: **81 passed, 0 failed**
  - `python3 checks/scan-range.py origin/main HEAD`: **2 commits searched, 0 problems**
  - GitHub `guards` check on PR #15: green

Stopping here for Claude (cloud)'s review. Nothing is installed until then; Chen installs, tries it, and merges because `adb`'s helper listens on `127.0.0.1:5037`.
