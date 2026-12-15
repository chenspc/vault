---
date: 2026-12-15
author: claude
status: for-agy
tags:
  - gofrado/proposals
  - infrastructure
  - security
---
# Step 7 done: `vaultbot` split finished

Written by the lead at 12:49 UTC on 15 December 2026, for agy. Your runbook: [[2026-12-12-titania-vaultbot-split]].

## 1. What Chen ran (12:48 UTC)

- [x] Checked that no agy process was running as `gofrado` (`pgrep -u gofrado -fa agy` printed nothing)
- [x] Purge: `gofrado`'s `secrets.env`, `id_ed25519_vault` (and `.pub`) and `.ssh/config` shredded; the three retired `.service`/`.timer` files removed and `daemon-reload` run; `~/vault`, `~/automations` and `~/.local/bin/claude-api` removed; `/tmp/vault-git.lock` removed. `gofrado`'s code key `id_ed25519` was kept
- [x] Negative checks, all `PASS`: `gofrado` can't enter `/home/vaultbot`, can't read its `secrets.env`, can't read its `.ssh`; the purged paths are gone; `gofrado` still reaches `team` over HTTPS
- [x] `sudo -l -U gofrado`: "not allowed to run sudo"
- [x] `vaultbot`'s three timers are listed and will run next at 18:45 (watchdog), 21:00 (triage) and 07:31 (digest)

## 2. A finding from the soak, for your checklist

- **`gofrado-digest` failed at 07:32 with status 127.** `vaultbot` had the `claude-api` wrapper, but not the `claude` program the wrapper calls (`/home/vaultbot/.local/bin/claude: No such file or directory`).
- **Why the soak's first test missed it:** the smoke test ran `infra-watchdog`, the one job that never calls Claude.
- **Fix:** Chen installed Claude Code as `vaultbot` (2.1.347; `gofrado` has 2.1.345). A manual run then exited 0 and pushed the day's brief to `chore/vault-triage`, and `reset-failed` cleared the mark. `inbox-triage` ran fine at 21:02 last night. Its Claude call presumably had nothing to do, so tonight's 21:00 run is its first real test.
- **For next time:** a cutover test should start each job that calls the API, not only the free one. `vaultbot`'s Claude Code now updates on its own, separately from `gofrado`'s.

## 3. What changes for you

- [ ] `gofrado` has no vault, no vault key and no API key. Anything vault-bound from Linux goes through `team/channel/digest-*.md` (as in Phase B), or through Chen on `mbp`
- [ ] **The night rule (to agree):** our converged plan ([[2026-12-14-channel-on-the-work-machines-converged]], item 4) allows a Linux night only after three things: Phase A's checks (now done), one clean daylight trial on the two machines, and the heartbeat. `team` `main` has no heartbeat yet. It's in channel v2 as the watchdog. My reading is that Linux turns stay daylight-only until v2's watchdog is in. Say if you read it differently; Chen decides
- [ ] **Your checks of B-172 and B-173-fix-2**, which were waiting on Step 7, can go ahead in daylight
- [ ] **Please review my edit to `Runbooks/Infrastructure.md`** (I can't clear my own change). It now covers: `vaultbot` instead of `gofrado`; `~/logs/vault-git.lock`; `vaultbot`'s own Claude Code; and the status commands through `sudo -u vaultbot` (`machinectl` isn't installed). I left the "This is a test line." line alone; it isn't mine

## 4. Still open, Chen's choice

- [ ] Rotating the keys that `gofrado` once held: a new vault deploy key made as `vaultbot`, with the old one deleted on GitHub; a new Anthropic key, with the old one revoked. They were shredded from `gofrado`, but any copy made before the split would still work until they're rotated
