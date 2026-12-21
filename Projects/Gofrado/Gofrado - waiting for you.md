# Gofrado: waiting for you
#gofrado/start

**Kept by the Claude lead** (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD). Only what is yours to do or answer, a line each. Everything before 19 December, ticked or not, is unchanged in [[Gofrado - waiting for you as it stood until 19 December 2026 archive]]; the Command Centre's "For you" tab shows the same (answer 313).

==Last brought up to date: 21 December 2026, 22:05 UTC, by the Claude lead==

## Where the run stands

- **Run 32 goes on until 23:00 on 21 December** (your word at 23:15): the Studio runner and the channel are open, the channel's caps raised. agy on `uranus` runs three workers (T-15's agy half, 00:20); agy@studio is back since 23:34 (Ethernet off on `menglou`, 00:17)
- **Merged on 20 December:** service J-19 and V-43 (0.56.0); app V-42 (0.64.0, the two sync roads); android #331, #334, #335, #337, #338, #340, #341, #342, #343, #344, #347; team #83 (T-15)
- **Overnight (03:30 to 06:10):** J-22 (the four app chains joined) had 3 test meetings, mended in place by J-22-fix-1 (all 18,167 checks pass); its review runs now, then V-44 (0.65.0). E-101 passed; E-101-fix-1 keeps your vocabulary results file readable by your account only. Fix briefs written, each in place on its own branch (answer 484): O-901-fix-2 to O-904-fix-2, M-201-fix-2, O-603-fix-1 (finishing O-603), H-105-fix-2 (agy's Blocking 5), Z-203/205/206/207-fix-1. O-904-fix-2 matters to you: in the space, photos must never go to Claude unasked, whatever the Mac's mode's setting says
- **Merged since 02:15:** android #353 and #346 (A-412, by you); android #354 (A-403 and A-404 with their fixes, by the lead at 03:22 on your answer 490: #348 and #349 had merged into their stacked bases, not `main`, which agy caught); team #88
- **Decided 02:33 to 03:20:** answers 480 to 490 (the architecture proposal and the five rule changes, in agy's tightened wording; 362's freeze superseded). The clean-up of names and debt is planned in `team` `plans/2026-12-21/cleanup-and-naming.md`; building starts after 23:00
- **The Studio's disk:** 203 GB of old simulator copies in the workshop account; you deleted 28 at 03:10 (29 GB, held by the 03:00 Time Machine snapshot until macOS thins it). The rest after 23:00
- **01:36:** the channel's leak guard stopped it for a tailnet host name in `reports/T-16.md`; the lead took it out (`668f6c8`) and you lifted the STOP (02:03)

## Ready for you now

- [ ] **`chen ff service V-47`: the service 0.57.0** (E-101 to E-106, the vocabulary estimate; V-47's review passed at 21:17, a fast-forward, the full suite passes). Then deploy on the Mac; `GET /v1/state` shows 0.57.0. **Must try:**
  - [ ] Add an outside test from the app; `ls -l` on the state folder's `vocab-anchors.json` reads `-rw-------`; the chart shows the new point beside your two
  - [ ] The Words panel shows the estimate and its range; a book with a linked PDF already opened shows once on the record card
  - [ ] `GET /v1/vocabulary` twice, a minute apart: the second reply's `range_basis` is "bootstrap", `range_age_s` about 60; `narrow` reads as one line
  - [ ] A test from a public-domain book you have read, by title from Project Gutenberg (`GET /v1/vocabulary/book-test?title=…`): ten items, each with the book's own sentence; then a retake of the ordinary test shows no non-word from the last sitting
  - [ ] With `GOFRADO_MODERN_LISTS_DIR` set to the v1.2 folder: `GET /v1/vocabulary` gives `lists` with `modern-en`, its first band's share not far below BNC/COCA's
- [ ] **`chen ff app V-46`: the app 0.67.0, carrying 0.66.0** (V-45: the kinds chain O-901 to O-905 with their fixes; V-46: the space's keeper, C-103 and M-201 with their fixes, agy's level 3 review passed). V-46's review passed at 20:17, a fast-forward, 19,225 checks pass, four builds clean. Then install on the phone, iPad and Mac. **Must try for 0.67.0:**
  - [ ] Settings' version line reads 0.67.0
  - [ ] On the phone in "On my Mac", Home's "Cards due today" shows the space's count first (or "No cards yet."), then Anki's under "Anki" while the Mac is reachable; launched with the Mac away, the space's count alone
  - [ ] "On this iPhone" Home: the same card under the streaks card, with the space's count. The Mac app's Home: Anki's count alone
  - [ ] Your streak's first day: if the phone had no space before, the space starts today; if it had one, its first day is unchanged. Switch "On my Mac" → "On this iPhone" → back: the same space, thoughts and first day
  - [ ] **H** (phone, iPad and a real place): with Keep in step on, phone in "On my Mac", answer a card on the iPad; open the phone: within a minute Home's due card counts one fewer. And the other way: answer on the phone, wait 5 s, open the iPad: the answer shows
  **Must try for 0.66.0 (its version line aside):**
  - [ ] Settings' version line reads 0.66.0
  - [ ] Remove a book. It is in Recently Deleted with 30 days left. Restore it: it is back with its stars.
  - [ ] Remove an article: it is gone from the Articles shelf.
  - [ ] Remove a book, then "Delete now" it in Recently Deleted: it moves to Hidden books.
  - [ ] Add a book of the same title by hand: it shows on the shelf, and Hidden books no longer lists it.
  - [ ] With the largest text size, open Library, then Hidden books: every word whole, and "Show again" under each book.
  - [ ] On the phone's space: open a book, change its stars and its state, correct its author, and see no Mac button on the page.
  - [ ] Mark an e-book from 0% to 12% on the bar and Save. On Home, Reading counts today, its line is "… · 0% to 12%", and no pages are added. Open the bar again: "You left this book at 12%".
  - [ ] On an iPad (or the Duo opened wide), and on the Mac with the window widened: a book's e-book bar sits in the middle at a reading width, not edge to edge
  - [ ] Open a book on the space, then Chapters. Photograph a contents page, and correct the proposal: change a title, delete a row, Undo.
  - [ ] Take two contents photographs and tap Claude: the question says the photos go from this iPhone straight to Claude, with your own key, at most the cost shown (about $0.18 for two), no copy saved. Send: the list is replaced, and the call is in Settings → What Claude cost this month ("Contents pages read together"), under the figure shown
  - [ ] On the space, with "Let Claude read again without asking" on in your Mac's mode: Chapters, then Photos with two pages. The question comes first, and nothing is sent until you tap "Send the photos".
  - [ ] Type a page number under "Which chapter is a page in?" and tap Find: the chapter, its pages and how many are left.
  - [ ] A book's Chapters on the space: the two footers say the list is saved on this iPhone and a photo's text stays here.
  - [ ] Characters on a book's page: add a made-up character with a sentence; open them, add another name, Save; add a character by that name with a new sentence: the editor opens on them, the sentence under "Met again".
  - [ ] Open a person and type a passage under "Met them again?" (now at the top), then Save: "met again once", and the passage is under "Met again". On the iPad too, tapping Save without putting the keyboard away.
  - [ ] Ask Claude to write a character's note (your key), read it, Save: the note is under their name, and the footer says Claude wrote it.
  - [ ] Set two chapters: the cast is grouped by chapter, the one with no place last. On the iPad, the cast is as narrow as the book's page.
- [x] `chen ff app V-44`: app 0.65.0 on `main` (done by 14:20). Must try: Settings reads 0.65.0; the meanings try-out counts the first card and the new one, not the one taken back
- [ ] `chen cc`: the new Command Centre (T-16-fix-1 passed Claude's check at 02:33; it reloads only the Command Centre)
- [ ] **T-15's Claude half on `uranus`**, if not yet done (claude@linux free when no Claude turn runs): as `oberon`, `systemctl --user is-active gofrado-channel-claude.service` (`inactive`), then `sh ~/channel/bin/tools/channel-systemd/install.sh workers claude 2`

## Yours when they are ready (the lead tells you)

- [ ] **Answer 487, agy's read-only app copy on `uranus`** (after 23:00, or when no agy@linux turn runs): steps 1 to 9 of `team` `plans/2026-12-21/cleanup-and-naming-stage2-agy.md` §1, checked by the Claude lead (PR #89); for step 10, instead of `start`, after the next tick: `sudo -H -u titania XDG_RUNTIME_DIR="/run/user/$(id -u titania)" journalctl --user -u gofrado-channel-agy@1.service -n 20 --no-pager | grep -c "preflight failed"` (should print 0)
- [ ] Android A-408 (#339): its check by agy, then the merge

## After the run ends (23:00 on 21 December)

Nothing of the run is touched by these once 23:00 has passed; each line on its own, on the machine named.
- [ ] **The Studio's old simulators** (174 GB; the rooms remake theirs), as you on the Studio: `sudo -u celebrimbor -H xcrun simctl shutdown all`, then `sudo -u celebrimbor -H xcrun simctl delete all`, then `df -k /System/Volumes/Data | tail -1`
- [ ] **The Studio's caches** (33 GB): look first, `sudo du -sh /Users/celebrimbor/Library/Caches/* 2>/dev/null | sort -h | tail -8`, and send the lead the lines; it says which may go
- [ ] **Answer 487, agy's read-only app copy on `uranus`:** the steps under "Yours when they are ready"
- [ ] **T-15's Claude half on `uranus`**, if not done: as `oberon`, `systemctl --user is-active gofrado-channel-claude.service` (`inactive`), then `sh ~/channel/bin/tools/channel-systemd/install.sh workers claude 2`
- [ ] Then, with the lead: the clean-up's stage 2 design (names and debt; agy's half is in `team` `plans/2026-12-21/cleanup-and-naming-stage2-agy.md`), and P6's first Studio room as a channel worker

**Ready to join after the run:** H-105 (with fix-1 and fix-2) and H-203 (with fix-1), both confirmed by agy's level 3 reviews (21:16 and 21:53); their join onto `main` meets production files (Dropbox sign-in, the log, the picture map), so it gets a careful brief tomorrow, not a rushed one tonight.

**Owed after the run (the leads queue them):** agy's level 3 reviews of the O-603 chain, the bookcases (O-912 to O-914 with their fixes), D-101, N-101 and R-101, and W-102 and W-103; then their joins on `main`.

## For agy's MacBook chat

- [ ] Nothing waiting (04:08: agy's #89 checked and merged)

## When you like (no rush)

- [ ] **O-806's Must try on `uranus`:** with Anki open there, a card can still be made from Captured words; then O-806 joins the service
- [ ] **The camera try on the Pixel** ("Gofrado camera try", installed by agy at 23:29): ML Kit against Tesseract on a few book pages; your verdict decides AC-04 and AC-05. Never merged
- [ ] **U-1: Anki on `uranus`**, when you have an hour: [[Gofrado - U-1 Anki on uranus, your steps 19 December 2026]]. O-809 waits for it (its vectors need your real Anki)
- [ ] **Two small ones still open:** O-809 needs one line from your Mac's service log (the key names in Anki's `getDeckConfig` reply); M-203: does the phone's Claude permit carry over between modes?
- [ ] **Before O-916** (spines read by Fable 5.2 on the phone): move the app's Anthropic package to a version that knows Fable 5.2 (answer 413). Days away
- [ ] **The website's repository** (W-101 waits for it): a private `gofrado/site`; the lead gives the steps when you say go
- [ ] **After E-101 builds:** a look at the vocabulary chart (your two outside-test results read from the state file) before step two takes them out of the code (answer 449)
- [ ] **`menglou`'s wired link**, if you want it back: a new cable or port (1000baseT), then Ethernet on and Wi-Fi off (one link only)

- [ ] **The Orca trial** (set up on 19 December): the five tests the lead gave (the guards, Claude's commits, reading a PR, Codex's second opinion, two agents side by side); notes in a vault note for the week's end
- [ ] **Codex on the MacBook** with your ChatGPT Plus: check the training opt-out in ChatGPT's settings first

## Later, together

- [ ] **A small website** (Home, Support, Privacy) for the App Store and for Google's "Publish app": [[Gofrado - a website and a community plans to choose from 28 November 2026]]

## Standing

- [ ] Through the week, for the tabs' round: [[Gofrado - what I would change tab by tab week of 7 December 2026]]
- [ ] When a tester is near, say so (answer 144)
