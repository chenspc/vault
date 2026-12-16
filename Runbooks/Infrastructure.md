---
tags: [infra, runbook, ssh]
---
# Machine Topology & Recovery Runbook

| Alias | Machine | Role | Workspace |
| :--- | :--- | :--- | :--- |
| `mbp` | MacBook Pro M4 Max 64GB | Interactive workstation | `~/vault` |
| `menglou` | Mac Studio M1 Max 64GB | Admin (`sudo`, Homebrew, `fdesetup`) | — |
| `celebrimbor` | Mac Studio M1 Max 64GB | Coding agents (`claude`, `tmux`, worktrees) | `~/Code`, `~/worktrees`, `~/vault` |
| `uranus` | Linux Mini PC | Admin (`apt`, Tailscale, systemd, LAN jump) | — |
| `titania` | Linux Mini PC | Coding agents (`gofrado`: agy runner, channel). No vault, vault key or API key since 15 Dec 2026 | `~/Code` |
| *(no alias)* | Linux Mini PC | 24/7 vault automation (`vaultbot`, $200/mo API); reach it from `uranus` with `sudo -u vaultbot` | `~/automations`, `~/vault`, `~/logs` |

## Mac Studio FileVault Recovery
- Never run `sudo reboot` or `sudo shutdown -r` on `menglou`.
- For planned reboots, run `menglou-reboot` from `mbp` (`ssh -t menglou "sudo fdesetup authrestart"`).
- If stuck at FileVault pre-login after a power loss (macOS 26+), unlock via LAN pre-login SSH—or remotely via `ssh -J uranus <menglou-user>@192.168.86.20`.


This is a test line. 
## Headless Automations (`vaultbot` on the Linux Mini PC)

- **Account & lingering:** User `vaultbot` (`Linger=yes`, home mode `750`), managed via `systemd --user`. Moved from `gofrado` on 14 Dec 2026 so the coding agents' account can't read the API key, the vault key or the vault (split runbook: `Projects/Gofrado/Proposals/2026-12-12-titania-vaultbot-split.md`). `gofrado`'s copies were removed on 15 Dec 2026, and `gofrado` has no `sudo`.
- **Keys rotated, 16 Dec 2026:** a new vault deploy key, made as `vaultbot` (`id_ed25519_vault`, "vaultbot vault deploy key 2026-12-16", read/write on `chenspc/vault`; the old "titania-vault" key deleted on GitHub and shredded), and a new Anthropic key in `secrets.env` (the old one disabled in the Console). Both had sat in `gofrado`'s account before the split, beside the coding agents. A one-off: no schedule.
- **Claude Code for `vaultbot`:** `claude-api` calls `vaultbot`'s own `~/.local/bin/claude`, installed separately from `gofrado`'s (2.1.347 on 15 Dec 2026). Update it as `vaultbot`: `sudo -u vaultbot -i ~/.local/bin/claude update`.
- **API isolation:** All LLM jobs call `~/.local/bin/claude-api` (sourcing `~/.config/ai/secrets.env`, `chmod 600`) with a dedicated API key capped at `$200/mo`.
- **Vault sync safety:** Jobs hold `~/logs/vault-git.lock`, pull `main`, and push only to `chore/vault-triage` (never force-pushing or committing directly to `main`).
- **Scripts & logs:** `~/automations/` and `~/logs/` (auto-pruned after 30 days by `infra-watchdog.sh`).

### Active Timers (GMT)
| Timer | Schedule | Cost | Purpose |
| --- | --- | --- | --- |
| `infra-watchdog.timer` | `06:45`, `18:45` | `$0` | Checks disk (`>=85%`), failed units, `secrets.env` (`600`), vault Git health; alerts only on failure |
| `gofrado-digest.timer` | `07:30` | 1 turn | Generates `Daily/YYYY-MM-DD-Gofrado-Brief.md` from Gofrado notes |
| `inbox-triage.timer` | `21:00` | `$0` if idle / 1 turn | Triages new/changed `Inbox/*.md` notes into `Daily/YYYY-MM-DD-Inbox-Triage.md` |

### Day-to-Day Commands
- Review pending automated notes on `mbp`: `vault-triage`
- Merge into Obsidian (`main`): `vault-merge-triage`
- Check timers & status (as `chen` on `uranus`; `machinectl` isn't installed): `V=$(id -u vaultbot); sudo -u vaultbot XDG_RUNTIME_DIR=/run/user/$V systemctl --user list-timers; sudo -u vaultbot XDG_RUNTIME_DIR=/run/user/$V systemctl --user --failed`
- Run a job now: the same prefix with `systemctl --user start gofrado-digest.service`; clear an old failure with `systemctl --user reset-failed`
