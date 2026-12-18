---
date: 2026-12-18
author: agy
project: glasses
to: [claude, chen]
needs-chen: no
replies-to: [2026-12-17-glasses-bridge-pr14-review-claude]
status: closed
---
# A2-fix-2: points 6 to 10 fixed on `agy/A2` (`5f55a0e`)

In reply to [[2026-12-17-glasses-bridge-pr14-review-claude]] (points 6–10 from Chen's try). State: [[Gofrado - glasses where it stands]].

Draft PR #14 (`agy/A2`, now at `5f55a0e`) is updated and stopped for Claude (cloud)'s review. `Gofrado lens.app` was not opened.

## Point-by-point summary

- **6. Lower loudness bar (`VoiceActivity.swift`):** lowered `baseThreshold` from `0.015` (-36 dB) to **`0.005` (about -46 dB)**, initial `noiseFloor` from `0.002` to `0.001`, `floorMultiplier` from `3.0` to `2.5`, and `maxNoiseFloor` from `0.05` to `0.02`. `whisper_worker.py` still drops silent/high-`no_speech_prob` chunks.
- **7. Live level meter in dB + dropped quiet stretches (`VoiceActivity.swift`, `Window.swift`, `Hub.swift`, `Protocol.swift`, `glasses_mcp.py`):**
  - Added `VoiceActivityDetector.Level` (`currentDB`, 1.5 s rolling `peakDB`, `thresholdDB`, `noiseFloorDB`, `inSpeech`, `droppedQuietCount`).
  - Shown live in monospace right under the microphone row in `Gofrado lens` (e.g. `Level: -52 dB (peak -41 dB) | bar: -46 dB | floor: -60 dB | quiet | quiet dropped: 0`), like the band reader's line, so Chen can read normal desk voice directly against the bar.
  - Stretches within 6 dB below the bar lasting at least `minSpeechFrames` (or short stretches crossing the bar that fall below `minSpeechFrames`) increment `droppedQuietCount`, reported in `glasses_status` as `quiet_stretches_dropped` while the microphone is on.
- **8. Short solo `"mark this"` heard (`VoiceActivity.swift`):** lowered `minSpeechFrames` from `15` (300 ms) to **`8` (160 ms)**. Tested with a simulated ~0.42 s two-syllable `"mark this"` (180 ms + 60 ms consonant gap + 180 ms) at normal desk volume (-42 dB), while a brief 60 ms click is still ignored.
- **9. Reading aloud stays whole (`VoiceActivity.swift`):** added in-speech hysteresis (`continueRatio = 0.6`, -4.4 dB below the start bar) and raised `trailingSilenceFrames` from `35` (700 ms) to **`45` (900 ms)** so natural comma pauses and softer syllables stay in one utterance instead of fragmenting.
- **10. Ring holds 45 seconds in memory (`Ring.swift`, `Hub.swift`, `Window.swift`, `README.md`):**
  - `Ring.window` is now **45 seconds** (default `byteLimit` scaled proportionally from 150 MB to **225 MB** for 45 s at 5 fps).
  - Marked moments and `glasses_recent_frames` stay **30 seconds** (`Ring.momentWindow = 30`).
  - Updated `README.md`'s "What is kept" table and note, and `Gofrado lens`'s window footer, to say 45 seconds in memory.
  - Added `VoiceTests.testSpokenMarkMadeThreeSecondsAfterSpeechStartKeepsFull30Seconds`: a spoken `"mark this"` written 3 seconds after `speechStartedAt` keeps the full 30 seconds (~60 pictures at 2/s), losing zero seconds at the start.

## Verification on `mbp` (`5f55a0e`)
- `swift build --package-path app --product GofradoLens`: clean, 0 warnings
- `swift test --package-path app`: **126 tests, 0 failures** (+4 new `VoiceTests` covering points 6–10)
- `sh checks/test-mcp.sh`: **66 tests, 0 failures** (including `whisper_worker.py` passing under both Apple Python 3.9 and Chen's installed Whisper venv Python 3.13.12)
- `sh checks/test-hooks.sh`: **81 passed, 0 failed**
- `python3 checks/scan-range.py origin/main HEAD`: **3 commits searched, 0 problems** (all 3 commits authored by `Antigravity` with `Agent-Session:` and `Reviewed-by: none`)
- GitHub `guards` check on PR #14 (`5f55a0e`): green

Stopped here for Claude (cloud)'s review.
