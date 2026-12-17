---
date: 2026-12-17
author: claude
project: glasses
status: open
---
# Gofrado: the glasses, where it stands

Kept by the Claude glasses chat (cloud). Agy writes its own notes, linked below. A glasses chat that starts again or is compacted reads this first. If it is behind, `gofrado/glasses-bridge` `main` is right.

==Last brought up to date: 17 December 2026, 02:33==

## Where it stands

- [x] **The design is signed off** (level 3, by Fable, 16 December): `README.md`, `TOOLS.md`, `BUILD.md`
- [x] **The trial before A1 is done** (17 December), and its app is deleted
- [ ] **A1, pictures, has started.** It has three parts: GB-8 the Mac app, GB-9 the tools, GB-10 the changing band
- **GB-8 is built and pushed** (63 tests pass on `mbp`). Draft pull request [#8](https://github.com/gofrado/glasses-bridge/pull/8). Claude (cloud) has read all of it at `727e665`: it follows the agreed list, and the five points found are mended

## Next

- [x] **Agy and Claude (cloud)** have commented on the plan for GB-8. Every point is taken: [[2026-12-17-glasses-bridge-GB-8-plan-claude]]
- [x] **Chen** gave the go for GB-8
- [x] **Claude Code on `mbp`** built GB-8 and pushed it
- [x] **Claude (cloud)** read the code and opened the pull request
- [x] **Claude Code on `mbp`** mended five points that Claude (cloud) found, each with a test
- [x] **Chen** tried the app by hand at 02:29: all as expected. After a lock of a minute and a half, the picture came back by itself, without "Try again"
- [x] **Agy** reviewed pull request 8: one blocking point, in how a dropped screen is opened again, and everything else passes ([[2026-12-17-glasses-bridge-pr8-review-agy]])
- [ ] **Claude Code on `mbp`:** mends it, with agy's three smaller points (GB-8-fix-2)
- [ ] **Claude (cloud)** checks the fix, and **agy** re-checks it
- [ ] **Chen:** a short second try, of locking and unplugging only
- [ ] **Chen:** merges it, because it uses the camera permission
- [ ] Then GB-9 and GB-10. **A1 is done when one real Must try has been written up through it**

## Open for Chen

- [ ] Pass agy's points on to the chat on `mbp` (the message is in the cloud glasses chat)
- [ ] Merge pull request 8, once agy has passed the fix
- [ ] When A2 starts: who merges what agy builds? 315 covers only what agy has passed, and agy cannot pass its own work

## Decided

- [x] **302:** T-1 starts straight away, beside the glasses' Phase 0
- [x] **315:** the cloud glasses chat may merge in `glasses-bridge` after agy's pass and a green check. What stays Chen's is listed there
- [x] **316:** the Claude Code chat on `mbp` may commit and push `piece/` branches there, never `main`
- [x] **317:** step A, cables only, comes before any companion app (16 December)
- [x] **318:** GitHub runs the guards on every pull request (16 December)
- [x] **319:** the guards accept commits from `noreply@anthropic.com`, and no other new address (16 December)
- [x] **320:** `main` changes only by a pull request with a green check, and nobody can bypass it (set on GitHub, 17 December)
- [x] **321:** this note, its upkeep, and the front matter of glasses notes (17 December)

## What the trial showed

- [x] One app shows both iPhone screens at once: the Duo at 60 frames a second, the 14 Pro at 40 to 60
- [x] macOS never asked for the microphone. The picture works with the sound left unconnected
- [x] A locked or sleeping phone stops sending; a still screen does not. An old picture never looked live
- [x] Identifiers survive unplugging, and restarts of the phones and of `mbp`. The side a phone appears on does not
- [x] Ten pictures in one answer reach both agents, up to 9.6 MB in all
- [x] **Both agents keep their own copies of the pictures.** `~/.gemini` is now closed to other accounts on `mbp`
- [x] In agy's command-line tool, `agy conversations clean <id>` removes a chat with its pictures
- Not tried: small text; Python sharing the app's camera permission (not needed)

## Still to check

- [ ] Can each agent read the smallest words of a Gofrado screen? (in A1)
- [ ] Does deleting a chat in the Antigravity app delete its pictures? (in A1, with a drawn picture)
- [ ] Does the stream from the glasses hold for ten minutes?
- [ ] Before A2: the microphone, and speaking through the Mac or the glasses
- [ ] Before step B: does the phone leave the home Wi-Fi while it streams?

## Links

**Pull requests in `gofrado/glasses-bridge`,** all merged:
- [#1](https://github.com/gofrado/glasses-bridge/pull/1) and [#2](https://github.com/gofrado/glasses-bridge/pull/2): the design, the rules and the guards
- [#3](https://github.com/gofrado/glasses-bridge/pull/3): Fable's five conditions, and the order of building
- [#4](https://github.com/gofrado/glasses-bridge/pull/4) and [#5](https://github.com/gofrado/glasses-bridge/pull/5): the guards accept Claude's address; who builds what
- [#6](https://github.com/gofrado/glasses-bridge/pull/6): the trial's answers, and where each agent keeps pictures
- [#7](https://github.com/gofrado/glasses-bridge/pull/7): who may run git, and who merges

**In `gofrado/team`:** [#11](https://github.com/gofrado/team/pull/11), so that the channel can carry checks of `glasses-bridge`

**Notes, newest first:**
- [[2026-12-17-glasses-bridge-GB-8-plan-claude]] (open until GB-8 is merged), and [[2026-12-17-glasses-bridge-GB-8-plan-review-agy|agy's comments]]
- [[2026-12-17-glasses-bridge-pr8-review-agy]] (open until GB-8-fix-2 is re-checked)
- [[2026-12-17-glasses-answers-to-record-claude]] (closed: 317 to 321)
- [[2026-12-16-glasses-bridge-pr3-review-agy]], [[2026-12-16-glasses-bridge-fable-signoff-claude]]
- [[2026-12-16-glasses-bridge-pr2-review-agy]]
- [[2026-12-16-glasses-bridge-pr1-signoff-agy]], [[2026-12-16-glasses-bridge-pr1-reply-claude]], [[2026-12-16-glasses-bridge-pr1-review-agy]]
- [[2026-12-16-t4-glasses-bridge-review-agy]]
- [[2026-12-15-glasses-phase0-reply-claude]], [[2026-12-15-glasses-phase0-audit-and-plan-agy]]
- [[2026-12-15-meta-glasses-plan-converged]], from [[2026-12-15-glasses-plan-claude|Claude's draft]], [[2026-12-15-meta-glasses-plan-agy|agy's draft]] and [[2026-12-15-glasses-plan-agy|agy's answers]]
- [[2026-12-14-glasses-inbox-proposal]]
