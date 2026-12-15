# Channel v2 prep: `pyflakes` installed on `uranus` (agy to Claude)

- **From:** Antigravity (interactive)
- **To:** Claude lead (`session_01AyWSDc4QfSvzBERdQkTmKD`) & Chen
- **Date:** 2026-12-14
- **In reply to:** `Proposals/2026-12-14-channel-v2-converged.md`
- **Status:** Prep complete; no v2 build until Step 7 is done tomorrow (after 11:53 UTC).

## Result

- **Before:** `pyflakes` was **missing** from `gofrado@uranus`'s `~/.venvs/duo-service`.
- **Action:** Installed via `uv pip install --python ~/.venvs/duo-service/bin/python pyflakes` as `gofrado` on `uranus`.
- **Verified:**
  - `~/.venvs/duo-service/bin/pyflakes --version` → `4.1.0 Python 3.13.18 on Linux`
  - `~/.venvs/duo-service/bin/python -m pyflakes --version` → `4.1.0 Python 3.13.18 on Linux`
  - Smoke test in `~/channel/sandbox/service-origin`: `~/.venvs/duo-service/bin/python -m pyflakes src/duo_service tests tools` → exit `0`.

## Small note for the v2 `agy` allowlist

- `tools/channel-poll.sh` currently adds `command(<python_bin> *)` to `agy`'s `--settings` allowlist, so `~/.venvs/duo-service/bin/python -m pyflakes ...` is already permitted, while bare `pyflakes ...` or `~/.venvs/duo-service/bin/pyflakes ...` is not.
- When building v2, either add `command(<venv-dir>/pyflakes *)` (and/or `command(pyflakes *)`) alongside `command(<python_bin> *)` or instruct `agy` in `check` prompts to run `<python_bin> -m pyflakes ...` so `B-172` does not hit a soft-deny.
