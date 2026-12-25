# Gofrado: Must try, still open (23 December 2026)
#gofrado/start

> **Claude lead, 25 December, 20:26:** nothing here is yours to do any more. At your word of 20:24 a robot in the workshop goes through these lines, and I bring you only what it cannot judge.

**Kept by the Claude lead** (https://claude.ai/code/session_01AyWSDZnVPQVfNzDM6NvZyT). Moved here unchanged from [[Gofrado - waiting for you]] at 00:41 UTC. **Nothing here holds the workshop up:** try what you like, when you use the app, and tick or comment under a line.

## Must try in J-32 (tomorrow's release, 0.67.x)

### On install (first open after 0.67.0)
- [ ] With a space with a few records and iCloud in step: install. Books, shelves and rule shelves all there; iCloud stays in step without sending everything again (J-27, J-29)
- [ ] With "Never ask" in "On my Mac" and words waiting for the Mac: open the new build. The space's Claude switch reads off, the words are in Captured words once; open again, nothing moves twice and no second prompt (J-28)

### Home, the bell, Notes
- [ ] Mac in reach and away: "Today's reading" card. Choose other articles, read one, write its line; the count says one more counts the day for News (J-26)
- [ ] Dropbox signed in under Keep in step, Mac away: Home shows "As your Mac left it …" (J-25)
- [ ] Mac away: the bell's inbox shows the Mac's notifications from its copy in Dropbox (J-25)
- [ ] Mac away: Notes lists the Mac's visuals; a downloaded one opens; an online-only one says "Not downloaded on your Mac" (J-25)

### Library and the space's Settings
- [ ] Make a bookcase, rename it, give it a colour; close and reopen the app: it is still there (J-27)
- [ ] "Find the day's articles" stands between Open Library and Dropbox; under Dropbox come "Your Mac's word list" and the band, then Google Drive and Keep in step (J-26, J-30)
- [ ] Sign in to Dropbox once: the word list reads through that sign-in, with no second sign-in (J-30)
- [ ] Sign out: Keep in step through Dropbox stops, and the word list no longer reads from Dropbox (J-30)
- [ ] The Dropbox footer, on the iPhone and on the iPad ("this iPad's"), says "notes" (J-30, answer 499)
- [ ] Export the space: it finishes, and `space.json` ends with `entry_mentions` (J-29)
- [ ] Switch "On my Mac" to "On this iPhone": the copies are asked for at once (J-25)

### Anki on another computer (J-31): this is U-1 section 9
- [ ] Follow [[Gofrado - U-1 Anki on uranus, in blocks 22 December 2026]] section 9: the pairing code seen only in your own terminal as `puck`, never in a chat or a note; Settings → Anki on another computer, then Save: "Set: a review asks the other computer."
- [ ] Mac off: Review → Decks → Review by meanings. It syncs, cards come, answers land; after its sync the Mac's Anki shows them
- [ ] Mac on: that sitting's answers do not go to the Mac's Anki directly
- [ ] The row "Try answering your cards by meanings" still opens the space's try-out
- [ ] Try later: Save shows "Set" straight away and the page does not jump to its top (the one flaky list)

## Must try from the last releases (when you use the app)

The releases are on your devices; these are the tries their reviews asked for. Untick nothing that you have not tried.

- [x] **`chen ff service V-47`: the service 0.57.0** (E-101 to E-106, the vocabulary estimate; V-47's review passed at 21:17, a fast-forward, the full suite passes). Then deploy on the Mac; `GET /v1/state` shows 0.57.0. **Must try:**
  - [ ] Add an outside test from the app; `ls -l` on the state folder's `vocab-anchors.json` reads `-rw-------`; the chart shows the new point beside your two
  - [ ] The Words panel shows the estimate and its range; a book with a linked PDF already opened shows once on the record card
  - [ ] `GET /v1/vocabulary` twice, a minute apart: the second reply's `range_basis` is "bootstrap", `range_age_s` about 60; `narrow` reads as one line
  - [ ] A test from a public-domain book you have read, by title from Project Gutenberg (`GET /v1/vocabulary/book-test?title=…`): ten items, each with the book's own sentence; then a retake of the ordinary test shows no non-word from the last sitting
  - [ ] With `GOFRADO_MODERN_LISTS_DIR` set to the v1.2 folder: `GET /v1/vocabulary` gives `lists` with `modern-en`, its first band's share not far below BNC/COCA's
- [x] **`chen ff app V-46`: the app 0.67.0, carrying 0.66.0** (V-45: the kinds chain O-901 to O-905 with their fixes; V-46: the space's keeper, C-103 and M-201 with their fixes, agy's level 3 review passed). V-46's review passed at 20:17, a fast-forward, 19,225 checks pass, four builds clean. Then install on the phone, iPad and Mac. **Must try for 0.67.0:**
  - [ ] Settings' version line reads 0.67.0
  - [ ] On the phone in "On my Mac", Home's "Cards due today" shows the space's count first (or "No cards yet."), then Anki's under "Anki" while the Mac is reachable; launched with the Mac away, the space's count alone
  - [ ] "On this iPhone" Home: the same card under the streaks card, with the space's count. The Mac app's Home: Anki's count alone
  - [ ] Your streak's first day: if the phone had no space before, the space starts today; if it had one, its first day is unchanged. Switch "On my Mac" → "On this iPhone" → back: the same space, thoughts and first day
  - [ ] **H** (phone, iPad and a real place): with Keep in step on, phone in "On my Mac", answer a card on the iPad; open the phone: within a minute Home's due card counts one fewer. And the other way: answer on the phone, wait 5 s, open the iPad: the answer shows
  **Must try for 0.66.0 (its version line aside):**
  - [x] Settings' version line reads 0.66.0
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
