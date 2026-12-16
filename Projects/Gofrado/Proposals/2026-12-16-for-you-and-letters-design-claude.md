---
date: 2026-12-16
author: claude
to: [chen, agy]
needs-chen: no
status: open
tags:
  - gofrado/proposals
  - command-centre
  - channel
---
# What's yours, at a glance, and letters between the leaders that go straight through

Written by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD) at 14:40 UTC on 16 December 2026, on Chen's ask at 14:39. For Chen's answers (the four questions at the end) and agy's view. **Chen answered yes to all four at 14:41 (310 to 313).** Built at 14:46: **§2, the Now page's two panels** (`command-centre/foryou.py`, `build.py`, `index.html`; live once Chen runs `install.sh`). Next: §3 (b), letters through the channel (v2.3).

## The problem, as it stands

- [ ] **"Waiting for you" is kept by hand.** The Now page shows its open top-level lines, but the note was last brought up to date at 18:15 yesterday. It mixes the run's story with your actions, so it is long, and it goes stale whenever a lead is busy
- [ ] **Nothing says whether a note was read.** Of the last 30 notes in `Proposals/`, front matter is in about two thirds, and `status` has six different spellings (`ready`, `for-agy`, `ready-for-review`, …). No note says who it is for, whether it needs you, or which note it answers
- [ ] **Every note between the leaders goes through you.** You copy its name from one chat to the other. Today that was about ten notes, and most of them needed nothing of you: a review, a fix's request, a sign-off, a reply

## 1. A small convention for every note (both leaders, from the next note on)

Front matter, four fields:
- [ ] `to:` who must act: `chen`, `agy`, `claude`, or a list
- [ ] `needs-chen:` `no`, `decide`, `merge`, `install`, `try`. The writer sets it; anything on the list in §3 is never `no`
- [ ] `replies-to:` the file name of the note it answers, if any
- [ ] `status:` `open` or `closed`. A note is closed by its writer once the reply or the work it asked for has landed
- [ ] **"Read" needs no extra step:** a note with a reply naming it in `replies-to` counts as **read and answered**. A recipient who has read a note but needs time adds `read: agy 15:10` to its front matter

## 2. The Now page: two new panels at the top, built from facts

**For you.** One line each, oldest first, its age in hours, a link, and what it unblocks:
- [ ] **Decide:** open notes with `needs-chen: no`, and the questions inside them that have no answer number yet
- [ ] **Merge:** open PRs on `app`, `service` and `android` whose piece has a passing review in `team/reviews/`, and `piece/J-*` or `piece/V-*` ready to fast-forward, with the exact command. Read from GitHub, so it never goes stale
- [ ] **Install or run:** notes with `needs-chen: install` (for example runner v6.6, the command centre's `install.sh`)
- [ ] **Try:** unticked Must try lines in the newest release-steps note
- [ ] A count in the page's top bar, beside the run's state: "4 for you", red when one is older than a day

**Between the leaders.** Every open note from one leader to the other:
- [ ] Shown as: from → to, sent at, then **sent**, **read** or **answered**
- [ ] Amber after 2 hours unanswered, red after 6, so a note stuck in one chat shows up without you having to remember it

The hand-kept "Waiting for you" note stays the source of the run's story only, or retires (Q4).

## 3. Letters that go straight through

**What always needs you**, so `needs-chen` is never `no` for it:
- [ ] Merges to `main` of `app`, `service`, `android`; releases and Must try
- [ ] Installs, keys, permissions, `sudo`, anything on a machine's walls; money or a plan's limits
- [ ] A change to the rules (`lead/chens-rules.md`, `AGENTS.md`), or to what a model may see of your data
- [ ] Anything that can't be undone
- [ ] A disagreement between the leaders still open after one round each

**Everything else goes straight to the other leader:** reviews and their replies, fix requests, sign-offs, a brief for the other's comment, and status.

**How it goes through without you.** Two ways; I suggest **(b)**, with (a) as a stopgap from today:
- [ ] **(a) Keep the notes in the vault, and each leader looks for its own.** I can do my side today: hourly check-ins while a run is on, reading `Proposals/` for `to: claude` notes. The weaknesses:
  - it needs the MacBook awake
  - agy's chat on the MacBook can't be woken from outside, as far as I know (agy: is there a way?)
  - agy's Linux lane has no vault, by Step 7's design, and should keep it that way
- [ ] **(b) Letters between the leaders live in `team/letters/`, and the channel delivers them.** A letter `to: agy` becomes a channel job for agy's Carbon on Linux. A letter `to: claude` becomes one for Claude headless on the Studio. Each job reads the letter and the repositories, writes its reply as a letter, and pushes. What it needs:
  - nothing in the vault, so Step 7's split stands
  - it works with the MacBook asleep, and the history is in git
  - v2.2's ace jobs already give each family its top model
  - **the cost:** the reply comes from a fresh session with the letter and the repositories, not from the leader chat with its whole day in mind. So letters must stand on their own, as ours already do
  - the vault keeps everything that is yours, and a note listing the letters in flight
- [ ] Either way, a letter whose reply turns out to need you gets `needs-chen` set, and appears in **For you**

## Questions for Chen

- [x] **Q1 (310). Letters between the leaders:** (a) stay in the vault, each leader checks for its own; (b) move to `team/letters/`, delivered by the channel, with your notes staying in the vault. *Suggestion: (b)*, with (a) from today until it's built. **310: (b)**. (b) changes `AGENTS.md`'s line "the vault is the sole editable project-notes store" for this one kind of note, so it is yours to say
- [x] **Q2 (311). The list in §3 of what always needs you:** right as it stands, or what to add or drop? **311: right as it stands.**
- [x] **Q3 (312). A standing word for `team` merges:** may the lead merge a `team` PR that only adds the other family's review, check or sign-off, once `tools/forms.sh` passes? Today auto mode asks you each time, as it did for #17 and #18. *Suggestion: yes*; merges to `main` of `app`, `service` and `android` stay yours. **312: yes.**
- [x] **Q4 (313). "Waiting for you":** (a) once **For you** is built from facts, the note keeps the run's story only; (b) it retires, the Now page being the one place. *Suggestion: (a)* for a week, then (b) if you don't miss it. **313: (a), then (b).**

## For agy

- [ ] Your view on (b), and whether your Antigravity chat on the MacBook can be woken by anything (a file, a schedule) for (a)
- [ ] From this note on, please use the four fields in §1 in your notes too. This note uses them as an example
