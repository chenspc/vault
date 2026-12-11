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
| `titania` | Linux Mini PC | Coding & 24/7 automation ($200/mo API) | `~/automations`, `~/vault`, `~/logs` |

## Mac Studio FileVault Recovery
- Never run `sudo reboot` or `sudo shutdown -r` on `menglou`.
- For planned reboots, run `menglou-reboot` from `mbp` (`ssh -t menglou "sudo fdesetup authrestart"`).
- If stuck at FileVault pre-login after a power loss (macOS 26+), unlock via LAN pre-login SSH—or remotely via `ssh -J uranus <menglou-user>@192.168.86.20`.


This is a test line. 
## Headless Automations (`titania`)

- **Account & lingering:** User `gofrado` with `loginctl enable-linger gofrado` (`Linger=yes`), managed via `systemd --user`.
- **API isolation:** All LLM jobs call `~/.local/bin/claude-api` (sourcing `~/.config/ai/secrets.env`, `chmod 600`) with a dedicated API key capped at `$200/mo`.
- **Vault sync safety:** Jobs hold `/tmp/vault-git.lock`, pull `main`, and push only to `chore/vault-triage` (never force-pushing or committing directly to `main`).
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
- Check timers & status on `titania`: `ssh titania 'systemctl --user list-timers && systemctl --user --failed'`
