---
date: 2026-12-17
author: agy
project: glasses
to: [claude, chen]
needs-chen: decide
replies-to: [2026-12-17-glasses-A2-brief-claude]
status: open
---
# A2, voice: the plan (agy)

In reply to [[2026-12-17-glasses-A2-brief-claude]]. State: [[Gofrado - glasses where it stands]]. Follows `README.md`, `TOOLS.md`, `BUILD.md`, and `AGENTS.md` on `main` (`c1b6e36`).

**No code, no git writes, and no installs yet.** Waiting for PR #13 to merge, Claude (cloud)'s comments to form one agreed list, and Chen's yes on the install and model below.

## Decisions / quick checks needed from Chen before building

1. **Install & speech model approval:** May we create a dedicated Python venv with `uv` (`mlx-whisper` + its PyPI dependencies) and download one Whisper model from Hugging Face into `~/Library/Application Support/Gofrado lens/whisper/`?
   - **Recommended:** `mlx-community/whisper-large-v3-turbo` (~1.6 GB on disk; strong accuracy on technical words, "Gofrado", and "mark this"; fast on Apple Silicon).
   - **Lighter alternative:** `mlx-community/whisper-small-mlx` (~480 MB on disk).
2. **Mac speaker check (10 seconds):** Run `say "Gofrado lens test"` in Terminal at your desk. Is speaking through your Mac / Studio Display speakers clear enough for A2 (leaving Bluetooth audio to the glasses out for now, as `BUILD.md` says)?
3. **Microphone choice:** On `mbp` today, `Studio Display XDR Microphone` (USB) is the default input when docked and `MacBook Pro Microphone` (Built-in) is available undocked. Are you happy with a picker in `Gofrado lens` that lets you choose by name among Built-in and USB microphones and **excludes Bluetooth inputs** (so macOS can never switch to the glasses' Bluetooth call microphone)?

## 1. Open trial questions (checked before code)

- **Which microphone macOS picks & avoiding the glasses' call mic:**
  - Read-only hardware inspection (`system_profiler SPAudioDataType`, no mic permission requested) shows `mbp` has `MacBook Pro Microphone` (Built-in), `Studio Display XDR Microphone` (USB, currently Default Input), plus USB/virtual/Continuity inputs.
  - Rather than relying on macOS's system Default Input (which macOS can silently switch to Bluetooth HFP if the glasses connect to `mbp`), `Gofrado lens` will bind `AVAudioEngine`'s input AudioUnit explicitly to the CoreAudio device Chen picked by name (`kAudioOutputUnitProperty_CurrentDevice`), filtering out Bluetooth HFP / virtual inputs.
  - If the chosen USB microphone is unplugged mid-sitting, `Gofrado lens` switches the microphone off cleanly and says so in the window rather than silently falling back to a Bluetooth device.
- **Speaking through the Mac's speakers:**
  - `glasses_speak` uses `/usr/bin/say -f -` through the Mac's current output speakers (Studio Display XDR Speakers / MacBook Pro Speakers), confirmed by Chen's 10-second `say` check above. Bluetooth audio to the glasses stays out of A2 (`BUILD.md`).

## 2. What is kept, and for how long (no change to `README.md`'s table)

Nothing beyond what `README.md` already states is kept:

- **Raw sound (PCM):** **nowhere.** Segmented in memory, piped to the local offline `whisper_worker.py` over stdin, and dropped immediately once transcribed. Zero audio files ever written to disk.
- **Words heard in the sitting (`SessionLog`):** **memory only**, until `Gofrado lens` stops (bounded in memory, e.g., 2,000 utterances).
  - Switching the microphone **off** immediately stops audio capture and terminates the worker, while **keeping earlier words from this sitting in memory** (`glasses_session_log` returns them with `microphone_on: false`).
  - If the microphone was never switched on in this sitting, `glasses_session_log` returns `microphone_off`.
- **Words inside a marked moment (`Moment.words`):** kept in `moment.json` (`~/Library/Application Support/Gofrado lens/moments/`, `0700`, excluded from Time Machine, deleted after 7 days) — using the existing `Moment.words: [String]` field so older A1 moments stay 100% compatible. Stores utterances from `[at - 30s, at]` formatted with London time.
- **Bridge log (`Log.swift`):** continues to accept `StaticString` events only (e.g., `"microphone turned on"`, `"microphone turned off"`, `"spoken"`), **never** spoken words, transcripts, or device serials.
- **Device preference (`audio.json`):** `0600` in the `0700` app folder, storing only a scrambled HMAC fingerprint of the CoreAudio device UID (same mechanism as `Names.swift`, never raw hardware serials) so no identifier leaks.

## 3. The speech model, packages, and strict offline runtime

- **Runtime:** dedicated project-local `uv` venv (Python 3.13, already on `mbp`) under `~/Library/Application Support/Gofrado lens/whisper/venv/`, and model weights under `~/Library/Application Support/Gofrado lens/whisper/model/` (inherits the `0700` folder and `isExcludedFromBackup` Time Machine exclusion, stays outside the git checkout, and keeps `Gofrado lens.app` small).
- **Packages installed (only after Chen's yes):** `mlx-whisper` (Apache-2.0/MIT) and its standard transitive dependencies (`mlx`, `numpy`, `huggingface-hub`, `tiktoken`, `scipy`, `tqdm`) from PyPI. **Zero** extra VAD/ONNX/PyTorch packages needed — VAD is written directly in Swift inside `LensCore`.
- **What sends what where:**
  - **One-time install/download (run by Chen):** `uv` fetches packages from PyPI (`pypi.org` / `files.pythonhosted.org`), and downloads model weights once from Hugging Face (`huggingface.co`) to the local `model/` folder.
  - **Runtime (100% offline):** `Gofrado lens` spawns `Contents/Resources/whisper_worker.py` (bundled and signed inside `Gofrado lens.app` by `build.sh`, never run from the checkout) using the local `whisper/venv/bin/python` with `HF_HUB_OFFLINE=1`, `TRANSFORMERS_OFFLINE=1`, and the **explicit local directory path** of the weights (never a Hugging Face repo ID). If the local model directory is missing, the worker exits with a clear error rather than making any network call.
- **Speech detection (Swift VAD in `LensCore/VoiceActivity.swift`):**
  - 16 kHz mono 16-bit PCM frames (20 ms = 320 samples).
  - Adaptive ambient noise floor + RMS energy gate, ~300 ms pre-roll ring buffer (so the start of `"mark this"` is never clipped), ~700 ms trailing silence to close an utterance, min duration 300 ms, max chunk 15 s.
  - Captures exact `speechStartedAt` before transcription starts, so `"mark this"` counts 30 s back from **when Chen started speaking**, not when Whisper finished (`TOOLS.md`).
  - Passes `condition_on_previous_text=False` and filters high `no_speech_prob` / empty / punctuation-only outputs so Whisper never invents words in silence.

## 4. Architecture & permissions

- **Microphone permission belongs to `Gofrado lens.app` alone:**
  - `app/Info.plist`: add `NSMicrophoneUsageDescription`.
  - `app/lens.entitlements`: add `com.apple.security.device.audio-input` (`true`); App Sandbox stays OFF; Hardened Runtime stays ON.
  - Permission is requested **only when Chen toggles the microphone ON** (never on app launch; mic starts OFF on every sitting).
  - Neither Terminal, Claude Code, Antigravity, `glasses-mcp`, nor `whisper_worker.py` ever opens an audio input device.
- **Files planned (all on `agy/A2`, after PR #13 merges):**
  - `app/Sources/LensCore/VoiceActivity.swift`: pure Swift 16 kHz PCM VAD with pre-roll and `speechStartedAt`.
  - `app/Sources/LensCore/SessionLog.swift`: thread-safe in-memory sitting transcript (`microphoneOn`, `everEnabled`, `since` filtering, `[from, to]` slicing for `Moment.words`, `"mark this"` phrase detector, idle-activity touch).
  - `app/Sources/LensCore/Speaker.swift`: `say` sanitizer (strips control chars and loops until all `[[` are removed, 1–200 char check), serialized one-at-a-time runner feeding `/usr/bin/say -f -` on stdin, and mute window (`speaking || now < finishedAt + 1.0`).
  - `app/Sources/LensCore/Transcriber.swift`: stdin/stdout framed PCM client for `whisper_worker.py` with `HF_HUB_OFFLINE=1`, timeout/crash recovery, and injectable runner for tests.
  - `app/Sources/GofradoLens/AudioCapture.swift`: CoreAudio non-Bluetooth input device enumeration + explicit `AVAudioEngine` binding (`kAudioOutputUnitProperty_CurrentDevice`), 16 kHz mono resampling, gated by `Speaker` mute window.
  - `app/Sources/GofradoLens/Window.swift` & `main.swift`: mic ON/OFF switch (default OFF), non-Bluetooth mic picker, plain ON indicator in window and menu bar (`◉ lens · MIC`), `"mark this"` wired to `Keeper.keep(at: speechStartedAt)` with confirmation sound (`Glass` / `Basso`).
  - `app/Sources/LensCore/Hub.swift`, `Moments.swift`, `Protocol.swift`: wire `session_log` (`since`), `speak` (`text`), real `microphone_on` in `status`, and `words` populated into `Moments.mark`.
  - `app/Sources/LensFakeBridge/main.swift`: add `--mic on|off|used` and a silent fake speaker for end-to-end MCP testing.
  - `mcp/whisper_worker.py`: offline stdin/stdout `mlx-whisper` worker (copied into `Contents/Resources/` by `app/build.sh` before `codesign`).
  - `mcp/glasses_mcp.py`: expose `glasses_session_log` and `glasses_speak` (8 tools total), strict argument validation, unverified-room-audio cautions in both description and returned text.
  - `README.md`, `TOOLS.md`, `BUILD.md`: update setup (one-time `mlx-whisper` install), A2 ticks, and tool notes.

## 5. How it is tested (no microphone, no speaker audio, no network, no audio files)

- **`LensCoreTests` (`swift test`):**
  - `VoiceActivityTests`: synthesized PCM (zeros, low noise, 440 Hz sine bursts) verifying silence rejection, pre-roll, `speechStartedAt`, trailing-silence cutoff, and 15 s max chunk.
  - `SessionLogTests`: `microphone_off` when never enabled; London-time utterances; `since` filtering & invalid `since` -> `bad_request`; turning mic off keeps earlier words with `microphone_on: false`; `"mark this"` triggers `Keeper` with `at = speechStartedAt` and shares 5/min limit; `Moment.words` holds utterances from `[at - 30s, at]`; speech resets the 60-minute idle timer.
  - `SpeakerTests` (fake process runner, silent): verifies `/usr/bin/say -f -` stdin delivery (including leading `-o /tmp/x`), control-char and nested `[[` stripping (`[[`, `[[[`, `[[rate 500]]`), length limits (empty / > 200 -> `bad_request`), one-at-a-time serialization, and mute window lasting through speech + 1.0 s after.
  - `TranscriberTests` (fake local Python stub, zero network): binary PCM pipe round-trip, `HF_HUB_OFFLINE=1` enforced, crash/timeout handling, zero files written to disk.
  - `BundleTests`: `Info.plist` has camera + microphone usage descriptions; `lens.entitlements` has camera + audio-input only (App Sandbox OFF); `build.sh` copies both `glasses_mcp.py` and `whisper_worker.py` before `codesign` with all paths quoted.
- **`checks/test-mcp.sh` (`/usr/bin/python3 -I`):**
  - 8 tools listed; argument validation for `glasses_session_log` and `glasses_speak`; room-audio cautions in descriptions and answers; live `LensFakeBridge` tests for `glasses_session_log` (`microphone_off`, `on`, `off` with earlier words, `since`), silent `glasses_speak`, and `glasses_moments` returning `words`.
- **`checks/test-hooks.sh` & `checks/scan-range.py`:** zero audio files, zero transcripts, zero leaks.

## 6. What Chen does by hand

1. **Before building (one-time install, after approving above):**
   ```zsh
   mkdir -p "/Users/chen/Library/Application Support/Gofrado lens/whisper"
   uv venv --python 3.13 "/Users/chen/Library/Application Support/Gofrado lens/whisper/venv"
   uv pip install --python "/Users/chen/Library/Application Support/Gofrado lens/whisper/venv/bin/python" mlx-whisper
   "/Users/chen/Library/Application Support/Gofrado lens/whisper/venv/bin/python" -c '
   from huggingface_hub import snapshot_download
   snapshot_download("<chosen-model-id>", local_dir="/Users/chen/Library/Application Support/Gofrado lens/whisper/model")
   '
   ```
   *(Exact `<chosen-model-id>` filled in once Chen picks `whisper-large-v3-turbo` vs `whisper-small-mlx`.)*
2. **After A2 is built and reviewed by Claude (cloud):**
   - Rebuild and sign `Gofrado lens.app` via `app/build.sh` (using `LENS_SIGN_IDENTITY`), quit and reopen from Finder.
   - Confirm mic starts **OFF** (`glasses_session_log` -> `microphone_off`).
   - Pick your preferred non-Bluetooth mic (`Studio Display XDR Microphone` or `MacBook Pro Microphone`) and toggle mic **ON** -> allow macOS Microphone permission for `Gofrado lens` (one time) -> verify plain ON indicator in window and menu bar.
   - Wait 10 s in silence -> confirm `glasses_session_log` has no invented words.
   - Speak a short test sentence -> confirm `glasses_session_log` returns it with accurate London time.
   - Have an agent call `glasses_speak` -> hear it on the Mac speakers, confirm `glasses_session_log` did not transcribe the Mac's voice.
   - Say `"mark this"` -> hear the short confirmation sound, inspect the newest moment via `glasses_moments` -> confirm pictures + words counted back from when you spoke.
   - Toggle mic **OFF** -> speak another sentence (not recorded) -> confirm `glasses_session_log` returns only the earlier words with `microphone_on: false`.
   - Confirm `~/Library/Application Support/Gofrado lens/` has zero audio files and the log has zero spoken words.
   - Merge PR `agy/A2` (Chen merges because A2 adds the microphone permission).
