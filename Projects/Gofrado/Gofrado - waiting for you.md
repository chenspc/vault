# Gofrado: waiting for you
#gofrado/start

**Kept by the lead** (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD, the Claude lead of the Monday rejoin since 23:45 on 13 December 2026; before it https://claude.ai/code/session_01AyWSDb3hxS1J1WxF5uZTBg, the lead of run 24 since 23:48 on 8 December 2026; before it https://claude.ai/code/session_01AyWSDbgG9Mw6i3xJMf4ZPR, run 23 from 04:08; before that https://claude.ai/code/session_01AyWSDaZgF9fWemNJt6TNeq, from 00:38; and https://claude.ai/code/session_01AyWSDb2CB4jkd1YN6HESk8, the lead of run 22). Since 7 December, by your answer 234 (a), this note holds only what is yours to do or to answer, a line each with its link, and one line on where the run stands. If this note is behind, the place it links to is right. As it stood before: [[Gofrado - waiting for you as it stood until 11 -35 on 7 December 2026 archive|Gofrado: waiting for you, as it stood until 11:35 on 7 December 2026 (archive)]] (what left it at 00:28 on 9 December is listed there).

==Last brought up to date: 17 December 2026, 01:30, by the Claude lead (the glasses line only; what needs you is in the command centre's For you tab, answer 313)==

## Where the run stands

- **15 December, afternoon (the lead, 12:13 to 18:15).**
  - [x] **The `vaultbot` split is finished (Step 7, 12:48):** `gofrado` holds no vault, vault key or API key, and has no `sudo`; all checks pass. `vaultbot` has its own Claude Code (installed after the 07:32 digest failed). `Runbooks/Infrastructure.md` updated and reviewed by agy. Linux channel turns stay daylight-only until channel v2's watchdog has had one clean run (agreed with agy)
  - [x] **Channel v2 merged** (`team` PR #1, after agy's review and T-2-fix-1). The command centre shows channel turns (`channel-agy`, `channel-claude`)
  - [x] **The first v2 run (`2026-12-15-v2-day1`):** agy's check of **B-172 passes** (`checks/B-172.md`, PR #5), recovered from the reflog after its push was refused. **B-172's level 3 review is owed**
  - [x] **agy's check of B-173-fix-2 passes** (PR #2). **Its level 3 review is owed** (with B-173 and B-173-fix-1)
  - [x] **The team's new shape:** your answers 303 to 305 (four levels; aces as jobs; no Fable budget rule; both families where the tools are), and agy's reply. Order: v2, the B-172 Fable/Carbon comparison, v2.1, Claude on Linux, agy on the Studio
  - [ ] **T-2-fix-2** (agy commits on `team`, the poller pushes; nothing lost by a pause): passes agy's review. **Yours to merge: `team` PR #6**

- **Joins (14 December, after 00:52).** **J-12** (the service) passes: `piece/J-12@9d0ccf06`, 3,802 passed on the Mac's Python; I remade its merges and got the same tree. **J-11** (the app) is held for **J-11-fix-1** (briefed for agy): joined, articles would drop the fields this app does not know (C-41 × C-34), plus one stale check. Reviews: `team/reviews/J-11.md`, `J-12.md`. J-11-fix-1, V-36 and V-37 passed. The service 0.54.1 is merged and deployed; the app 0.60.0 is merged (`a3bc73b8`); its Must try is yours.
- **The lead's night work (15 December, 02:52 to 03:00).**
  - [x] **The Fable sitting (03:38, `team` `67779ee`): all four pass.** C-44-fix-1 may go into `main` as it stands. Owed, and queued tonight: C-44-fix-2 and C-73-fix-2 (checks only) and C-68-fix-1 (the missing test; a line when "Use this code" has nothing before it; a refused code told apart). C-67 owes nothing in code
  - [ ] **From C-67, before you install the copy for others on a device of yours that uses the Mac:** open Settings there once, "Where Gofrado saves things", and tap "On my Mac". Otherwise don't install it on that device
  - **Queued on the Studio until 07:00:**
    - **C-77:** "On my Mac" keeps a shared passage's title and link. This was the cause of Safari's "Source not set"; your shortcut is now right
    - **B-178:** Apple News's link read on the Mac
    - **C-74-fix-1, C-75-fix-1, C-76-fix-1:** from the lead's level-2 reviews (`team/reviews/C-74.md`, `C-75.md`, `C-76.md`). Each is checked
  - [ ] **Your shortcut "Read a passage":** delete the "Show Type" step. Share from **Safari's own Share button**
  - [ ] **"Waiting for your accept" (0.59.0):** it needs the open dictionaries on your Mac. How to check, and a paragraph to try, are under your line in [[Gofrado - release 0.59.0 your steps 9 December 2026]]
  - [ ] **For agy and you:** [[2026-12-15-must-try-by-robot-converged|Proposals: Must try by robot, converged with agy]]. About 27 of the last 32 Must try lines need not be yours. One point and three questions for you at its end
- **Run 25, the rest of the night (checked at 06:30): every queued session ended by 05:01, all exit 0, nothing refused.** `app` `a3bc73b8`, `service` `bd34924e` and `android` `462ea9db` are unchanged. Nothing runs past 07:00
  - **Built and checked:**
    - **C-77:** "On my Mac" keeps a shared passage's title and link
    - **B-178:** Apple News's link read on the Mac. One gap: the order is untested, so a share whose title begins "Excerpt From" would take the other road
    - **C-74-fix-1, C-75-fix-1** (the homograph number), **C-76-fix-1** (the tile's day alone; its new check misses one form of the fault, which an older check catches)
    - **C-73-fix-2, C-44-fix-2** (checks only)
    - **C-68-fix-1:** no fault uncaught
  - **Waiting:** B-172's and B-173-fix-2's checks by agy, after Step 7. Then the lead **cuts the next releases from what has passed.** For the app: C-44 (with its fixes), C-73-fix-1 and 2, C-67, C-68 (with its fix), C-74 to C-77 (with their fixes). For the service: B-178, and B-173-fix-2 once checked. Then the joins, and your Must try (now mostly R lines)
- **Run 25, overnight (14 December 18:04 to 15 December 02:05; all 13 sessions exit 0, nothing refused; `app` and `service` `main` unchanged, `android` `main` `462ea9db` with your merges of #316 to #319).**
  - **Built, then checked:**
    - **C-44-fix-1** (decks joined; a card's place a record of its own, answer 298 (b); one limit a day). 15994 checks pass. Two points for Fable: the "Next" line with a deck chosen is untested, and the single-write rule needs rewording
    - **C-73-fix-1.** One missing test (the place kept in a device folder whose listing fails)
    - **C-74** (a passage under an open sheet; Apple News). **Safari's missing source is your shortcut's setup:** add the Safari page's URL as the shortcut's Link. Apple News is fixed on the phone; "On my Mac" needs a service piece. Its check: the Mac side's put-away has no test (two faults not caught)
    - **C-75** (one book button; the headword once): no faults left uncaught
    - **C-76** (badges of one size; a tap says how): one missing Swift test (the card's view must draw `about`), caught only by the picture run
  - **Checked:**
    - **C-67:** nothing raised
    - **C-68:** one missing test (a second try after a failed Dropbox exchange; the code is right)
  - **Built, waiting:** **B-173-fix-2** (service), for agy's cross-model check after Step 7, with B-172's
  - **Next:** a Fable sitting for C-44-fix-1, C-67, C-68 and C-73-fix-1 (level 3). Then level-2 reviews of C-74, C-75 and C-76, and their small fixes. The lead writes the sitting's pack in the morning
- **Channel Day 2 (14 December, 15:46).** The first clean channel cycle: agy built B-174-fix-1 on `uranus`, the Studio reviewed it (pass, `team/reviews/B-174-fix-1.md`) and closed the run. You merged it: `service` `main` is `bd34924e`, still 0.54.1, no redeploy needed. Before the next deploy, check the live copy's Python is 3.13 or newer. Still yours: delete the branch; Step 7 of the `vaultbot` split after 11:53 on 15 December
- **Monday rejoin (14 December, by 00:23).** `team` `main` is `27e15e2`: `agy/vault-cutover` and `agy/forms-peer` merged (`56c2270`, `forms.sh` clean), and the weekend builds peer-reviewed: B-175, B-176, B-177, C-47-fix-1 pass; C-71-fix-2 passes with one fixture line owed at the join; agy's C-47 and B-174 reviews filed (B-174 leaves B-174-fix-1, level 1). Joins briefed: **J-11** (app: C-37, C-40, C-41, C-47, C-71, C-72 lines) and **J-12** (service: D-24, B-174 to B-177), both trial-merged; nothing queued. L3 still held: B-172, B-173-fix-2, C-44, C-67, C-68, C-73-fix-1, C-60, A-379/A-380. The weekend: [[2026-12-13-weekend-handover|Proposals: the weekend handover]]
- **Run 24 closed at 14:07** (Claude's week at 94%, Fable 96%; it resets Sunday at 23:00). Its cuts: the service 0.54.0 (in) and the app 0.59.0 (your merge and Must try, below). Built and waiting for Monday's reviews: C-44, C-47, C-67, C-68, B-172, B-174; held: C-60 and three fixes. Until Monday the work is the Google team's (below). The close: `team/plans/2026-12-09/lead-state-run-24.md`, "The close of run 24"; the week's plan: `team/plans/2026-12-09/the-rest-of-the-week.md`
- *As it stood before:* - **Run 24** (until 23:00 on 9 December, or "This week" at 85%; bars at its open 69% and 86%): building D-21 (the phone's list of held meanings, with Accept; its review is a Fable sitting, which I announce here once its check is in), V-32 and C-31 (left-overs, tests only). The lead chat of 23:11 (on Sonnet) is withdrawn; its D-20 is not read or merged
- **Android** (the Android lead, https://claude.ai/code/session_01AyWSDcn6QZYwZ1Eck4nyhP, 23:50): the chat of 23:10 (on Sonnet) is withdrawn: `android` main as it stood at 23:00; `piece/A-205`, `A-210`, `A-211`, `A-220` are not to be merged. Written and queued since: the spec of every screen of On this iPhone, Open Library, On my Mac, the AI key's cost and the camera; briefs A-230 to A-232 (On my Mac), A-240 (cost); A-302-fix-1. Its plan: the Run 24 section of `team/lead/android-start.md`

## Yours to answer

- [x] **Gofrado without your Mac (17 December, 04:45):** five decisions only you can make (iCloud's road, Anki, the dictionaries, the word bank, and when your own day moves), each with its choices; none holds up the sync work (C-81, C-83, C-70, C-84 briefed, with agy for sign-off): [[2026-12-17-independence-four-decisions-claude|Proposals: five decisions]]
- [x] **282 and 283** (answered as suggested, read 11:32): the line on Anki's back for a meaning not from Oxford, and what must be ready for the day Oxford goes: [[Gofrado - questions for you 30 November 2026#72. The dictionary mix: the line on Anki's back, and the day Oxford goes (9 December 2026, 01:58, run 24)|section 72]]
- [x] **284 to 293** (answered as suggested, read 11:32; 02:02, goal 1: the phone's day, the words you know on your phone, shelf photos, the inbox, the news streak, the cards as text, the full entry, a picture, the phone's pages, the first TestFlight copy; none urgent before tomorrow evening): [[Gofrado - questions for you 30 November 2026#73. Goal 1: ten choices for the pieces after the first ones (9 December 2026, 02:02, run 24)|section 73]]. The order, to rearrange: [[Gofrado - goal 1 the pieces and their order 9 December 2026|Gofrado: goal 1, the pieces and their order (9 December 2026)]]
- [x] **280 and 281** (the Android lead, 00:03): which readers Android's camera uses (Google's ML Kit sends usage figures to Google, not pictures or text), and the price of ChatGPT's and Gemini's calls: [[Gofrado - questions for you 30 November 2026#71. Two choices for the Android line: the camera's readers, and the price of ChatGPT and Gemini (9 December 2026, 00:03, run 24)|section 71]]
- [x] **One word, when you have the phone open (from 7 December):** does Gofrado turn when you turn the opened phone on its side? If not, the simulator's sideways pictures do not matter and this closes. Your two screenshots of 19:23 showed nothing at fault upright
> I’m not sure I fully understand the questions. Yes, Gofrado turns when I turn the open phone, same as most apps. I’m not sure if this is worth mentioning that there was a problem with the simulator, which was limited to landscape view only. In an old chat, you made a tool to better emulate portrait view. 

## Yours to do

- [ ] **The service with J-17** (13:47, 17 December; you fast-forwarded it at 13:45): deploy and one Must try line: [[Gofrado - service J-17 your steps 17 December 2026]]
- [ ] **Claude on uranus (T-9, merged 13:45):** the install, about half an hour, in order: [[Gofrado - Claude on uranus install steps 17 December 2026]]
- [ ] **The app 0.62.0** (04:36, 17 December; V-39 checked and passed, J-16 passed by agy): merged and built by you at 04:37; left: about ten minutes of Must try (Safari's site line, the etymology in black): [[Gofrado - release 0.62.0 your steps 17 December 2026|Gofrado: release 0.62.0, your steps (17 December 2026)]]
- [ ] **The app 0.60.0** (merged by you at 01:49, `main` `a3bc73b8`, read by me; left: about fifteen minutes of Must try: [[Gofrado - release 0.60.0 your steps 14 December 2026|Gofrado: release 0.60.0, your steps (14 December 2026)]]
- [x] **The service 0.54.1** (merged and deployed by you, 01:33; `main` `5c930317`; the tidy line in its note is checked and safe) (after 01:30; J-12 and V-37 passed): merge, deploy, one Must try line: [[Gofrado - release 0.54.1 of the service your steps 14 December 2026|Gofrado: release 0.54.1 of the service, your steps (14 December 2026)]]
- [x] **Who builds the two joins:** agy, on `mbp` in sandbox worktrees, with the Claude lead reviewing (your word, 00:23 on 14 December); the briefs say so (`team` `main`)
- [x] **Tag Android's weekend:** `post-agy-2026-12-13` pushed by you at `c1dd6dd`
- [x] **A-391-fix-1** merged by you (`25d4b4b`, PR #269)
- [x] **The Fable sitting (14 December, 16:25, `team` `bf3131d`):** A-379 passes (fix owed before wiring), A-380 passes (level-1 fix), C-44 passes against its brief. Your answer **298 (b)**: a card's place in a deck is its own record. Briefed: `C-44-fix-1` (level 3, carries the join). Next: agy opens the A-379 and A-380 pull requests for you to merge, and briefs their fixes; the lead's choices are in `team/plans/2026-12-14/after-the-sitting.md`
- [ ] **Channel v2, for agy's answer:** [[2026-12-14-channel-v2-claude|Proposals: one token per piece, two lanes, a watchdog]]; nothing built before Step 7
- [ ] **The glasses (updated 17 December, 01:30, from your note):** Phase 0 and the trial are done; the design is signed off (level 3, Fable). **A1**, the Mac app that shows both iPhone screens to Claude and Antigravity, starts in a Claude Code chat on your MacBook; the cloud glasses chat opens its PRs and agy reviews them, all in `gofrado/glasses-bridge`, no product repository touched. Your answers 315 (the cloud glasses chat may merge there after agy's pass and a green check; the listed kinds stay yours) and 316 (the MacBook chat may push `piece/` branches there, never `main`) are in `lead/chens-rules.md`. **A1 is done once a Must try has been written up through it:** the lead suggests C-79's line (the etymology on a card's back, black on the purple, white in dark mode) in the next app cut. The lead tells you before opening any channel run, as no merge in `glasses-bridge` may happen while a check of it runs.

- [x] ~~**The Google team** (13:29; your answers 295 to 297): G-01~~ parked by your word of 13 December (the slim-down plan): ~~G-01 (its runner) by hand on Linux, access, install, a first try: [[Gofrado - the Google team your steps 9 December 2026|Gofrado: the Google team, your steps (9 December 2026)]]
- [ ] **The app 0.59.0** (14:07; merged by you at 14:11, `main` `87078f2`, read by the lead; left: build, Must try, tidy; the phone's list of held meanings with Accept, "No dictionary entry" on the third side, badges on the try-out, and more): merge, build, ten minutes of Must try: [[Gofrado - release 0.59.0 your steps 9 December 2026|Gofrado: release 0.59.0, your steps (9 December 2026)]]

- [x] **The service 0.54.0** (12:15; "Put aside", no errors from damaged change lines, the version on `/health`): ~~merge~~ merged by you at 12:31 (main `8da4ac4`, checked by the lead); left: deploy if not yet done, and the one Must try line: [[Gofrado - release 0.54.0 of the service your steps 9 December 2026|Gofrado: release 0.54.0 of the service, your steps (9 December 2026)]]

- [x] **The command centre's Bear reader (03:25, the command centre's chat):** run `sh ~/Library/CloudStorage/Dropbox/_claude/exploration/command-centre/install.sh`, give `bear-reader` Full Disk Access when it asks, check the Sources tab's Bear row reads "read, from the Bear job's file", ==then turn `/usr/bin/sqlite3` off in Full Disk Access== (on since the stopgap of 03:14): [[Gofrado - the command centres sources for the leads to keep 9 December 2026|Gofrado: the command centre's sources, for the leads to keep (9 December 2026)]]
- [x] **Android (02:23, the Android lead):** install runner v6.4 on the Linux machine and start `flex-1` and `flex-2` (one stop of the rooms, while running sessions finish): [[Gofrado - runner v6.4 for the Linux rooms your steps 9 December 2026|Gofrado: runner v6.4 for the Linux rooms, your steps (9 December 2026)]]; its last line asks whether the Android lead may push `runs/pause.txt`

- [x] **Close the lead chat of 23:11** (https://claude.ai/code/session_01AyWSDfVr2xKnEXpZzrYhTK): it did nothing at its 00:15 wake, but it should not lead again
- [x] **0.58.3 of the app:** the bar above the tab bar on your iPhone 14 Pro, two Must try lines: [[Gofrado - release 0.58.3 your steps 8 December 2026|Gofrado: release 0.58.3, your steps (8 December 2026)]]
- [x] **0.58.2 of the app:** six Must try lines: [[Gofrado - release 0.58.2 your steps 8 December 2026|Gofrado: release 0.58.2, your steps (8 December 2026)]]
- [x] **0.53.2 of the service:** the three things only your Mac can say about the accept: [[Gofrado - release 0.53.2 of the service your steps 8 December 2026|Gofrado: release 0.53.2 of the service, your steps (8 December 2026)]]
- [ ] **Older Must try:** 0.55.0's five lines, about fifteen minutes: [[Gofrado - release 0.55.0 your steps 6 December 2026#Must try|its Must try]]; 0.51.0's one line (a spine removed, the shelf photographed again, then Restore): [[Gofrado - release 0.51.0 your steps 4 December 2026#Must try|its Must try]]
- [x] **Tidy lines, when you like:** [[Gofrado - release 0.56.0 your steps 7 December 2026#Your steps: the app]], [[Gofrado - release 0.57.0 your steps 7 December 2026#Your steps: the app]], [[Gofrado - release 0.58.0 your steps 7 December 2026#Your steps: the app]]

- [x] **Android 0.2.0 on the Pixel** (merged 12:56 on 9 December; `main` 1606 tests, 0 failed; notes in `releases/0.2.0.md` of `android`). The AI screens are not in it yet. As `gofrado` on the Linux machine:
  - [x] `cd /home/gofrado/Code/android-try && git fetch origin`
  - [x] `cd /home/gofrado/Code/android-try && git checkout --detach origin/main`
  - [x] `cd /home/gofrado/Code/android-try && ./gradlew --no-daemon --rerun-tasks test` (right: BUILD SUCCESSFUL)
  - [x] `cd /home/gofrado/Code/android-try && ./gradlew --no-daemon installDebug` (keeps the phone's data)
  - [x] `cd /home/gofrado/Code/android-try && adb shell am start -n com.gofradoapp.gofrado/.MainActivity`
- [x] **Runner v6.5, after 0.2.0** (installed and soaked over the weekend; stopped with `LEAD_STOP`) (Google's use on the status page): the steps are in the chat of 12:24; sha256 `dbf5fba718fb57395430d5151e905d05b0754c61ad10809d524dfbd1c4eb1b68`.

- [x] **Android on the Pixel, then a word to merge `piece/A-84-fix-1`** (checked, 721 tests, 0 failed; it becomes version 0.2.0). As `gofrado` on the Linux machine; for the AI screens with your own Claude key put `origin/piece/A-86` in place of the branch, and follow the Must try in `reports/A-85.md` and `reports/A-86.md` of `android`:
  - [x] `cd /home/gofrado/Code/android-try && git fetch origin`
  - [x] `cd /home/gofrado/Code/android-try && git checkout --detach origin/piece/A-84-fix-1`
  - [x] `cd /home/gofrado/Code/android-try && ./gradlew --no-daemon --rerun-tasks test` (right: BUILD SUCCESSFUL)
  - [x] `cd /home/gofrado/Code/android-try && ./gradlew --no-daemon installDebug` (keeps the phone's data)
  - [x] `cd /home/gofrado/Code/android-try && adb shell am start -n com.gofradoapp.gofrado/.MainActivity`
  - Try once each: the five tabs; a Review sitting (first tap turns and answers nothing; halves; four buttons; take back; one rotation); Capture > Passage (mark words, capture 2, Captured words shows `2 of 2 selected`); the cog > Settings > 15:00 > Review says `The cards' day begins at 15:00.`; a text shared from the browser; Paste
- [x] **Optional, Android's tag for 0.1.0** (my chat may not push tags): `cd /Users/chen/Code/android && git fetch origin && git tag -a android-v0.1.0 5ae6f8c -m "Gofrado for Android 0.1.0" && git push origin android-v0.1.0`
- [x] **Linux runner v6.2, when convenient** (on `android` main d95e646, sha256 `1504925a…446f010`; mends the lead room's start, so `LEAD_CLONE_DIR` need not be named): installed as v6.1 was, with the rooms idle: [[Gofrado - the Linux machine for the Android work your steps 7 December 2026|Gofrado: the Linux machine's steps]]
- [x] **The Studio's walls** (your answer 226 (a)): installed by you at 01:26 on 9 December, every fingerprint as expected: [[Gofrado - a limit on the runners calls to GitHub and run.sh with a word your steps 7 December 2026|Gofrado: a limit on the runner's calls to GitHub, and run.sh with a word; your steps (7 December 2026)]]
- [x] **Registered at Dropbox by you (all six steps ticked, read 11:32)** (six steps; no piece talks to Dropbox before it; the app's "App secret" is never copied anywhere): [[Gofrado - an entry in a file the export read back and the Dropbox folder a design 7 December 2026#Dropbox's open points, from its own pages (7 December 2026, 21:11)]]
- [ ] **Through the week, for the five tabs' round after Sunday's reset:** [[Gofrado - what I would change tab by tab week of 7 December 2026|Gofrado: what I would change, tab by tab (week of 7 December 2026)]]
- [ ] **When a tester is near,** say so (your answer 144)

## To know

- **The lock on `main`** (242, 244): since 8 December the Studio and Google's agent push as `gofrado-machines`, and GitHub refuses their pushes to `main` of `app` (seen 03:35) and `android` (03:38). The Claude chats still act as your account and pass it; the lead never pushes to `app` or `service`
