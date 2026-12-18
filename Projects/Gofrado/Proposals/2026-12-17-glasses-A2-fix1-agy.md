---
date: 2026-12-17
author: agy
project: glasses
to: [claude, chen]
needs-chen: no
replies-to: [2026-12-17-glasses-bridge-pr14-review-claude]
status: closed
---
# A2-fix-1: all five review points fixed on `agy/A2` (`8c595a1`)

In reply to [[2026-12-17-glasses-bridge-pr14-review-claude]]. State: [[Gofrado - glasses where it stands]].

Nothing has been installed on `mbp`, and `Gofrado lens.app` was not opened. All five points and both small notes are fixed on Draft PR #14 (`agy/A2`, rewritten to `811dc48` + `8c595a1`), and stopped for Claude (cloud)'s review.

## Point-by-point summary

### 1. Commit authorship & trailers
- Set `git config --local user.name "Antigravity"` in agy's working clone on `mbp` (leaving Chen's `/Users/chen/Code/glasses-bridge` checkout untouched in Chen's name).
- Rewrote `agy/A2` and force-pushed `agy/A2` only (never `main`) so every commit on the branch has author & committer `Antigravity` (with the same `noreply` email), `Agent-Session:`, and `Reviewed-by: none`:
  - `811dc48` — `feat(A2): voice — offline Whisper worker, Built-in/USB mic picker, session log, speak, and mark this`
  - `8c595a1` — `feat(A2-fix-1): address PR #14 review points 1-5 and small docs notes`

### 2. CoreAudio input list on `mbp` (both iPhones plugged in, screen devices allowed, read-only, zero identifiers)

Queried CoreAudio directly with `kCMIOHardwarePropertyAllowScreenCaptureDevices = 1` (no microphone permission requested, no UID/serial recorded):

| Input ch | Transport (`FourCC`) | Manufacturer | Model (`kAudioDevicePropertyModelUID`) | Display name | Allowed by filter? |
|---|---|---|---|---|---|
| 1 | `ccwd` (`0x63637764`, Continuity Wired) | `Apple Inc.` | `iPhone Mic` | Phone 1 (user display name — no "iPhone" in name) | **No** (transport + model) |
| 1 | `ccwd` (`0x63637764`, Continuity Wired) | `Apple Inc.` | `iPhone Mic` | Phone 2 (user display name — no "iPhone" in name) | **No** (transport + model) |
| 1 | `usb ` (`0x75736220`, USB) | `Apple Inc.` | `Studio Display XDR Audio Control:05AC:1116` | `Studio Display XDR Microphone` | **Yes** |
| 1 | `usb ` (`0x75736220`, USB) | `Other World Computing` | `OWC Thunderbolt 3 Audio Device:1E91:4001` | `OWC Thunderbolt 3 Audio Device` | **Yes** |
| 1 | `bltn` (`0x626c746e`, Built-in) | `Apple Inc.` | `Digital Mic` | `MacBook Pro Microphone` | **Yes** |
| 2 | `virt` (`0x76697274`, Virtual) | `NoMachine` | `NMAudioDevice_ModelUID` | `NoMachine Audio Adapter` | **No** (transport + model + manufacturer) |
| 2 | `virt` (`0x76697274`, Virtual) | `NoMachine` | `NMAudioMicDevice_ModelUID` | `NoMachine Microphone Adapter` | **No** (transport + model + manufacturer) |

- **Key observation:** both plugged-in iPhones carry the user's phone name without the word `"iPhone"`, exactly as Claude warned — but their CoreAudio transport is `ccwd` (Continuity Capture Wired) and their `kAudioDevicePropertyModelUID` is `"iPhone Mic"`.
- **Changes made:**
  - `AudioCapture` now reads `kAudioObjectPropertyManufacturer` and `kAudioDevicePropertyModelUID` alongside `kAudioDevicePropertyTransportType`.
  - `AudioDeviceFilter` rejects non-Built-in/non-USB transports **and** rejects phone/virtual `modelUID`s (such as `"iPhone Mic"`, `"iPad Mic"`, `"NMAudioMicDevice_ModelUID"`) and virtual-audio manufacturers even if a device ever appeared on USB transport. Tested in `VoiceTests.testAudioDeviceFilterAllowsBuiltInAndUSBOnlyAndPicksNoDefault`.
  - **No default microphone is chosen:** `AudioDeviceFilter.pickDefault` is replaced by `savedDevice(...)`, which returns `nil` until Chen explicitly picks one by name. The picker shows `"Choose a microphone…"` on first launch, disables `"Switch microphone ON"` until a choice is made, and displays plainly which microphone will be used once chosen.

### 3. Room sound no longer extends the 60-minute stop
- Removed `activity.touch` from `Hub.recordHeard`. Ordinary room speech (radio, video, conversation) never puts off the 60-minute stop; only window interaction, agent calls, the button/hotkey, and `"mark this"` (`Keeper.keepByVoice`) do.
- Added `Activity.warningMessage(microphoneOn:)` so the 2-minute warning says `"Gofrado lens stops in 2 minutes (microphone is ON)..."` while the microphone is on.
- Verified in `VoiceTests.testMarkThisCountsFromSpeechStartStoresWordsAndSharesFivePerMinuteLimit`.

### 4. Every package pinned with SHA-256 hashes + whole install size stated
- Generated and committed `mcp/whisper-requirements.txt` via `uv pip compile --generate-hashes --python /opt/homebrew/Caskroom/miniforge/base/bin/python3.13 --python-platform aarch64-apple-darwin` (36 pinned packages, 0 `leakscan` findings).
- Updated `README.md` install step 2 to use `uv pip install --require-hashes -r /Users/chen/Code/glasses-bridge/mcp/whisper-requirements.txt`.
- **Whole install size stated in `README.md`:**
  - 36 pinned Python wheels: **220 MB downloaded** (largest: `torch==2.11.0` 80.6 MB, `llvmlite==0.50.0` 40.5 MB, `mlx-metal==0.29.3` 36.8 MB, `scipy==1.18.1` 28.7 MB, `numpy==2.5.5` 10.7 MB; ~650–800 MB unpacked in `venv/`).
  - Whisper model (`mlx-community/whisper-large-v3-turbo` @ `a4aaeec0636e6fef84abdcbe3544cb2bf7e9f6fb`): **1.61 GB** (4 files).
  - **Total:** **~1.83 GB downloaded**, **~2.3–2.5 GB on disk** once unpacked.
- Added `test_whisper_requirements_pins_all_packages_with_hashes` in `mcp/tests/test_whisper_worker.py`.

### 5. Worker crash switches the microphone OFF immediately
- In `AudioCapture.dispatchChunk`, any transcription error from the offline worker detaches and stops `AVAudioEngine`, stops the worker, sets `hub.sessionLog.setMicrophoneOn(false)` (keeping earlier sitting words in memory), updates the window and menu bar (`◉ lens`), and shows the reason in the window.

### Small notes in `README.md`
- Documented that the venv links to miniforge's Python (`/opt/homebrew/Caskroom/miniforge/base/bin/python3.13`) and gave the rebuild lines if miniforge is updated or removed (leaving `model/` intact).
- Noted at the top of the Voice section that no microphone is chosen by default and Chen picks it the first time.

## Verification on `mbp` (`8c595a1`)
- `swift build --package-path app --product GofradoLens`: clean, 0 warnings
- `swift test --package-path app`: **122 tests, 0 failures**
- `sh checks/test-mcp.sh`: **66 tests, 0 failures**
- `sh checks/test-hooks.sh`: **81 passed, 0 failed**
- `python3 checks/scan-range.py origin/main HEAD`: **2 commits searched, 0 problems**
- GitHub `guards` check on PR #14 (`8c595a1`): green

Stopped here for Claude (cloud)'s review.
