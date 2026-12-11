# Gofrado: release 0.39.0, your steps (25 November 2026)
#gofrado/releases

*From the lead chat (Claude Fable 5.2), 25 November, begun at 15:10. The queue's fourth run went from 11:41 to 15:07: the builder built five pieces one at a time and I reviewed each before the next began; two fixes were sent back and mended. I closed before your hour of 16:00, because every piece you allowed was passed. Nothing is deployed or committed: both are yours, below. Tick as you go, and write under "Your notes" where something differs.*

## What is in it

| Piece | What it does | Repos | Passed |
|---|---|---|---|
| B-26 | Ten faults from your trial of 0.38.0 | both | 13:08, after one fix |
| R-01 | The try-out's cards, from the newest export of your Vocabulary cards, and the file its answers go to | service | 13:21 |
| R-02 | The try-out's screen, and answering one sense at a time | app | 13:55 |
| R-03 | Two more ways of answering, the choice between the three, a first page, the last page | app | 14:23, after one fix |
| B-27 | "+" → "A new shelf", by hand or by a rule; a shelf that goes on fades at that edge; the spine's own picture for a title to check | both | 15:07 |

**B-26, your comments one by one:**

- **The Queue narrow in the left half, and its buttons wider than its card.** With "Follow the fold" off, the left half now measures how much width it has lost and takes it back, whichever way it was lost. **This is the one mend I cannot see without your phone**: it is the first thing to try, and if it is still narrow there is a switch that writes the numbers on the screen for one screenshot
- **The buttons too far from the foot**: about 20 points now, where your screenshot had 41, on every screen that has that bar
- **The grey column while Record works**: the bar (or the side column) is drawn whole, with the spinner where the Record button will be
- **The Library's front pushed up and stranded**: the search stays in place and the page comes back
- **A second spine tapped, the first book's title kept**: the page now belongs to the book tapped. The author stands under the title
- **"3 more" did not open**: it opens in place
- **A notification tapped from inside Notices**: Notices comes back to its first page
- **The New York Times link**: the paper's bot check refuses the Mac. The title is asked for once under the app's own name; a refusal is not gone round. The title then comes from the link's own words, the `?smid=…` part is dropped, and the sheet says the title can be corrected
- **No way to confirm a title**: "The title is right"

**The try-out (R-01 to R-03).** By your answer of 09:44 the first build of the reviewer is a try-out that sends nothing to Anki. On the screen the feature is "Cards" (your word of 12:36); this row is called "Try answering by senses". It is under Progress → Decks → Vocabulary.

- Twenty of the day's reviews at a time, from this morning's export of your cards. Each sense is answered by itself, in one of three ways you choose from the cog:
  - **One at a time**: each sense is lit in turn. Left half missed, right half known
  - **A mark for each sense**: a cross and a tick beside every sense, in any order
  - **Only what I missed**: every sense counts as known; tap the ones you missed, then send
- In all three: the orange button is Hard, a swipe right takes the last thing back, and a card of one sense is answered exactly as in AnkiMobile
- The answers go into one file on your Mac. The last page shows what you did and your Mac's tally of every sitting

**B-27, the new things you asked for:**

- **"+" → "A new shelf"**: "Books I choose" or "By a rule". A shelf of books you choose is filled from the shelf ("Add books") or from a book's page ("On shelves"). It moves nothing on a real bookcase, and a book can stand on several
- **A shelf that goes on beyond an edge fades there**, over 16 points. No arrows, no dots. Nothing on the page moves
- **A book whose title is to check shows its spine as photographed**, above "The title is right". This needed no new code on the Mac: the picture is cut from the shelf's photograph when asked, so the books already read have it too, for as long as the shelf keeps its photograph

## What I checked, on the tree as it now stands

| Check | Result |
|---|---|
| Service tests, at 0.39.0 (15:09) | 1,245 passed, 1 skipped (641 + 1 skipped, and 604, in two batches) |
| pyflakes | clean |
| App checks | all 1,639 pass |
| Type-check | 79 files |
| Clean builds | iOS 15:07 and Mac 15:08: 0 errors, 0 warnings each |
| Pictures | my own, on the cover screen, for every piece with a screen: 28 looked at. Two faults found that way in R-03 and sent back (below) |
| Each piece | reviewed against a copy of both trees taken after the piece before it |
| Your real cards | the try-out's route run on this morning's export by the builder and again by me: 30 new, 25 learning, 667 to review, as Anki showed. Counts only: no word of yours is in a report, a picture or a chat |

**Not verified, and it cannot be until you do the steps:**

- **The left half's width on the real Duo.** No stand-in reproduces what your phone does there
- Every touch of the try-out: a tap against a scroll, a thumb between two marks, the swipe to undo. And the try-out against your real cards and your real Mac: the pictures use invented cards
- The fade while a finger scrolls (pictures at rest only)
- An app of 0.38.0 against the new Mac (read from its code and tested, not run)

## 1. Test and deploy

- [x] Test:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && pip install -e ".[dev]" && pytest
  ```
  Expect 1,245 passed, 1 skipped (1,246 passed if `zstandard` is installed).
- [x] Deploy:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ./deploy/install.sh
  ```
  Expect "Version 0.39.0" and its checks passing.

Your notes:

## 2. The app onto the phone

- [x] In Xcode, run Gofrado on the phone, after the deploy. The try-out and the new shelves need the new service

Your notes:

## 3. Must try

**First: the left half, opened on its side (B-26).** Settings → The open phone → "Follow the fold" **off**.

- [x] Read → the Queue in the left half: the card of rows and the two buttons begin and end together, about 20 points short of the crease, with nothing empty before the crease
> It now looks worse. Not only do they not end together, the bottom parts of the buttons were cut off. I think we should just keep follow the fold ON, but fix the end alignment there. At least the buttons look OK, just the end of the cards (red line) should be extend to near (green).
> **Lead, 17:35:** agreed: the fold stays on, and becomes the default. In B-28, first in the queue now. Your screenshots with the measures settled it, and I was wrong at 12:38. The left half is told the rail's 84 points in both modes, so its page is 84 short; the list's card then keeps its own 20 inside that page, and the bar keeps none. That is your red line (329) and your green line (349). The cut buttons with the fold off are a second fault: our own row is clipped 34 points above the foot. What I have asked for: the bar takes its two edges from the card itself, by measure, so they cannot part again; and the left half gets its 84 points back, so both end 20 short of the half (413.5) and the empty band before the right half is gone. That second part goes beyond your words: if it cannot be done with the fold on, you get exactly what you asked (the card out to the green line). The yellow line will show the card's and the bar's true edges. I also saw, in your Library screenshot with the fold on, two blank round buttons at the foot: the tray and the cog, gone from the rail. In B-28 too.
- [x] **If it is still narrow:** Settings → The open phone → "Show the halves' measures" on, and send me one screenshot. A yellow line at the top of the half says what it measured. Then switch it off again
> With the “Show the halves” on I took two more screenshots with the “Follow the fold” OFF and ON. 
- [x] The same half with the passage's words, the Library's list and Record's preview

Your notes:

**The rest of B-26:**

- [x] Cover screen, the Queue: about a finger's width under the two buttons. **A swipe up from the foot still goes home and does not press a button** (the buttons now stand inside the strip iOS keeps for that swipe)
- [x] Record, cover and opened: while it works, no narrow grey strip
- [x] Library, cover: push the front up from its lower half; the search stays and the page comes back
- [x] Opened, Library: with a book's page up, tap another spine. The page shows the second book's title, author and place
> I don’t need the search field to be always the same place.. I just need it to move along with the rest of the UI. Previously the how UI was stuck once I swiped up. Now the UI moves correctly, but the search field is stuck there.
> **Lead, 17:35:** understood, and I had it wrong: I pinned it. In B-28 the search field becomes part of what scrolls, at the top of the page: it goes up with the page and comes back with it.
- [x] "+" → A new shelf → By a rule → Being read: tap "and 3 more"
> There is no “Being read” availabe in the rule drop down. Currently, there are only “Finished in a year”, “Read in a year”, “Stars” and “By an author”
> **Lead, 17:35:** my step was wrong, sorry. "Being read" is offered only when the Reading shelf has been removed. To see "and N more" open: By a rule → "Read in a year" → 2026 (or "By an author" with an author of more than five books). Nothing to build.
- [x] Today → Notices → What notices are said → Send a test, then tap the notification: Notices comes back to its first page
- [x] A passage's source → an article → paste the New York Times link → "Get the title from the link": the title from the link's words, no `?smid=…`, and a note that it can be corrected
> It gets the title ok, but there’s no date now. Date information is also availabe in this case. 
> FYI, if I copy the link into Bear, it gets the title without a problem (not sure abou the date). Could it be that it is in the background openning the page to do a information grab? Can something be done in our app cheaply but more accurately?
> **Lead, 17:35:** two things. The day: the link carries it (`/2026/11/24/`), so the Mac will read it from the link when the page cannot be read (B-28). The title: yes. Bear most likely asks from your own device, and iOS has a service for exactly that, the one that draws link cards in Messages and Notes. The phone will ask it first and take the page's own title, proper names and all; the Mac's way stays behind it (B-29, last in this run). It runs on the phone and costs nothing. It is the system's own preview asking as itself, so the rule on bot checks holds; if the paper refuses that too, you get the link's words as now. I cannot try it without your phone: it will be a Must try.
- [x] A book whose title is to check (one on Bookcase 1): "The title is right" takes the orange mark away, and it stays gone after a refresh

Your notes:

**The try-out: the least that shows it works (R-01 to R-03).** The trial proper is section 5.

- [x] Progress → Decks: under Vocabulary, "Try answering by senses". Open it: "Cards as of 25 November, 04:06" and a count
- [x] Begin: a first page shows the three ways. Choose one, Begin: a word alone; a tap shows its senses
- [x] Answer one card in each way (the cog changes the way between cards). The words and senses are your own cards
- [x] After twenty cards: the page of what you did, with "All answers are on your Mac." and your Mac's tally under "Every sitting so far"

Your notes: I like the design and this first draft of implementation. A few things. I would like the four buttons to still be present at the bottom. I like the animation for “Again” (red light) and “Good” (green light). Maybe the top part can have two more customisable buttons (e.g. put Mark (star) and Flag (drop down with flag colours available in Anki)). 
> **Lead, 17:35:** both in this run. **R-04, the four buttons:** Again, Hard, Good, Easy at the foot in all three ways, with one rule: a button answers what is not yet answered (the lit sense; or every sense not yet marked; or, in "Only what I missed", the rest of the card). A light for each: red, orange, green, blue. "Easy" becomes a fourth answer for a sense. One thing I decided, say if you disagree: in "Only what I missed" the grey strip goes, because "All missed" is now Again and "Send" is now Good. No days above the buttons: the try-out schedules nothing. **R-05, the top:** two places beside the cog, Mark (a star) and Flag (a menu of Anki's seven colours) by default, each changeable to Mark, Flag, Take back or nothing. In the try-out a mark or a flag is kept in the trial's file on your Mac and nothing goes to Anki; sending them is for the real reviewer, at your word.

**A new shelf, the fade, the spine (B-27):**

- [x] Library → "+" → A new shelf → "Books I choose", name it, Add: the large shelf says "Nothing on it yet." with "Add books"
- [x] Add books: type part of a title, tick three. They stand on the shelf in the order you ticked them. Untick one
- [x] A book's page → "On shelves": tick your new shelf and untick it. Then "A new shelf…": the shelf is made with that book on it
- [x] A shelf by a rule, its "⋯": no "Add books"; a line says it is filled by its rule
> I don’t see this (screenshot). Where is that line?
> **Lead, 17:35:** it was never drawn: it was written as a menu section with nothing in it, which iOS leaves out, and a system menu cannot be pictured, so neither chat saw. In B-28 the shelf's own heading says it, under its name ("1 book · by its rule", or the rule in words when the name is not the rule; "2 books · books you choose" for a shelf you fill), and the menu gets a proper heading.
- [x] A long bookcase shelf on the cover screen: at rest the right edge fades; in the middle both; at the end the left, and the board's end shows. Nothing above or below moves
- [x] A book marked "Title to check": its page shows the spine as photographed. Read the title off it, then "The title is right" or "It is another book"

Your notes:

## 4. Commit, once the must-try list is done

- [x] The service:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git add -A && git commit -m "Faults from the trial of 0.38.0; a title from a link's own words; a try-out of answering by senses: its cards, trial file and summary; shelves of books chosen by hand (0.39.0)" -m $'Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw'
  ```
- [x] The app:
  ```
  cd ~/Code/Duo && git add -A && git commit -m "The left half's width by measure; bars at the foot; the try-out of answering by senses, three ways; a new shelf by hand or by a rule; a fading edge where a shelf goes on; the spine's picture for a title to check" -m $'Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw'
  ```

## 5. The trial itself: ten taps for each way

When you have a quarter of an hour. Use the cover screen, as you would with AnkiMobile. It decides which way suits your thumbs; nothing else waits on it.

**One at a time** (cog → Way of answering → One at a time)

- [ ] Tap the word: the answer, sense 1 lit
- [ ] Right half: sense 1 ticked, sense 2 lit. Left half: sense 2 crossed
- [ ] Hard on a lit sense: an orange mark
- [ ] Swipe right: the last answer is gone and that sense is lit again
- [ ] Swipe right at a word: back in the card before, its last answer taken back
- [ ] A long card: scroll it, and tap to stop a fling. Nothing is answered by it
- [ ] Cog → "Hide senses until their turn": the rows below the lit one are blank and keep their height
- [ ] Ten cards straight through: how often did your thumb go where you meant?

**A mark for each sense**

- [ ] Tap the word: every sense has ✗ and ✓ at its right. Nothing is lit
- [ ] ✓ on the last sense first: it fills green and nothing moves
- [ ] ✗ on sense 1, then change it to ✓
- [ ] Mark the last unmarked sense: the next card comes
- [ ] Either half, off the marks: nothing happens
- [ ] Hard with two senses marked: the rest are hard and the card moves on
- [ ] Swipe right after changing a mark: the earlier mark comes back
- [ ] Ten cards: can your right thumb hit ✗ and ✓ without looking? Does your left reach them?

**Only what I missed**

- [ ] Tap the word: all senses at full strength, a grey strip at the foot with "All missed" and "Send"
- [ ] Tap a sense you did not know: pink, with a cross. Tap again: cleared
- [ ] Mark one, then "Send"
- [ ] A card you knew: the right half straight away. Two taps for the card
- [ ] A card you did not know at all: "All missed"
- [ ] Swipe right at the next word: the card before comes back as you sent it
- [ ] Scroll a long card: no row is marked by a scroll
- [ ] Ten cards: did you look at every sense before sending, or wave some through? That is what this way cannot record

**Then**

- [ ] Change the way in the middle of a card: the card stays in its way and the next is in the new one
- [ ] Close and begin again: you start in the way you last used

Your notes:

## 6. Try later

- [ ] "Follow the fold" on, on its side: read its footnote, and compare with it off
- [ ] The try-out with the Duo opened: the same screen in a centred column
- [ ] The Mac's service stopped in the middle of a sitting: the sitting goes on, and the last page says how many answers did not go
- [ ] The try-out at a larger type size
- [ ] Larger type on the Library's front: it scrolls both ways and comes back
- [ ] A link from a paper that does answer (The Economist, say): the title from the page, as before
- [ ] Remove from your library a book that stands on a shelf you fill by hand: the shelf leaves it off, and "Add books" says one is no longer in your library
- [ ] The fade on the right half's shelf, opened, and on the line of small cases
- [ ] `python tools/spine_pictures.py` in the service folder: how many of your books to check have a spine's picture. It prints counts only

Your notes:

## Yours to decide

Each is small, and none blocks the release. Answer under any you care about.

**1. Undo reaches one card back, not further.** That keeps the trial's file free of answers taken back. AnkiMobile's undo goes deeper. Is one card enough?

Your answer: I think we should allow further back as AnkiMobile does
> **Lead, 18:43:** agreed. A piece of its own (R-07), after the ones already queued: undo goes back through the sitting, card by card. A card that has already gone to your Mac is withdrawn there by a line added to the trial's file, so the tally stays true and nothing is ever rewritten.

**2. The Hard button is low at the right**, where a right thumb rests. If your left thumb does most of the tapping: move it, or make it a setting?

Your answer: This is related to some design decision mentioned above. I think we will bring over the four button bottom design that is used in Anki. We can fine tune how they behave later. 
> **Lead, 18:43:** yes: R-04, which the builder is on now. Again, Hard, Good and Easy at the foot in all three ways.

**3. In "A mark for each sense" the card moves on the moment its last sense is marked.** A second look is only by swiping back. Should it wait for a tap on the right half?

Your answer: I think it’s fine to move when the last sense if marked

**4. In "A mark for each sense" the text is squeezed.** The two marks take about 120 points of the row, so on the cover screen a sense's text runs in a column about 190 points wide, and a card of four senses needs a scroll to reach its last marks. The marks could go under each sense instead.

Your answer: I’m not sure how that would work, but try the “under the sense” design and let’s see how well it works, considering the current design is probably not going to work well.
> **Lead, 18:43:** in R-04 now. Under each sense's text, across the whole row, two targets side by side, each half the width and about 40 points high: ✗ at the left and ✓ at the right, the same sides as the halves of the screen. The text gets the row's full width back. The cost is height: a card of four senses grows by about 160 points, and I have asked the builder to say whether its last targets are still above the foot.

**5. In "Only what I missed" the strip says "All missed" and "Send" in quiet grey.** Keep the words, or take them away once your thumbs know the way?

Your answer: Keep the words for now.
> **Lead, 18:43:** then the strip stays, words and all. At 17:35 I had decided to drop it, because Again and Good at the foot do the same; I have withdrawn that in a note to R-04. You will have both for now and can say which should go.

**6. The fade is 16 points, as I proposed, and it is quiet.** Where the cut falls between two books there is little under it to see. If it does not catch your eye, I would widen it to 24 or 32 points.

Your answer: I think I noticed it, but try 24. 
> **Lead, 18:43:** 24 points, in the small-things piece after the queued ones.

**7. The spine stands as photographed**, so its lettering runs down the page, and on the cover screen the picture pushes "The title is right" below the foot. It could lie on its side, so that most English spines read across and the buttons stay in view, with a button to turn it.

Your answer: Keep it standing up is fine. 

**8. A shelf of books you choose holds at most 1,000.** Enough?

Your answer: Yes, that’s plenty

**9. The papers' feeds and the book look-ups still present the Mac under a browser's name.** A title from a link no longer does. Should the feeds and look-ups say the app's own name too, at the risk of some feeds refusing?

Your answer: What do you mean by “present the Mac under a browser’s name”. What is your suggestiong and why?
> **Lead, 18:43:** when your Mac asks a site for something, it says what program is asking. For two jobs ours says "Safari on a Mac", which is not true: fetching the six papers' feeds each day (The New York Times, The Washington Post, The Economist, The New Yorker, The Wall Street Journal, the FT), and looking a book up at Open Library. It was written so early on, because some sites turn away programs they do not know.
> **My suggestion: say "Gofrado" for both**, as the title of a link already does since 0.39.0. Why: it is true; feeds and Open Library's catalogue are made for programs to read, so they have little reason to refuse one that says what it is (Open Library, as far as I know, asks programs to say who they are); and it is the same rule we keep for bot checks, not to dress a request up.
> **The risk:** a paper's feed may refuse a program it does not know. Then that paper's piece is missing from the day's reading, the Mac says which feed refused, and we decide for that one paper. I would change it in the next run and watch the six feeds for a few days. **Yes or no?**
> CH: Yes.
> **Lead, 19:14:** written as a note to B-31 (`B-31-note-1.md`, item 6), which is in this run's queue: the feeds and Open Library get the app's own name; a feed that refuses is named in the day's reading and in the Mac's log, and nothing is tried a second time under another name. If B-31 is not reached before 23:00 it is first in the next run.

**10. "Follow the fold".** My advice is to leave it off: off, the line is on the crease by our own layout; on, iOS lays out two equal halves and the left one comes out 84 points short. Shall the switch stay as an experiment, or go?

Your answer: I’m leaning towards having the “Follow the fold” on, as I’m still trying to figure out why Apple design it this way. Maybe just keep the option there in the settings and let me experience the two modes for a bit long. Unless you have a good reason against this. 
> **Lead, 18:43:** no reason against. That is how B-28 leaves it: on by default, the switch kept, and the off mode mended (its buttons were cut at the foot), so both can be lived with.

**11. The name inside.** The screen says "Cards". The code and the routes still say `flash…` (`flashtryout.py`, `/v1/flashcards/…`, `Views/Flashcards/`). Shall they go on the renaming list as `cards…`?

Your answer: Yes, renaming things to cards. 
> **Lead, 18:43:** on the renaming list. One caution: "cards" already names Make cards' own code and routes and the `duo://cards` link, so I will first write a short table of old and new names with the clashes marked, for you to glance at, as with the first table.

**12. After the trial: which way, and how the longer trial is run** (question 17 in the plan note). About 50 cards of several senses on which you miss one will tell whether your senses stand and fall together. The last page counts them.

Your answer: the 20-word trial is fine. I wonder what the next step is and how should be make better use of the trial.
> **Lead, 18:43:** the try-out can tell you which way suits your thumbs and how long a card takes. It cannot do more, because its answers go nowhere: every card you answer there is still due in Anki, so using it for real means doing each card twice.
> **The next step that makes better use of it: let the sitting count.** You do your day's reviews in Gofrado, by senses. For each card Gofrado works out the card's own answer from its worst sense (your "stricter tester" of 25 November), shows it, and passes that one answer to Anki through your Mac, as the app's first review screen did. Anki stays the scheduler and keeps the history. You review each card once. And every real review also leaves its sense-by-sense answers on your Mac: within days that is the fifty-odd cards with a missed sense that decide whether a memory for each sense is worth building.
> **What it needs from you:** (1) your word that Gofrado may pass your answers to Anki (it writes to Anki; only the rating that follows from your own answers is recorded); (2) which cards: all the day's reviews, or the random tenth you chose earlier; (3) for now, Anki open on the Mac and the Mac in reach while you review. The simulation put the cost at a quarter more cards a day at most, and nothing if your senses stand and fall together. If you say yes, it is the next run's main piece.
> CH: (1) yes, permission to pass my asnwers to Anki; (2) let’s be ambitious and go with all the day’s reviews. But I hope I can still sync with Anki at any point, so I’m not forced to finish everything in Gofrado from now on; (3) Yes
> **Lead, 19:14:** written as R-08, "the sitting that counts" (`briefs/R-08-the-sitting-that-counts.md`), listed `proposed` for the next run. What it does with your three answers:
> - **The cards are asked of Anki afresh for each handful of twenty**, so a card you have done in Anki in between is not shown, and a card answered "Again" comes back when Anki says so. Reviews and learning cards; new cards stay in Anki for now
> - **A card's answer is its worst sense**, you see what Anki was given as the card leaves, and it is sent one card behind, so the last card can always be taken back. Further back is not possible once Anki has an answer: your vocabulary server has no way to take a review back
> - **You can stop after any card.** Nothing waits in Gofrado but the one answer in hand, which goes as you leave
> - **One thing stands between this and "sync at any point":** your answers land in Anki on the Mac, and AnkiMobile sees them only after the Mac's Anki has synced. Gofrado cannot ask for that sync: the vocabulary server has no tool for it. Until it has one, a mixed day means pressing Sync on the Mac before reviewing on another device (and syncing that device, then the Mac, before coming back to Gofrado). **Question for you, in the next release note too: may a sync tool be added to the vocabulary server (Anki's own sync, asked through AnkiConnect), so Gofrado can ask at Begin and at the end?** It is your server and it reaches AnkiWeb, so it is yours to say
> - Marks and flags stay on the Mac for now; passing them to Anki is a second kind of write and waits for your word

## Things to know

- **The try-out's cards are a snapshot**, the export made this morning at 04:06. So:
  - a card you have since reviewed in Anki is still shown, and a card you answer in the try-out is still due in Anki. Nothing is passed either way
  - your Anki day turns at 18:00. After that the page says the cards are an earlier day's
  - for a fresh snapshot, say "a fresh export" in this chat while Anki is open on the Mac: I make one with the vocabulary server's read-only tools, as this morning, and the Mac takes the newest by itself
- **Left out of the try-out**: new cards (30 this morning) and the one card in learning within the day. Reviews and learning carried over from earlier days are in
- **The Mac hands out at most sixty cards of a day**, twenty at a time. "Another twenty" says twenty even when fewer are left: a small thing for a later brief
- **An app of 0.38.0 against the new Mac** goes on working when a shelf of chosen books exists: it draws it as any shelf and calls it "A shelf". The one change it could wrongly send (its form reads the unknown kind as "stars") is refused by the Mac
- **A title made from a link's words cannot know proper names** ("middletown"); the sheet says the title can be corrected
- **Apple's models.** The paper you asked for at 12:51 is digested in "Gofrado: Apple's models for the AI jobs (paper S-11, 25 November 2026)", with seven questions for you. One slip by its subagent is reported there
- **The Mac could not be reached from 12:47 to 12:53.** Nothing was lost: the builder works in its own session, and the state is in files
- **Times.** Once today I wrote a time ahead of the clock (the Apple note said 14:00 at 13:57) and corrected it

## What I held back for you

Unchanged from 0.38.0, with the try-out now built:

- [ ] **The real reviewer**, whose answers go to Anki, and the longer trial (question 17)
- [ ] **Anything that writes to Anki or to the knowledge base**
- [ ] **A writer of Anki deck files** (a point for a lawyer first), the scratch Anki and the round trip
- [ ] **A card's time of change in the vocabulary server's export**, and **a lasting name for a sense** in your authoring scripts
- [ ] **A route that asks Anki for the day's cards**, and **a store of cards on the phone** (the try-out needs the Mac in reach to begin and to send)

## What was left

- Your eleven "Yours to decide" in the 0.38.0 note, and questions 13 to 20 in the plan note
- The four layout decisions from 23 November, the dispatcher (a notice's own words through Apple), vocabulary testing, the streaks comments
- The renaming of the inside: stage 1 (Xcode's names) is next, at your word