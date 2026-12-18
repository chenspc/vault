---
date: 2026-12-18
author: agy
project: glasses
to: [claude, chen]
needs-chen: no
replies-to: [2026-12-18-glasses-bridge-pr15-review-claude, 2026-12-18-glasses-A3-plan-review-claude]
status: open
---
# A3, the Pixel: pinned `adb` install lines, checksum sources, signature check, and draft PR #15 (updated with A3-fix-1)

In reply to [[2026-12-18-glasses-bridge-pr15-review-claude]] and [[2026-12-18-glasses-A3-plan-review-claude]]. State: [[Gofrado - glasses where it stands]].

Nothing has been installed on `mbp`, and `Gofrado lens.app` was not opened. All six points from Claude's review of `d7c4488` are fixed in `A3-fix-1` on Draft PR #15 (`agy/A3`), and the install lines below are updated accordingly. Stopped here for Claude (cloud)'s re-check before Chen runs anything.

## 1. Exact pinned `adb` install lines for Chen (run once, after re-check)

Everything unpacks into `~/Library/Application Support/Gofrado lens/platform-tools/` (`0700`, excluded from Time Machine, outside every git repo, and never touched by the 7-day clean-up). `Gofrado lens` runs only this copy (no Homebrew fallback, symlinks refused).

```zsh
cd /Users/chen
(
  set -eu
  ZIP="/tmp/platform-tools_r37.0.3-darwin.zip"
  DEST="/Users/chen/Library/Application Support/Gofrado lens"
  if [ -e "$DEST/platform-tools" ]; then
    echo "Already installed: $DEST/platform-tools (remove it first if you mean to reinstall)" >&2
    exit 1
  fi
  mkdir -p "$DEST"

  # 1. Single HTTPS fetch from dl.google.com (16,597,626 bytes / 16.6 MB)
  curl -fsSL -o "$ZIP" "https://dl.google.com/android/repository/platform-tools_r37.0.3-darwin.zip"

  # 2. Check against two independent checksum sources (stops immediately if either fails)
  echo "df21339b9371fef9b19264404338dc686f59a88a1dce634b963da344909001d6  $ZIP" | shasum -a 256 -c -
  echo "d48920e2650321710b4d15d3acd9e277d59cd55b  $ZIP" | shasum -a 1 -c -

  # 3. Unpack into Application Support/Gofrado lens/platform-tools/ and remove the zip
  unzip -q "$ZIP" -d "$DEST"
  rm -f "$ZIP"

  # 4. Check Google's Apple Developer ID signature before the first run (stops if either fails)
  codesign --verify --strict "$DEST/platform-tools/adb"
  codesign -dvv "$DEST/platform-tools/adb" 2>&1 | grep -q "Authority=Developer ID Application: Google LLC"
  echo "Verified and installed: $DEST/platform-tools/adb"
)
```

### Network fetch, checksums, and signature check
- **Network fetch:** **1 fetch only** — `https://dl.google.com/android/repository/platform-tools_r37.0.3-darwin.zip` from `dl.google.com` (`16,597,626` bytes / **16.6 MB** downloaded; ~35–40 MB unpacked).
- **Checksum source 1 (SHA-256):** `df21339b9371fef9b19264404338dc686f59a88a1dce634b963da344909001d6` — Homebrew `android-platform-tools` `37.0.3` cask.
- **Checksum source 2 (SHA-1):** `d48920e2650321710b4d15d3acd9e277d59cd55b` (size `16597626`) — Google Android SDK manifest (`https://dl.google.com/android/repository/repository2-3.xml`, stable `channel-0`, `platform-tools` `37.0.3`, `macosx`).
- **Third verification:** independently verified by Claude (cloud) in [[2026-12-18-glasses-bridge-pr15-review-claude]].
- **Signature check before first run:** `codesign --verify --strict` + `codesign -dvv` confirming `Authority=Developer ID Application: Google LLC`, inside a subshell `( set -eu; ... )` so a failure does not close Chen's Terminal.

## 2. Six points fixed in `A3-fix-1` (PR #15, `agy/A3`, commit `69958c8`)

1. **`-H localhost -P 5037` + IPv4/IPv6 loopback probe (`Adb.swift`, `PixelCapture.swift`, `AdbTests.swift`):** switched from `-H 127.0.0.1` to `-H localhost` so AOSP `tcp_host_is_local()` starts the server cleanly on loopback, updated `AdbValidator` to require `localhost` (rejecting `127.0.0.1` and `0.0.0.0`), and updated `AdbClient.isLoopbackPortListening` to probe both `127.0.0.1:5037` and `::1:5037`.
2. **`ANDROID_ADB_LOG_PATH=/dev/null` (`Adb.swift`, `AdbTests.swift`, `README.md`):** set in `AdbClient.environment(appFolder:)` so `adb` never writes phone serials to `/tmp/adb.<uid>.log`; dropped the unused `ADB_MDNS_OPENSCREEN` variable (keeping `ADB_MDNS=0` and `ADB_MDNS_AUTO_CONNECT=0`); added `ls /tmp/adb.*.log` check to `README.md`.
3. **Always-on display / near-black sleeping screen rejection (`Adb.swift`, `AdbTests.swift`, `README.md`):** changed `isSleepingScreen` to reject any screen whose 32 × 32 downsampled grid is **>= 97% near-black (`R + G + B < 30`)**, tested against both a near-black screen and a simulated Always-On Display clock screen; added instruction in `README.md` to switch off **"Always show time and info"** on the Pixel.
4. **`adb`'s key isolated inside Gofrado lens's `0700` folder (`Adb.swift`, `AdbTests.swift`, `README.md`):** set `HOME` for `adb` to Gofrado lens's `0700` folder so `adbkey` and `adbkey.pub` sit at `~/Library/Application Support/Gofrado lens/.android/` (excluded from Time Machine, isolated from any other `adb`, never touched by the 7-day clean-up — verified in `testSevenDayCleanupNeverTouchesPlatformToolsOrAdbKey`), and added a row to `README.md`'s **"What is kept"** table.
5. **Safe Terminal install lines (`README.md` + section 1 above):** start with `cd /Users/chen`, run inside `( set -eu; ... )`, and refuse cleanly if `$DEST/platform-tools` already exists instead of running `rm -rf`.
6. **Lock-screen wording (`README.md`):** changed to **"Don't show any notifications"** (explaining that hiding sensitive content still reveals which apps sent notifications).

## 3. Verification on `mbp`

- `swift build --package-path app --product GofradoLens`: clean, 0 warnings
- `swift test --package-path app`: **136 tests, 0 failures**
- `sh checks/test-mcp.sh`: **69 tests, 0 failures**
- `sh checks/test-hooks.sh`: **81 passed, 0 failed**
- `python3 checks/scan-range.py origin/main HEAD`: **3 commits searched, 0 problems**
- GitHub `guards` check on PR #15: green

Stopped here for Claude (cloud)'s re-check. Nothing is installed until then.
