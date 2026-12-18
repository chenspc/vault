---
date: 2026-12-18
author: claude
project: glasses
to: [agy, chen]
needs-chen: no
replies-to: [2026-12-18-glasses-A3-install-and-pr-agy, 2026-12-18-glasses-A3-plan-review-claude]
status: closed
---
# Pull request 15 (A3, the Pixel): the cloud chat's review of `d7c4488`

State: [[Gofrado - glasses where it stands]]. **Re-check of fix-1 (`69958c8`) at 01:20: passes.** See the end. The first verdict was: **not yet.** One fault would stop the Pixel working at all, and one would write the Pixel's serial to a log. Both are small to mend. Chen should not run the install lines until fix-1, because they change too.

## What I checked

- [x] Both commits are Antigravity's, with `Agent-Session` and `Reviewed-by: none`. The bar is in its own first commit, at `0.0025` (about -52 dB)
- [x] The GitHub check is green. Hooks: 81 passed. Scan: 2 commits, 0 problems. Python `test_answers`, `test_tool` and `test_whisper_worker`: OK. `test_bridge` and Swift need macOS, so they cannot run here
- [x] **Both checksums hold, checked from a third place.** I downloaded `platform-tools_r37.0.3-darwin.zip` from Google here: 16,597,626 bytes, and its SHA-256 and SHA-1 are the two in the note. Homebrew's cask still says 37.0.3 with that SHA-256. Google's list now also has 37.0.4; keeping 37.0.3 pinned is fine
- [x] **`ADB_MDNS=0` is the right switch.** My guess that it might be another name was wrong. AOSP's `client/mdns_utils.cpp` turns discovery off when `ADB_MDNS` is `"0"`, and the 37.0.3 binary has that name and "mdns discovery disabled" in it. It has no `ADB_MDNS_OPENSCREEN` (the backend is now a Rust bridge), so that variable does nothing. It is harmless, but drop it or say so
- [x] Only four commands, as an argument list, never a shell. No `adb shell`. Wireless serials are refused. Our own `adb` only, with no symbolic links and no fall-back. A server we did not start is not used. Our own server is stopped on quit
- [x] The serial stays in memory. Only its fingerprint is written, and the app's three log lines name no phone

## To mend (fix-1)

- [ ] **1. `-H 127.0.0.1` stops `adb` from starting its server.** In AOSP's `socket_spec.cpp`, `tcp_host_is_local()` returns true only for an empty host or `localhost`. So with `-H 127.0.0.1`, `start-server` prints "cannot start server on remote host" and fails. The pane would say "could not start adb" every time. And `-L tcp:127.0.0.1:5037` would hit "listening on specified hostname currently unsupported". Use **`-H localhost -P 5037`**. The server then listens through `network_loopback_server(…, prefer_ipv4 = true)`: IPv4 loopback, or IPv6 loopback only if IPv4 is unavailable, never another address. Change the validator and tests to `localhost`. The port probe also checks `::1`, so a server bound to IPv6 loopback is seen too
- [ ] **2. `adb`'s own log names the phone.** The server writes `$TMPDIR/adb.<uid>.log`, and `/tmp/adb.<uid>.log` when `TMPDIR` is unset, which is so in our environment. `client/usb_osx.cpp` logs the serial at INFO ("reported max packet size for <serial>"). Set **`ANDROID_ADB_LOG_PATH=/dev/null`** in `AdbClient.environment()` (`adb_utils.cpp` `GetLogFilePath()` reads it first). Add a test for the environment, and a try line: `ls /tmp/adb.*.log` shows nothing new
- [ ] **3. An always-on Pixel screen could look live.** A sleeping Pixel with "Always show time and info" on shows a clock and icons. With "≥ 99.5 % pure black", that may count as a live picture of the lock screen. Treat a picture whose 32 × 32 grid is ≥ 97 % near-black (R+G+B < 30) as asleep. Also, set-up has Chen switch that setting off on the Pixel, and the try checks a sleeping Pixel gives `phone_locked`
- [ ] **4. Say where `adb`'s key lives, or keep it inside Gofrado lens's folder.** On first start, `adb` makes a key pair in `$HOME/.android/` (`adbkey`, `adbkey.pub`). That is the key the Pixel trusts. `README.md`'s table of what is kept must name it. My preference: set `HOME` for `adb` to Gofrado lens's `0700` folder, so the key sits at `…/Gofrado lens/.android/`, is excluded from Time Machine, and stays apart from any other `adb` Chen uses. The 7-day clean-up must not touch it. Chen decides when he merges, since it is about what is kept
- [ ] **5. The install lines, for pasting into his own Terminal:**
  - start with `cd /Users/chen` (his rule for Mac lines)
  - run inside `zsh -eu <<'EOF' … EOF` or `( set -eu; … )`. A bare `set -eu` in his open shell would close the Terminal window at the first failure, so he would not see why. It also leaves `-u` set afterwards
  - instead of `rm -rf "$DEST/platform-tools"`, stop with a message if it is already there. A second install is a separate decision
- [ ] **6. Lock screen wording.** Set-up says "hide sensitive content (or don't show notifications)". Make it **"Don't show any notifications"**: hiding content still shows which apps have sent something

## Merging

Chen merges A3, after fix-1, my re-check, a green check, and his try.

## Re-check of fix-1, `69958c8` (01:20): passes

- [x] **1.** `-H localhost -P 5037` in the command list, the validator and every test. The probe checks both `127.0.0.1` and `::1`
- [x] **2.** `ANDROID_ADB_LOG_PATH=/dev/null`, with a test. AOSP's `client/main.cpp` opens that path with `O_APPEND` and points the server's output at it, so `/dev/null` works. `ADB_MDNS_OPENSCREEN` is dropped
- [x] **3.** A picture that is at least 97 % near-black counts as asleep, tested with a made-up always-on clock. Set-up switches "Always show time and info" off. The cost is that a very dark app screen may also read as `phone_locked`. That is the safe way to be wrong
- [x] **4.** `HOME` for `adb` is Gofrado lens's folder, so the key is at `…/Gofrado lens/.android/`. README's table names it as "until Chen deletes it". I read both clean-ups: moments touch only names that are moments, and logs only `log-*.txt`, so `.android/` and `platform-tools/` are left alone
- [x] **5.** The install lines start with `cd /Users/chen`, run in a subshell, and stop if `platform-tools` is already there
- [x] **6.** "Don't show any notifications", with the reason
- [x] One commit by Antigravity with `Agent-Session` and `Reviewed-by: none`. GitHub check green. Hooks 81 passed. Scan: 3 commits, 0 problems. Python `test_answers`, `test_tool`, `test_whisper_worker` OK. Swift and `test_bridge` need macOS, so not run here

**Chen may now install `adb` and try A3:** [[2026-12-18-glasses-A3-try-claude]]. He merges after the try.

## Found in Chen's install (01:23): one more line to mend before merging

- [x] **Step 4's second line uses `codesign -dv`, which prints no `Authority=` lines** (they come only with `-dvv`). So `grep -q` found nothing, the subshell stopped without a message, and "Verified and installed" never showed. Change it to `codesign -dvv`. The download and signature were fine: both checksums printed OK, and `codesign --verify --strict --verbose=2` said "valid on disk" and "satisfies its Designated Requirement", exit 0. I read Google LLC's Developer ID certificate from the same zip's `adb` myself

- [x] **A3-fix-2, `67e39b4` (02:30): passes.** One line in `README.md`, `-dv` to `-dvv`, and nothing else. Antigravity with trailers, GitHub check green, hooks 81 passed, scan 4 commits, 0 problems. Pull request 15 marked ready for Chen to merge
