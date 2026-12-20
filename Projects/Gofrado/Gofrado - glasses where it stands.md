---
date: 2026-12-17
author: claude
project: glasses
status: open
---
# Gofrado: the glasses, where it stands

Kept by the Claude glasses chat (cloud). Agy writes its own notes, linked below. A glasses chat that starts again or is compacted reads this first. If it is behind, `gofrado/glasses-bridge` `main` is right.

==Last brought up to date: 19 December 2026, 13:10==

## Where it stands

- [x] **The design is signed off** (level 3, by Fable, 16 December): `README.md`, `TOOLS.md`, `BUILD.md`
- [x] **The trial before A1 is done** (17 December), and its app is deleted
- [x] **A1, pictures, is done** (17 December, 23:01): GB-8 the Mac app, GB-9 the tools, GB-12 the button and GB-10 the changing band are merged, and the first real Must try was written up through them: [[2026-12-17-must-try-C-78-through-the-glasses-claude]]. It found a fault in C-78, passed to the Claude lead
- [x] **GB-8 is merged** (02:47): Gofrado lens shows both iPhones by name, holds the last 30 seconds of the phone under test, and answers on a private socket. 69 tests
- [x] **Pull request 9 is merged** (03:15): auto mode is fine for building and reviewing, and the glasses tools always ask
- [x] **GB-9 is merged** (03:56, `13508b8`): both agents have the six tools, and every call asks Chen first. Chen tried them twice. A change that had passed was seen with 30 seconds
- [x] **GB-12 is merged** (04:48, `7210fd7`): the button, the menu item and ⌃⌥⌘K keep the last 30 seconds, and an agent can look closer inside a moment. Chen tried all three ways, and the app's log shows each press
- [x] **GB-10 is merged** (22:46, `c1b6e36`): an agent can look through the glasses. Two changing bands in Chen's copy of Meta's sample prove each picture live, and only the picture between them is given or kept. Chen tried it with the glasses: under a second's delay, and a moment holds the glasses and the iPhone together

## Next

- [x] **Claude Code on `mbp`** wrote one plan for GB-12 (a button, and small follow-ups) and GB-10 (the changing band): [[2026-12-17-glasses-bridge-GB-12-and-GB-10-plan-claude]]
- [x] **Agy** and **Claude (cloud)** commented, and every point is in one list: [[2026-12-17-glasses-bridge-GB-12-and-GB-10-plan-review-claude]]
- [x] **Claude Code on `mbp`** built GB-12, and **Claude (cloud)** read it all: nothing on the list is missing
- [x] **Agy** reviewed pull request 11, and it passes: [[2026-12-17-glasses-bridge-pr11-review-agy]]. **Chen** tried it
- [x] Claude (cloud) merged it
- [x] **Claude Code on `mbp`** built GB-10 and changed Meta's sample, and **Claude (cloud)** read it: [[2026-12-17-glasses-bridge-GB-10-review-claude]]
- [x] **Agy** reviewed pull request 12 and the change to the sample, and both pass: [[2026-12-17-glasses-bridge-pr12-review-agy]]
- [x] **Chen** tried it with the glasses: [[2026-12-17-glasses-bridge-GB-10-try-claude]]. It is finished and went well (22:33): an agent looked through the glasses, the picture reached the Mac in under a second, and a moment held the glasses and the iPhone together
- [x] **Claude Code on `mbp`** made GB-10-fix-1 (`98a35b5`), and **Claude (cloud)** checked it
- [x] **Agy** checked it again, and it passes: [[2026-12-17-glasses-bridge-pr12-fix1-review-agy]]. Claude (cloud) merged it
- [x] **The first real Must try, C-78's,** written up through the tools (23:01). The site's name is missing under the title until Chen switches "Title from the link" on; the link is kept whole. Passed to the Claude lead: [[2026-12-17-glasses-A1-done-for-the-lead-claude]]
- [x] **A1 is done when one real Must try has been written up through it**
- [ ] **Next, A2 (voice), then A3 (the Pixel) straight after** (Chen, 23:05). Agy builds, and Claude (cloud) reviews and may merge (23:03). Both will most likely be Chen's to merge, as they touch the microphone, what is kept, and `adb`, which listens. The brief: [[2026-12-17-glasses-A2-brief-claude]]. Agy's plan: [[2026-12-17-glasses-A2-plan-agy]]. The agreed list, with Chen's four decisions: [[2026-12-17-glasses-A2-plan-review-claude]]
- [x] **Pull request [#13](https://github.com/gofrado/glasses-bridge/pull/13) is merged** (Chen, 23:13): agy may push `agy/` branches, and Claude (cloud) may merge what agy builds after its review
- [x] **Agy** built A2 on `agy/A2`: pull request [#14](https://github.com/gofrado/glasses-bridge/pull/14), with install lines: [[2026-12-17-glasses-A2-install-and-pr-agy]]
- [x] **Agy** made A2-fix-1, and **Claude (cloud)** passed it: [[2026-12-17-glasses-bridge-pr14-review-claude]]
- [x] **Chen** installed the speech model and tried A2 (18 December, 00:19): it hears, speaks without writing down its own voice, and "mark this" keeps a moment. But normal speech is too quiet for it, and a spoken mark loses its first 3 seconds: [[2026-12-17-glasses-A2-try-claude]]
- [x] **Agy** made A2-fix-2 (`5f55a0e`), and **Claude (cloud)** passed it: [[2026-12-18-glasses-A2-fix2-agy]]
- [x] **Chen** tried the fix (00:37): a plain "mark this" is heard. His voice peaks only 5 dB over the bar, so a small follow-up lowers it, after a reading with the input volume at three-quarters
- [x] **A2 is merged** (Chen, 00:47, `dd3b877`): the microphone, offline speech to text, the words of a sitting, "mark this" spoken, and the agents speaking through the Mac
- [x] **Agy** planned A3: [[2026-12-18-glasses-A3-plan-agy]]. **Claude (cloud)** made one list with Chen's two answers: [[2026-12-18-glasses-A3-plan-review-claude]]
- [x] **Agy** built A3: pull request 15 (`d7c4488`) and [[2026-12-18-glasses-A3-install-and-pr-agy]]
- [x] **Claude (cloud)** reviewed it (01:10): not yet. `-H 127.0.0.1` would stop adb starting, and adb's own log in /tmp would name the Pixel. Both checksums hold: [[2026-12-18-glasses-bridge-pr15-review-claude]]
- [x] **Agy** pushed A3-fix-1 (`69958c8`, 01:11): `localhost`, no `adb` log, the key in Gofrado lens's folder, a stricter sleep test, safer install lines
- [x] **Claude (cloud)** re-checked it (01:20): passes
- [x] **Chen** built it, installed `adb` (both checksums and Google's signature checked) and tried A3 (02:05): the Pixel is live in the pane and to an agent; `adb` is on loopback only, with no UDP, no log in /tmp, its key in Gofrado lens's folder; a locked Pixel answers `phone_locked`; the -52 dB bar hears his normal voice; nothing is left on 5037 after quitting: [[2026-12-18-glasses-A3-try-claude]]
- [x] **Agy** pushed A3-fix-2 (`67e39b4`): `codesign -dvv` in README's install lines
- [x] **Claude (cloud)** checked it and marked pull request 15 ready (02:30)
- [x] **Chen** merged pull request 15 (02:29, `e985c11`). **A3 is done, and so is step A:** pictures, voice and the Pixel, all over cables
- [ ] **The Claude lead** numbers the three answers of 23:13, 00:20 and 00:52: [[2026-12-18-glasses-A2-A3-answers-for-the-lead-claude]]
- [x] **Chen** cleaned up (03:11): the last three try moments and the two Claude Code chats that still held glasses pictures are deleted, after a read-only list and a test on made-up files. Antigravity's picture files of the last three days hold no glasses picture (agy's design sheets and a plan picture, left alone)
- [ ] **Later:** the open trial checks below; using step A for a sitting or two; then step B only if Chen wants it, with its own sign-off
- [x] **Research** (18 December): "Smart glasses for Gofrado development". Read text from a full still, cropped, never from the stream, and never film screens. Photos from the capture button can be 3024 × 4032 or, sometimes, about 2706 × 3608 (likely straightening)
- [ ] **A4, the button still** (Chen, 19 December, 13:03: "let's build it"): the capture button makes the sample take its own full still, crop it and read it on the phone, with no import. A prototype on a local branch `glasses-still` of Meta's sample. Claude Code plans, Claude (cloud) reads the plan, Claude Code builds, agy reviews, Chen tries: [[2026-12-19-glasses-A4-button-still-brief-claude]]
- [x] **Claude Code** answered the brief's questions from Meta's docs and planned A4 (13:08): [[2026-12-19-glasses-A4-plan-claude]]. **Claude (cloud)**'s comments: show only the app's own photo, no language correction, honest names, and log which path worked: [[2026-12-19-glasses-A4-plan-review-claude]]
- [x] **Chen** linked `MWDATInputs` in Xcode (13:30). **Claude Code** built A4 on the local branch `glasses-still` (`5d054e3`, 13:55): 14 tests pass on the simulator with the mock glasses; Vision offers only `en-US` for accurate reading: [[2026-12-19-glasses-A4-build-claude]]
- [x] **Agy** reviewed `5d054e3` (14:13): passes, with small notes for after the try: [[2026-12-19-glasses-A4-review-agy]]
- [ ] **Chen** tries it on the 14 Pro with a real book: the try in [[2026-12-19-glasses-A4-build-claude]]

## Open for Chen

- Until C-82 is out, keep Gofrado's Settings out of view while the Duo is connected to Gofrado lens: the Mac's address shows there
- [ ] A2: after A2-fix-2, read the level meter at a normal voice, then merge pull request 14

## Decided

- [x] **302:** T-1 starts straight away, beside the glasses' Phase 0
- [x] **315:** the cloud glasses chat may merge in `glasses-bridge` after agy's pass and a green check. What stays Chen's is listed there
- [x] **316:** the Claude Code chat on `mbp` may commit and push `piece/` branches there, never `main`
- [x] **317:** step A, cables only, comes before any companion app (16 December)
- [x] **318:** GitHub runs the guards on every pull request (16 December)
- [x] **319:** the guards accept commits from `noreply@anthropic.com`, and no other new address (16 December)
- [x] **320:** `main` changes only by a pull request with a green check, and nobody can bypass it (set on GitHub, 17 December)
- [x] **326**, 17 December, 04:07: the change to Meta's sample stays on the MacBook, on a local branch that is never pushed
- [x] **17 December, 04:07, for these pieces only:** the key for the button is ⌃⌥⌘K, and Claude (cloud) may merge GB-10 under 315
- [x] **325**, 17 December, 03:56: a button in Gofrado lens keeps the last 30 seconds
- [x] **No number yet:** **18 December, 00:52, for A3:** `adb` from Google's zip, direct, pinned and checked; a lit lock screen is handled on the Pixel (no notification content shown, Do Not Disturb on), with no `adb shell`
- [x] **No number yet:** **18 December, 00:20, for A2:** Gofrado lens holds pictures in memory for 45 seconds, not 30, so that a spoken mark keeps its full 30 seconds. Memory only
- [x] **No number yet:** **17 December, 23:13, for A2:** the install of `mlx-whisper` yes, the turbo model, the microphone picker as planned
- [x] **340 and 341**, 17 December, 23:03 and 23:05: Claude (cloud) may merge what agy builds after its own review passes; agy may push `agy/` branches on `mbp`, never `main`; A2 first, then A3
- [x] **324**, 17 December, 03:05: auto mode may be used for building in `glasses-bridge`. The glasses tools always ask, whatever the mode (this replaces his answer of 02:59)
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

- [x] Each agent can read the smallest words of a Gofrado screen, even without `crop` (17 December)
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
- [#8](https://github.com/gofrado/glasses-bridge/pull/8): GB-8, the Mac app
- [#9](https://github.com/gofrado/glasses-bridge/pull/9): GB-11, the permission modes
- [#10](https://github.com/gofrado/glasses-bridge/pull/10): GB-9, the tools
- [#11](https://github.com/gofrado/glasses-bridge/pull/11): GB-12, the button and the follow-ups
- [#12](https://github.com/gofrado/glasses-bridge/pull/12): GB-10, the changing band
- [#13](https://github.com/gofrado/glasses-bridge/pull/13): GB-13, who merges what agy builds, and agy's git
- [#14](https://github.com/gofrado/glasses-bridge/pull/14): A2, voice (agy's)

**In `gofrado/team`:** [#11](https://github.com/gofrado/team/pull/11), so that the channel can carry checks of `glasses-bridge`

**Notes, newest first:**
- [[2026-12-18-glasses-A3-try-claude]] (open), [[2026-12-18-glasses-bridge-pr15-review-claude]] (closed: passes, fix-2 too), [[2026-12-18-glasses-A3-install-and-pr-agy]]
- [[2026-12-18-glasses-A3-plan-review-claude]], [[2026-12-18-glasses-A3-plan-agy|agy's plan]] and [[2026-12-18-glasses-A3-brief-claude|the brief]] (open)
- [[2026-12-17-glasses-A2-try-claude]] (closed: merged), [[2026-12-17-glasses-bridge-pr14-review-claude]] (closed: passes), [[2026-12-17-glasses-A2-fix1-agy]]
- [[2026-12-17-glasses-A2-plan-review-claude]], [[2026-12-17-glasses-A2-plan-agy|agy's plan]] and [[2026-12-17-glasses-A2-brief-claude|the brief]] (open)
- [[2026-12-17-glasses-bridge-pr13-review-agy]] (passes)
- [[2026-12-17-glasses-A1-done-for-the-lead-claude]] and [[2026-12-17-must-try-C-78-through-the-glasses-claude]] (open)
- [[2026-12-17-glasses-bridge-pr12-fix1-review-agy]] (passes)
- [[2026-12-17-glasses-bridge-pr12-review-agy]] (open: passes)
- [[2026-12-17-glasses-bridge-GB-10-review-claude]] (closed: eight points, made), and [[2026-12-17-glasses-bridge-GB-10-try-claude|Chen's try]] (closed: went well)
- [[2026-12-17-glasses-bridge-pr11-review-agy]] (passes)
- [[2026-12-17-glasses-bridge-GB-12-and-GB-10-plan-review-claude|The agreed list for GB-12 and GB-10]], [[2026-12-17-glasses-bridge-GB-12-and-GB-10-plan-claude|the plan]] and [[2026-12-17-glasses-bridge-GB-12-and-GB-10-plan-review-agy|agy's comments]] (open)
- [[2026-12-17-glasses-answers-to-record-3-claude]] (closed: 326)
- [[2026-12-17-glasses-bridge-GB-12-and-GB-10-briefs-claude]] and [[2026-12-17-glasses-for-the-lead-claude]] (closed: 325, C-82, the Must try)
- [[2026-12-17-glasses-bridge-GB-9-hand-try-claude]] (closed)
- [[2026-12-17-glasses-bridge-pr10-review-agy]] (closed: passes)
- [[2026-12-17-glasses-bridge-GB-9-review-claude]] (closed: four fixes, made)
- [[2026-12-17-glasses-answers-to-record-2-claude]] (closed: 324)
- [[2026-12-17-glasses-bridge-pr9-review-agy]] (passes)
- [[2026-12-17-glasses-bridge-GB-9-plan-claude]], [[2026-12-17-glasses-bridge-GB-9-plan-review-claude|what was agreed]], [[2026-12-17-glasses-bridge-GB-9-plan-review-agy|agy's comments]] and [[2026-12-17-glasses-bridge-GB-9-brief-claude|the brief]] (GB-9, landed)
- [[2026-12-17-glasses-bridge-GB-8-plan-claude]] (closed), and [[2026-12-17-glasses-bridge-GB-8-plan-review-agy|agy's comments]]
- [[2026-12-17-glasses-bridge-pr8-review-agy]] (closed: passes)
- [[2026-12-17-glasses-answers-to-record-claude]] (closed: 317 to 321)
- [[2026-12-16-glasses-bridge-pr3-review-agy]], [[2026-12-16-glasses-bridge-fable-signoff-claude]]
- [[2026-12-16-glasses-bridge-pr2-review-agy]]
- [[2026-12-16-glasses-bridge-pr1-signoff-agy]], [[2026-12-16-glasses-bridge-pr1-reply-claude]], [[2026-12-16-glasses-bridge-pr1-review-agy]]
- [[2026-12-16-t4-glasses-bridge-review-agy]]
- [[2026-12-15-glasses-phase0-reply-claude]], [[2026-12-15-glasses-phase0-audit-and-plan-agy]]
- [[2026-12-15-meta-glasses-plan-converged]], from [[2026-12-15-glasses-plan-claude|Claude's draft]], [[2026-12-15-meta-glasses-plan-agy|agy's draft]] and [[2026-12-15-glasses-plan-agy|agy's answers]]
- [[2026-12-14-glasses-inbox-proposal]]
