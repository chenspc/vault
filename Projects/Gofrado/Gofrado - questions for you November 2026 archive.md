# Gofrado: questions for you, November 2026 (archive)
#gofrado/archive

**Kept by the lead** (https://claude.ai/code/session_01AyWSDaZgF9fWemNJt6TNeq). By your answer 233 (a), a section of [[Gofrado - questions for you 30 November 2026|Gofrado: questions for you (30 November 2026)]] that is answered and more than seven days old is moved here, whole and unchanged, under the number it had in the list. Nothing here is open and nothing is to be answered here: a new question goes into the list. What was decided, a line each: [[Gofrado - standing decisions by question number|Gofrado: standing decisions, by question number]].

**Moved on 8 December 2026:** sections 1 to 6, 8, 9 and 11 to 13 (questions 1 to 23, 31 to 38, 49 to 60 and 70 to 82), all asked on 30 November. Sections 7 and 10 stay in the list for now: questions 27, 28 and 40 to 48 have no answer written under them.

## 1. From your Must try of 0.44.0<!-- {"fold":true} -->

**1. The keyboard put away with something typed.** You wrote that putting the keyboard away "should bring back the initial two-field screen". With a few words already typed in one box, what then? Piece S-03 is written on my suggestion; another answer is a small change to its brief before the run.
My suggestion: both boxes come back and each keeps its text.
Your answer: As suggested
**The lead, 30 November, 03:12:** S-03 stands as it is written.

**2. The four kinds of marking** (words blue, phrases green, names purple, sentences yellow). The buttons are clear from your comment. Five things are not:

- **a. What each kind suggests.** My suggestion: words, the pale wash of words that may be new, as today; phrases, the phrases the Mac offers today; names, the runs of capitalised words and a book's known characters, as today's mauve; sentences, nothing: a tap takes the whole sentence, and neighbours join into one
- **b. A name with no book behind it** (an article, or no source). Today a name exists only as a book's character. My suggestion: collected and recorded as sentences are, written nowhere else for now
- **c. Where sentences are recorded "for now".** My suggestion: a file of their own on the Mac, each with its source, page and time, in the nightly backup; the passage's page shows a count ("3 sentences kept") and nothing more until reading notes are designed. Not in Bear, not in your word bank
- **d. The colour of what you marked.** Today the wash has one colour that you choose from five in Settings. My suggestion: what you tap takes its kind's colour, the suggestions are the pale form of the kind that is on, and the choice of five goes
- **e. Several kinds in one passage, captured together?** My suggestion: yes; one Capture, each kind on its own road

"Make it a phrase" leaves Words in the same piece, as you said.
Your answer: As suggeseted.
**The lead, 30 November, 03:12:** Taken: piece S-04, in two parts, the Mac first and then the app. Briefed during run 12.

**3. "Recently Deleted" with thirty days.** You wrote "Maybe". Shall I build it as Photos has it?

- The shelf is named "Recently Deleted"; each row says its days left
- After 30 days an article goes for good. The Mac has no timer, so it happens when the Library is next read after the day
- "Delete now" on a row, with a red question; "Restore" as today
- For good means: it can no longer be restored in the app. Words captured from it stay in your word bank as they are; nothing there is rewritten
- Articles only, as the shelf is today; books are not on it

My suggestion: yes, as above.
Your answer: As suggested. 
**The lead, 30 November, 03:12:** Taken: piece B-90, briefed during run 12.

**4. The service's log was not where I said.** This is the home of the question now; your answer in [[Gofrado - release 0.44.0 your steps 29 November 2026|Gofrado: release 0.44.0, your steps (29 November 2026)]] is read. Your "Display Order" table shows that all four rows the Mac reads are the built-in ones, so a handful's order is right today if the Mac reads Anki's numbers as I believe. The log would prove it. The deploy script writes it to `~/Library/Logs/duo-service.log` on the MacBook, so either the command ran on another Mac or the file has another place.

- [x] On the MacBook, the Mac the service runs on. It prints the log's path and nothing else:
  ```
  cd ~/Library/LaunchAgents && grep -A1 -e StandardOutPath -e StandardErrorPath local.duo-service.plist
  ```
- [x] If that names a file, run this with the folder it names (the line below assumes the usual one). Names of settings and numbers only, nothing of a card:
  ```
  cd ~/Library/Logs && ls -l | grep -i -e duo -e gofrado; grep -h "deck settings:" duo-service.log | tail -n 6
  ```

Your answer: 
```
(base) % cd ~/Library/LaunchAgents && grep -A1 -e StandardOutPath -e StandardErrorPath local.duo-service.plist
grep: local.duo-service.plist: No such file or directory
```

**The lead, 30 November, 03:12:** Neither file is there, and the deploy script writes both. So these two commands ran on a Mac the service is not installed on, or as another user. Asked in the chat at 03:01: was it the MacBook?
> Probably my mistake the first time. I’ve just run the commands on my MacBook. See below
```
(base) % cd ~/Library/LaunchAgents && grep -A1 -e StandardOutPath -e StandardErrorPath local.duo-service.plist
    <key>StandardOutPath</key>
    <string>/Users/chen/Library/Logs/duo-service.log</string>
    <key>StandardErrorPath</key>
    <string>/Users/chen/Library/Logs/duo-service.log</string>
(base) % cd ~/Library/Logs && ls -l | grep -i -e duo -e gofrado; grep -h "deck settings:" duo-service.log | tail -n 6
-rw-r--r--    1 chen  staff             1948140  1 Dec 01:43 duo-service.log
2026-11-29 23:47:16,240 duo_service.cardsorder INFO deck settings: Anki's getDeckConfig gave 50 keys: answerAction, autoplay, buryInterdayLearning, desiredRetention, dyn, easyDaysPercentages, fsrsParams5, fsrsParams6, fsrsWeights, id, ignoreRevlogsBeforeDate, interdayLearningMix, lapse, lapse.delays, lapse.leechAction, lapse.leechFails, lapse.minInt, lapse.mult, maxTaken, mod, name, new, new.bury, new.delays, new.initialFactor, new.ints, new.order, new.perDay, newGatherPriority, newMix, newPerDayMinimum, newSortOrder, questionAction, replayq, rev, rev.bury, rev.ease4, rev.hardFactor, rev.ivlFct, rev.maxIvl, rev.perDay, reviewOrder, secondsToShowAnswer, secondsToShowQuestion, sm2Retention, stopTimerOnAnswer, timer, usn, waitForAudio, weightSearch
2026-11-30 18:04:20,148 duo_service.cardsorder INFO deck settings: Anki's getDeckConfig gave 50 keys: answerAction, autoplay, buryInterdayLearning, desiredRetention, dyn, easyDaysPercentages, fsrsParams5, fsrsParams6, fsrsWeights, id, ignoreRevlogsBeforeDate, interdayLearningMix, lapse, lapse.delays, lapse.leechAction, lapse.leechFails, lapse.minInt, lapse.mult, maxTaken, mod, name, new, new.bury, new.delays, new.initialFactor, new.ints, new.order, new.perDay, newGatherPriority, newMix, newPerDayMinimum, newSortOrder, questionAction, replayq, rev, rev.bury, rev.ease4, rev.hardFactor, rev.ivlFct, rev.maxIvl, rev.perDay, reviewOrder, secondsToShowAnswer, secondsToShowQuestion, sm2Retention, stopTimerOnAnswer, timer, usn, waitForAudio, weightSearch
2026-11-30 22:02:45,066 duo_service.cardsorder INFO deck settings: Anki's getDeckConfig gave 50 keys: answerAction, autoplay, buryInterdayLearning, desiredRetention, dyn, easyDaysPercentages, fsrsParams5, fsrsParams6, fsrsWeights, id, ignoreRevlogsBeforeDate, interdayLearningMix, lapse, lapse.delays, lapse.leechAction, lapse.leechFails, lapse.minInt, lapse.mult, maxTaken, mod, name, new, new.bury, new.delays, new.initialFactor, new.ints, new.order, new.perDay, newGatherPriority, newMix, newPerDayMinimum, newSortOrder, questionAction, replayq, rev, rev.bury, rev.ease4, rev.hardFactor, rev.ivlFct, rev.maxIvl, rev.perDay, reviewOrder, secondsToShowAnswer, secondsToShowQuestion, sm2Retention, stopTimerOnAnswer, timer, usn, waitForAudio, weightSearch
(base) %
```

## 2. The review ([[Gofrado - plan A the review as it feels 30 November 2026|Gofrado: plan A, the review as it feels (30 November 2026)]])<!-- {"fold":true} -->

**5. "Sentence sequence stays with the sense."** Today a meaning's sentences stand under its row while it is lit, and go back to the foot once it is answered. Which do you mean?

- (a) They stay under their meaning once it is answered, until the card is sent
- (b) Every meaning's sentences always stand under its row, before its turn too; nothing at the foot
- (c) The sentences at the foot follow the order of the meanings

My suggestion: (a).
Your answer: (c)
**The lead, 30 November, 03:12:** (c): the sentences at the foot stand in the order of their meanings. Piece R-33, small, briefed during run 12.

**6. "batch size should be tunable."** A row in the review's cog, "Cards in a handful".
My suggestion: 5, 10, 15 or 20, kept on the phone, 20 as now. More than 20 needs the Mac changed as well (its limit is 20, and a handful must be read within 50 seconds); say if you want it.
Your answer: Can we use a design where things are rolling in the background without needing the user to stop at 20 and have to decide to start again or not?
**The lead, 30 November, 03:12:** Yes. The review rolls on: the next cards are fetched unseen while you answer, with no stop at 20. It ends when you leave or nothing is due, and the last page comes then. Anki is asked to sync at Begin and when you leave. Piece R-31, briefed during run 12; it takes the place of a handful's size in the cog. 

**7. "Sort the senses in reverse familiarity."** Two things.

- **What moves:** (a) the rows themselves, least familiar at the top; or (b) the rows stay as the card has them and only the order of asking changes. A card's layout is part of how it is remembered, so (b) is the gentler one
- **Familiar by what:** the Mac has kept each of your answers meaning by meaning since 26 November. I was wrong about this in the sorted note: nothing new has to be recorded. What is missing is sending it to the phone, and a sure name for a meaning (the Mac's own key finds about 99 in 100; the rest would keep the card's order)

My suggestion: (a), your words, with a row in the cog "Meanings: the card's order / least familiar first" so that you can go back; familiar by your last five answers to that meaning.
Your answer: I think the senses all have their number already assigned, which we don’t need to change. But we can have an option, after one review, the next time this card shows up, we should show the least familiar sense first, so that we are emphasising the front of the card (the word) and the least familiar meaning early in the new review. Once things are all green, we can go back to the original sequence. If this is hard to build into syncing with Anki, maybe we can keep something on the phone to store this type of information. This is a design experiment in which we are adding features to Anki.
**The lead, 30 November, 03:12:** Understood: the numbers stay; it is an option; a meaning that was not green at the card's last review is asked first at its next, and once all were green the card's own order is back. Nothing needs syncing with Anki and nothing new is kept on the phone: the Mac already keeps each answer by meaning, and can send the last ones with the card. One thing, asked in the chat at 03:01: does that meaning's row move to the top, or stay where it is and only be asked first? Piece R-32 after your answer.
**Your answer, from the chat's dialog, 03:24:** it moves to the top, with its number kept. **The lead:** R-32 is briefed during run 12. 

## 3. Cards on Progress ([[Gofrado - plan C Cards on Progress 30 November 2026|Gofrado: plan C, Cards on Progress (30 November 2026)]])<!-- {"fold":true} -->

You asked for context on both. Each stood in your list of 29 November; the whole list, as you wrote it, is kept in the index.

**8. "How to see the cards in the menu needs rework."** It was your second line, straight after "change Terrain to Card which then shows the information of the decks in a map".

What is there today:

- The panel (Terrain, then Map, soon Cards) is a grid, one small cell for each word family. A tap on a cell opens a box with the family's name and **one line of text for each card**. The card itself cannot be opened from there
- No page anywhere lists cards. A card's face is seen only inside a review
- A review is reached by Progress, Decks, the Vocabulary deck's card, a row, a start page, Begin; or from Home's Anki card
- The cog inside a review is one long menu of about nine groups, longer than the cover screen

What you may have meant:

- (a) "menu" was "map": the box on the map should show the cards themselves, front and answer, not a line of text
- (b) a list of a deck's cards to browse and search
- (c) the way in to a review is too deep: a direct way from the Cards panel
- (d) the cog's long menu inside a review needs grouping

My suggestion: (a), with (c). Say which, or that it was something else.
Your answer:
> This is a bigger topic than my one-line thought reflected. I will expand the discussion here. What I hope to build is some visualisation of how the knowledge is distributed within defined boundaries. I had the vocabulary (English vocabulary, to be more specific) deck in mind as it has a well defined “terrian” as I called it. The biggest scope is all English words, which we could approaximate to all the entries in the OED. This is not contained in any of our maps or knowledge base as we don’t have the detailed information, albeit we are sure about its existence and have a good estimate of how “large” that grand scheme is (with one 2026 figure listing 520,779 entries). The one we adpoted as the boundaried in our statistics and visualisation is the BNC list where ~25000 word families are included based on frequency and the methodology they used to build the list. Within those boundaries, we graduately built up my vocabulary deck which sits at ~6000 cards. They have been mapped onto the BNC list and we’ve made visualisation for it, note that a relatively small number of cards fall beyond the range of the BNC list, for which we simply appended them to the end. For those 6000 cards, we then have the rich statistics from our Anki review history. In addition to the statistics of Anki cards, we have two more datasets and visualisation bbased on the BNC list: one is the vocabulary estimate based on the test we designed and the books we’ve read (of which all new words are collected to the best of my ability); the other is the word lexical terrain of many publically available books in the References (based on the naming in 0.44.0). 
> I believe there are many aspects of these tools can be improved.
> 1. They can probably be unified into one interface. I’m thinking the “Progress -> Words” tab. 
> 2. The plotting mechanism can probably be optimised significantly. Currently, when I press the Play button in “Progress -> Map”, I can feel the whole interface is slowing down and the scrolling is effectively unusable while the slide moves towards the right. My guess is that the interface was designed for a webpage that uses some slow plotting function in its implementation. The data is also served from Mac. Since we are experimentign with rebuilding the vocabulary deck to be a Gofrado deck, we should think of ways to make this map more efficient, not just for a smoother replay of progression, but for building a better visualisation tool that is based on what we hope to achieve with the layered knowledge base we described in this answer. 
> 3. The dots are too small for phone screens, even for the Duo’s inner screen. I think maybe we can add some binning/splitting design, where fewer points are needed for the whole 25000 map by binning at a certain rate. This is not the image binning where nearby pixels are bined, but instead, we can for example bin every n words, so that the total number of dots (squares) becomes 25000/n, then below the binned map, we can have a dot (square) line of length n to display the n words in any selected dot in the map. For any dot that has a card in the deck, pressing the dot can show the card below. 
> 4. With the information/data we have across the components we have, for a book of which the full text is availabe, we can even generate a pre-emptive word list where words that are likely new to the user (estimated based on the user’s own vocabulary map generated by our method, whose accuracy improves the more one reads) are collected into a list or made into a sub vocabulary deck.

**The planning chat (run 11's lead), 30 November, 14:29:** Taken as the design of the whole panel: [[Gofrado - plan C2 the map of what you know 30 November 2026|Gofrado: plan C2, the map of what you know (30 November 2026)]]. On your four points. (1) One place under Progress, Words: the map, a strip under it and a card under that, with layers for your cards, your estimate and a book. (2) The slowness is neither a web page nor the Mac: the grid is a native drawing and Play fetches nothing. But at every step the app works through every card's history again and repaints every square, on the thread that scrolls. A piece that needs no answer mends that first. (3) Groups of 25 families to a square on the cover screen, a band to a row, a strip of 25 below, the card under it. (4) Words you may meet in a book, from your own estimate, which the Mac already works out family by family and does not send. One thing differs from your account: in the app's grid a card outside the list has no square at all. Questions 52 to 55. 

**9. "Make a highlighting tool for marking out word in the learning terrain."** It stood between "remaking the vocabulary deck as a test" and "a third side". The "learning terrain" is the same panel under its first name.

What is there today: "Find a word" outlines one cell, and a tap outlines one. Nothing lights several words at once, and no mark is kept.

What you may have meant:

- (a) pick several words by hand, and they stay lit on the grid until you clear them
- (b) light a whole set at once: one book's words, the cards due, the cards marked in Anki, the ones you answered Again this week
- (c) Find lights every match, not one
- (d) a mark made on the grid goes to Anki as its "marked". That is a write to Anki, which waits for your word

My suggestion: (b) first, then (a); both kept on the phone only.
Your answer: as suggested. But think again after reading my answer to question 8 when designing the interface.
**The planning chat (run 11's lead), 30 November, 14:29:** Taken, and thought again as you asked: the lit sets become layers of the grouped map (a book, due today, Again this week, your own picks), not a tool on the old grid. Plan C2, piece C2-6. 

**10. Decks and Cards: two panels or one?** Your first line: "Card which then shows the information of the decks in a map".
My suggestion: two for now. Cards gains a head with each deck's numbers (due, kinds, answered) and a way in to the review; Decks keeps the year of days.
Your answer: as suggested 
**The planning chat (run 11's lead), 30 November, 14:22:** Taken: two panels. Two small pieces for the next run: a head on the Cards panel with each deck's numbers, and a way in to the review from it.

## 4. Capture ([[Gofrado - plan D capture - more kinds less friction 30 November 2026|Gofrado: plan D, capture: more kinds, less friction (30 November 2026)]])<!-- {"fold":true} -->

**11. "A read-later function to add to today's list."**

- **Which list:** Home's card of the day's reading, or today's note in Bear? My suggestion: the card
- **Does a piece read from it count towards the day's two?** My suggestion: yes
- **How it gets in from outside:** a Shortcuts action "Read later" that takes a link (small), then a Share extension so that Gofrado stands in Safari's share sheet (large, and the new target in Xcode is yours to add). My suggestion: the action first

Your answer: As suggested. But I want the Share extension too – is this a good case to use a second builder? Don’t force it. But if it genuinely helps, do it.
**The planning chat (run 11's lead), 30 November, 14:22:** Taken: the card of the day's reading; a piece read from it counts; the Shortcuts action first, then the Share extension. On the second builder: no, not for this. The Share extension is small, two or three pieces, and what it waits for is you and not a builder: the new target in Xcode, and a way for it to hand a link to the app (an App Group, or the app's own link scheme), are yours to add. It also lives in the same repository as everything else the builder touches, so a second builder would add a joining of branches and save no time. It goes into the main line after "Read later"; your steps in Xcode are written out before the run that needs them. 

**12. "A handy option to keep the photo if the recognition isn't good enough."** Today a page that reads badly asks you to take it again, and its photo is never kept.
My suggestion: a button "Keep this photo" on such a page; the photo stays on the phone only, beside the pages' photos. After three bad pages in one sitting, one line with a way to the setting "Keep the photos of pages" and back again.
Your answer: As suggested. Need testing later.
**The planning chat (run 11's lead), 30 November, 14:22:** Taken: two pieces, the button first and the hint after it, each with its Try later. 

## 5. A card's shape ([[Gofrado - plan B a cards shape 30 November 2026|Gofrado: plan B, a card's shape (30 November 2026)]])<!-- {"fold":true} -->

**13. "Options for one sense per card or many sense per card. Can modes be hot-switchable?"**

- (a) In Gofrado only: the same Anki card asked with all its meanings on one screen, as today, or one meaning to a screen. Anki still gets one answer for the card. This can be switched between any two cards
- (b) In Anki itself: one note for each meaning, or one for each word. Two different decks, a write to Anki and to your word bank, and not switchable

My suggestion: (a).
Your answer: 
> I’m tempted to pre-emptively make cards for all the word families in the BNC list, so that the card building process becomes matching the capturing the sentences to their corresponding meanings. Word families that have never been encountered, or recorded, in reading can just stay hidden. Once a sentence is captured, the meaning is effectively activated (if not already). We should also rate (on some scale, so that we can also provide a tuneable option) the meaning by how common and useful for a user to learn that meaning, and decide whether certain meanings should be included once their card is activated even if the trigger meaning doens’t belong to cover all the most common meanings. This in my opinion effectively solved the inconsistency we had with the Anki vocabulary deck on Gofrado where the “full dictionary entry” wasn’t included. We need to add a button or option to show the full list of meanings, which in this new design will look nature since they are just more “meanings” in the card rather than a whole new field. 
> In terms of the ground truth of dictionary entry, we should use the dictionary files we have for now as a solid foundation of this development – it also provides a valid ground for comparison between old and new cards/systems. In the future, we can explore using open sources such as WordNet or Wiktionary.

**The planning chat (run 11's lead), 30 November, 14:29:** Taken as a design of its own: [[Gofrado - plan B2 the vocabulary deck made ahead 30 November 2026|Gofrado: plan B2, the vocabulary deck made ahead (30 November 2026)]]. What the code adds to it: the Mac already reads your dictionary files itself; the dictionary's meanings carry identifiers and labels, and your word bank's meanings carry an identifier of the same kind, so your present cards can probably be brought across by exact match; nothing in the dictionary says how common a meaning is, so the first rank is its own order and its labels; and Gofrado's own decks are too small for this, so it gets a store of its own beside your word bank. Questions 56 to 60.

**14. "Cards, break and merge of blocks."** What is a block?

- (a) A meaning with its sentences, in Gofrado only: blocks asked apart or together. Then it is question 13 (a)
- (b) A card in Anki split into several, or several joined. A write to Anki, and each card's history must follow
- (c) The same for Gofrado's own decks, which hold no history yet

My suggestion: (a) now; (b) only after the copy of question 15 has been tried.
Your answer: (a) si what I meant. This can also be part of the new card design we just discussed in Question 13. The block concept is easy to define and implement in a vocabulary card. However, I do hope that this mechanism matures into something more generally applicable for other card/deck types, which we should remember to explore after we are happy with the new vocabulary deck.
**The planning chat (run 11's lead), 30 November, 14:29:** Taken: a block is a meaning with its sentences, and it is the unit of the deck made ahead. Blocks for other kinds of deck are its last stage. 

**15. "Let's use remaking the vocabulary deck as a test."**

- (a) A copy: the Vocabulary deck remade as one of Gofrado's own decks on the Mac, by meaning or by word, to compare. Nothing in Anki changes; the copy never leaves your Mac
- (b) The real deck made again in Anki. A write

My suggestion: (a).
Your answer: (a) seems like the natural choice after what we have discussed in previous questions.
**The planning chat (run 11's lead), 30 November, 14:29:** Taken: the copy. With your answer 13 it is more than a copy: your present deck is brought across into the deck made ahead, and Anki stays as it is, to compare with. 

**16. "Cards can have a third side (reference, link, image, history)."** The Mac already holds a card's etymology, its full dictionary entry and its source, and drops them before the phone.
My suggestion: those three first, reached by a swipe up on the answer side; then the picture (how a picture leaves Anki is not checked); then links; history last (the card's reviews, read from Anki).
Your answer: Yes let’s try bringing back the information that’s already in the Anki cards first. I missed the full dictionary entry and images.
**The lead, 30 November, 03:12:** Taken: a third side with what your Anki card already holds: the etymology, the full dictionary entry, the source and the picture. The picture is one more thing read from Anki, never written. The full entry is shown as the card's own page, scripts off and nothing fetched. Piece B-92, briefed during run 12. 

**17. "Add-pinyin can be in-place."**

- (a) The phone shows the pinyin a card already has. Today the Mac strips it. No write
- (b) A button in the review adds pinyin to the card in Anki. A write, which today only your own skill does

My suggestion: (a) now. (b) needs your word and a door in your vocabulary server.
Your answer: (a)
**The lead, 30 November, 03:12:** Piece B-91, briefed during run 12.

## 6. Notes ([[Gofrado - plan E Notes as a Zettelkasten 30 November 2026|Gofrado: plan E, Notes as a Zettelkasten (30 November 2026)]])<!-- {"fold":true} -->

**18. Where does a small note live?** In a store of Gofrado's own on the Mac; in Bear, with Gofrado showing it; or as Markdown files in a folder.
My suggestion: Gofrado's own store on the Mac, in the nightly backup, with Markdown going out one way (question 24).
Your answer: As suggested (from the chat's dialog, 30 November, 03:24).

**19. Does a thought still go to the daily note or a project note as well?**
My suggestion: yes, unchanged. The store keeps its own copy with an identifier, its tags and where it went.
Your answer: As suggested (from the chat's dialog, 30 November, 03:24).

**20. "UUID for everything?"** The phone already gives a waiting thought a UUID and a time, and both are dropped on sending.
My suggestion: yes for thoughts and notes: the phone's UUID, kept and never shown. The app's other things keep the names they have.
Your answer: As suggested (from the chat's dialog, 30 November, 03:24).

**21. The two-letter coloured tags.** I need your first list: each tag's name, its two letters and its colour. Also: one tag to a thought or several, and are they written to Bear as tags too?
My suggestion: about twelve tags of yours, several allowed, kept in Gofrado only.
Your answer: As suggested
**The planning chat (run 11's lead), 30 November, 14:22:** Taken. Since there is no list, tags are made in the app: a small page where a tag gets its name, its two letters and its colour, and where one is renamed or retired. Several to a thought; kept in Gofrado only; written into the head of each exported note.

**22. The pages the tab shows today** (the finished pages from the Mac's folder).
My suggestion: they stay, as a section "Pages" under the notes.
Your answer: As suggested
**The planning chat (run 11's lead), 30 November, 14:22:** Taken.

**23. May Claude suggest tags for a thought?** The "wherever it fits" choice already sends a thought's text to Claude.
My suggestion: no; by hand.
Your answer: As suggested. We may eventually need something more responsive and local. Keep that in your thoughts and we revisit this in the future.
**The planning chat (run 11's lead), 30 November, 14:22:** Taken: by hand. Kept in plan E as a later step: suggestions made on the phone itself, with neither the Mac nor Claude. 

## 8. Time ([[Gofrado - plan G time - finding it and claiming it back 30 November 2026|Gofrado: plan G, time: finding it and claiming it back (30 November 2026)]])<!-- {"fold":true} -->

**31. Where free time is read from.** The Mac already has the day's events and timetable from your daily note. The phone's own calendar needs a new permission, which is yours to add in Xcode.
My suggestion: the daily note first; the phone's calendar after.
Your answer: I would like to gradually decouple the app from the daily note. Calendar integration is the first step. At the moment, most of my calendar is controlled by my daily-note system, so swithin from the daily note to iPhone calendar should meet little resistence. Let’s plan the switch. Let me what permission needs to be added. 
**The lead, 1 December, 16:32:** Taken: the phone's calendar is the first step away from the daily note. The permission is one line in the app's Info, `NSCalendarsFullAccessUsageDescription`, with a sentence saying why Gofrado reads your calendar; iOS shows that sentence when it asks you. Reading events needs what Apple calls full access: since iOS 17 there is no kind that only reads. As far as I know the phone needs no capability or entitlement for it, and the Mac app would need the sandbox's Calendar box only if it is to read a calendar too: both to be checked against Apple's pages when the plan is written. The line is yours to add, since the project's settings are yours; I give it with the plan. The switch itself is a plan of its own, plan G2, "the calendar in place of the daily note", written before the next run and built in none of this one.

**32. What is a gap worth telling you about?**
My suggestion: thirty minutes or more, between 08:00 and 22:00.
Your answer: I think the overal aim is to identify when a user may have time to read or review based on their calendar, and quickly add a reading plan based on what they’ve been reading or wanting to read. Start small. Reiterate the process of finding the time, trial and review the effect, give honest feedback and better suggestions would be a good way of doing it. I wouldn’t trust the gaps on the calendar to the tee, since some people may under-fill or over-fill their calendar while some may stick to their calendar better. Since we will have data on when they record new words or highlights, we can compare that and overtime makes better suggestion. We should also aim to design a one-tap-and-drag for quickly squeezing a reading session or review sesison into the daily timetable. Sometimes, even some overlap with the existing calendar events is fine because things most often don’t go as planned. As long as adding and starting a reading session is easy, one should be able to make more use of the gaps.
**The lead, 1 December, 16:32:** Taken as the aim of plan G2, in your words: find when you may have time to read or review; offer a reading plan from what you are reading or want to read; start small; try, review the effect, and suggest better; trust the calendar's gaps only so far, and correct them by when you really capture and highlight; make adding a session one tap and a drag, some overlap allowed. My thirty minutes between 08:00 and 22:00 becomes a first guess that your own record corrects.

**33. "Wasted time": Screen Time?** Apple lets an app show Screen Time's figures on the phone but never read them, so they cannot count in a streak, reach the Mac or reach Claude. Giving the app to anyone else with it needs Apple's permission.
My suggestion: no. "Claimed back" is minutes you read in a gap Gofrado offered, by a timer or a number you type, as a streak with a goal in minutes.
Your answer: Ok. Let’s drop this. 
**The lead, 1 December, 16:32:** Dropped: no Screen Time. Its row in the index is closed.

**34. Suggestions when the cards are not finished.** A first list of situations is drafted in the plan for you to cut.
My suggestion: fixed messages from that list, not written live by Claude; one a day at most, in the 18:00 summary; a way to pause them for some days.
Your answer: Your suggestion sounds reasonable. Let’s do a research of how people get back to the horse if they had lapsed with the review schedule. Also, their needs to piece or words for encouraging people to accept the situation and adjust reviewing strategy as opposed of forcing it. 
**The lead, 1 December, 16:32:** Taken: fixed messages, one a day at most, with a pause. Two things from your answer go before any message is written: a short research note on how people come back to a review schedule after a lapse, and words that help a person accept the backlog and change the plan rather than force it. The research is done (16:41): [[Gofrado - coming back to reviews after a lapse research 1 December 2026|Gofrado: coming back to reviews after a lapse (research, 1 December 2026)]], with what I take from it and thirteen draft messages for you to cut.

## 9. The workshop ([[Gofrado - the leads reviewing what it costs and how to spend less 30 November 2026|Gofrado: the lead's reviewing, what it costs and how to spend less (30 November 2026)]])<!-- {"fold":true} -->

Added at 02:22, from your word of 02:15.

**35. May I work as that note proposes from the next run?** Its steps 1 to 9 need nothing from you: one step for a piece, three levels of care, planted faults done by the reviewer, helpers on Opus, a sweep piece for left-overs, the release note by script, taps named for screens.
My suggestion: yes.
Your answer: OK

**36. A new lead chat for each run?** Every step in this chat re-reads about 250,000 tokens. A new chat begins from a short handover and re-reads less. The cost to you: you start it with one line, and the notes of that run carry its link.
My suggestion: yes, from run 12; I write the handover before you open it.
Your answer: OK

**37. The runner keeps the run by itself?** An end hour in the queue's file, after which it starts nothing; one line into `team` when a session ends. A small piece in the next run; you install it with the runner stopped.
My suggestion: yes.
Your answer: OK

**38. Pieces of level 1 (words, versions, the workshop's own tools) passed on the reviewer's check, with one in five read in full by me?**
My suggestion: yes.
Your answer: OK

**The lead, 30 November, 03:12, on 35 to 38:** All four taken. The routine is `rules/lead.md` in `team`; the reviewer plants the faults from run 12; the handover is the Bear note [[Gofrado - the leads handover|Gofrado: the lead's handover]]; the runner's change is written and tested, and your steps to install it are in the chat.
## 11. New on 30 November, from the planning chat (run 11's lead)<!-- {"fold":true} -->

Renumbered at 14:20 on 30 November. For three hours these two stood here as 39 and 40, numbers the run's lead had already used above: my mistake, I added them without reading the note again.

**50. A tag that makes a Bear note a place Capture can write to.** Your word of 10:52: "I would like to use the Capture UI we built. I think we will need a note tag set up for it."

- Today "A project note" lists only Bear notes tagged `#horarium` whose title ends in "— Plan hub". So [[Gofrado thoughts|Gofrado, thoughts]] cannot be chosen in Capture
- My reading of what you want: any Bear note that carries one tag of your choosing appears in Capture beside your projects, and a thought sent there is added at the note's end, with its time
- Three things to settle: the tag's name; whether such notes stand in the projects' list or under a heading of their own; and that you mean a tag on the note, not a tag on the thought (that one is question 21)

My suggestion: the tag `capture`; a heading of their own, "Your notes"; a tag on the note.
Your answer: I think we should keep the Bear integration as it is for now. Meanwhile, we focus on making the Obsidian integration work. For development purposes, we can keep a copy of the captured thoughts and use them to test sending to Obsidian if that helps. We can send to both for the time being. 

**51. Reporting a fault from inside the app, with screenshots.** Your word of 10:56: "If I find a bug while using, can we find a way in the app that I can use to report it and record it either to Bear or to a note? I may want to use screenshots".

What I would build, in two pieces (the Mac, then the app):

- **Where you report:** in Capture, one more place for a thought, "A problem in Gofrado". With it chosen, a button adds screenshots from your photos, up to four
- **What goes with it by itself:** the app's version and build, the screen you were on, the time, folded or open, and whether the Mac was in reach
- **Where it is recorded:** one Bear note for each report, tagged `gofrado/bug`, with its screenshots in it. The lead reads the open ones when a run begins and writes under each what became of it
- **With the Mac out of reach** the report waits on the phone, as a thought does

Four things to settle:

- a. One note for each report, or one long note "Gofrado, bugs"? My suggestion: one each, since each carries its own screenshots and its own reply
- b. Only in Capture, or also a row in Settings? My suggestion: Capture only
- c. Is the list of what goes with it right?
- d. **A screenshot would travel from the phone to the Mac inside your tailnet and into Bear.** Your rule that only text goes over the network was made for pages of books. Is a screenshot of the app allowed on that road? It may show a card of yours: it stays on your phone, your Mac and in your Bear, never goes to the Studio or a repository, and the lead repeats nothing of a card from it

My suggestion: (a) one each; (b) Capture only; (c) yes; (d) yes.
Your answer: As suggested. 

**49. Two taps in the four kinds (S-07), as built in 0.45.0.** (a) With words or phrases on, a tap on a kept character's name takes the word; before, it opened the character. It still opens the character with names on. (b) With sentences on, a tap on any sentence of a long mark lets the whole mark go.
My suggestion: (a) as built, since a character is a name and belongs to the purple dot; (b) change it, so that a tap on the end sentence shortens the mark by that sentence and a tap in its middle lets it go.
Your answer: As suggested. 

## 12. From the planning chat: the map and the deck made ahead<!-- {"fold":true} -->

Added at 14:29 on 30 November. **Numbers 50 to 69 are the planning chat's; the run's lead goes on from 70**, so that two chats never give one number twice.

On [[Gofrado - plan C2 the map of what you know 30 November 2026|Gofrado: plan C2, the map of what you know (30 November 2026)]]:

**52. The grouped map's numbers, and what a square says.** On the cover screen 25 families to a square (40 to a row, a band to a row); opened, 10 to a square. A square is as full as the share of its families that have a card, and its colour says how well they are held, by the measure you chose.
My suggestion: as written.
Your answer: As suggested.

**53. One interface under Progress, Words.** The map moves there, with layers named "My cards", "What I know" and "A book". The Cards panel keeps each deck's numbers and the way in to the review.
My suggestion: yes.
Your answer: As suggested.

**54. May the Mac send each family's chance of being known?** It works it out already and sends only each band's sum. The model itself is not changed; your rule keeps that for discussion.
My suggestion: yes.
Your answer: As suggested.

**55. "Words you may meet" in a book.** Which families count: a chance below one in two of being known, no card, not in your word bank. For books whose text the Mac has; the text stays on the Mac and only the list reaches the phone.
My suggestion: below one in two, with a setting later.
Your answer: As suggested.

On [[Gofrado - plan B2 the vocabulary deck made ahead 30 November 2026|Gofrado: plan B2, the vocabulary deck made ahead (30 November 2026)]]:

**56. What "a card for each family" holds.** A family is a headword with its derived forms, and a derived form often has a dictionary entry of its own.
My suggestion: the card made ahead holds the headword's entry. A member word with an entry of its own gets its card the day you first capture it, and shows in the same square of the map.
Your answer: As suggested.

**57. The rank of a meaning, for the trial.** The dictionary says nothing of how common a meaning is.
My suggestion: its own order and its labels first (a meaning marked archaic, rare or of one subject ranks lower), on 200 families. Claude rating the meanings only after the trial has shown what that would cost for all of them.
Your answer: As suggested.

**58. Which meanings wake with a card.**
My suggestion: the one you met, and the two highest by rank; a setting from "only the one met" to "all".
Your answer: As suggested.

**59. Reviewing the new deck.** It would need a schedule of Gofrado's own, beside "Anki stays the scheduler".
My suggestion: not yet. Build it, bring your present deck across, look and compare (stages 1 to 5); then decide how it is reviewed.
Your answer: As suggested.

**60. The short gloss and the Chinese.** Your Anki cards have both, written by Claude at Make cards. The dictionary's own text has neither.
My suggestion: a hidden meaning shows the dictionary's text. When a meaning becomes active it gets its short gloss and its Chinese as Make cards writes them today, at today's cost for each new meaning.
Your answer: As suggested.
## 13. From the reviews of run 12<!-- {"fold":true} -->

Added by the lead of run 12, 30 November, 18:30. **None of these holds release 0.45.0.** Numbered from 70, as section 12 asks: 50 to 69 are the planning chat's. I first numbered these 50 to 62 by mistake and put that right at 19:50. Each is as built until you say otherwise; the notes are in [[Gofrado - release 0.45.0 your steps 30 November 2026|Gofrado: release 0.45.0, your steps (30 November 2026)]].

**70. The trial of the answer buttons placed by iOS (U-03).** It is off until you turn it on in the review's cog. Only the phone folded and upright was shown working. On the stand-in for the opened phone the four went to a bar across the top, the case we said would end the trial, and iOS shows a symbol for each answer and no word.
My suggestion: try the four cases on the phone (folded, opened, on its side, opened with the page divided), then say "keep" or "remove". If it stays, it gets its missing checks and pictures; if it goes, the code goes.
Your answer: remove

**71. The row "Meanings" in the try-out (R-35).** "Least familiar first" does nothing in the try-out, whose cards carry no last answer, yet the row shows in its cog.
My suggestion: hide the row in the try-out.
Your answer: As suggested.

**72. " (noted …)" on a thought sent late (B-97, B-98).** A thought sent more than five minutes after you tapped has " (noted …)" added to its text, so that Bear shows when you thought it. The Mac now keeps the moment itself, yet the store and the exported file carry the suffix too.
My suggestion: Bear keeps the suffix, since a line in a note has no other time; the store's text and the exported file leave it out.
Your answer: As suggested.

**73. The waiting list's time (B-97).** Each waiting thought showed the moment its sending failed. It now shows the moment you tapped Capture.
My suggestion: leave it so; it is the thought's own time.
Your answer: As suggested.

**74. A damaged store of thoughts (B-96-fix-1).** If `thoughts.json` is ever damaged, each thought still reaches Bear, the store is left untouched, and nothing is kept until the file is mended. Today only the service's log says so.
My suggestion: one line on the phone's Settings page, where the Mac's state is shown, and a line in the morning's brief. A piece for the next run.
Your answer: As suggested.

**75. "Keep the page", then "saved" (W-08).** The scan station says "Keep the page", "Keeping the page" and "Check before keeping"; its results say "saved". The builder left "Keep" as the opposite of "Leave this page out".
My suggestion: "Save the page" and "Check before saving"; "Keep" only where it stands beside "Leave out" in the scan review.
Your answer: As suggested.

**76. Two failures that now read the same (W-08).** When the vocabulary server fails, the screen says "Gofrado on your Mac did not answer", the words a service that is not running gives. Your list asked for the name; the difference is gone from the screen.
My suggestion: the plain line stays, and with the Developer switch on a second line says which part failed.
Your answer: As suggested.

**77. "saved" where the sense is "stays" (W-08).** Three texts: "This device saves no Health data"; "Sources listed here are saved, but they no longer decide the day"; "Its days and its badges are saved".
My suggestion: "This device stores no Health data"; "Sources listed here stay, but they no longer decide the day"; "Its days and its badges stay".
Your answer: As suggested.

**78. Wording after the word list (W-09).** (a) "Ask Claude to read again the spine not read". (b) The Settings heading "Claude reads again". (c) The screen's title "From a note", among "reading notes". (d) "This list replaces what the day's note carries over", under "For tomorrow". (e) "Clear" on the Anki page, which empties a list.
My suggestion: (a) "Ask Claude to read the unread spine again"; (b) "Reading again"; (c) "From reading notes"; (d) "This list replaces what the day's note holds for tomorrow"; (e) "Remove all".
Your answer: As suggested.

**79. The accessibility audit: where to begin (U-01).** Its first count is 2,674 issues over 177 screens: contrast 1,472 (526 "failed", 946 "nearly passed"), text cut off 582, text that does not grow with the text size 500, others 120. The ten worst: the try-out's colours (177, the same card drawn in every scheme), then nine screens of the Library (40 to 73 each). The builder looked at three by eye: the small grey source line under a sentence does lack contrast; Settings' "Done" on glass looks fine and the audit is probably wrong there; a "text cut off" on Home was not cut off in the picture.
My suggestion: contrast "failed" first, starting with the source line and the Library's rows; the list of allowed counts made steady in the next run before any count is allowed to fail a build.
Your answer: As suggested.

**80. A preview in Xcode reads the keychain (U-02).** A preview's model reads your service token as the app does at launch, then empties it at once; nothing is sent. Only in Xcode's canvas on the MacBook.
My suggestion: a small piece so that a preview never reads the keychain at all.
Your answer: As suggested.

**81. The third side's title over a picture alone (B-95).** The sheet says "Full entry" when the card has a picture and no entry.
My suggestion: "Picture" when there is a picture alone; "Full entry" otherwise.
Your answer: As suggested.

**82. PyYAML on the Studio (B-98).** One test reads an exported file's head back with a real YAML reader, and it skips in the workshop because the venvs have no PyYAML. I install nothing there.
My suggestion: you add it to the three venvs on the Studio when you next sit at it; I will write the line in the release note under "The workshop".
Your answer: 
```
celebrimbor@mac ~ % cd ~ && ~/.venvs/builder-1/bin/python -m pip install pyyaml && ~/.venvs/reviewer/bin/python -m pip install pyyaml
Collecting pyyaml
  Downloading pyyaml-6.0.4-cp313-cp313-macosx_11_0_arm64.whl.metadata (2.3 kB)
Downloading pyyaml-6.0.4-cp313-cp313-macosx_11_0_arm64.whl (179 kB)
Installing collected packages: pyyaml
Successfully installed pyyaml-6.0.4
Collecting pyyaml
  Using cached pyyaml-6.0.4-cp313-cp313-macosx_11_0_arm64.whl.metadata (2.3 kB)
Using cached pyyaml-6.0.4-cp313-cp313-macosx_11_0_arm64.whl (179 kB)
Installing collected packages: pyyaml
Successfully installed pyyaml-6.0.4

[notice] A new release of pip is available: 26.2.2 -> 26.3
[notice] To update, run: /Users/celebrimbor/.venvs/reviewer/bin/python -m pip install --upgrade pip
celebrimbor@mac ~ %
```
