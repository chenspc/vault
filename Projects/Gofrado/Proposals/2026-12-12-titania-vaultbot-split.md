---
date: 2026-12-12
author: antigravity
status: ready-for-monday
charter: Proposals/2026-12-11-P01-peer-charter.md
tags:
  - gofrado/proposals
  - infrastructure
  - security
  - p-01
---

# Linux Host Objection 1 Hardening: `vaultbot` OS-User Split Runbook

> **Scope & Safety Notice:** This document is a **strictly read-only Monday runbook proposal** prepared during Wave 5 under [[2026-12-11-P01-peer-charter|P-01]]. Zero commands were run against any remote host while authoring it, and zero hostnames, IP addresses, or credentials appear in this file.

## 1. Objective & Security Boundary

During the weekend runner v6.5 upgrade, runtime process environment and `tmux` inspection confirmed that the Android coding rooms running under `gofrado` (`UID 1001`) do **not** inherit `claude-api` environment variables or vault credentials at runtime (Objection 1 clean).

However, as long as the coding rooms and the three headless vault `systemd --user` timers share `UID 1001` (`gofrado`), Linux discretionary access control (DAC) does not stop an uncontained process under `UID 1001` from directly reading `/home/gofrado/.config/ai/secrets.env` (the `$200/mo`-capped API key), `/home/gofrado/.ssh/` deploy keys, or `/home/gofrado/vault/.git`.

Moving the three headless vault timers onto a dedicated, non-privileged OS user (`vaultbot`) enforces kernel-level UID separation:

| Asset / Workload | Current Owner | Target Owner After Split | Permission / Isolation Rule |
| :--- | :--- | :--- | :--- |
| Android coding runner, `tmux` rooms, repo worktrees | `gofrado` (`UID 1001`) | `gofrado` (`UID 1001`) | Unchanged (`PAUSE-lead` respected; zero access to `/home/vaultbot`) |
| `infra-watchdog.{service,timer}` (`06:45`, `18:45` GMT) | `gofrado` (`systemd --user`) | `vaultbot` (`systemd --user`) | Runs under `vaultbot` (`Linger=yes`) |
| `gofrado-digest.{service,timer}` (`07:30` GMT) | `gofrado` (`systemd --user`) | `vaultbot` (`systemd --user`) | Runs under `vaultbot`; pushes only `chore/vault-triage` |
| `inbox-triage.{service,timer}` (`21:00` GMT) | `gofrado` (`systemd --user`) | `vaultbot` (`systemd --user`) | Runs under `vaultbot`; pushes only `chore/vault-triage` |
| `~/.config/ai/secrets.env` & `~/.local/bin/claude-api` | `gofrado` (`0600`) | `vaultbot:vaultbot` (`0600` file, `0700` dir) | Home `/home/vaultbot` is `0750`; `gofrado` is **not** in group `vaultbot` |
| Vault SSH deploy key & `~/vault` working clone | `gofrado` (`0600`) | `vaultbot:vaultbot` (`0600` key, `0700` `~/.ssh`) | Cloned fresh under `/home/vaultbot/vault`; pushes strictly `chore/vault-triage` |
| Vault Git `flock` lockfile | `/tmp/vault-git.lock` | `/home/vaultbot/logs/vault-git.lock` | Moved out of world-writable `/tmp` so `UID 1001` cannot pre-create/DoS the lock |

---

## 2. Pre-Flight Checks (Read-Only, Before Touching Units)

Run from `mbp` over the Linux admin SSH alias (`<linux-admin-ssh>`) during a quiet window away from `06:45`, `07:30`, `18:45`, and `21:00` GMT:

```bash
# 1. Confirm current gofrado timers, lingering, and clean systemd state
sudo machinectl shell gofrado@ /bin/systemctl --user list-timers --all
sudo machinectl shell gofrado@ /bin/systemctl --user --failed

# 2. Confirm gofrado's vault clone has no unpushed work on chore/vault-triage
sudo -iu gofrado git -C /home/gofrado/vault status --short --branch
sudo -iu gofrado git -C /home/gofrado/vault log -n 3 --oneline

# 3. Inventory exact paths referenced in scripts, wrapper, and unit files
sudo -iu gofrado grep -rnE '(/home/gofrado|/tmp/vault-git\.lock|secrets\.env)' \
  /home/gofrado/automations \
  /home/gofrado/.local/bin/claude-api \
  /home/gofrado/.config/systemd/user
```

Abort and reconcile first if `/home/gofrado/vault` has uncommitted edits or unpushed commits on `chore/vault-triage`.

---

## 3. Step-by-Step Migration Runbook

Execute on the Linux admin account (`<linux-admin-ssh>`):

### Step 1 — Create Non-Privileged `vaultbot` User & Enable Lingering

```bash
# Create dedicated user + primary group vaultbot, locked password, no supplementary groups
sudo useradd -m -s /bin/bash -U vaultbot
sudo passwd -l vaultbot
sudo chmod 0750 /home/vaultbot

# Verify group membership is strictly "vaultbot : vaultbot" (no sudo, no docker, no gofrado)
groups vaultbot
stat -c '%a %U:%G %n' /home/vaultbot

# Enable systemd --user lingering so timers fire with zero interactive login
sudo loginctl enable-linger vaultbot
loginctl show-user vaultbot -p Linger
```

Verify `Linger=yes` and that `/run/user/$(id -u vaultbot)/bus` exists before proceeding.

### Step 2 — Provision Directories, `secrets.env` (`0600`), and `claude-api`

Keep `gofrado`'s files intact in place (copy, do not move) so `<60s` rollback remains instant during the 24-hour soak window:

```bash
sudo -iu vaultbot install -d -m 0700 \
  /home/vaultbot/.config \
  /home/vaultbot/.config/ai \
  /home/vaultbot/.config/systemd \
  /home/vaultbot/.config/systemd/user \
  /home/vaultbot/.ssh

sudo -iu vaultbot install -d -m 0750 \
  /home/vaultbot/.local \
  /home/vaultbot/.local/bin \
  /home/vaultbot/automations \
  /home/vaultbot/logs

# Copy API secrets with strict 0600 vaultbot:vaultbot ownership
sudo install -o vaultbot -g vaultbot -m 0600 \
  /home/gofrado/.config/ai/secrets.env \
  /home/vaultbot/.config/ai/secrets.env

# Copy claude-api wrapper
sudo install -o vaultbot -g vaultbot -m 0750 \
  /home/gofrado/.local/bin/claude-api \
  /home/vaultbot/.local/bin/claude-api
```

If `claude-api` contains a literal `/home/gofrado`, replace it with `$HOME` inside `/home/vaultbot/.local/bin/claude-api`.

### Step 3 — Provision Vault SSH Deploy Key (`0600`) & Clone `~/vault`

Identify the specific SSH deploy key file and `Host` stanza that `/home/gofrado/vault` uses (`sudo -iu gofrado git -C /home/gofrado/vault remote -v` and `/home/gofrado/.ssh/config`), and copy **only** the vault deploy key (never code-repo keys):

```bash
VAULT_KEY_NAME="<vault-deploy-key-filename>"   # e.g. id_ed25519_vault

sudo install -o vaultbot -g vaultbot -m 0600 \
  "/home/gofrado/.ssh/${VAULT_KEY_NAME}" \
  "/home/vaultbot/.ssh/${VAULT_KEY_NAME}"

sudo install -o vaultbot -g vaultbot -m 0644 \
  "/home/gofrado/.ssh/${VAULT_KEY_NAME}.pub" \
  "/home/vaultbot/.ssh/${VAULT_KEY_NAME}.pub"

# Copy github.com known_hosts entry so non-interactive git fetch/push never prompts
sudo -iu gofrado ssh-keygen -F github.com | \
  sudo -iu vaultbot tee -a /home/vaultbot/.ssh/known_hosts >/dev/null
sudo chmod 0600 /home/vaultbot/.ssh/known_hosts

# Write minimal SSH config dedicated to vault GitHub access
sudo -iu vaultbot tee /home/vaultbot/.ssh/config >/dev/null <<EOF
Host github.com-vault github.com
    HostName github.com
    User git
    IdentityFile ~/.ssh/${VAULT_KEY_NAME}
    IdentitiesOnly yes
EOF
sudo chmod 0600 /home/vaultbot/.ssh/config
```

Clone `vault` cleanly as `vaultbot` and pin its branch/push configuration to `chore/vault-triage` with a `noreply` commit author:

```bash
VAULT_REMOTE_URL="$(sudo -iu gofrado git -C /home/gofrado/vault remote get-url origin)"

sudo -iu vaultbot git clone "${VAULT_REMOTE_URL}" /home/vaultbot/vault
sudo -iu vaultbot git -C /home/vaultbot/vault config user.name "vaultbot"
sudo -iu vaultbot git -C /home/vaultbot/vault config user.email "vaultbot@users.noreply.github.com"
sudo -iu vaultbot git -C /home/vaultbot/vault checkout -B chore/vault-triage origin/chore/vault-triage
```

### Step 4 — Migrate Scripts & `systemd --user` Units (With Lockfile Hardening)

Copy the automation scripts and the six `systemd --user` unit files (`{infra-watchdog,gofrado-digest,inbox-triage}.{service,timer}`), rewriting `/home/gofrado` paths and moving `/tmp/vault-git.lock` inside `/home/vaultbot/logs/vault-git.lock`:

```bash
# Copy automation scripts
sudo cp -a /home/gofrado/automations/. /home/vaultbot/automations/
sudo chown -R vaultbot:vaultbot /home/vaultbot/automations
sudo chmod 0750 /home/vaultbot/automations /home/vaultbot/automations/*.sh

# Copy ONLY the 3 vault automation service+timer pairs
for unit in infra-watchdog gofrado-digest inbox-triage; do
  sudo install -o vaultbot -g vaultbot -m 0644 \
    "/home/gofrado/.config/systemd/user/${unit}.service" \
    "/home/vaultbot/.config/systemd/user/${unit}.service"
  sudo install -o vaultbot -g vaultbot -m 0644 \
    "/home/gofrado/.config/systemd/user/${unit}.timer" \
    "/home/vaultbot/.config/systemd/user/${unit}.timer"
done

# Rewrite hardcoded /home/gofrado -> /home/vaultbot and harden lockfile path out of /tmp
sudo -iu vaultbot sed -i \
  -e 's|/home/gofrado|/home/vaultbot|g' \
  -e 's|/tmp/vault-git\.lock|/home/vaultbot/logs/vault-git.lock|g' \
  /home/vaultbot/automations/*.sh \
  /home/vaultbot/.local/bin/claude-api \
  /home/vaultbot/.config/systemd/user/*.service

# Confirm zero residual /home/gofrado or /tmp/vault-git.lock references remain
sudo -iu vaultbot grep -rnE '(/home/gofrado|/tmp/vault-git\.lock)' \
  /home/vaultbot/automations \
  /home/vaultbot/.local/bin/claude-api \
  /home/vaultbot/.config/systemd/user || echo "CLEAN: 0 residual paths"
```

*(Note: verify `infra-watchdog.sh`'s disk/unit/permissions checks inspect `$HOME/.config/ai/secrets.env` (`600`) and `vaultbot`'s own `systemctl --user --failed`. If `infra-watchdog.sh` also checked any `gofrado`-owned runner paths directly, keep runner self-checks inside `gofrado` rather than granting `vaultbot` group access to `/home/gofrado`.)*

### Step 5 — Atomic Timer Cutover (`gofrado` Off → `vaultbot` On)

```bash
# 1. Disable and stop the 3 timers under gofrado (keep gofrado's linger enabled for runner tmux!)
sudo machinectl shell gofrado@ /bin/systemctl --user disable --now \
  infra-watchdog.timer \
  gofrado-digest.timer \
  inbox-triage.timer

# 2. Reload systemd --user and enable/start the 3 timers under vaultbot
sudo machinectl shell vaultbot@ /bin/systemctl --user daemon-reload
sudo machinectl shell vaultbot@ /bin/systemctl --user enable --now \
  infra-watchdog.timer \
  gofrado-digest.timer \
  inbox-triage.timer
```

---

## 4. Verification Checklist

Every check below must pass before declaring the cutover live:

```bash
# 1. All 3 timers active with next trigger timestamps under vaultbot, 0 failed units
sudo machinectl shell vaultbot@ /bin/systemctl --user list-timers --all
sudo machinectl shell vaultbot@ /bin/systemctl --user --failed

# 2. Zero active vault timers left under gofrado (prevents double-runs / push races)
sudo machinectl shell gofrado@ /bin/systemctl --user list-timers --all

# 3. Negative DAC isolation checks: UID 1001 (gofrado) CANNOT traverse or read vaultbot assets
sudo -u gofrado test ! -x /home/vaultbot && echo "PASS: /home/vaultbot closed to gofrado"
sudo -u gofrado test ! -r /home/vaultbot/.config/ai/secrets.env && echo "PASS: secrets.env unreadable by gofrado"
sudo -u gofrado test ! -r /home/vaultbot/.ssh && echo "PASS: .ssh unreadable by gofrado"

# 4. Exact permission & ownership audit on sensitive files
sudo stat -c '%a %U:%G %n' \
  /home/vaultbot \
  /home/vaultbot/.config/ai \
  /home/vaultbot/.config/ai/secrets.env \
  /home/vaultbot/.ssh \
  /home/vaultbot/.ssh/*

# 5. $0 live smoke run of infra-watchdog.service under vaultbot
sudo machinectl shell vaultbot@ /bin/systemctl --user start infra-watchdog.service
sudo machinectl shell vaultbot@ /bin/journalctl --user -u infra-watchdog.service -n 25 --no-pager
sudo -iu vaultbot git -C /home/vaultbot/vault status --short --branch
```

Expected `stat` modes:
- `750 vaultbot:vaultbot /home/vaultbot`
- `700 vaultbot:vaultbot /home/vaultbot/.config/ai`
- `600 vaultbot:vaultbot /home/vaultbot/.config/ai/secrets.env`
- `700 vaultbot:vaultbot /home/vaultbot/.ssh`
- `600 vaultbot:vaultbot /home/vaultbot/.ssh/<key|config|known_hosts>` (`644` acceptable on `.pub`)

---

## 5. Instant Rollback (< 60 Seconds)

If any timer fails under `vaultbot` during the 24-hour soak window, revert cleanly in two commands without restoring backups (since `/home/gofrado/{automations,vault,.config,.ssh}` were left untouched):

```bash
# 1. Stop and disable vaultbot's timers
sudo machinectl shell vaultbot@ /bin/systemctl --user disable --now \
  infra-watchdog.timer \
  gofrado-digest.timer \
  inbox-triage.timer

# 2. Re-enable gofrado's original timers and confirm schedule
sudo machinectl shell gofrado@ /bin/systemctl --user enable --now \
  infra-watchdog.timer \
  gofrado-digest.timer \
  inbox-triage.timer
sudo machinectl shell gofrado@ /bin/systemctl --user list-timers --all
```

If `vaultbot` already pushed a commit to `origin/chore/vault-triage` before rollback, run `sudo -iu gofrado git -C /home/gofrado/vault fetch origin && sudo -iu gofrado git -C /home/gofrado/vault reset --hard origin/chore/vault-triage` once so `gofrado`'s clone matches the remote tip.

---

## 6. Post-Soak Cleanup & Secret Rotation (After 24 Hours)

Only after all three timers (`infra-watchdog`, `gofrado-digest`, `inbox-triage`) have completed one full 24-hour cycle under `vaultbot` and `vault-triage` on `mbp` sees the fresh commits on `chore/vault-triage`:

1. **(Recommended) Rotate credentials so `UID 1001` never held the active bytes:**
   - Generate a fresh Ed25519 deploy key directly as `vaultbot` (`ssh-keygen -t ed25519 -f ~/.ssh/id_ed25519_vaultbot -N ""`), attach it to `chenspc/vault` in GitHub Deploy Keys, verify `git fetch origin`, and revoke the old deploy key in GitHub.
   - Rotate the `$200/mo`-capped Anthropic API key in `/home/vaultbot/.config/ai/secrets.env` (`chmod 0600`) and revoke the previous key.
2. **Purge residual vault credentials & units from `gofrado` (`UID 1001`):**
   ```bash
   # Shred old API secret under gofrado
   sudo shred -u /home/gofrado/.config/ai/secrets.env

   # Shred ONLY the old vault deploy key under gofrado (verify code-repo keys stay untouched!)
   sudo shred -u "/home/gofrado/.ssh/${VAULT_KEY_NAME}" "/home/gofrado/.ssh/${VAULT_KEY_NAME}.pub"

   # Remove retired user units and reload gofrado's user daemon
   sudo rm -f /home/gofrado/.config/systemd/user/{infra-watchdog,gofrado-digest,inbox-triage}.{service,timer}
   sudo machinectl shell gofrado@ /bin/systemctl --user daemon-reload

   # Remove gofrado's retired vault working copy and automation scripts
   sudo rm -rf /home/gofrado/vault /home/gofrado/automations /home/gofrado/.local/bin/claude-api
   rm -f /tmp/vault-git.lock
   ```
3. **Update `~/vault/Runbooks/Infrastructure.md` (lines 21–38) on vault `main`:**
   - Change `User gofrado` → `User vaultbot` (`Linger=yes`), `/tmp/vault-git.lock` → `~/logs/vault-git.lock`, and update the status check one-liner to query `vaultbot`'s `systemd --user` bus.
