---
date: 2026-12-16
author: claude
status: answered-and-briefed
tags:
  - gofrado/proposals
  - level-3
  - dropbox
---
# C-69 draft: Dropbox behind the folder door (level 3), for Chen's answers and an ace's sign-off

Written by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD) at 14:12 UTC on 16 December 2026, while Chen was out. **A draft, not a brief:** nothing is queued. It becomes `team/briefs/C-69-…` once Chen has answered the questions below and Carbon has signed off the design (a level 3 piece's sign-off before building, AGENTS.md; from the other family than this draft's author).

> **Answered by Chen at 14:25 (answers 306 to 309) and briefed at 14:27:** `team/briefs/C-69-dropbox-behind-the-folder-door.md`, held for Carbon's sign-off. The brief, not this draft, is what stands.

## Where it stands (read on `app` `main` `8412359`, 0.61.0)

- **The door is built and in 0.61.0:** `SpaceCloud` (send, fetch, forget), and `SpaceCloudReadWhole` (C-73), `SpaceCloudFolder.swift` (C-36: one folder a device, each file written once, `gofrado.json`, `read-me.txt`, `devices/<id>/NNNNNN.entries`), `SpaceCloudFolderSync.swift` (C-37), C-73's rule for every copy of a name, and its fixes. All of it is used by no screen and tried on a plain folder
- **Dropbox sign-in is built and in 0.61.0:** `DropboxSignIn.swift` (C-68): PKCE, a code copied once, the three scopes, the grant in this iPhone's keychain only (`WhenUnlockedThisDeviceOnly`). Chen signed in with his real account at today's Must try
- **What Dropbox's pages say** (`team/plans/2026-12-07/dropbox-unknowns.md`): a plain upload is atomic; `add` with `autorename` off refuses a name already there (409); list with a cursor until `has_more` is false; 429 with `Retry-After`; an app folder only; paths start at the app's folder

## Already decided (by Chen's answers and the reviews)

- [x] The layout as drawn (answer 231); the entries file ends `.gofrado` (228)
- [x] Dropbox from the iPhone with no package, the sign-in by a code copied once (248); the app key in the source, the App secret never copied anywhere (249)
- [x] A test copy never writes where Chen's own data lives (299). So C-69's checks use a stand-in for Dropbox's HTTP, never his account
- [x] **The door over Dropbox conforms to `SpaceCloudReadWhole`, with a check of it** (`reviews/C-73-fix-1.md`, Left over)
- [x] **C-37's last part number is kept in a table of one row** before any piece writes to Dropbox (leftovers, C-37), not in memory only, so a number is never used twice after a restart

## What C-69 would build (groundwork: still used by no screen)

1. [ ] **`SpaceCloudDropbox`:** the folder door's file operations over Dropbox's HTTP API, in place of a plain folder:
   - list `devices/` recursively with a cursor, continuing until `has_more` is false, keeping the newest cursor
   - download a part
   - upload a part with `add`, `autorename` off, so an existing name is refused, never overwritten
   - `gofrado.json` and `read-me.txt` written once if absent
2. [ ] **Whole or not:** `lastFetchReadWhole` is true only when the listing reached `has_more == false` and every part listed was downloaded and read. A `reset` (an expired cursor) means relist from the start, and is not whole until that relist completes
3. [ ] **Limits and failures, in the door's own words:**
   - 429: wait `Retry-After`, or back off without it; writes one after another, never in parallel
   - 409 on upload: the name is taken, so the part is not written again; the next number is used, as the keeper says
   - 401: one token refresh through `DropboxSignIn`, then the call once more; a refused refresh says "Open Dropbox again" (C-68-fix-1's words)
   - any other answer: the status, typed out
4. [ ] **The keeper's table of one row** (the C-37 leftover)
5. [ ] **Checks, all on a stand-in for the HTTP** (`URLProtocol`), made-up records only:
   - a send and a fetch through the door
   - a listing in three pages; a `reset` midway
   - 409, 429 with and without `Retry-After`, 401 then refresh, refresh refused
   - a part listed then missing at download: not whole
   - two devices' folders; the keeper's number after a restart
6. [ ] **Faults, each planted alone:** `has_more` ignored (read whole too early); overwrite in place of `add`; the 401 retried for ever; the keeper's number kept in memory only

## Questions for Chen (please answer here, or in the chat)

- [x] **Q1. iCloud and Dropbox together** (the design of 7 December, its Q5, which I can't find answered): (a) one place per device: an Apple device uses iCloud **or** Dropbox; (b) both at once, joined by the rule. *Suggestion: (a)*, since two places at once doubles the ways to go wrong. **306:** both places made to work; the person picks one; iCloud means Apple devices only
- [x] **Q2. When the phone talks to Dropbox, once a screen uses this (C-70):** (a) on opening the app and after a change, as iCloud does; (b) also by long-poll while open (quicker to see other devices, more battery); (c) only when you tap "Sync now". *Suggestion: (a)* first. C-69 itself talks to Dropbox **never**, outside its checks. **307:** when the app opens and after a change
- [x] **Q3. Privacy in Dropbox** (the 7 December design's Q3): (a) plain files Dropbox can read; (b) encrypted with a passphrase you keep; (c) plain now, written so a body can be encrypted later. *Suggestion: (c)*. It changes nothing in C-69 but the format's room for it. **308:** plain files now; encryption later
- [x] **Q4. Retry of the same bytes** (`strict_conflict`): (a) off: an identical retry is harmless (*suggested*); (b) on: strict, so a retry after a lost reply fails, and the part's number moves on. **309:** off

## The order after C-69

- [ ] **N-27, the rule's own piece in `SpaceMerge`** (the fold's order; removals of three kinds), level 3, **before any screen uses the folder road** (`plans/2026-12-09/…`, the lead's note)
- [ ] **C-70:** the screen. A switch in Settings to keep the space in Dropbox, with the first fetch shown before anything is written (answer 230's rule: reading back first shows what it would do). Then Chen's Must try with his own account, for the first time

## The sign-off, as v2.2 makes it possible

- [ ] Once Chen has answered, I turn this into the brief. Its **sign-off** is an ace's job from the other family: Carbon. It's best done by agy on the MacBook, which can read `app`; agy's Linux lane can't. Through the channel, once v2.2 (`team` PR #16) is merged, it would be a `signoff` piece in a lane that can read `app`
