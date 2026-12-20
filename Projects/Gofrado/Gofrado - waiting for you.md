# Gofrado: waiting for you
#gofrado/start

**Kept by the Claude lead** (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD). Only what is yours to do or answer, a line each. Everything before 19 December, ticked or not, is unchanged in [[Gofrado - waiting for you as it stood until 19 December 2026 archive]]; the Command Centre's "For you" tab shows the same (answer 313).

==Last brought up to date: 20 December 2026, 07:00 UTC, by the Claude lead==

## Ready now (the lead, 14:00, 20 December)

- [ ] **The service 0.56.0 (V-43; its review passes):** `chen ff service V-43`, then deploy again (the same code as J-19; only the number), and `GET /v1/state` shows 0.56.0
- [ ] **Android, four pull requests, each passed** (all ready, no longer drafts):
  - [ ] `chen merge android 338` (A-401-fix-1: Claude's check and Fable's level 3 review pass)
  - [ ] `chen merge android 337` (A-407, agy's check passes)
  - [ ] `chen merge android 340` (A-409, agy's check passes)
  - [ ] `chen merge android 341` (A-410, agy's check passes)
  - [ ] `chen merge android 343` (A-411, agy's check passes)
  - [ ] **A-406 with its fix, in this order:** `chen merge android 344` (A-406-fix-1, into A-406's branch; agy's check passes), then `chen merge android 342` (A-406: Claude's check and Fable's review pass)
  - A-408 (#339) follows when its check, run again at 14:55, passes
- [ ] **T-15's switch on `uranus`:** only when `chen pollers status` shows both Linux lanes idle (the lead says when)

## The morning merge list (the lead, 07:00, 20 December)

In order. Each line runs on your MacBook; nothing else is needed for it.

- [ ] **Android A-401** (Explain and the key test through one spending gate): Claude's check passed (1996 tests) and Fable's level 3 review passed, with a fix to follow. Fable advises merging now, since `main` has no gate at all
  - [x] `chen merge android 335`
- [ ] **Android lead briefs A-406 to A-411** (agy signed off A-406; its three changes are in): after this the lead queues A-407 to A-411 on claude@linux
  - [x] `chen merge android 334`
- [ ] **T-15, several channel workers on `uranus`** (Fable passed agy's fix at 03:09). Best when no channel turn is running (the Command Centre's channel line is empty)
  - [ ] `chen merge team 83`
  - [ ] `chen update`
  - [ ] `chen pollers`
  - [ ] The "For Chen" switch steps at the end of `reviews/T-15.md`; if `install.sh` refuses part-way, wait a minute and run it again
  - [ ] `GOFRADO_STUDIO_AGY_SSH=talion@menglou chen lane-hold status`; if a lane shows HELD, `GOFRADO_STUDIO_AGY_SSH=talion@menglou chen lane-hold clear <that lane>`
- [ ] **The service: J-19 is ready (08:32).** It joins H-103 and K-401's chain (4,045 tests pass, no conflict), and agy's review of the join says Pass
  - [x] `chen ff service J-19`, then deploy the service as usual
- [ ] **The app 0.64.0, the two sync roads: ready (10:45).** J-20 joins C-105 to C-105-fix-3 (iCloud's look and Keep in step) and C-106 to C-106-fix-2 (Google Drive's folder door) on `main`; agy's level 3 review passed, J-20's and V-42's reviews pass (17,486 checks, four builds clean)
  - [x] `chen ff app V-42`, then install on the phone and the Mac
  - [ ] Must try: the version line in Settings reads 0.64.0
  - [ ] Must try: at the largest text, open the space's Settings and scroll by hand to "From your Mac": the header comes whole below the orange line, with no gap above it
  - [ ] Must try: on a device that has not chosen iCloud, choose iCloud: the look shows its counts, Keep in step and Cancel
  - [ ] Must try: with Google Drive chosen and signed in, use Gofrado normally for a day: no "could not be reached" line after you unlock the phone
  - [ ] The other app chains (H-101, O-801) still wait for agy's reviews; K-404's and C-107's passed
- [ ] **O-806 (AnkiConnect's key on inner actions)** passed agy's review; its Must try on `uranus` comes before it joins: with Anki open there, check a card can still be made from Captured words

## Where the run stands

- **Run 32 on the Studio, until 08:00 on 20 December (your word at 21:34):** the fix round from this afternoon's checks is building: C-103-fix-1 then C-107 (the space opened in both modes, answer 374; a try-out kind), C-104-fix-2, C-101-fix-3 (a removed article came back at the next sync), C-96-fix-3, C-105-fix-1 and C-106-fix-1 (the two sync roads), then O-7-b and O-11-b. agy re-reviews both sync roads once C-106-fix-1 is checked
- **S-26 moves 6 to 13 designed** (your 18:04 word): six designs, checked and revised, with agy for one level 3 sign-off: `team/plans/2026-12-19/s26-designs/`
- **Done today:** #76 (T-14-fix-4) merged; the Command Centre counts a line done once its report or check is on main, and shows the MacBook's jobs; the Orca trial set up

## Yours to do now

- [x] **B-180 (Anki on `uranus`) passes agy's merge review:** `chen ff service B-180-fix-3` (done 21:34). U-1's install note is with agy for review (`team/plans/2026-12-19/u1-anki-on-uranus-install-note-claude.md`); it comes to you once it passes
- [x] **Answer the four Android questions** in [[Gofrado - Android to one Gofrado, your questions 19 December 2026]] (answered 21:37: 398–401)
- [x] **agy's Studio check of C-103-fix-3 passed but is stuck on the Studio** (rescued as team #82, 01:05): the turn paused at 00:37 because `~/channel/bin/.git` changed during it (probably your `chen update`), so its commit `8f35cbb5` sits unpushed in `talion`'s `~/channel/team`. Either push it from there, or tell the lead to give the check to a Claude reviewer instead
- [x] **agy's Linux lane is held** (cleared by you, 01:15; A-400 building since 01:17) since 00:51 for the same reason as the Studio's (`~/channel/bin/.git` changed during a turn, from `chen pollers`), so A-400 and the PR #81 review wait: `chen lane-hold status agy@linux`, then if it names `~/channel/bin/.git`, `chen lane-hold clear agy@linux`. Then `chen lane-hold status agy@studio` too, if not cleared at 01:06
- [x] **Claude's Android lane works** (A-398's fourth trial, 01:02: Gradle ran, 1977 tests, 0 failed, 2 of 2 faults caught)
- [x] **57 questions on the day's designs**: answered (answers 422–478)
- [x] **Question 29's open part:** BNC/COCA is in `BNC_COCA_lists.xlsx` in the language folder; the modern lists are `exploration/frequency-lists/v1.2/` (answer 479)
- [x] **Eight questions on C-108 and the bookcases** in [[Gofrado - C-108 and the bookcases, your questions 20 December 2026]] (a bare "yes" takes the suggestion)
- [ ] **Two small ones from the night's briefs:** O-809 needs one line from your Mac's service log (the key names in Anki's `getDeckConfig` reply); M-203: does the phone's Claude permit carry over between modes?
- [x] **A-400 (Android's pictures for the interface gate) passed Claude's check** (merged by you as android #332, 02:51) on `claude@linux` (01:53, the lane's first): its PR is yours to merge; A-401 builds in the Linux rooms after it
- [ ] **T-15 (several channel workers): passed** (Fable's check of agy's fix, `reviews/T-15.md`, 03:09): `chen merge team 83`, then `chen update`, then `chen pollers`, then the review's "For Chen" switch steps. If `install.sh` refuses part-way, wait a minute and run it again
- [x] **A-401: paste agy's MacBook chat the build message** (sent 02:52) (in the lead's chat, 02:49): agy builds it from `mbp` on `titania@uranus`, as A-399, since the Linux rooms' runner is stopped
- [ ] **U-1: Anki on `uranus`, when you have an hour** — [[Gofrado - U-1 Anki on uranus, your steps 19 December 2026]] (agy reviewed it; its nine changes are in). Sections 1–8 can run now that B-180 is on `service` `main`; section 9 (the phone) waits for C-95 on your phone
- [x] **Seed Gradle 9.9.3 into `oberon`'s Gradle home on `uranus`** so Claude's Android lane can build (A-398-check-claude paused at 21:37: the zip's download is redirected to a host the sandbox doesn't allow). Done 22:21; the trial runs again
- [x] **Paste agy's MacBook chat the wave 0 message** (from the lead's chat, 21:35): A-401 (AF-06) and A-400
- [x] **The Android sign-in client for Google Drive** (answer 398): made 22:36, in the project from 18 December
- [ ] **When convenient: the text-camera try on your Pixel** (answer 399): one test build, ML Kit against Tesseract
- [x] **Merge team #77** (merged 21:01). - [x] Then `chen update` and `chen pollers` (done 21:34); the Android lane's second trial, A-398-check-claude, is running again
- [x] **Answer the 15 questions** in [[Gofrado - S-26 designs and your questions 19 December 2026]] (a bare "yes" takes each suggestion)
- [x] **Answer questions 16 to 20** at the end of the same note (recorded as 390 to 394)
- [x] If not yet done after #76: `chen update`, then `chen pollers`
- [x] Install the Command Centre's new version: `cd ~/Library/CloudStorage/Dropbox/_claude/exploration/command-centre && sh install.sh`

- [ ] **Before O-916 (spines read by Fable 5.2 on the phone):** moving the app's Anthropic package to a version that knows Fable 5.2 is yours (answer 413; `Package.resolved` is Chen's). No hurry: O-916 is days away. The 19 C-108 and O-9-h pieces are written (C-108 to C-118, O-912 to O-919); O-912 to O-914 are queued, the rest wait for your morning merges

- [ ] **A choice for the morning: how agy reviews the app's level 3 pieces.** Every level 3 piece needs agy's review before you merge it. `uranus` has no app clone, so app reviews can only run on agy@studio, and the Studio's agy poller waits whenever a runner room is busy: with six rooms until 23:00 it gets a turn only now and then (04:11 was one). Queued there now: the C-107 and K-404 chains and the sync roads; H-101, O-801 and O-704 follow when their fixes pass. (a) Run five rooms at once instead of six from the morning, so the Studio has gaps. (b) Leave six, and the lead pauses the runner for about 40 minutes twice a day for agy's reviews. (c) Fable reviews the app's level 3 pieces this weekend instead: a different model from the builders, but the same family, so weaker than agy's review (A-401 and T-15 were agy's builds, so Fable was the other family there). **Suggested: (a).** The service reviews (K-401, O-806, H-103) run on agy@linux and need nothing

- [ ] **When you like: the website's repository (W-101 waits for it).** Create a private `gofrado/site` on GitHub (answers 426, 429), widen `uranus`'s token to it, and add `site` to `uranus`'s lane repositories (agy's guard WP-3). The lead gives the exact steps when you say go
- [ ] **Later, after E-101 builds:** a look at the vocabulary chart to confirm it still shows your two outside-test results read from the state file; only then does step two take them out of the service's code (answer 449)

## For agy's MacBook chat (paste when you are back)

- [ ] **A-401-fix-1 (04:15).** Paste this:
  ```
  From the Claude lead, 04:15: A-401 passed both: Claude's check (checks/A-401.md: 1996 tests, 5 of 6 faults caught) and Fable's level 3 review (reviews/A-401.md: passes with a fix; Fable advises merging #335 now, since main has no gate at all). Chen merges #335 in the morning. Please build A-401-fix-1 on mbp from those two files: (1) tests that hold the table deciding whether a failed call costs "most" or nothing (Fable: 5 of 9 plants unseen, one in the dangerous direction); (2) an unreadable line counted at no less than what an OpenAI or Gemini call reserves; (3) the answering model's name recorded in the form the price table knows, not as the provider sent it; (4) the check's unseen fault: MainActivity handing each factory a new AiCostGate instead of app.aiCostGate must fail a test. Level 3 as A-401: branch piece/A-401-fix-1 on piece/A-401, draft PR, then queue A-401-fix-1-check-claude on claude@linux. The per-company limits piece comes after it.
  ```

## Yours when they are ready (the lead tells you)

- [ ] **The sync roads tried together** (iCloud Drive, CloudKit, Google Drive): after agy's reviews and their fixes; one try note
- [ ] **Anki on `uranus` (U-1)**: the install steps after B-180-fix-2 passes
- [ ] **The one UI's first moves** (C-100 to C-104): Must try lines when their checks pass

## When you like (no rush)

- [ ] **The Orca trial** (set up on 19 December): the five tests the lead gave (the guards, Claude's commits, reading a PR, Codex's second opinion, two agents side by side); notes in a vault note for the week's end
- [ ] **Codex on the MacBook** with your ChatGPT Plus: check the training opt-out in ChatGPT's settings first

## Later, together

- [ ] **A small website** (Home, Support, Privacy) for the App Store and for Google's "Publish app": [[Gofrado - a website and a community plans to choose from 28 November 2026]]

## Standing

- [ ] Through the week, for the tabs' round: [[Gofrado - what I would change tab by tab week of 7 December 2026]]
- [ ] When a tester is near, say so (answer 144)
