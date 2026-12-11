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