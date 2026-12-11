# Gofrado: release 0.38.0, your steps (25 November 2026)
#gofrado/releases

*From the lead chat (Claude Fable 5.2), 25 November, begun at 06:11. The queue's third run went from 00:25 to 06:07: the builder built seventeen pieces one at a time and I reviewed each before the next began. Nine are for the screen (your comments in the 0.37.0 note, and the small faults my reviews had noted). Eight are groundwork for flashcards: they read and compute and show nothing. Nothing is deployed or committed: both are yours, below. I closed the queue before its hour of 10:00, because every piece was passed and whatever could follow needs you (a screen, a write to Anki or the knowledge base, or a change to your own scripts). So you are free to commit and deploy. Tick as you go, and write under "Your notes" where something differs.*

## What is in it

**For the screen**, from your comments of 00:21 in the 0.37.0 note:

| Piece | What it does | Repos | Passed |
|---|---|---|---|
| B-17 | The year's map rests at today's end by construction, so a rotation cannot leave it short. A paper's day is shown once in a row | app | 01:13 |
| B-18 | Opened on its side, the line between the two halves is on the fold: the right half is about as wide as the cover screen | app | 01:30 |
| B-19 | The Library's front is held still: nothing below the heading moves when you choose another shelf. The line of cases is even. A pair of buttons changes the level; the swipe is gone | app | 01:43 |
| B-20 | On the cover screen the words' pane is a card with a handle: low while you choose words, up for a word's card. The Queue's and Record's bars line up with their rows | app | 02:05 |
| B-21 | One line of cases, without rooms. Reading and Finished can stand anywhere in it | both | 02:21 |
| B-22 | Opened, the left half lists the whole bookcase, and the shelf on the right follows it | app | 02:59 |
| B-23 | "All books" is every book: those in the app and the titled spines on your shelves | both | 03:22 |
| B-24 | A shelf by a rule, under "+": finished in a year, read in a year, by an author, by stars | both | 03:47 |
| B-25 | Nine small faults the reviews had noted | both | 04:50, after one fix |

**Groundwork for flashcards**, from your "Let's move it up to the next thing in line". Nothing on a screen, nothing asked of Anki, nothing written anywhere:

| Piece | What it does | Repos | Passed |
|---|---|---|---|
| F-01 | Reads an Anki deck file | service | 03:59 |
| F-02 | The scheduler: FSRS-6 on Anki's defaults, equal to the reference to eleven decimal places | service | 04:13 |
| F-03 | The same scheduler in Swift, for the phone | app | 04:20 |
| F-04 | The day's cards by Anki's rules. For your deck it gives Anki's own 30 new, 25 learning, 667 to review | service | 04:59 |
| F-05 | Why some cards' replayed memory differed from Anki's: now 94.3% agree | service | 05:21 |
| F-06 | The simulation you asked for: what answering by senses would cost | service | 05:41 |
| F-07 | The day's cards in Swift, proven against the Mac's on the same test file | both | 05:55 |
| F-08 | Which name for a sense survives re-authoring, measured on the knowledge base's backups | service | 06:07 |

**Six of these go beyond what I named to you at 03:30** (F-01 to F-03): B-25, F-04, F-05, F-06, F-07 and F-08. I added them in the night because the run had hours left, each of a kind you had allowed: faults already noted in reviews, and flashcards work that only reads and computes. What I held back for you is at the end.

**What the flashcards work found is in the plan note**, "Gofrado: spaced repetition in the app, a plan (25 November 2026)", with the questions only you can answer. In five lines:

- Your deck runs FSRS on Anki's defaults; it has never been optimised
- Gofrado's scheduler is Anki's algorithm. Replaying your whole history, 94.3% of cards end in exactly Anki's memory, once your day is taken to have turned at 4:00, then 21:00 from about 25 July, then 18:00 from about 2 September
- The simulation: answering by the worst sense costs at most a quarter more cards a day, and nothing if your senses are remembered together. Your history cannot say which. A trial can, in under a week
- The phone can carry the whole deck (2.9 MB of text) and build the same day as the Mac
- No name for a sense that can be worked out from its content is safe for good; a short trial does not need one

## What I checked, on the tree as it now stands

| Check | Result |
|---|---|
| Service tests, at 0.38.0 (06:08) | 1,216 passed, 1 skipped (618 + 1 skipped, and 598, in two batches) |
| pyflakes | clean |
| App checks | all 1,507 pass |
| Type-check | 75 files |
| Clean builds | iOS 06:07 and Mac 06:09: 0 errors, 0 warnings each |
| Pictures | looked at for every piece with a screen, on the cover screen (the simulator, which shows your rail faithfully), opened, and the opened Duo on its side by the Mac's drawing |
| Each piece | reviewed against a copy of both trees taken after the piece before it |
| Your real Anki files | I ran the flashcards tools on them myself and got the builder's numbers each time. Counts only: no word or card's history is in any report |

**Not verified, and it cannot be until you do the steps:**

- Nothing has run on the phone. This release is again mostly touch: the handle, the drag in the line, the list that the shelf follows, the rotation
- Your own data in the new code: your `bookcases.json` giving its line's order from the rooms it has; your own count of "All books"; your own counts for each rule. The fixtures stand in for all three

## 1. Test and deploy

- [x] Test:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && pip install -e ".[dev]" && pytest
  ```
  Expect 1,216 passed, 1 skipped. The skipped test reads Anki's newest file layout and needs the package `zstandard`, which is optional: the service does not use it. With `pip install zstandard` in the same environment it is 1,217 passed.
- [x] Deploy:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ./deploy/install.sh
  ```
  Expect "Version 0.38.0" and its checks passing.

Your notes:

## 2. The app onto the phone

- [x] In Xcode, run Gofrado on the phone, after the deploy. The line without rooms, "All books" and the shelves by a rule all need the new service

Your notes:

## 3. Must try

**The year's map (B-17), on Progress → Decks and Streaks:**

- [x] With the Duo opened, rotate it from upright to its side and back, several times: today's column flush at the right, the oldest week whole, no sliver. *Your rotation is still its only test*
- [x] Scroll a map back by hand, then rotate
- [x] Tap a day
- [x] In the Queue, a row whose source is a paper and its day shows the day once


Your notes: The get title from link function didn’t work for something as simple as https://www.nytimes.com/2026/11/24/us/iowa-ammunition-plant-lead-explosion-middletown.html?smid=nytcore-ios-share
> **Lead, 11:41:** in B-26, first in the queue now. The builder finds what the Mac got back from the paper. If the paper refuses the Mac, the request is not dressed up as a browser's (the rule on bot checks). The title is then proposed from the link's own words ("Iowa ammunition plant lead explosion Middletown"), the tracking part (`?smid=…`) is dropped, and the sheet says the title is from the link and can be corrected.

**Opened on its side (B-18), Read → Passage:**

- [x] The line between the halves sits on the crease, and the right half is as wide as the same page on the cover screen (392 points against 382)
- [x] Turn upright and back: no jump, nothing reloaded
- [x] The empty page: is Paste there, beside "Mark words"? *You wrote that it was missing; in every picture it is there. Where did you miss it?*
> I can see Paste button now. I don’t know why it disappeared last time on my app. Solved now
- [x] The Queue in the left half. *Was it the bar wider than the rows, or are the rows themselves narrow on your phone? The first is mended in B-20; the second would need a screenshot*
> Leave as is. Looks ok for now. 

Your notes: After pressing “Record”, the waiting screen has a verticle grey column while processing. See screenshot. I think this may be caused by some “spinning wheel” animation while the system carrying out the Record action.
> **Lead, 11:41:** in B-26. The screenshot is not in this note (no picture is attached to it): please send it in the chat. Until then the builder works from your words. My guess: the strip under the rail at the right, painted by the waiting screen's own background, as the words' pane's was before B-20.
> **Lead, 11:46, with your screenshot:** my guess was wrong. It is not the rail. The column is the bar's own background, drawn 46 points wide and as tall as the sheet, with only the spinner in it (533 to 579 points across, in a side column of 210). The builder has the numbers. 

**The Library's front (B-19), on the cover screen:**

- [x] Choose Reading, Finished, a bookcase, the shelf with the four-volume series: nothing below the heading moves
- [x] The pair of buttons beside the shelf steps through a bookcase's levels and stops at the ends. A tap on the chosen case still goes round. A swipe on the shelf does nothing
- [x] The line is even, four cases in view, and the chosen case comes to the middle

Your notes: 
1. Often the shelf is wider than the screen can display. A user can scroll left and right to see different sections. I wondered if some small visual cue could be added to the side, such as a narrow stripe gradation of shadow on the side that indicate there are more books if scrolled. Think of some good design.
> **Lead, 11:41:** yes. In B-27, after the reviewer try-out. My proposal: where the shelf goes on beyond an edge, that edge fades over about 16 points, books and board alike; at the end of the shelf the fade is gone and the board's end shows. No arrows and no dots. You will see it in pictures before it reaches the phone.
2. There is a strange bug. After I enter the library tab, at the top is the search, and if I scroll up from the lower half the screen, the interface moves up. Now the search line disappears, and I have no way to scroll the interface back down to its original place.
> **Lead, 11:41:** a bug. In B-26: the page must rest where it opened, with the search in place, and move only when it is taller than the screen. 

**The words' card (B-20), on the cover screen, Read → Passage:**

- [x] Tap words: the card stays low (a handle, one row of capsules, a small Capture at its end)
- [x] The handle, by a tap and by a drag. A capsule tapped brings the card up on that word
- [x] Capture from the small button with no source set: you are asked once, and the capture goes on by itself
- [x] No grey block under the rail's buttons. In the Queue, the two buttons have equal room and the bar is in line with the rows

Your notes: In the Queue, the two buttons are unproportionally far from the bottom of the screen leaving a significant grey cap. Can this be reduce to have a samller, visually pleasing gap? Also, after open the screen, the Queue panel is quite narrow, leaving a big unused gap between in and the passage selection panel on the right. This also visualliy makes it occupy a narrower area than the two buttons at the bottom. See screenshot.
> **Lead, 11:41:** both in B-26. The gap under the buttons is brought to what a bar at the foot has elsewhere in the app, for all seven screens that share that bar. The narrow Queue: I asked you about exactly this at 00:40, guessed that each half lays itself out as a whole wide screen, and withdrew the guess when the simulator's stand-in did not show it. Your phone says the guess was right. Each half will be told it is a narrow page, for every list it can hold (the Queue, the words, the Library's list, "All books", Record's preview). The screenshot is not in this note either: please send it in the chat.
> **Lead, 11:46, with your screenshots:** measured. Under the buttons there are 41 points on both screens; about 20 is asked for. And the narrow Queue is not a list's margins: the left half lays its content out exactly 84 points too narrow (349.7 instead of 433.5), which is the rail's width taken off a half that does not touch the rail. The same screenshot shows the halves equal, with the passage beginning 25 points left of the crease: so the line is **not** on the fold there. One question decides why, and it is in the chat: is "Follow the fold" on in Settings?

**The line without rooms (B-21):**

- [x] The line is as you left it, with no room names
- [x] A long press and a drag: Finished between two bookcases, then to the front; a bookcase before Reading
- [x] "+" has no "Rooms". A new bookcase is numbered among all bookcases and stands at the end
> I think only allowing adding a bookshelf by rule is a little two strong. Maybe change it to ‘Add a new book shelf’ then inside there one can either manually add books one by one or add by rule.
> **Lead, 11:41:** agreed. In B-27: "+" → "A new shelf", with a name, and then either "Books I choose" or "By a rule". A shelf of books you choose gets its books from a book's page ("Put on a shelf") and from the shelf itself ("Add books", a list with a field that narrows it). A book can stand on several such shelves; they are shelves of the mind, like Reading and Finished, and move nothing on a real bookcase. Say if you meant something else. 
- [x] A book's place is said without its room

Your notes:

**Opened, the list on the left (B-22), in the Library on a bookcase of several levels:**

- [x] Scroll the list slowly down and back: the shelf on the right changes once at each heading
- [x] A fast fling: it ends on the level at the top, with no flicker
- [x] The buttons while the list is still coasting: the button wins
- [x] A row on another level: the right switches to that level, and a spine there opens the book. Back, the list is where it was
> Bug: when a book is open, pressing another book, only changes the location of the book displayed on the left, instead of to the information page of the correct book. This leave it in a weird situation where the title/author stays the same as the first open book, but the location changes and makes no sense. Going back to the list with the return arrow in the top left corner does lead back to the new book. But this is clearly a UI bug. Also, I think in the book information page, The Author block should be near the top. At the moment, it’s below both “where it stands” and “reading” status, which is strange.
> **Lead, 11:41:** both in B-26. The wrong page is a bug: the page keeps the first book's title while taking the new book's place. And the author goes directly under the title. 
- [x] The end of the list: the last level's heading reaches the top, with blank space under a short level. Say if that space feels wrong

Your notes:

**"All books" (B-23):**

- [x] The count. It should be about your 27 plus the titled books on your shelves that are not among them
- [x] "On bookcases" in the order "By place": walk it along a real bookcase
- [x] A book marked "Title to check": open it and correct it
> I don’t see a confirm button. Also, if it’s title to check, shall we save the cropped picture of the book, similar to what was saved for non-book objects or unrecognised books, helping the user to check?
> **Lead, 11:41:** two answers. A button "The title is right" is in B-26 (it was missing: you could only correct). The spine's own picture, kept and shown on the book's page for a title to check, is in B-27. I do not know yet whether the Mac can still cut that picture from the shelf's photograph for books already read; the builder finds out, and if not, it starts with the next photograph of a shelf.
- [x] Stars on a book known only from a shelf, still there after a refresh

Your notes:

**A shelf by a rule (B-24):**

- [x] "+" → A shelf by a rule. Each of the four rules: the count shown before Add, against what you expect
- [x] Remove Reading: read the question, see what stays, bring it back
- [x] A shelf's "⋯": change its rule, give it a name, recolour it
> I can see the Reading shelf holds 8 books, five of them are listed, there is a “3 more” line at the bottom, however, clicking on it doesn’t expand the list
> **Lead, 11:41:** a bug. In B-26.

Your notes:

**Small things (B-25):**

- [x] A notification that opens Today, tapped while Settings is open: Settings goes and Today shows
If the test is done from the Capture screen settings cog -> notifications -> send a test, when the test notification arrives and get pressed, the UI goes into the notification tab. But if I send a test from “Today -> notification bell (Notices) -> (scroll down to the bottom) What notices are said -> Send a test”, when the test notification arrives, pressing it won’t do anything. My guess is that since we are already in the Notification UI, it doesn’t move. I think the second scenario should still lead us to the notification page to be consistent with the first one.
> **Lead, 11:41:** your guess is right: Notices is already up, so nothing moved, but you were on a page inside it. In B-26: a notification then brings Notices back to its first page and reads it again. The same for Settings. 

Your notes:

## 4. Commit, once the must-try list is done

- [x] The service:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git add -A && git commit -m "One line of cases without rooms; every book; shelves by a rule; flashcards groundwork: Anki packages, FSRS, the day's cards, a simulation, sense keys (0.38.0)" -m $'Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw'
  ```
- [x] The app:
  ```
  cd ~/Code/Duo && git add -A && git commit -m "The Library's front held still; the words' card on the cover screen; the fold between the halves; every book; shelves by a rule; the scheduler and the day's cards in Swift" -m $'Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw'
  ```

## 5. Try later

- [ ] The Mac app's window resized on Progress (B-17)
- [ ] The Duo half open with "follows the fold" off (B-18)
- [ ] A long press still moves a case (B-19)
- [ ] Record's preview, the batch note, the chapters, the page scan and the scan as you go: their bars have no picture; one piece of code serves all (B-20)
- [ ] "As a list" on the cover screen begins at the level shown and changes nothing behind it (B-22)
- [ ] A bookcase of 200 books scrolled quickly: say if it stutters (B-22)
- [ ] In "All books": the foot's line of spines not read; a search across both kinds of book (B-23)
- [ ] A new shelf by a rule moved along the line (B-24)
- [ ] The source sheet's heading reads "Source", whole, on the cover screen; Notifications' settings fill at once; a narrow thing on a shelf has its name in whole words or none (B-25)

Your notes:

## Yours to decide

Each is small, and none blocks the release. Answer under any you care about.

**1. The right half opened is 392 points; the cover screen's page is 382.** The line is on the fold. Exactly 382 would put it 10 points right of the crease.

Your answer: Let’s not have the line and follow apple’s “Follow the fold” settings automatically
> **Lead, 18:44:** done in B-28 (passed 18:42, in release 0.40.0): the fold is followed unless you switch it off, and with it on no line is drawn. The switch stays, as you say in the 0.39.0 note, so that you can live with both for a while.

**2. The words' card.** The small Capture in the low row is my addition to your words. And "up" stops 139 points from the top, which cuts the passage's first line in half: a little higher would cover that line whole.

Your answer: Leave a little of the first line visible is fine. I think it suggest to the use that they can go back to select more
> **Lead, 18:44:** kept as it is.

**3. The pair of level buttons is in the page, beside the shelf, not in the rail.**

Your answer: That’s good. 

**4. The price of nothing moving:** on a shelf with no series there are about 25 points of empty air between the board and "As a list". And in a case's two lines of counts, "to check" is left out when there are also books not read (the heading and the list still say both).

Your answer: Why do we need those 25 points of empty air? Is it purely for when there is a series like “The art of computer programming”? I so, maybe we can move the series name to above the books as opposed to under the shelf board.
> **Lead, 18:44:** yes, that is all they are for: the series' line and its name. They are kept empty on every other shelf so that nothing below moves when you change shelf. Your idea is better and goes into the small-things piece after the queued ones: the series' line and name stand above its books, in the air that is already there under the heading, and the strip under the board goes, for every shelf alike. Everything below the shelf then sits 25 points higher.

**5. The line now brings the chosen case to the middle at each choice** (B-25, so that a case at the edge is never cut). So the line moves under your finger when you tap a case away from the middle. Before, it moved only when the case was out of view.

Your answer: Not sure what you mean by this…
> **Lead, 18:44:** the row of small bookcases under the shelf scrolls sideways. Since 0.38.0, when you tap one of them the row slides so that the one you tapped comes to the middle. So just after your tap the small cases shift a little under your finger. Before, the row stayed still unless the tapped case was partly out of view. I chose the sliding so that a case at the edge is never left cut in half. If you have not noticed it, nothing needs doing. If the movement bothers you, say so and the row will move only when it must.

**6. The four words of "Showing"** in "All books": "All", "In the app", "On bookcases", "On no bookcase".

Your answer: Do you suggest we should unify? If so, pick one that you think is the best
> **Lead, 18:44:** my pick, in the small-things piece: **All · From reading · On bookcases · Not on a bookcase.** "In the app" was the odd one: every book listed is in the app. What that group really holds is the books known from your reading (a cover, a capture, a list), as against spines read off a shelf's photograph.

**7. What a rule means.** "Finished in a year" holds only books that have a finishing day, so "Finished in 2025" will be much smaller than Finished (the books Finished holds by your rule of 23 November have no day). The knowledge base's finishing day is when its record was last written, which may not be the day you finished. "Stars" began on 24 November. Reading's and Finished's own rules cannot be changed, only their names and colours.

Your answer: I haven’t thought this through. You can propose the best way to implement the rule-based methods. Explain your suggestion once you have it. You can go ahead and implement your design. If I’m not happy, I will change it. But do give me your design reasons and remind me to test
> **Lead, 18:44:** thank you. I will design it and have it built as one piece with your answers 8 and 9 below, give the reasons in its release note, and remind you to test. The outline: Reading and Finished are marks that you set, each with its day. "Finished in a year" goes by the day you marked a book finished, or by a year you give on the book's page when the day is not known. "Read in a year" goes by the days of your captures and pages. Nothing is guessed from when a record was last written.

**8. The rooms are still in the Mac's file and in the service, unread by the app.** May they go?

Your answer: Rooms can go. Not needed any more based on our current design. If the use want to show room information they can put it into the bookshelf name. 
> **Lead, 18:44:** rooms go, in that same piece. The nightly backup keeps the file as it was.

**9. Before the source picker offers the books on your shelves:** a book that a capture names joins the app's list, and a book there with no mark stands on the Finished shelf (your rule of 23 November). With 250 shelf books one tap away, choosing sources would fill Finished with books you have not finished. That rule wants your word before the picker is widened.

Your answer: Let’s break the old rule and not fill the Finished shelf with unread books. I think we should only put books confirmed by the user to the Finished shelf. In my case, I think I did finished those books that are currently on the Finished shelf, so mark them as finished and keep them there. 
> **Lead, 18:44:** agreed, in the same piece: Finished holds only what you confirm. The books on it now are marked finished and stay. A book with no mark is then on neither shelf. After that the source picker can offer the books on your shelves without filling Finished.

**10. A faint grey line crosses the "All books" card under its second row** in the pictures. The builder found what it is (one pixel of the page's grey between two rows) and two small mends did not take it out. Do you see it on the phone? If not, it stays.

Your answer: I’m not sure what this is. You need to explain to me again later. 
> **Lead, 18:44:** in "All books", a hair-thin grey line runs across the white card just under its second row, where there should be no divider: one pixel of the page's grey showing between two rows. It shows in the pictures the chats take. I do not know whether it can be seen on the phone. If you have never noticed it, nothing needs doing; if you look for it and it bothers you, say so.

**11. Still open from 0.37.0: how Record words a source that is a paper and its day.** Nothing of Record was changed.

Your answer: Not sure what you mean by this. Explain
> **Lead, 18:44:** a passage's source can be just a paper and a day, with no article title (The Economist, 24 November 2026). Such a source has no title of its own, so its title is made from the day and the paper, and its publication is the paper again. When you record a word from it, Record's preview and what it writes then name the paper twice in the source line. It is harmless but untidy. Tidying it means changing how Record words a source, and Record is the one thing that writes to the knowledge base, so I do not touch it without your word. The question is only: **may Record's wording be changed so that the paper is named once?**
> CH: I prefer the tidy version.
> **Lead, 19:14:** written as a note to B-31 (`B-31-note-1.md`, item 7), in this run's queue. For a source that is only a paper and its day, Record will write `The Economist, 24 November 2026`, and add `, read 2026-11-27` only when you read it on another day. Nothing else of Record changes, what is already in the knowledge base stays in the old wording, and Record's preview shows you the new line before anything is written.

## Things to know

- **Your Duo's rail is 84 points wide, on both screens**, measured from your three screenshots: the cover screen's page is 382 wide; opened on its side the two halves share 867 and the fold is at 475.5. The simulator's cover pictures already show the rail, so those pictures were true all along; the Mac's drawing of the opened Duo now uses 84 (I had guessed 56)
- **The Mac's `bookcases.json` is not rewritten by the deploy.** The line's order is worked out from the rooms it has until you first move a case or add a shelf; then the order is kept. Last night's copy is in the state folder's nightly backup
- **An app of 0.37.0 against the new Mac** still gets what it asks for; a shelf moved from it puts the newer shelves at the front of the line
- **A thing narrower than its longest word has no name on the shelf** ("bookend" on a narrow bookend); its name is in the list
- **Times.** Four times in the night's files I wrote a time a minute or two ahead of the clock, and corrected each. The stamp is now taken from the clock in the same step that writes it

## What I held back for you

The builder had time for more. I did not queue these, because each is yours to allow or to shape:

- [ ] **The reviewer's screen and its gestures**, and the trial of answering by senses (question 17 in the plan note)
- [ ] **Anything that writes to Anki or to the knowledge base**
- [ ] **A writer of Anki deck files.** The paper on Anki's files names re-writing Anki's table definitions as a question for a lawyer (Anki's code is under the AGPL). The scratch Anki and the round trip of a deck file wait for you at the Mac too: the paper has the ten steps
- [ ] **One more column in the vocabulary server's export** (a card's time of change), without which Gofrado cannot show a day's reviews in Anki's very order. The export is your server's
- [ ] **A lasting name for a sense** written by your authoring scripts (`sense_uid`). Not needed for a short trial
- [ ] **A route in the service that asks Anki for the day's cards**, and a store of cards on the phone

## What was left

- The four layout decisions from 23 November, the dispatcher (a notice's own words through Apple), vocabulary testing, the streaks comments: all still with you
- The renaming of the inside: stage 1 (Xcode's names) is next, at your word
- Your open answers in the 0.37.0 note: Paste, the Queue, the grey rectangle