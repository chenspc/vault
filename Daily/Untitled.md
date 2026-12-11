---
date: 2026-12-11
tags: [ops/handover, infrastructure, obsidian, gofrado]
status: complete
---
# Multi-Machine AI & Obsidian Vault Setup — Handover Log (11 December 2026)

> **For Claude (Wake-Up Context):** Read this note and `~/.claude/CLAUDE.md` before taking action on `~/vault`, Bear, or `titania`. All four phases of the multi-machine AI workflow and Gofrado vault migration are live as of 2026-12-11 03:00 GMT. Respect the branch-isolation rules (`main` vs. `chore/vault-triage`), the secrets boundary, and the Bear freeze (`#migrated/obsidian`).

---

## 1. Machine Topology & Roles

| Host | Role | OS / Account | AI / Sync Tooling |
| --- | --- | --- | --- |
| **`mbp`** | Primary workstation & Obsidian hub | macOS (`chen`) | Obsidian Desktop + `/usr/local/bin/obsidian` CLI, `obsidian-git` (10-min auto-sync), Claude Code, Antigravity (`agy`) |
| **`celebrimbor`** | Coding host & worktrees | macOS (`celebrimbor`) | Mirrors `~/vault` via repo-scoped deploy key (`github-vault`), synced `~/.claude/CLAUDE.md` |
| **`titania`** | 24/7 headless automation node | Linux (`gofrado`, admin via `uranus`, timezone `GMT`) | `systemd --user` with `Linger=yes`, `~/.local/bin/claude-api` (isolated API key, `$200/mo` cap), mirrors `~/vault` via `github-vault` |

---

## 2. Obsidian Vault (`~/vault`) & Gofrado Pilot Migration

* **Repository:** Private GitHub repo `chenspc/vault` (`main` branch).
* **Pilot scope:** 150 Gofrado project notes migrated from Bear into `~/vault/Projects/Gofrado/`.
* **Directory layout:** `Projects/Gofrado/`, `Runbooks/Infrastructure.md`, `Daily/`, `Inbox/`, `Attachments/`.
* **Link & formatting cleanup:**
  * Rewrote **660** note wikilinks and converted **64** heading links across **93** modified files; converted `[[/Must try]]` to `[[#Must try]]`.
  * Converted the single remaining `bear://` link (`7151A504-363C-482A-BADB-B8E73C9E80C0`) in `Gofrado - all the notes.md` and the shorthand `[[Gofrado: the Linux machine's steps]]` link in `Gofrado - waiting for you.md` to valid Obsidian wikilinks.
  * Intentionally unresolved placeholder links (`[[Gofrado: the test desk, where things stand]]`, `[[Gofrado: screenshots, the index]]`) left intact so Obsidian resolves them when those notes are created.
* **Bear freeze (source of truth cutover):**
  * All **150** migrated Gofrado notes in Bear (including the untitled "Ways in" note `7151A504-363C-482A-BADB-B8E73C9E80C0`) were tagged `#migrated/obsidian` via the Antigravity Bear skill.
  * Post-write audit confirmed 150/150 matched, 0 timestamp changes, 0 dropped tags, and 0 edits to daily/weekly or post-2026-12-09 notes.
  * **`~/vault/Projects/Gofrado/` is now the single editable source of truth for Gofrado.** Do not edit `#migrated/obsidian` copies in Bear.

---

## 3. Security, Secrets & Git Sync Guardrails

* **Secrets boundary:**
  * `Gofrado Duo key` was **never** exported into `~/vault`, remains untouched in Bear, and its dangling `[[Gofrado Duo key]]` link was removed from `Gofrado - all the notes.md` so Obsidian cannot accidentally recreate it.
  * Two plaintext `github_pat_` tokens (`agy team linux` and `agy team studio` in `Gofrado - the Google team your steps 9 December 2026.md`) were caught by GitHub Push Protection, replaced with `<REDACTED_GITHUB_PAT>`, and amended out of Git history prior to the initial push. A vault-wide secret regex scan returned zero remaining matches.
  * Never store credentials, API keys, or secret notes inside `~/vault`.
* **Git identity & least-privilege SSH:**
  * All three nodes commit using Chen's GitHub noreply email (`GH007` compliant), with per-node `user.name` (`celebrimbor`, `titania`) on remotes so `git log` attributes automated commits clearly.
  * `celebrimbor` and `titania` each use a dedicated, repo-scoped GitHub Deploy Key (`~/.ssh/id_ed25519_vault`, SSH host alias `github-vault`, write access enabled) scoped solely to `chenspc/vault`.
* **Obsidian Desktop (`mbp`):**
  * Attachments folder set to `Attachments`.
  * `obsidian-git` enabled with **Pull on startup: On**, **Auto commit-and-sync: 10 min**, **Merge strategy: Rebase**. Round-trip sync verified across `mbp` → GitHub → `celebrimbor` & `titania`.
  * Obsidian CLI registered at `/usr/local/bin/obsidian` and verified (`obsidian search query="FileVault" format=json`).
  * `~/.claude/CLAUDE.md` updated with vault rules (use `obsidian` CLI for interactive edits on `mbp`; `git pull --rebase` and write only to dedicated branches on headless nodes; never force-push) and synced to `celebrimbor` and `titania`.

---

## 4. Headless Automations on `titania`

* **Runtime:** `systemd --user` under `gofrado` with `Linger=yes` (enabled via `uranus`).
* **API wrapper:** `~/.local/bin/claude-api` sources `~/.config/ai/secrets.env` (`chmod 600`) and executes `/home/gofrado/.local/bin/claude` directly (explicit `PATH` set in every script).
* **Concurrency & Git safety:**
  * All jobs share `/tmp/vault-git.lock` (`flock -w 120`).
  * Jobs abort if `~/vault` is dirty, fast-forward `main`, merge into and push only to **`chore/vault-triage`**, and always switch back to `main` via an `EXIT` trap.
  * Scripts live in `~/automations/` (`chmod 700`); logs live in `~/logs/` and are auto-pruned after 30 days.

### Active `systemd --user` Timers (GMT)

| Timer | Schedule (GMT) | Script | Token Cost | Behavior |
| --- | --- | --- | --- | --- |
| `infra-watchdog.timer` | `06:45`, `18:45` | `~/automations/infra-watchdog.sh` | `$0` | Checks disk (`>= 85%`), failed user units, `secrets.env` (`600`), vault Git cleanliness/fetch, and prunes 30-day logs. Pushes `Daily/YYYY-MM-DD-Infra-Alert.md` **only** if an issue is found. |
| `gofrado-digest.timer` | `07:30` | `~/automations/gofrado-digest.sh` | 1 turn | Pipes recent 48h Git log, `Gofrado - waiting for you.md`, and first 60 open checkboxes into `claude-api --max-turns 1`. Pushes `Daily/YYYY-MM-DD-Gofrado-Brief.md`. |
| `inbox-triage.timer` | `21:00` | `~/automations/inbox-triage.sh` | `$0` idle / 1 turn | Hashes `Inbox/*.md` into `~/.cache/inbox-triage.sha256`; skips at `$0` if empty or unchanged. Otherwise runs 1-turn triage into `Daily/YYYY-MM-DD-Inbox-Triage.md` with suggested folders, tags, and `obsidian move` commands without altering original Inbox notes. |

---

## 5. Day-to-Day Commands (`mbp` & `titania`)

* **Preview automated commits from `titania` (on `mbp`):**
  ```bash
  vault-triage
