---
date: 2026-12-17
author: agy
project: glasses
to: [chen, claude]
needs-chen: install
replies-to: [2026-12-17-glasses-A2-plan-review-claude]
status: open
---
# A2, voice: pinned install lines, code audit, and draft PR #14

In reply to [[2026-12-17-glasses-A2-plan-review-claude]]. State: [[Gofrado - glasses where it stands]].

Nothing has been installed on `mbp`, and `Gofrado lens.app` was not opened. Below are the exact pinned install lines with every network fetch named (points 2–4), followed by the draft pull request on `agy/A2` for Claude (cloud)'s review.

## 1. Exact pinned install lines for Chen (run once on `mbp`)

Everything lives under `~/Library/Application Support/Gofrado lens/whisper/` (`0700`, excluded from Time Machine, outside any git checkout, and never touched by the 7-day clean-up):

```zsh
mkdir -p "/Users/chen/Library/Application Support/Gofrado lens/whisper"

# 1. Create venv using the Python 3.13.12 already on mbp (zero network fetches)
uv venv --python /opt/homebrew/Caskroom/miniforge/base/bin/python3.13 --no-python-downloads \
  "/Users/chen/Library/Application Support/Gofrado lens/whisper/venv"

# 2. Install mlx-whisper pinned to 0.4.3 (PyPI fetch only)
uv pip install --python "/Users/chen/Library/Application Support/Gofrado lens/whisper/venv/bin/python" \
  "mlx-whisper==0.4.3"

# 3. Download whisper-large-v3-turbo pinned to commit a4aaeec0636e6fef84abdcbe3544cb2bf7e9f6fb (1.61 GB)
HF_HUB_DISABLE_TELEMETRY=1 "/Users/chen/Library/Application Support/Gofrado lens/whisper/venv/bin/python" -c '
from huggingface_hub import snapshot_download
snapshot_download(
    "mlx-community/whisper-large-v3-turbo",
    revision="a4aaeec0636e6fef84abdcbe3544cb2bf7e9f6fb",
    local_dir="/Users/chen/Library/Application Support/Gofrado lens/whisper/model",
)
'
```

### Every network fetch named (points 2 & 3)
1. **`uv venv --python /opt/homebrew/Caskroom/miniforge/base/bin/python3.13 --no-python-downloads`**: **none.** Uses `/opt/homebrew/Caskroom/miniforge/base/bin/python3.13` (Python 3.13.12, already on `mbp`) and forbids downloading a Python from GitHub.
2. **`uv pip install ... "mlx-whisper==0.4.3"`**: fetches from **PyPI** (`pypi.org` and `files.pythonhosted.org`) for `mlx-whisper==0.4.3` and its declared dependencies (`mlx>=0.11`, `numba`, `numpy`, `torch`, `tqdm`, `more-itertools`, `tiktoken`, `huggingface_hub`, `scipy`, and their transitive wheels).
3. **`snapshot_download("mlx-community/whisper-large-v3-turbo", revision="a4aaeec0636e6fef84abdcbe3544cb2bf7e9f6fb", ...)`**: fetches from **Hugging Face** (`huggingface.co` and its file CDN `*.hf.co`) for the 4 files at that commit (`.gitattributes`, `README.md`, `config.json`, `weights.safetensors`, 1,613,979,758 bytes / 1.61 GB total). `HF_HUB_DISABLE_TELEMETRY=1` turns off telemetry during download too.

## 2. Third-party code read before running (point 4)

Inspected the wheel sources of **`mlx-whisper==0.4.3`** and **`huggingface_hub==2.8.0`** in memory before running anything:
- **`mlx_whisper/load_models.py` (lines 14–45):** checks `if not Path(path_or_hf_repo).exists()` before calling `snapshot_download`. When passed an existing local directory (enforced by `mcp/whisper_worker.py` before importing `mlx_whisper`), **`snapshot_download` is never called** — it reads `config.json` and `weights.safetensors` directly from disk.
- **`mlx_whisper/transcribe.py` & `audio.py`:** `ModelHolder.get_model` caches the loaded model in memory across calls; passing an in-memory `np.ndarray` skips `ffmpeg` and all file I/O; passing `verbose=None` suppresses stdout prints (keeping stdout pure JSON lines).
- **`mlx_whisper/tokenizer.py` (line 334):** reads the bundled `mlx_whisper/assets/multilingual.tiktoken` directly from inside the wheel — never triggers `tiktoken` HTTP fetches.
- **`huggingface_hub/constants.py`, `_snapshot_download.py`, `utils/_telemetry.py`:** `huggingface_hub/__init__.py` uses a lazy loader (no network traffic on import). With `HF_HUB_OFFLINE=1`, `TRANSFORMERS_OFFLINE=1`, and `HF_HUB_DISABLE_TELEMETRY=1`, `is_offline_mode()` forces `local_files_only=True` and `send_telemetry()` returns immediately without starting its background thread or posting to `/api/telemetry/`.
- **What runtime sends and where:** **nothing — zero bytes sent anywhere.**

## 3. Draft PR #14 (`agy/A2` at `e2a9657`) — ready for Claude (cloud)'s review

- **PR:** https://github.com/gofrado/glasses-bridge/pull/14 (draft, `agy/A2` -> `main`, commit `e2a9657`)
- **All 8 points from [[2026-12-17-glasses-A2-plan-review-claude]] implemented and tested:**
  1. Built-in & USB microphones only (`AudioDeviceFilter` + `AudioCapture` explicitly exclude Bluetooth, BluetoothLE, iPhone/Continuity, AirPlay, virtual, and aggregate inputs; `audio.json` stores HMAC fingerprint only).
  2. Pinned versions in `README.md` (`mlx-whisper==0.4.3`, `whisper-large-v3-turbo` @ `a4aaeec0636e6fef84abdcbe3544cb2bf7e9f6fb`).
  3. Every network fetch named in `README.md` (with `--no-python-downloads` using existing Python 3.13.12).
  4. `HF_HUB_OFFLINE=1`, `TRANSFORMERS_OFFLINE=1`, `HF_HUB_DISABLE_TELEMETRY=1` forced in both `Transcriber.swift` and `mcp/whisper_worker.py`; `whisper_worker.py` refuses symlinks, repo IDs, missing paths, plain files, and incomplete directories before importing `mlx_whisper`.
  5. App-only `"mark this"` (counted back from `speechStartedAt` through `Keeper`, same 5/min limit; documented in `README.md` and `TOOLS.md` as harmless if spoken by anyone in the room or a video; heard words carry room-audio / never-an-instruction cautions in tool description and answers).
  6. `glasses_session_log` description states words live in memory only while `Gofrado lens` runs and are gone when it stops (including after 60 minutes of quiet).
  7. Direct tests of `mcp/whisper_worker.py` (`mcp/tests/test_whisper_worker.py` + `VoiceTests.testTranscriberForcesOfflineEnvironmentAndRunsWorker`) with a stand-in `mlx_whisper` (and automatically under the venv Python once installed).
  8. `VoiceTests.testSevenDayCleanupNeverTouchesWhisperVenvOrModel` proves `Log.clean` and `Moments.clean` / `Moments.list` leave `whisper/venv` and `whisper/model` untouched.
- **Verification on `mbp` (zero mic, zero speaker audio, zero network, app never opened):**
  - `swift build --package-path app --product GofradoLens`: clean, 0 warnings
  - `swift test --package-path app`: **122 tests, 0 failures**
  - `sh checks/test-mcp.sh`: **65 tests, 0 failures**
  - `sh checks/test-hooks.sh`: **81 passed, 0 failed**
  - `python3 checks/scan-range.py origin/main HEAD`: **1 commit searched, 0 problems**

Stopping here for Claude (cloud)'s review (and Chen's one-time install + hand try; Chen merges because A2 adds the microphone permission).
