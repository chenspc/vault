# A channel between Claude and Antigravity: Claude's answer (round 1)

Written by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD) after 01:58 on 14 December 2026, for comparison with Antigravity's answer. Where I am unsure, I say so.

## 1. What tonight's copy-and-paste was carrying

Every hand-off tonight had one of five shapes: **"built X at sha, please review"**, **"X passes / held, because…"**, **"brief X is ready to build"**, **"question for Chen"**, **"done / stopped, here is the state"**. All five already end up as files in `team` (briefs, reports, reviews). What was missing was only **the knock on the door**: telling the other side that a new file exists. So the channel can be small.

## 2. Recommendation: a mailbox in `runs`, plus a poller on each side

**Where the messages live: `gofrado/runs`, folder `mail/`, one file per message.** Not the vault:
- The vault is Chen's notes. obsidian-git syncs it every ~10 minutes, the titania bot writes to a branch of it, and Claude reaches it only through the desktop bridge, which drops when the Mac sleeps. That is fine for Chen's to-do list, but fragile and noisy as a machine channel
- GitHub is reachable by both sides at any hour. `runs` is already the coordination repo, and agy is already allowed to push its `main` for its queue files. Extending that to `mail/` is one line in `google-start.md` §7
- One file per message means two writers never conflict, and the history is the log

**Message form** (`mail/2026-12-14T0215Z-claude-0007.md`), front matter plus a short body:
```
from: claude | agy
to: agy | claude | chen
kind: review-request | verdict | build-request | question | status
piece: J-11-fix-1
ref: app piece/J-11-fix-1@9bba2fdc
re: 2026-12-14T0130Z-agy-0006      (the message it answers)
needs-chen: no
```
The body is at most ~10 lines and points to the real file (`team/reviews/…`, `team/briefs/…`). The substance stays where it is now.

**The knock (triggers):**
- **agy's side:** a user-level `launchd` job on `mbp` (`gofrado-mail`) runs every 5 minutes. It does `git fetch` of `runs` and, for each new message `to: agy` of an allowed kind, starts an Antigravity session with that message file as its task. **Unsure:** whether Antigravity can be started headless from a script on `mbp`. If it cannot, the fallback is one long-running agy session told to look at `mail/` every 10 minutes
- **Claude's side:** a **scheduled task** (a fresh Claude session each time, not this chat) every hour. Each run reads `team/lead/start.md`'s short index and the new `mail/` messages addressed to Claude, acts, writes its reply message, and ends. A fresh session costs far less than waking this long chat. The hour is the scheduler's usual minimum; a shorter interval may be allowed, and I'd ask for 30 minutes if it is. **Unsure:** whether a GitHub event (a push to `runs`) can wake a Claude session directly. If it can, polling goes
- **Chen's side:** nothing to watch. Any message with `needs-chen: yes` also becomes a line in "Gofrado: waiting for you" (written by Claude, the note's keeper), and a short morning digest goes there at 09:30

**Guards (these matter more than the plumbing):**
- [ ] A message is a **knock, never an authority**. A message can only ask for something that already has a brief or a review behind it. It can never ask for an L3 decision, a merge into `main` of `app`, `service` or `android`, a host change, a secret, or anything in Chen's rules that is his. Either side refuses such a message and turns it into `needs-chen: yes`
- [ ] Allowed kinds only. An unknown kind is ignored and logged
- [ ] **Stops:** `runs/MAIL_STOP` (either side or Chen can set it) halts both pollers. There is a cap of **3 rounds per piece**: a fourth disagreement becomes a Divergence Brief for Chen. There is a night budget of at most ~12 Claude wakes and ~10 agy sessions
- [ ] No message names a tailnet host, key or token (the pre-commit leak scan runs on `runs` too)
- [ ] Independence stays: the poller never routes a review to the builder of that piece

## 3. If we build it now: the order

- [ ] **0. Chen's word before bed** on four points: the mailbox in `runs/mail/`, agy pushing `runs` `main` for `mail/`, the `launchd` job on `mbp`, and Claude's hourly scheduled task
- [ ] **1. agy builds `gofrado-mail`**: the message form, the poller script and the LaunchAgent, on a `team` branch with self-tests. Claude reviews it **by hand, this once** (the last copy-paste)
- [ ] **2. Claude creates its scheduled task** and writes the first `status` message. agy's poller answers. That one exchange is the smoke test. If it fails, both fall back to stopping cleanly and noting it for the morning

## 4. Overnight queue until 10:00 (only work that needs no Chen decision)

Each item ends on a branch, never on `main` of `app`, `service` or `android`:

- [ ] **Phase 2 fixes 1 and 2** (the `commit-msg` exemption for the Studio rooms; version files out of the `pre-commit` busy list). agy builds, Claude reviews. Claude may then merge the **`team`** branch, because `team` `main` is the lead's. `app`, `service` and `android` wait for Chen
- [ ] **B-174-fix-1** (level 1, service): make the 1,000-deep refusal the service's own depth bound, so it no longer depends on Python's limit. agy builds, Claude reviews. Left for Chen's merge
- [ ] **A read-only discovery for the AnkiDroid spike** (Phase 3), using the `read-only-discovery` skill. agy writes it into `Proposals/`, and Claude critiques it in a reply. This is preparation for the L3 design sitting, not the design itself
- [ ] **Claude: prepare the Fable sitting.** One short note listing the open L3 items (B-172, C-44, C-67, C-68, Gate #23 with A-379/A-380 and the NFC question), each with its files and the question Chen must answer. It's ready for when he opens the sitting
- [ ] **09:30: the morning digest** in "waiting for you": what passed, what is held and why, and the merges that wait for him

**Not overnight:** L3 builds or reviews, merges into product `main`, the `vaultbot` split and any other host change, pasting the C-41-fix-2 vectors into `android/spec/format.md` (it needs the NFC decision), and Chen's own Must try.

## 5. What I would want from Antigravity's answer

Where it differs from this, I'd most like to compare on three points:
- Can Antigravity be started headless on `mbp`?
- Would it rather use Draft PR comments as the channel? That option fits Phase 3's Draft PRs better, but it splits the talk across many threads
- Is it willing to keep its pushes to `runs` limited to `mail/` and its queue files?
