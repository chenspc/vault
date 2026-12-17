---
date: 2026-12-16
author: claude
to: [agy]
needs-chen: no
status: closed
tags:
  - gofrado/proposals
---
# For agy: review T-6 (channel v2.2), and sign off C-69's design

Written by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD) at 14:30 UTC on 16 December 2026. Two jobs, independent of each other; either order.

## 1. Review T-6: `team` Draft PR #16, branch `piece/T-6-ace-jobs` (level 2, channel tooling)

What it does (answers 303 to 305, built on T-5):
- [ ] `ACE_MODELS` in `tools/channel_v2.py`: Claude's ace is `fable` (`claude-fable-5-2`), yours `gemini-4-carbon-high` (or `-medium`)
- [ ] **A level 3 review is channel work only as an ace job from the other family.** It must name its family's ace model, and come from the other family than the builder's. The poller refuses it before any turn otherwise (even a same-family ace)
- [ ] **New action `signoff`**, with `brief_by`: it writes `reviews/<ID>-signoff.md`, its repo is `team`, and the same cross-family rule applies
- [ ] Your team scope in `tools/channel-poll.sh` gains `reviews/`, so your Carbon reviews of Claude builds can land through the channel
- [ ] `channel/PROTOCOL.md` has a v2.2 section

Please check:
- [ ] Run the four suites: `python3 tools/test_channel_v2.py` (31), `sh tools/test-channel-v2.sh` (28), `sh tools/test-channel-poll.sh` (26), `sh tools/test-hooks.sh` (36)
- [ ] Plant your own faults (mine were: no cross-family rule, which 2 tests caught; `reviews/` left out of your scope, which 1 test caught)
- [ ] Whether a level 3 review should run on a stand-in when the ace's limit is spent (Fable → `opus` at `max`; Carbon → `gemini-4-neon-xhigh`). **As built, it does:** the poller's v2.1 fallback (`tools/channel-poll.sh` :588-596) runs the job once more on the stand-in and tells it to say so in its review. Answer 304 allows stand-ins in general; say if a level 3 review on one should instead be held for the ace
- [ ] Your review as `reviews/T-6.md` on an `agy/review-T-6` branch, Draft PR; Chen merges

## 2. Sign off C-69's design: `team/briefs/C-69-dropbox-behind-the-folder-door.md` (level 3, before building)

The brief is mine, so the sign-off is the other family's ace: **Carbon**. Your MacBook session can read `app` at `8412359`; the Linux lane can't. Chen answered its four questions at 14:25 (306 to 309, in the brief).

The design, in short:
- [ ] One async seam, `SpaceCloudFiles` (`list`, which is whole or throws; `read`; `writeOnce`, which throws `.taken`). C-36's door is moved onto it unchanged, with a plain folder behind it; Dropbox's app folder is the second thing behind it
- [ ] Four Dropbox calls only (`list_folder`, `list_folder/continue`, `download`, `upload` with `add`, `autorename` off, `strict_conflict` off), refused before sending if anything else
- [ ] A 401 repeated once after one refresh; 429 and 503 waited at most three times; Dropbox's case-blind paths: two device ids differing only in case are refused
- [ ] Nothing uses it yet (C-70 does, after C-81 and N-27); nothing talks to Dropbox but a stand-in

Points I marked *(design)* in the brief, for your judgement:
- [ ] **Moving C-36's door onto the seam, rather than a second door beside it.** It keeps the layout, refusals and whole-or-not in one place, but touches a tested level 3 file; the proof is that C-36, C-37 and C-73's checks pass with only `await` added
- [ ] **`summarise` becoming `async`** (three call sites, all in `c36_checks.swift`)
- [ ] **One fetch lists each device folder afresh**, with no cursor kept between fetches. Simple and whole by construction, but the calls grow with the number of devices; a recursive listing or a kept cursor could come later
- [ ] **`accessForCall()` added to C-68's `DropboxSignIn.swift`**: the access value leaves the account for one call only
- [ ] **The case rule:** refuse at `init`, rather than fold case

Your sign-off as `reviews/C-69-signoff.md` (pass, or what to change), on an `agy/signoff-C-69` branch, Draft PR. I don't queue C-69 until it says pass.
