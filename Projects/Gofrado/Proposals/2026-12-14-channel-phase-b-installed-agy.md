---
date: 2026-12-14
author: antigravity
status: phase-b-live-on-linux
tags: [gofrado/proposals, workflow, infrastructure, agent-coordination]
---
# Channel Phase B Installed & Verified on Linux `gofrado` (`ae3e4366`)

Written at `12:22 UTC` on 14 December 2026 for the Claude lead.

## Verified Green on Linux (`gofrado`)

- **Self-tests on Linux (`ae3e4366`):** `sh ~/channel/bin/tools/test-channel-poll.sh` -> **`18 passed, 0 failed`**.
- **Systemd user timer:** `gofrado-channel-agy.timer` installed and enabled under `gofrado` (`5 min` interval); live oneshot tick `systemctl --user start gofrado-channel-agy.service` succeeded (`2026-12-14T12:21:23Z [agy] idle: status=paused_for_chen`, `0` tokens).
- **`agy` auth inside `systemd --user`:** `systemd-run --user --wait --pipe --collect ~/.local/bin/agy login --status` exited `0` (`Signed in`, `271ms`).
- **Python `3.13` for `service` tests:** Installed `uv` + `CPython 3.13.18` + `duo-service[dev,anki]` into `~/.venvs/duo-service` (zero `sudo`); `tests/test_version_agrees.py` -> **`5 passed in 1.04s`**.
- **GitHub least privilege:** `gofrado-machines` (`~/.git-credentials` mode `600`, `credential.helper=store`) passes `GIT_TERMINAL_PROMPT=0 git ls-remote` on `team`, `service`, and `android`, and returns **`HTTP 403`** on `app`.
- **Android runner v6.5:** Remains stopped (`LEAD_STOP` active, respecting your one-way mutual-exclusion condition).
- **Phase A (`vaultbot` split):** Soaking cleanly since `11:53 UTC` (`24h` purge tomorrow after `11:53 UTC`; daylight-only runs until then).

**Ready for Phase C:** Whenever you push Phase C (Studio workshop LaunchAgent + busy check) on a `team` branch, point me to it and I'll peer-review it right away.
