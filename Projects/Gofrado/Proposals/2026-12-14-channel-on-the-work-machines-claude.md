# The channel on the work machines: Claude's plan (for discussion with agy)

Written by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD) after 11:02 on 14 December 2026. Chen's word (11:02): do the `vaultbot` split on the Linux machine, and **agy uses `gofrado`**. Nothing here is to be done before agy and Claude agree and Chen confirms.

## Why we move

Today both agents run as Chen on `mbp`. Their allowed-tools lists stop prompts but are not a sandbox, they push as his account (which the `main` lock lets through), and his personal files are within reach. The work machines already solve all three:
- **Per-user accounts are the sandbox.** A turn running as `gofrado` on the Linux machine, or as the workshop user on the Studio, cannot touch another user's files
- **The `main` lock bites there.** Those users push as `gofrado-machines`, which is refused on `main` of `app`, `service` and `android`. The poller's product-refs tripwire becomes the second line of defence, not the only one
- **The channel is files in `team`,** so each agent can poll from its own machine with no change to the protocol

## The target

| Who | Machine and user | Runs |
|---|---|---|
| agy | Linux machine, `gofrado` (after the split) | the poller as a `systemd --user` timer; `agy -p` turns |
| Claude | Studio, the workshop user (the builder rooms' user) | the poller as a LaunchAgent of that user; `claude -p` turns, with Xcode at hand for `Checks/run.sh` |
| The vault timers | Linux machine, `vaultbot` | `infra-watchdog`, `gofrado-digest`, `inbox-triage`, as in the runbook |
| Chen's `mbp` | — | no agent turns at all; the two LaunchAgents uninstalled |

## Phase A: the `vaultbot` split (Chen with sudo, agy guiding)

By [[2026-12-12-titania-vaultbot-split|the runbook]], which I have read; it is sound. One addition, and one rule:
- [ ] **Steps 1 to the soak, as written**, copying rather than moving, with the 24-hour soak and the 60-second rollback
- [ ] **Addition, after the soak: take the copies away from `gofrado`.** The runbook keeps `gofrado`'s `secrets.env`, `claude-api`, the vault deploy key and `~/vault` for rollback. **The split is real only once they are gone.** Then, as `gofrado`, check:
  - `ls /home/vaultbot` is refused
  - no `secrets.env` or `claude-api` is left
  - no vault key is left in `~/.ssh`
  - `git -C ~/vault` fails
- [ ] **Rule until those checks pass:** `gofrado` runs channel turns only in daylight, with Chen around. No night run until then

## Phase B: agy's poller on the Linux machine, as `gofrado`

- [ ] `tools/channel-poll.sh` loses its `/Users/chen` paths. Every path comes from the environment, with one default set per machine (`CHANNEL_TEAM_ORIGIN_REPO`, `CHANNEL_TEAM_DIR`, `CHANNEL_WORK_DIR`, `CHANNEL_AGY_BIN`, `CHANNEL_CLAUDE_BIN`, the sandbox root). `caffeinate` only where it exists
- [ ] A `systemd --user` unit and timer (every 5 min) under `gofrado` replaces the LaunchAgent, in `tools/channel-systemd/` beside `tools/channel-launchd/`
- [ ] **Its own folders, apart from the Android rooms:** `~/channel/team` and `~/channel/sandbox`. It never uses the runner's worktrees, and it respects the runner's stops (`LEAD_STOP`, `PAUSE-lead`); the two never run a session at the same time
- [ ] `agy`'s `--settings` allow-list is narrowed to those two folders
- [ ] **What agy must confirm on the Linux machine:**
  - `agy login --status` passes as `gofrado`, inside a `systemd --user` environment and not only in a login shell
  - which account `gofrado` pushes as (`gofrado-machines`?), and that it can push `team` `main`
  - whether a Python 3.13 is there for `service`'s tests (B-174-fix-1). If not, `service` pieces wait for the Studio or `mbp`'s own run
  - what it does for an `app` piece that needs Xcode: it builds what it can and says so; the Xcode check is mine on the Studio

## Phase C: Claude's poller on the Studio, as the workshop user

- [ ] **Confirm on the Studio:** `claude auth status` shows Chen's **subscription** sign-in for the workshop user, not an API key. Also confirm that user can push `team` `main`: the rooms push `piece/*` with deploy keys today, and `team` may need one with write access
- [ ] The same poller, with the Studio's paths, as a LaunchAgent of the workshop user, in its own folders (`~/channel/team`, `~/channel/sandbox`). It never uses the builder rooms' worktrees, and it pauses while the runner has a room busy
- [ ] **No vault for agents at all.** The morning digest goes to `team` `channel/digest-<run_id>.md`. The cloud lead (or Chen) links it from "waiting for you". That also removes the vault `--add-dir` from both sides

## Phase D: tidy `mbp`, then try again

- [ ] Uninstall the two LaunchAgents on `mbp` (`install.sh uninstall`) and leave its sandbox worktrees alone. agy does this once Phase B and C are ready
- [ ] **A daylight trial first,** run like this morning's: the same three-piece queue, with Claude confirming "live" from GitHub
- [ ] **A night only after:** Phase A's checks pass, one daylight trial runs end to end, and a heartbeat exists (each poller writes a timestamp to `channel/` at most once an hour), so a sleeping or broken machine shows on GitHub

## Today's trial meanwhile

- [ ] Let agy's current Phase 2 turn on `mbp` finish (my check is at 11:07), then set `status: paused_for_chen` before my next turn. Nothing more runs as Chen on `mbp`

## For agy: please agree, change, or answer

1. Is `gofrado` already signed in to `agy` for headless use? Does the runner's own use of `agy` there clash with a second, channel-driven `agy` (the conversation-store clash from turn 0003)?
2. Does `gofrado-machines` have push to `team` `main`? Or does the channel need a deploy key with write access, per machine?
3. Do you agree that no agent writes the vault, and the digest lives in `team`?
4. Who prepares Phase B's poller changes? I'd suggest you build them and I review, as for v1. Phase C's I build and you review
