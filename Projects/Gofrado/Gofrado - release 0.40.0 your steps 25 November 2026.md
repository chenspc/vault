# Gofrado: release 0.40.0, your steps (25 November 2026)
#gofrado/releases

*From the lead chat (Claude Fable 5.2), 25 November, begun at 22:09. The queue's fifth run went from 17:34 to 22:08: the builder built nine pieces one at a time and I reviewed each before the next began; three fixes were sent back and mended (one for B-28, two for R-06). I closed before your hour of 23:00, because every piece you allowed was passed. Nothing is deployed or committed: both are yours, below. Tick as you go, and write under "Your notes" where something differs.*

**Read "B-32" below before you deploy.** It changes, once, what stands on your Reading and Finished shelves, and it has two steps to do before the deploy.

## What is in it

| Piece | What it does | Repos | Passed |
|---|---|---|---|
| B-28 | From your trial of 0.39.0: the halves of the open phone; the Library's search; a rule shelf's heading; a day from a link | both | 18:42, after one fix |
| R-04 | The try-out: four buttons at the foot, and "easy" | both | 19:03 |
| R-05 | The try-out: a star and a flag at the top; the four buttons lower | both | 19:33 |
| R-06 | The try-out: the sentences follow the sense being asked | app | 20:21, after two fixes |
| B-29 | A link's title from iOS's own preview, on the phone | both | 20:42 |
| B-30 | Renaming the inside, stage 1: the groundwork before you rename in Xcode | app | 20:55 |
| R-07 | The try-out: undo as far back as the sitting goes | both | 21:10 |
| B-31 | Small things from your answers; two of its seven stopped for you | both | 21:35 |
| B-32 | What the shelves mean: Reading and Finished hold exactly the books you marked; a day for a finished book | both | 22:04 |

**B-28, your comments on 0.39.0 one by one:**

- **The left half "looks worse", and its buttons cut at the foot.** You said: keep "Follow the fold" on and mend the alignment there. Done that way: the fold is followed by default and the switch stays. Your screenshots showed what my reading at 12:38 had missed: iOS tells the left half that 84 points at its right are not its own, in both modes. The left half's pages now take that back at their own root, and the bar's edges are measured from the card itself. With the fold off, the buttons are no longer cut. **This is mended in iOS's own drawing in the simulator, and still unseen on your phone**: it is the first thing to try
- **The search field stuck while the page moved.** The Library's front now has a search field of its own that is part of the page and moves with it
- **No "Being read" in the rule's list.** That rule is offered only when the Reading shelf has been removed: my step was wrong. A shelf filled by a rule now says so in its heading ("2 books · by its rule"), and says the rule in words once you rename it
- **The New York Times link gave a title and no date.** The day is now read from the link's own path whenever it has one, and kept with the source. And the title now comes from your phone first (B-29)
- **The two blank round buttons at the foot.** Not reproduced. The builder's guess is that the system's own search moves the bar's buttons there; the front no longer uses it, and "As a list" still does. One step below tells the two apart

**The try-out (R-04 to R-07), from your notes and your answers of 18:37:**

- **Four buttons at the foot in all three ways**: Again, Hard, Good, Easy, with a light for each (red, orange, green, blue). One rule: a button answers what is not yet answered. "Easy" is a fourth answer for a sense. They stand 20 points above the foot, as the Queue's do
- **"A mark for each sense" has its marks under each sense** (your answer 4), two wide targets
- **"Only what I missed" keeps its strip and its words** (your answer 5)
- **A star and a flag at the top right**, beside the cog. The flag's menu has Anki's seven colours. Each card opens with the star and flag it has in Anki. Either place can be Mark, Flag, Take back or nothing (the cog → "Buttons at the top"). **They are kept in the try-out's file on your Mac and nothing is sent to Anki**
- **The sentences follow the sense** (your note of 17:50): while a sense is lit, its sentences take the same pale ground and bar and their "sense N" pill fills; the others fade. Nothing moves. When the lit sense's sentence is below the foot, a small "↓ sentence below" stands above the buttons. In the other two ways a sentence's pill takes its sense's answer colour
- **Undo steps back across cards** (your answer 1), to the first card of the twenty in hand. A card already on your Mac is withdrawn there by an added line; only the answers that stand are counted
- The ✓ or ✗ of an answered sense now stands under the sense's number, smaller. It was at the row's end, where it re-wrapped the definition when it appeared

**B-29, a link's title.** "Get the title from the link" asks your phone first, through iOS's own link preview, as Bear does. At most 8 seconds; it stops if you close the sheet. Your Mac then takes the paper's name off the end of the title and adds the paper and the day, without asking the paper itself.

**B-30, for the rename.** The build and picture scripts find the project's name for themselves. The five Shortcuts actions have their identities written into the app, set to what they were. Your steps in Xcode are written; they come in a note of their own when this release is committed.

**B-31, small things from your answers:**

- The large shelf's edges fade over 24 points (your answer 6). The line of small cases keeps 16: 24 is nearly a third of a case there
- "Showing" in All books: All · From reading · On bookcases · Not on a bookcase
- At the end of a try-out sitting the button says how many cards are left ("Another 7"), and goes when none are
- Your Mac says "Gofrado" to the papers' feeds and to Open Library (your "Yes." of 19:04). A paper that refuses is named under the day's pieces; nothing is tried again under another name
- A check that no page in the left half forgets to fill it
- **Stopped for you: a series' name above its books.** It does not fit on every shelf without something growing, so two designs are pictured for you to choose between (below)
- **Stopped for the next run: Record naming a paper once.** The words Record writes are read back by the list of words to see again, so the two must change together. Record is unchanged

**B-32, what the shelves mean (your answers 7 to 9 on 0.38.0). It changes two shelves once, on your Mac.**

- **Reading holds exactly the books you marked as being read. Finished holds exactly the books you marked finished.** A book with no mark stands on neither. The knowledge base, the reading plan and the library's lists no longer put a book on either shelf. Your words: "only put books confirmed by the user to the Finished shelf"
- **Nothing leaves a shelf at the change.** The first time the new service looks at the shelves, it marks every book then on Finished as finished ("mark them as finished and keep them there"). **It also marks every book then on Reading as being read. That is my addition, not your word**: I asked for it so that no book moves. Each of these marks says it was made by the change, and a book's page says so
- **It is made once.** It waits if the knowledge base, the reading plan or the library cannot be read at that moment. It copies your marks file first (`reading-states.json.before-0.40.0`, beside it). A tool counts what it would do without doing it: that is a step before the deploy, below
- **A finished book can carry the day you finished it**: a day, a year alone, or "day not known". It is kept on your Mac with the mark, never in the knowledge base or Anki. Where the knowledge base has a record of the book, its page offers that record's day in one tap. The day is only ever offered: it is the day a record was last written, not the day you finished
- **"Finished in a year" goes by your day or year alone. "Read in a year" goes by what the Mac holds with a date**: a page read, or a sentence captured from the book
- **Two things follow that you may not expect:**
  - **Straight after the change, every "Finished in a year" shelf is empty**, because every finished book starts with its day not known. The form says how many there are. Each takes one tap where the knowledge base has a record
  - **From now on a book stands on Reading only when you mark it.** Until now a book you added in the app went on Reading by itself
- **Not done, for stated reasons:** the rooms have not gone (the apps of 0.39.0 and 0.40.0 cannot read a reply without them, so they need a stand-in first), and the source picker is unchanged (it was to follow the rooms). Both get a brief of their own

## What I checked, on the tree as it now stands

| Check | Result |
|---|---|
| Service tests, at 0.40.0 (22:07) | 1,271 passed, 1 skipped (648 + 1 skipped, and 623, in two batches) |
| pyflakes | clean |
| App checks | all 1,877 pass, with 10 more for the scripts' names and 9 pages checked for the left half |
| Type-check | 81 files, no error (see "Things to know" for a slip of mine here) |
| Clean builds | iOS 21:59 and Mac 22:02: 0 errors, 0 warnings each |
| The one-time marking of the shelves | read line by line: made once, waits if a source is out of reach, copies the file first, marks only books with no mark of their own, leaves a damaged file alone. 15 tests |
| Pictures | my own, on the cover screen, for every piece with a screen. Three faults found that way and sent back: pages pushed in the left half (B-28), the "sentence below" mark moving the rows (R-06), and a room kept for the badge costing a line (R-06, my own request) |
| Each piece | reviewed against a copy of both trees taken after the piece before it |
| The project file, `Info.plist`, the entitlements | untouched by every piece |

**Not verified, and it cannot be until you do the steps:**

- **The left half's width on the real Duo.** It is mended where the simulator shows the fault; your phone is the proof
- **The change of the shelves on your real files.** Its first real run is the deploy. The count before and the count after are in your steps
- The blank round buttons: not reproduced
- iOS's link preview against a real paper: neither chat has a phone, and pictures have no network
- Every touch of the try-out: the swipe to undo across cards, the star, the flag's menu (the system's, never pictured), the marks under a sense; and the sheet for giving a day
- The new build script under the real watcher: the watcher still holds the one it was started with

## 1. Test, count, deploy

- [x] Test:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && pip install -e ".[dev]" && pytest
  ```
  Expect 1,271 passed, 1 skipped (1,272 passed if `zstandard` is installed).
- [x] **Before the deploy, count what the change of the shelves will do.** It writes nothing:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && python tools/shelves_change.py
  ```
  Expect one line: "The change would mark R book(s) as being read and F as finished; K already have a mark of his own and are left as they are. Nothing was written." Note R, F and K. If it says a source cannot be read (the knowledge base in the language folder is the likely one), try again in a minute, or deploy anyway: the change then waits by itself until every source can be read
> R = 8, F = 18, K = 0
- [x] **Still before the deploy, in the app (0.39.0):** count the books on your Reading shelf and on your Finished shelf
> Reading: 8, Finihsed: 18

*Lead, 26 Nov 00:17:* 8 and 18 on both sides of the change, and none with a mark of its own: it did what the count said.
- [x] Deploy:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ./deploy/install.sh
  ```
  Expect "Version 0.40.0" and its checks passing.

Your notes:

## 2. The app onto the phone

- [x] In Xcode, run Gofrado on the phone, after the deploy

Your notes:

## 3. Must try

**First: the shelves after the change (B-32).**

- [x] Open the Library once. **The same books stand on Reading and on Finished, the same number on each as you counted.** If a book has gone from either, stop and tell me: the file as it was is `reading-states.json.before-0.40.0`, and last night's backup has it too
- [x] Run the counting tool again (the second command of section 1). It says "The change was made already"
- [x] Open a book on Finished. Its page says it was marked on 25 November, when the shelves became your marks alone. Where the knowledge base knows the book, the page offers "The knowledge base's record was last written on …": tap "Use …", or "Give the day" and give a year
- [x] "+" → A new shelf → By a rule → Finished in a year. The footer counts the finished books with no day. It falls by one with each day or year you give, and that book appears under its year
- [x] Mark a book "Neither": it leaves both shelves
> Marking the book “Neither” will remove the date. So a mistaken tap could remove the record. Not a big problem, but it would be nice to allow the date to be cached in the backgroup before the user leaves this page, and can revert the action but pressing finshed again with the date still there. Otherwise, we can just rely on some backup if one really wants to find out when the book was previously marked as finished.

*Lead, 26 Nov 00:17:* Agreed, and a little further than you ask. The Mac will keep the day when a book's mark changes, so pressing Finished again brings it back, also after you have left the page and on another device. A kept day puts the book on no shelf and in no rule's count. It is piece B-39 in tonight's run. 

Your notes:

**The left half, opened on its side, with the fold followed (B-28).**

- [x] Read → Passage → Queue. The card and the two buttons both run from about 20 in at the left to about 20 short of the line between the halves, with no empty strip at the half's right. The bar's grey runs the whole half
- [x] Settings → "Show the halves' measures", then one screenshot of the Queue. The line should read `told … R 0`, and `card 20…393.5 · bar 0…413.5` or close. If it does not, send me the screenshot: the numbers say what to mend
- [x] Library → tap a book in the left list. Its page's cards run to about 20 short of the line. From it open Chapters: the same
- [x] Settings → "Follow the fold" off, the same Queue: the buttons are whole, not cut at the foot. Then switch it back on
- [x] **The blank buttons:** on its side with the fold followed, open Read → Library and look at the foot: are there two empty circles, and are the tray and the cog in the rail? Then open "As a list" and look again. Say which of the two shows the circles, if either
> Don’t see those anymore.

*Lead, 26 Nov 00:17:* Good. I read your five ticks here as: the left half is now right on the phone, in both settings of the fold. Say if any of the five was only half right.

Your notes:

**The Library and a link (B-28, B-29, B-31):**

- [x] The Library's front: scroll down; the search field goes up with the page. Scroll back, tap it, type a letter; it stays in view while you type
> The search is broken. Entering the first letter will display the result and hide the keyboard, preventing any search longer than one character

*Lead, 26 Nov 00:17:* A fault of B-28 that my review passed: neither chat can type in the simulator, and my step asked you for one letter only. At the first letter the page under the field changes from the front to the results, and the keyboard is lost with it. It is piece B-37, next in tonight's run after the piece now being built. Its must-try will be three letters, typed slowly.
- [x] A long shelf, scrolled to its middle: both edges fade, a little wider than before
- [x] A shelf made by a rule: its heading says "by its rule"
- [x] All books → Showing: All · From reading · On bookcases · Not on a bookcase
> Redesign this area, the three droplists are confusing and the left two are too close to be pressed accurately.

*Lead, 26 Nov 00:17:* The design, built tonight as part 3 of B-38: **one row, two buttons, at the row's two ends**, each drawn as a button and at least 44 points high. At the left what is shown ("Show: All", with the four choices). At the right the order with an arrow for its direction ("Recently read ↓"); its menu has the orders and one item that turns the direction. The third control goes. With larger type the two stand on two rows, each the full width. If you would rather have one button for both, say so: it is a small change.
- [x] **The New York Times link of your trial:** a passage's source → Article → "Get the title from the link". Within a few seconds the headline appears, with no " - The New York Times" at its end; the paper and the day are filled in; the note says "Read from the page; the day from the link's own path."
> Maybe we can just treat all articles from the journal as in a book named after that journal, then put all these journals on a bookshelf called “Articles” (removing “Notes”). We simplify the interface in this way. I imagine the list of articles would grow too quickly for the current UI to manage. The additional layer may be ther, after clicking on each journal, things can be display by date which suits how journals work.

*Lead, 26 Nov 00:17:* I like it, and it fits what is already there: in the knowledge base a word from an article is already filed under its paper's name, as under a book. *(Corrected by the lead, 01:07: that holds for four papers only. The knowledge base files every other article under "News", with the paper's name in the place. The shelf takes the paper from the article's own source, so the design stands. Whether Record should file each paper under its own name is a question for you in the note "Gofrado: the fifty journals".)* **Nothing of this is built tonight; it waits for your word.** A design, for your yes or your changes:

- **An "Articles" shelf in the line of cases**, beside Reading and Finished. Each paper or journal stands on it as one spine, the most recently read first, its thickness by how many of its articles you have read
- **A tap on a journal opens its page**: its articles by day, newest first, under a heading for each month. Each row has the title, the day and the words captured. A tap on an article opens what it opens today
- **"As a list"** for the shelf: the journals with their counts
- **"Add an article"** in the shelf's menu and on a journal's page: the link sheet, with the title fetched by itself (your next note)
- **The row "Articles and notes" goes** from the foot of the front. The "notes" in its name are the warnings about what could not be read; they would move to a line under All books
- An article with no paper named stands under a journal called "Other"

Three questions:

**A.** Is Articles a fixed shelf like Reading and Finished (it can be moved in the line, not removed)?

Your answer: Yes Articles shelf should be a fixed shelf, because it has special rules. Let’s allow Reading, Finished, and Articles to be hidden. This is just in case the user really don’t want to see them.

*Lead, 26 Nov 00:57:* So briefed: Articles is a fixed shelf, and each of Reading, Finished and Articles can be hidden from the line and brought back. Hidden is not removed: the books keep their marks.

**B.** Today an article is listed only when a word was captured from it. Should the shelf also hold the pieces you opened from the day's reading without capturing a word?

Your answer: No.

*Lead, 26 Nov 00:57:* Kept as today: only articles with a captured word. 

**C.** One paper under two spellings ("The Economist", "Economist"): joined by a simple rule (capitals, a leading "The"), with joining by hand added later if it is needed?

Your answer: Use the offcial name, The Economist. Merge variations. We should include top 50 journals in the app hidden by default, and display them after one artcile is added.

*Lead, 26 Nov 00:57:* A list of fifty, with official names, their variations and their link hosts, is being drawn up now (paper S-20). You get it as a table to strike out or add to. A journal shows on the shelf once it has an article. A name not in the list gets a spine under the name as given, joined by a simple rule. 

- [x] A Guardian or BBC article: the same
> There’s no easy way to add an article in the library interface. The only way I can think of is to go to the capture UI, pick a work, then add an article there before record. I tried both BBC and Guardian links – they worked. However, I think we can replace the “get the title from the link” button with a toggle (default on), and automatically process the link as if the button is pressed after the link is pasted. If the user is not happy with the automatica identification, they can toggle off for this article.

*Lead, 26 Nov 00:17:* Two parts. **The toggle: yes, as you describe, tonight** (B-39, part 1). "Title from the link", on by default; a pasted link is asked for at once, and a typed one when you pause; what you have typed yourself is never replaced; with the toggle off the fields are yours. An article opened again to be corrected opens with it off. **Adding an article from the Library** belongs with the Articles shelf above ("Add an article" there), so it waits for your word on that design. 
- [x] Close the sheet while it is asking: nothing happens afterwards

Your notes: In Library, the three symbols (colour palette/…, and +) are too small to press. THe colour palette and … can be merged into one, probaby easier to put the two buttons under the list of clours after the merge. I think the + sign can be moved to the position where the next bookshelf would be created and swaped with a bigger + sign, only keeping “scan a bookcase” and “a new bookcase”. There should be a better place for the “Add a book” option – there’s already one in “All books”. 

*Lead, 26 Nov 00:17:* Tonight, as B-38. **One button at the shelf's heading**, at least 44 points, opening one menu: the colours, then that shelf's own actions under them. **The "+" becomes a tile the size of a case at the end of the line**, where the next one would stand, offering "Scan a bookcase" and "A new shelf". I read your "a new bookcase" as today's "A new shelf"; say if you meant something else. **"Add a book" leaves the front** and stays in All books, where it already is.

**The try-out (R-04 to R-07). Progress → Decks → Vocabulary → "Try answering by senses":**

- [x] **One at a time,** a card of three senses: Easy on the first (it turns blue, the light moves on), the left half on the second, Good on the third. Watch the sentences: each sense's sentences light with it and the others fade
- [ ] ~~**A card of four senses:** "↓ sentence below" stands above the buttons while a sense with a sentence is lit, and no row moves as you answer. Scroll down: the sentence is lit there~~
- [ ] ~~**A mark for each sense:** ✗ under the first sense, ✓ under the second, then Hard: the third becomes hard and the card goes~~
- [ ] ~~**Only what I missed:** tap one sense's row, then Easy: the others are easy, the card again~~
- [x] **The star and the flag:** on the question side tap the star (it fills, the card stays); tap the flag and choose Purple. Answer the card, swipe right: both are as you left them. A card you flagged in Anki opens with its flag
- [x] **Undo:** answer five cards, then swipe right again and again: each answer, then each card's reveal, comes back, through all five, to the first card's question. Answer them otherwise and finish. On the last page "Every sitting so far" counts only your second answers
- [x] **In Anki the cards are unchanged:** no new flag, no new "marked" tag, nothing reviewed

Your notes: I think we can just go with the “One at a time” mode. One change I would like to make is that after the last one, a clear button and a send button appear at the bottom line replacing the four buttons. Remove the other two modes. They aren’t very good, at least not for the vocabulary deck. Keep the code, maybe we will bring them back in the future if they suit other card types better.

*Lead, 26 Nov 00:17:* Tonight, as R-09, after the sitting that counts (R-08, now being built), since the two share the page. Only "One at a time" is on the screen, for both kinds of sitting; the other two ways stay in the code, still checked, one line from coming back. After the last sense the four buttons give way to **Clear** and **Send**. Clear takes back this card's answers so that you answer it again. Send names the card's answer by its worst sense ("Send · Hard"); in a sitting that counts, that is what Anki is given. While the two show, a tap on the card's halves does nothing.

**One thing I took as written and would like your word on:** a card of one sense also waits for Send. That is a second tap on about half your cards. Keep it so, or let a card of one sense go at once?

Your answer: This is a good point. Let a card of one sense go at once.

*Lead, 26 Nov 00:57:* Written into R-09 as its note 1: a card of one sense is done by its one answer; Clear and Send appear only when two or more senses are asked. 

**Tomorrow morning:**

- [ ] The day's reading arrives as usual. It is the first fetched under the app's own name. If a paper refused its feed, the card says so under the pieces ("refused the feed (403 Forbidden)"): tell me which

Your notes:

## 4. Commit, once the must-try list is done

- [x] The service:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git add -A && git commit -m "A day from a link and a title from the phone; easy, marks and flags, and withdrawals in the try-out; the app's own name to the feeds and Open Library; Reading and Finished by his marks alone, with a day of finishing (0.40.0)" -m $'Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw'
  ```
- [x] The app:
  ```
  cd ~/Code/Duo && git add -A && git commit -m "The left half's inset taken back; the Library's own search field; four buttons, a star and a flag, sentences that follow the sense, undo across cards; a link's title from the system's preview; scripts that find the project; shelves by marks and a finished day (0.40.0)" -m $'Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw'
  ```
- [x] Tell me when both are done. **That is when stage 1 of the rename is safe**: I then send your steps in Xcode as a note of their own. Before them, try one saved shortcut and the "Check Gofrado notices" automation on this build, so that there is a before to compare with

Your notes:

## 5. Try later

- [ ] Share a page from Safari into Gofrado (a link with no title): the passage's source is named from the preview
- [ ] A link with the phone in Airplane mode: it waits about 8 seconds, then shows the link's own words
- [ ] "By a rule" → "Read in a year" → the year you have read most in: the form shows five books and "and N more"; tap it and the rest open in place
- [ ] A try-out late in the day's cards: the last page's button says how many are left
- [ ] The cog → "Buttons at the top": make the left one "Take back"; it does what the swipe does
- [ ] Dark appearance in the try-out: the lit sense's ground is a very quiet navy and the unlit senses are faint. Say if they should be stronger
- [ ] A book you read now but have not marked (a new reading record): it stands on neither shelf until you mark it

## Yours to decide

**1. Reading marked at the change.** You asked for Finished only; I had Reading marked too, so that no book moved. If you would rather Reading had started empty of unmarked books, say so: the marks the change made are told apart from yours and can be taken back.

Your answer: 

**2. Should adding a book in the app mark it as being read?** Since this release a book stands on Reading only when you mark it. Before, a book added in the app went there by itself.

Your answer:

**3. The days of finishing: one at a time, or all at once?** After the change every finished book has its day not known. Where the knowledge base has a record, the page offers its day in one tap. Shall I have a button made that takes every offered day at once? They are the days records were last written, not the days you finished.

Your answer:

**4. A series' name above its books (your answer 4 on 0.38.0).** Two designs, pictured in Dropbox, `_claude/exploration/duo-reports/2026-11-25-b31/`: in `series-a-folded-library-bookcase.png` the books are 18 points shorter and the shelf's box is as it is; in `series-b-…` the books keep their size, the box is 18 taller at the top and the strip under the board goes (7 points less in all). `series-now-…` is today's. Which, or neither?

Your answer: Actually, I don’t like a special case for series. Let’s just don’t give series any special treatment. Instead, treat the volumes them as individual books. 

**5. The count in the try-out's top bar ("1 of 6")** stands left of the page's middle, between the cross and the three buttons. Leave it, or put it at the middle?

Your answer:

**6. "Only what I missed"** now has both its strip ("All missed", "Send") and the four buttons at the foot: 224 of the cover screen's 678 points. "All missed" is Again and "Send" is Good. You asked to keep the words for now; say when one should go, and which.

Your answer:

**7. The marks under each sense:** a card of four senses does not fit the cover screen; its last marks need a scroll. Smaller marks (32 points) would help a little. Your thumbs decide.

Your answer:

**8. The sitting that counts (R-08, the next run's main piece): may a sync tool be added to your vocabulary server**, so that Gofrado can ask Anki on the Mac to sync at Begin and at the end? Without it, "sync at any point" means pressing Sync on the Mac before reviewing on another device. In that sitting: new cards stay in Anki; marks and flags stay on the Mac until you say they may go to Anki; undo reaches only the card not yet sent, because your server cannot take a review back.

Your answer:

**9. An article's day and the knowledge base.** The day read from a link is kept with the source in Gofrado. Record still writes the day you read it. Should Record write the article's own day when it is known? It belongs with "Record names a paper once", which waits for the next run.

Your answer:

**10. `flash…` to `cards…` inside the code (your yes of 18:37).** Make cards already owns `cards.py` and the `/v1/cards/…` routes, so the reviewer's files would become `cardsday`, `cardsenses`, `cardsim`, `cardstryout`, its routes `/v1/cards/tryout…` with the old paths still answering, and the files already on your Mac would still be read. Nothing for you to do unless you want other names.

Your answer:

**11. A page or a sheet on the cover screen.** In the simulator the cards of the article sheet and of a book's page have a margin of 20 at the left and none at the rail's side, and a sheet's grey runs on under the rail. Does your phone show that? I do not know whether it is new.

Your answer:

**12. The papers of this evening** each have a note of their own with questions first: "Gofrado: the phone's own store (paper S-12)", "Gofrado: where a sold app is served from, and what it costs (paper S-13)", "Gofrado: a dictionary the app may ship (paper S-14)". Still open from before: the seven questions on Apple's models (S-11) and questions 13 to 20 in the plan note.

## Things to know

- **A slip of mine in four reviews.** My own type-check script has printed an error since B-29, and I read only its last line ("done: 80 files") in the reviews of B-29, B-30, R-07 and B-31. The builder named it in its report on B-32. The error was the script's own gap (it leaves out a file that another file refers to), not a fault in the app: both clean builds compiled every time. The script is mended and I now read its whole output: 81 files, no error
- **The try-out's cards are still a snapshot** of this morning's export. A card you have since reviewed in Anki is still shown; nothing is passed either way. For a fresh one, say "a fresh export" in this chat while Anki is open on the Mac
- **The try-out now sends each card to your Mac as soon as it is done**, not one card later, and takes it back there on undo. One rare case is not mended: if the Mac's reply is lost after it kept a card and you then undo that card, the Mac keeps it
- **The build watcher on your Mac holds the build script it was started with.** Nothing changes for you now. After the rename it must be started again: it is in your steps
- **Record is unchanged.** A word from a paper-and-day source still reads `The Economist, "The Economist, 24 November 2026", …` in its preview
- **An app of 0.39.0 against the new Mac** still gets what it asks for
- **Pictures of the cover screen** are now taken without the option that drew a second rail. The builder's pictures for R-04 and R-05 had it; mine did not. Nothing in the app was affected
- **The builder reported one slip:** a search of the project file printed your team's ID once in its own tool output. It is in no file, report or message
- **For the next run:** the sitting that counts (R-08); Record naming a paper once, with its reader; the rooms going, with a stand-in for older apps, and then the source picker offering shelf books; and the rule that every brief says what its piece does with the Mac out of reach