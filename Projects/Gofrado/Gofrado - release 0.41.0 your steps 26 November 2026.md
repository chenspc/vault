# Gofrado: release 0.41.0, your steps (26 November 2026)
#gofrado/releases

*From the lead chat (Claude Fable 5.2), 26 November, finished at 05:10 (begun at 04:23, while the last piece was being built). The queue's sixth run went from 22:55 on 25 November to 05:05: the builder built twelve pieces one at a time and I reviewed each before the next began. Each passed at its first report. I closed before your hour of 07:00, because every piece was passed. Nothing is deployed or committed: both are yours, below. Tick as you go, and write under "Your notes" where something differs.*

**Read these four before you deploy.** Three change something once; the fourth is a fault I found at the close.

- **R-08, the sitting that counts.** "Review by senses" sends your answers to Anki. Neither chat has ever run it against your Anki: its first real answer is yours. The must-try begins with three cards and a look in Anki
- **B-34, the rooms go.** `bookcases.json` changes once, at the first write after the deploy, and the file as it was is kept beside it. One command before the deploy tells you what it will do
- **B-36, names inside the code.** At the first start of the new service the try-out's file `flashcards-tryout.jsonl` becomes `cards-tryout.jsonl`. A service of 0.40.0 put back afterwards would not find it and would begin an empty one: say so before going back
- **The count before the deploy: use the command in step 1 exactly, not `python tools/rooms_change.py`.** That tool, run by its own name before the deploy, would itself rename the try-out's file under the service of 0.40.0 still running, while printing "Nothing was written." I found this at 05:08, after the close, while writing your steps, and tried it on a scratch folder. The command in step 1 gives the same count and renames nothing. It is my slip: see "Things to know"

## What is in it

| Piece | What it does | Without the Mac | Passed |
|---|---|---|---|
| R-08 | The sitting that counts: "Review by senses", whose answers go to Anki | the Mac's only; a sitting already begun goes on, and its answers wait on the phone | 00:50 |
| B-37 | The Library's search keeps the keyboard past the first letter | the phone's own | 01:04 |
| R-09 | One way of answering; Clear and Send after the last sense | the Mac's only, as the sittings are | 01:27 |
| B-38 | The Library's controls, large enough to press | the phone's own | 01:50 |
| B-39 | A link's title comes by itself; a finished book's day is not lost | better with the Mac; the day kept is the Mac's | 02:12 |
| B-42 | No special case for a series | the phone's own | 02:21 |
| B-33 | Record names a paper once, and writes an article's own day | the Mac's only | 02:30 |
| B-35 | A passage's source: the picker offers the books on your bookcases too | the Mac's only, today | 02:57 |
| B-43 | A ledger of Claude's use: counts, tokens and cost by job, and no text | the Mac's only, today | 03:23 |
| B-34 | The rooms go; older apps still get a stand-in | the Mac's only | 03:48 |
| B-36 | `flash…` becomes `cards…` inside the code: names only | nothing changes | 04:05 |
| B-40 | The Articles shelf: a spine for each paper, a page for each journal, "Add an article"; Reading, Finished and Articles can be hidden | better with the Mac; the fifty journals and the joining of their names are the phone's own | 05:02 |

### R-08: the sitting that counts

- Progress → Decks → Vocabulary has a second row, **Review by senses**: your cards due in Anki now. Its answers go to Anki. The try-out's row stays, and still sends nothing
- Its first page says what Anki says is due, and in bold that answers in this sitting go to Anki. New cards are not in it. Cards that cannot be answered by senses are left to Anki, and counted
- A card's answer is its worst sense. It goes to Anki **one card behind**: when you answer the next card, stop, end the handful, or put the phone away. So the last card can always be taken back; further back, undo stops and says why
- The cross stops at any card. The last page says how many went to Anki, how many wait, how many were already done or dropped, how many are still due, and "To go on in Anki on another device, sync Anki on the Mac first"
- Anki shut, the Mac out of reach, Anki's review screen open: each is said in its own words. Answers wait on the phone and go when they can
- Marks and flags stay on the Mac. Every opening is kept sense by sense on the Mac (`cards-sittings.jsonl`), never in Anki or the knowledge base

Things about it you should know before you rely on it:

- The order is the weakest first, not Anki's own order of the day
- The next handful is asked for at the end of a handful: about 22 calls to your vocabulary server. How long that takes on your Mac, nobody knows yet
- An answer not yet sent is lost if the app is killed without going to the background first: one card at most
- Anki's own flag on a card is not shown here
- A rare double rating is possible for a card still being learned, if the Mac's call to your server fails after Anki took the answer. It is on the list to mend
- The older "Review on this phone" on Today is as it was

### B-37: the Library's search

The field was being made twice; at the first letter the page under it changed and a new, unfocused field took its place. Now there is one. **Not proven: nobody can type in the simulator.** If the keyboard still goes, say so: the next mend is known.

### R-09: one way, and Clear and Send

- Only "One at a time" is on the screen, in both kinds of sitting. The other two ways stay in the code, checked, one line from coming back
- On a card of two or more senses, after the last sense the four buttons give way to **Clear** and **Send**. Send names the card's answer by its worst sense ("Send · Hard"). Clear takes back the card's answers. While they show, a tap on the card's halves does nothing; a swipe right takes back the last sense
- A card of one sense goes at once (your answer of 00:41)
- In a sitting that counts the line says what Anki took, in Anki's own words ("back in 4 days", "still learning")

### B-38: the Library's controls

- One "⋯" at the shelf's heading, drawn at 24 points with 44 by 44 to press. It opens the colours, with the shelf's actions under them. On a bookcase it goes straight to the bookcase's page
- The "+" is a tile at the end of the line of cases: **Scan a bookcase**, **A new shelf**. "Add a book" is in All books and in the search's results
- All books: "Show: All" at the left, the order with its arrow at the right; the order's menu ends with the item that turns the direction

### B-39: a link's title, and a day kept

- In the article's sheet the button is now a toggle, **Title from the link**, on for a new article. A pasted link is asked for at once, a typed one after a second's pause. What you typed is never written over. Off: nothing is asked for. An article opened again to be corrected opens with it off
- A finished book's day is kept by the Mac when its mark changes to Reading or Neither, and comes back when you mark it Finished again, on any device. The page says "The day you gave before is back."

### B-42: no special case for a series

A series is no longer drawn as a group: no name under its volumes, and the empty band under the large shelf's board is gone. A book's series is still said in a shelf's list and found by the search.

### B-33: Record (the one piece that changes what is written to the knowledge base)

| Case | Until now | Now |
|---|---|---|
| A paper read on its own day | `The Economist, "The Economist, 24 November 2026", 2026-11-24` | `The Economist, 24 November 2026` |
| A paper read on another day | `…, 2026-11-27` | `The Economist, 24 November 2026, read 2026-11-27` |
| A titled article read after its own day | `The New York Times, "A title", 2026-11-27` | `The New York Times, "A title", 2026-11-24, read 2026-11-27` |
| A titled article with no day of its own; a book | as before | the same |

Nothing already in the knowledge base is rewritten; the list of words to see again reads both wordings. The article's own day is the day in the sheet's day field: from the link's path, or typed by you.

### B-35: the source picker

A passage's source → Book → "Your books" lists, after the library's books, every titled book on your bookcases that the library lacks, with the bookcase's name under it. A title still to check is not offered until you have said it is right. Choosing one marks nothing. A capture from it makes it one of the app's own books, with its Bear note, as a book typed as a source always has.

### B-43: a ledger of Claude's use

Every call the Mac makes to Claude now writes one line to `claude-usage.jsonl` in the service's own folder: the time, the job (one of 21), the model, the tokens, the cost and how long; for a failure, its kind. **No prompt, no answer, no title, no word of yours.** Settings → **Claude's use** shows this month and the last by job. The file is in the nightly backup. Where Claude's own reply gives no cost, it is reckoned from a small table of the prices I read on 25 November, and marked as reckoned.

### B-34: the rooms go

The rooms leave the service, the file and the app (your "Rooms can go"). Every bookcase stands in the one line, as it has on the screen since 0.38.0. The file as it was is kept once beside the new one, as `bookcases.json.before-0.41.0`. Replies still carry one room of no name, so an app of 0.39.0 or 0.40.0 on another device still opens the Library. A room's name is not carried over: the tool in step 1 says how many rooms have a name of their own, in case you want to put one into a bookcase's name. Nothing you see should change.

### B-36: names inside

Nothing you read changes. The old addresses and the old setting's name still work.

### B-40: the Articles shelf

- **"Articles" stands in the line of cases**, after Finished at first, and can be moved as the others. Each paper with at least one article is one spine, the most recently read first. The fifty journals of paper S-20 are in the app; a spine appears only once its paper has an article. Spellings of one paper are joined under its official name: "Economist", "The Economist" and a link to economist.com are one spine. A paper not among the fifty gets a spine under its name as first written; an article with no paper stands under "Other"
- **A tap on a spine opens the journal's page**: its articles by month, newest first, each with its day and its words kept and waiting. A title with a link opens the link, as before. "As a list" lists the journals
- **"Add an article"** is in the shelf's "⋯" and behind the "+" on a journal's page (there with the paper filled in). It opens the article's sheet. On Done the article is kept on the Mac (`saved-articles.json` in the service's state folder, so in the nightly backup) and stands in its journal with "no words yet". It is then offered where saved articles are offered for a passage's source. Nothing goes to the knowledge base
- **Reading, Finished and Articles can each be hidden** ("Hide this shelf" in the "⋯") and brought back from the "+" tile's menu, which lists what is hidden. Nothing else changes: the books keep their marks. "Remove the shelf" is gone from Reading and Finished: a fixed shelf is hidden, never removed. A Mac on which one was removed before shows it as hidden
- **"Articles and notes" has left the foot of the front.** "What could not be read" is one row under All books, only when there is something
- The search finds a journal by its name and an article by its title

Things about it you should know:

- A piece published under another name on a listed paper's own site joins that paper: "The Athletic" at nytimes.com stands under The New York Times, "1843 magazine" at economist.com under The Economist. Only on three sites that carry several titles (The Times with The Sunday Times, Nature, Science) does the written name win
- "Times" alone is The Times. The Sunday Times has a spine of its own for now, and mastheads are written in ordinary capitals (Wired, Time, Der Spiegel): both are questions in the S-20 note, still yours
- A spine thickens slowly: about 13 points for one article, 15 for three
- After hiding Finished or Articles while it is at the front, the front shows Reading, not the neighbour in the line. On my list to change

## What I checked, on the tree as it now stands

| Check | Result |
|---|---|
| Service tests, at 0.41.0 (05:04) | 1,348 passed, 1 skipped (694 + 1 skipped, and 654, in two batches) |
| pyflakes | clean |
| App checks | all 2,078 pass, with 10 for the scripts' names, 10 pages checked for the left half, the Library's search made once, and the journals' table held against S-20's file |
| Type-check | 87 files, no error |
| Clean builds | iOS 05:04:01 and the Mac 05:04:56: 0 errors, 0 warnings each |
| Each piece | reviewed against a copy of both trees taken after the piece before it, with the changed files read |
| The sitting that counts | held against your vocabulary server's own code, read only: the ratings' words, the refusals' words, the replies' shapes. Its tests use stand-ins |
| An app of 0.40.0 against the new Mac | nine replies of the new service decoded with the Swift models of 0.40.0 as you committed it: all read, and none shows it the new shelf |
| The joining of journals' names | tried by me on 53 spellings, beside the builder's checks |
| Your steps 1 and 3, in their order | walked at 05:10 on a scratch folder shaped as 0.40.0 leaves it, with invented contents: the count touches no file; the new service's start renames the try-out's file; a look at the Library changes nothing; the first change takes the rooms out and keeps the file as it was, byte for byte, beside it; the try-out answers at its old and new addresses; an added article makes `saved-articles.json` |
| Pictures | my own, on the cover screen, for every piece with a screen |
| The project file, `Info.plist`, the entitlements | untouched by every piece |

**Not verified, and it cannot be until you do the steps:**

- **Anything against Anki.** No chat has run the sitting against your Anki, and none will. The first three cards are the proof
- **Typing in the Library's search.** Nobody can type in the simulator
- **A pasted link on the phone**, its title arriving by itself
- **The changes on your real files**: `bookcases.json` losing its rooms, and the try-out's file renamed. Their first real run is after the deploy; the count before it is in your steps
- Your real articles on the new shelf: neither chat has read one
- Every touch: Clear and Send, the "⋯" and its sheet, the "+" tile's menu, hiding a shelf and bringing it back, "Add an article"
- The Library's front in dark with the new shelf, on the simulator: it would not launch for those pictures (three tries). I looked at it as the Mac draws it

## 1. Test, count, deploy

- [x] Test:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && pip install -e ".[dev]" && pytest
  ```
  Expect 1,348 passed, 1 skipped (1,349 passed if `zstandard` is installed).
- [x] **Before the deploy, count what the rooms' going will do.** This command writes nothing and makes no app (do not run `python tools/rooms_change.py` instead: see the top of this note):
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && python -c "import sys; sys.path.insert(0, 'tools'); import rooms_change; from duo_service.config import Settings; from duo_service import bookcases; print(rooms_change.counted(Settings.load().state_dir / bookcases.FILE_NAME))"
  ```
  Expect one line: "The change would take N room(s) out of the bookcases' file. M of them have a name of their own, with K of the T bookcase(s) standing in them. No bookcase is renamed: a room's name can be put into a bookcase's name by hand. Nothing was written." Note N, M, K and T. If M is not 0 and you want a room's name kept, put it into a bookcase's name yourself, before or after
> ```
> The change would take 1 room(s) out of the bookcases' file. 0 of them have a name of their own, with 0 of the 2 bookcase(s) standing in them. No bookcase is renamed: a room's name can be put into a bookcase's name by hand. Nothing was written.
> ```
- [x] Deploy:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ./deploy/install.sh
  ```
  Expect "Version 0.41.0" and its checks passing.
- [ ] After the deploy, in the service's state folder: `cards-tryout.jsonl` is there and `flashcards-tryout.jsonl` is not
> Where is this?

*Lead, 26 Nov 13:05:* In `~/.local/share/duo-service/state` (in Finder: Go → Go to Folder…, and paste that). Or in Terminal: `ls ~/.local/share/duo-service/state | grep -e tryout -e bookcases`. Expect `cards-tryout.jsonl`, `bookcases.json` and `bookcases.json.before-0.41.0`, and no `flashcards-tryout.jsonl`. Your count read 1 room with no name of its own, so nothing of yours was in the rooms.

Your notes:

## 2. The app onto the phone

- [x] In Xcode, run Gofrado on the phone, after the deploy

Your notes:

## 3. Must try

**First, and small: the sitting that counts (R-08, R-09). Anki open on the Mac, on its deck list.**

- [x] Progress → Decks → Vocabulary → **Review by senses** → Begin. **Three cards, then the cross.** The last page says "3 cards went to Anki."
- [x] On the Mac, in Anki: today's reviewed count has risen by three, and in the browser those three cards' history shows a review just now, each with the rating Send named
- [x] **If either is not so, stop there and tell me.** Nothing else in this list depends on it

Your notes: 
> 1. I would like to try putting the four buttons on the right hand side in a verticle line up under the phone’s signal indicator. That’s easier to press. 
> 2. The sense capsule starts with an amber colour that looks very similar to the “Hard” amber colour. I think it would be better to start with a more hollow capsule, then the colour gets updated after an answer (again/hard/good/easy) was picked. its colour doesn’t get updated to green or red immediately after the sense is tested, and currently only gets updated after all sense were done. 
> 3. If the phone is locked during a session, sometimes the connection is lost after unlocking the phone.

*Lead, 26 Nov 13:05:* **The three cards went through: the sitting works against your Anki.** That was the one thing no chat could prove. On your three notes:
1. Yes. In a sitting the strip at the right, under the signal ring, is empty today (the tabs are not shown), about 84 points wide and 500 tall. The four buttons can stand there in a column, and the foot's 80 points go back to the card. Planned, with a switch in the cog between the side and the foot, so that you can compare. One question in the plan note: the order from top to bottom.
2. Yes. A sense's capsule starts hollow, and takes its answer's colour (red, amber, green, blue) the moment that sense is answered, not when the whole card is done. Planned.
3. Most likely the phone's link to the Mac is not back in the first second after unlocking, and the page asks once and then says so. Planned: on coming back it waits and asks again quietly before it says anything, and a message already up clears by itself when the Mac answers. 

- [ ] Go on with a handful: a card answered Again comes back in a later handful once its step is up
- [x] A card of three senses: Clear and Send where the four buttons were, and Send names the answer. Clear, answer otherwise, Send
> Can we make the “Send” button an option in the cog? So one can choose between whether the last sense will directly send the answers or display the “Send” button to press.
> When this option is toggled as not having a send button step, can we have a nice animation where the sense each produce a halo moving towards the corresponding edges (left for red, right for green, bottom for amber and blue) and merge into the colour that is the combined result? So, three greens will shot three green halo waves that combines to green; 2 green 1 amber 1 red will be red (Again); 1 green 1 amber will be amber (Hard), so on so forth. The halo style should try to be consistent with the style of the current left right glowing after each answer.

*Lead, 26 Nov 13:05:* Yes to both. "Clear and Send after the last sense" becomes a switch in the cog. With it off, the last sense sends the card, and each sense's colour travels as a wave to its edge (red to the left, green to the right, amber and blue to the foot) and the waves settle into the one colour the card got, in the manner of today's glow. With "Reduce Motion" on in iOS it is a single glow. Neither chat can see motion, so the builder will give me a few still frames and the real judgement is yours on the phone. One question in the plan note: which way is the default. 
- [x] A card of one sense goes at once. The cog offers no ways of answering
- [x] Undo: take back the last card (allowed), then once more (the line says why not)
- [ ] Do one due card in Anki on the Mac between handfuls: it is not shown here afterwards
- [ ] Open Anki's review screen on the Mac during a sitting: the orange line. Back to Anki's deck list, answer the next card: both go
- [ ] Stop mid-handful, sync Anki on the Mac, go on in AnkiMobile: the cards answered here are not due there

Your notes: 
> 1. It seems to be that the sequence showing for reviews are different on Anki (Mac) and in Gofrado, even freshly after synchronisation, the two show different cards. I think Gofrado is not getting the real-time schedule of cards for some reasons. 
> 2. This might be a big chunk of work, but I would like to add support for importing normal Anki decks and review in the app. I understand it would be hard to introduce the extra features like the multisense function for arbitrary anki card type. But if we are simply trying to make an Anki client that takes in existing Anki cards and carry out the reviewing process the initial work may be doable. We will need obviously disply the cards correctly (consistent with Anki software), and then we’ve already have the answer sync function in place. I may have missed some things, but list them and we can start planning and implementing. 
> 3. Gofrado would sometimes say Anki is not open when it is open on the Mac. Usually this goes away if I do a few cards or go back to starting screen.

*Lead, 26 Nov 13:05:*
1. Gofrado does ask Anki afresh for every handful. But it takes the cards in the order your vocabulary server's tutor gives them: **the weakest first** (lowest chance of recall, then most lapses). Anki shows its day in another order (by due day, then a shuffle of its own). So the two hold the same due cards, new cards aside, and begin with different ones. I said "the weakest first, not Anki's own order" in this note, but too quietly. It can be Anki's own order: the rule is already in the app from the groundwork, and it needs each card's due day and time of change, which the Mac can read from Anki. A question in the plan note.
2. This deserves a plan of its own: it is the last section of the plan note, with the list you asked for and two questions.
3. Found in the code. The page says "Anki is not open" for every failure between the Mac and Anki, a slow answer included. And a handful is heavy: to pick twenty cards your server asks Anki about every due card, drawn in full, and the Mac then asks twenty-one more times. Planned: the Mac asks Anki directly and lightly for the handful (reads only; the answers still go through your server, with its guards), says the real reason when something fails, and tries once more quietly first. One command in the plan note would give me the Mac's own log lines for it, counts and reasons only. 

**The Library (B-37, B-38, B-42, B-34).**

- [x] Tap the search, type three letters slowly: the keyboard stays, and the results narrow at each. ✕: the front is back, the keyboard still up. Cancel: it goes. Once more with the phone open on its side
- [x] The one button at a shelf's heading: the colours, then the shelf's actions; "Change the name" opens its form. On a bookcase the same button goes to its page
- [x] The line of cases scrolled to its end: the "+" tile, with Scan a bookcase and A new shelf. A case long-pressed and dragged over the tile stays among the cases
- [x] All books: the two controls; turn the order from the order's menu
> If we remove the “Show: “ from the first button, maybe we can have the two buttons on the same row even for the cover screen

*Lead, 26 Nov 13:05:* Yes: "All" alone, with "Show" as the menu's own heading, and the two on one row on the cover screen. Planned, small.
- [x] A shelf with volumes of one series: no name under them, no empty band; each volume opens as its own book
- [x] The front, the line and a bookcase's page look as they did before the rooms went; a bookcase can be moved in the line
- [x] On the Mac, after the first change in the Library: `bookcases.json.before-0.41.0` sits beside `bookcases.json` in the service's state folder

Your notes:

**A link, a day and a source (B-39, B-35).**

- [x] A passage's source → Article → paste the New York Times link of your trial: the title, the paper and the day arrive without a tap
- [x] Turn the toggle off, change the title, Done: your title is kept
> I can change the title. However, turn on Title from the link again, the field doesn’t get updated. I think it should after the toggle is turned on again.

*Lead, 26 Nov 13:05:* Agreed. Turning it on again is asking: it will fetch and fill the title once more, over what is there. Planned, small. 
- [x] A finished book with a day: Neither, then Finished again: the day is there, and the page says it is back
- [x] A passage's source → Book: a book that is only on a bookcase is offered, with the bookcase's name under it. Choose it and capture a word: Reading and Finished are unchanged, and All books has one row for it
> “Choose one of your books” should be a search bar, instead of needing to press twice.
> If I input a new book title and its author. Where does this book go? I think we should consider a few scenarios: 
> 1. the title is already in my books or is very similar that it is possible the same one in my books
> 2. A new book, whose information can be fetch from online database. Do the search in the background
> 3. A new book, but information is not found online. 
> Regardless which situation, typing the title/author in should trigger or be offered a search. If a good result is found, suggest for confirmation

*Lead, 26 Nov 13:05:* Today a typed title and author become one of the app's own books as typed, at the first capture: a row in All books and a Bear note, with no look-up and no check against your books. Planned as a piece of its own: the Book source is one search field. As you type it offers, in this order, your own books (close spellings too), then what Open Library finds, looked up in the background, to confirm with one tap (the book then comes with its author, pages and edition), then "Use what I typed" for a book found nowhere. The look-up sends the typed title to Open Library under the app's own name, as "Add a book" does.

Your notes:

**The Articles shelf (B-40).**

- [x] "Articles" stands in the line after Finished. Tap it: one spine for each paper, and no "Articles and notes" row under All books
- [x] Tap a spine: the journal's page, its articles by month, newest first. Are any two spellings of one paper still on two spines?
> Since we merge articles in to their Journal, I think it’s better to have a larger (thicker) volume for ease of clicking. Also maybe separate them a little.

*Lead, 26 Nov 13:05:* Yes. A journal's spine at least 30 points wide, growing with its articles, and a few points of air between spines. Planned. (This also answers my question 14.) 
- [x] "Add an article" from the shelf's "⋯", with a pasted link: on Done it stands in its journal with "no words yet". Then a passage's source → Article → "Choose a saved article" offers it
> The positioning of the “…” button is overlapping with the search bar. Adjust it so that it looks visually pleasing.

*Lead, 26 Nov 13:05:* Yes: the button moves clear of the search field, level with the shelf's name. Planned. (My question 6, answered.)
- [x] "Hide this shelf" on Reading, from its "⋯": it leaves the line, and the front shows the next shelf. The "+" tile at the line's end now offers "Show Reading": it comes back where it stood
- [x] Move Articles in the line with a long press, close the app, open it: it is where you put it
> The Articles shelf is empty after a restart of the app. Adding an article by choose from saved articles would trigger others to show up. But I notice that this will duplicate the chosen article in the collection, obviously we don’t want duplicated ones. Probably a bug.

*Lead, 26 Nov 13:05:* Two faults, and the first is one my review should have caught.
1. **Empty after a restart.** The Library's front asks the Mac for your articles but never hands them to the shelf; only the source picker and "Add an article" do. So the shelf fills when you open either, and is empty before. My pictures and the builder's fed the articles in directly, so none showed it. A two-line mend, with a check that starts the Library cold.
2. **The duplicate.** Choosing a saved article in "Add an article" sets the link, and that starts the asking for the title and the tidied link, as if it were pasted. The article is then kept under a link or a title a little different from the one already listed, so it counts as another. The mend: choosing a saved article asks nothing, and the Mac treats the same link (tidied) or the same title as the same article, so the copy you have now folds back into one.
> 
Your notes:

**Record (B-33).**

- [x] A word captured from a source chosen by its paper and day: Record's preview names the paper once
> I used the shared link from The Economist app, which has additional information in the copied link text(“Why mathematicians must rely on machines to check new results https://economist.com/science-and-technology/2026/11/25/why-mathematicians-must-rely-on-machines-to-check-new-results from The Economist”). We should deal with this type of situation. Also, for our “Read a passage” shortcut, when copying from an app or a website, is it possible to automatically get the link along with selected text and try using the link information straightaway in stead of need to go back to the app/webpage again and copy the link via “share” or copy and paste. Two trips make it feel tedious and cumbersome.

*Lead, 26 Nov 13:05:* Both can be had.
1. **The Economist's shared text.** The link field will take the link out of whatever is pasted, the words before it as the title and "from …" as the paper. Planned, small.
2. **One trip.** The "Read a passage" action already takes a Passage, a Title and a Link; your shortcut passes only the passage. From Safari, a shortcut set to receive "Safari web pages" gets the page's selection, its link and its name together, so select, Share, the shortcut is one trip. From an app such as The Economist's it depends on what that app gives the share sheet, which a two-action shortcut can show. I will write the steps as a short note once you tell me where you read (the plan note asks).
- [x] A word from the New York Times link: the preview shows the article's own day (with ", read …" after it if today is another day)
- [x] After recording: the list of words to see again shows each with its paper and day

Your notes:

## 4. Commit, once the must-try list is done

- [x] First, the old screen's file: delete `~/Code/Duo/_to_delete/BookshelvesView.swift.b34` (or leave it: it is then committed with the rest and can go later)
- [x] The service:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git add -A && git commit -m "The sitting that counts; one way of answering, with Clear and Send; Record names a paper once and writes an article's own day; a ledger of Claude's use; the rooms gone, with a stand-in; the reviewer's files renamed from flash to cards; the Articles shelf's place, articles added by hand, fixed shelves hidden (0.41.0)" -m $'Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw'
  ```
- [x] The app:
  ```
  cd ~/Code/Duo && git add -A && git commit -m "Review by senses, answered to Anki; Clear and Send; the Library's search made once; one button at a shelf's heading and a tile to add; a link's title by itself; no special case for a series; bookcases' books as a passage's source; Claude's use; the rooms gone; the reviewer's files renamed from flash to cards; the Articles shelf, a journal's page, shelves hidden (0.41.0)" -m $'Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw'
  ```
- [x] Tell me when both are done. **That is when stage 1 of the rename is safe**: I then send your steps in Xcode as a note of their own. Before them, try one saved shortcut and the "Check Gofrado notices" automation on this build, so that there is a before to compare with

## 5. Try later

- [ ] After a morning's use: Settings → **Claude's use** shows the day's calls by job. On the Mac, from the service's folder: `python tools/usage.py`
- [ ] Airplane mode in the middle of a sitting that counts, two cards, close the app. Open its start page with the Mac in reach: "2 answers from before wait", then they are sent
- [ ] A waiting answer left over 18:00: dropped, and counted on the last page
- [ ] A swipe right while Clear and Send show: the last sense is taken back
- [ ] An iPad or Mac still on 0.40.0, if you have one installed: it still opens the Library
- [ ] The try-out ("Try answering by senses"): it opens, and "Every sitting so far" still counts the sittings from before this release
- [ ] An article from a paper not among the fifty: a spine under its own name
- [ ] One paper under two spellings, added by hand: one spine
- [ ] Hide Articles: an article is still found by the search and offered as a passage's source
- [ ] After your first change in the Library on the new service (move a case, say): `python tools/rooms_change.py` now says "The change was made already", and `bookcases.json.before-0.41.0` sits beside the file. After the deploy the tool is safe to run by its name

Your notes:

## Yours to decide

**1. While Clear and Send show, should a tap on one sense's row light that sense again, so that its answer alone can be changed?**
> My suggestion: yes, but only if you miss it in use. Today Clear takes back the whole card, and a swipe right takes back the last sense.

Your answer:

**2. Record's ", read 2026-11-27" after an article's own day: keep it, or leave the day read out?**
> My suggestion: keep it. The capture's own date is in the knowledge base anyway, but the source line is what you read on a card.

Your answer:

**3. Should Record file each paper under its own name?** Today the knowledge base files articles under their paper's name for four papers only (The New York Times, The Economist, The New Yorker, The Washington Post); every other paper is filed as "News".
> My suggestion: yes, with the names from the fifty journals of paper S-20, and nothing already recorded rewritten. It is a change to Record, so it waits for your word.

Your answer:

**4. "Review on this phone" on Today (the older reviewer): keep it, or put "Review by senses" in its place for Vocabulary?**
> My suggestion: keep both until you have used the new one for a week.

Your answer:

**5. The fixture `Checks/fixtures/day.json`: is it a real day of yours?** Paper S-17 noticed that it "looks like a real timetable". Neither chat has printed it.
> If it is, say so and it is replaced by an invented day in the next run.

Your answer:

**6. The "⋯" at a shelf's heading can be pressed about 12 points into the search field's corner. Does it get in the way?**

Your answer:

**7. From the builder (B-34): an app of 0.37.0 that moved Reading or Finished after a room is now refused. Is any device still on 0.37.0?**
> I take it that none is.

Your answer:

**8. From the builder (B-43): the ledger has 21 jobs, finer than my list (a page reread and a page's numbers apart; three jobs for a bookcase). Merge any on the page?**
> My suggestion: leave them until you have looked at a week of it.

Your answer:

**9. Still open from 0.40.0:** the sync tool in your vocabulary server, so that a sitting can end with Anki synced from the phone.

Your answer:

**10. A piece under another name on a listed paper's own site joins that paper** ("The Athletic" under The New York Times, "1843 magazine" under The Economist). Right, or should the name as written win everywhere?
> My suggestion: leave it. The site is the surer sign, and most names written on a paper's pages are its sections.

Your answer:

**11. From the builder: "Other" on the shelf and "News" in the knowledge base are two words for one thing. Which should change?**
> It goes with question 3. If Record files each paper under its own name, "News" is left only for papers with no name, and I would then call both "Other".

Your answer:

**12. From the builder: on a device still on 0.40.0, "Remove the shelf" on Reading now hides it, which that app does not show, so the tap seems to do nothing there. Acceptable until every device has 0.41.0?**
> My suggestion: yes.

Your answer:

**13. From the builder: with the Articles shelf hidden, an article is reached only by the search and as a passage's source. Enough?**
> My suggestion: yes. Hiding the shelf is a way of saying you do not want the list.

Your answer:

**14. From the builder: the spines take the drawing's usual mixed colours. One quiet colour from the shelf's scheme instead? And should a paper's spine thicken faster?**
> My suggestion: look at your own shelf first; both are a line to change.

Your answer:

## Things to know

- **A fault found at the close, and my slip.** One piece renames the try-out's file whenever the service's app is made (B-36); another piece's counting tool makes the app only to find a file's place (B-34). Together: `python tools/rooms_change.py`, run before the deploy as that piece's report asks, would have renamed the file under the service still running, while saying "Nothing was written." I passed the two pieces at 03:48 and 04:05 and did not put them together until I wrote your steps, at 05:08. The service as deployed is right; only that tool before the deploy is not. Nothing was rebuilt, since the run was closed: your step 1 takes the same count without making the app (tried by me on a scratch folder: the same line, and no file touched). The mend is first on the list for the next run, with a test that making the app writes nothing
- **A slip of mine at 00:12.** I rewrote the queue's table in the minute the builder took R-08, with the baton the builder's. Put right at 00:13; nothing in either repo was touched. The rule since: I do not write that file while the baton is the builder's, awake or not
- **A correction of mine at 01:07.** I had said the knowledge base already files a word from an article under its paper's name. That holds for four papers only (question 3 above)
- **The Mac was out of my reach from 02:41 to 02:48.** I waited and tried again; nothing was lost
- **A file to delete or commit:** `~/Code/Duo/_to_delete/BookshelvesView.swift.b34`, the old Bookshelves screen that nothing reached. A chat cannot delete
- The builder's `rm -f` on its own old pictures (B-38) was refused by the mount, and reported
- A bookcase's place within its room is still kept in the file, unused and harmless; it can go in a later tidy
- The ledger's table of prices has none for cached tokens. No call uses the cache by that way today; if one did, it would be counted under "no cost"
- **The six papers of the night**, each with a note of its own and its questions first: S-15 a reading day without the Mac; S-16 Bear on the phone; S-17 a first user manual; S-18 the coverage trial, specified; S-19 a place of its own on the phone, in pieces; S-20 the fifty journals. Each note says what I checked in it
