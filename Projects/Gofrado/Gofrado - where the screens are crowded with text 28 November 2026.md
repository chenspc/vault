# Gofrado: where the screens are crowded with text (28 November 2026)
#gofrado/interface

**The chat that reads this note is the lead's: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw**

From the lead's helper, 28 November 2026, 19:05, for Chen's word of 18:47 to 18:52. The evening's index is [[Gofrado - where to start at 23 -00 28 November 2026|Gofrado: where to start at 23:00 (28 November 2026)]].

## In short

- [ ] 73 screens were measured from the Swift source. 62 have some explanation; 11 have none that the script could find
- [ ] The five most crowded: **Settings** (up to 673 words, about 3 min 22 s to read), **When notices are said** (372), **Progress** (351), **Scan with Claude** (335) and **Review by senses, start** (321 by the script, about 120 words before Begin in the picture)
- [ ] The crowding has four causes, in this order: a grey footer under almost every row (Settings has 12, When notices are said 10); a paragraph above the first control (Batch note, 118 words; Lend this camera, 128 words; Chapters, 75 words); the same thing said twice (try-out "Nothing is sent to Anki" three times, Stand back far enough twice on one screen); and grey text carrying what the user must know (photographs going to Claude and costing API credit)
- [ ] Six explanations recur on several screens: "uses a little of your API credit" (6 screens), "read on this phone, only its text is sent" (3), "the service on your Mac is older" (14 places), "This device has no camera that can scan" (5), "Pull down to try again" (8), how a reading day counts (2 on one screen)
- [ ] Models of balance: Visuals, Claude's use, Articles and notes, Capture, Captured words (queue)

## How I measured

- [ ] **Source.** Every string literal from `strings.json` in `Views/` and `ContentView.swift`, put in the innermost `struct ...: View` that holds its line. Strings built in `Model/` (messages made by logic, such as `BackupLogic.footer`) are added where a view calls the function that holds them by `Type.name`, or by a long name used only once. Several of them use plain names (`line`, `title`) and are missed: the cards start screen is the clearest case, so I took its text from the picture as well
- [ ] **What counts as explanation.** A string of 6 or more words, or of 4 or more words set in a footer, caption or footnote font, grey (secondary) style or an empty page. Log lines, accessibility labels and format strings are left out. Buttons and labels of 5 words or fewer are left out
- [ ] **Always or in some state.** Braces are followed. A string under `if`, `else`, `switch`/`case`, `guard`, `catch`, an alert or a confirmation is "in some state". A string set from an action (a function, `Task`, a button's action, `.task`, `.onAppear`) is a "message": all messages of one view share one slot, so only the longest counts towards "at once". Alternatives of one `if`/`else` or `switch` count only their longest branch
- [ ] **Screens.** A view placed inside another is folded into it. A view reached by a sheet, navigation link, popover or full-screen cover is a screen of its own
- [ ] **Words at once, at most** = words always shown + the longest branch of each state group + the longest message. It is an upper bound: two states may never happen together. Where a tab holds segments (Progress) or cards that only show in some states (Today), the number is high for that reason, and I say so below
- [ ] **Reading time** at 200 words a minute
- [ ] **Pictures.** The P-06 sheets show the top of each screen only (the rest is cut off), so they confirm the top blocks, not the totals. 13 of the 25 most crowded screens are not on any P-06 sheet (they are listed as "not pictured")
- [ ] **Script.** `/home/claude/work/ui/out/crowding.py`, run as `python3 -I crowding.py <Gofrado folder> <strings.json>`. It writes `crowding.json` (every block, with line, words and state) and `crowding.tsv` (the ranking) beside it
- [ ] **Not verified.** I did not run the app. Text shown only on the Mac or only on the iPad is counted with the phone's (the script does not follow `#if os(...)`). Strings with `\(...)` are counted with each insertion as one word

## The 25 most crowded screens

Fate of a block: **cut**, **shorten**, **manual** (move to the manual), **tip** (show once, as a tip), **info** (behind an information button), **keep**.

### 1. Settings (`SettingsView`): 673 words at most, 129 always, 31 blocks, longest 98 words

- [ ] **For:** connect to the Mac and set the app's choices
- [ ] **Picture:** P-06-sheet-2, row 2, column 9 (settings). The top alone shows three grey footers under three fields, each two to four lines
- [ ] **Text:** "The address printed by “tailscale serve status” on the Mac." · "The GOFRADO_TOKEN value (DUO_TOKEN in an older file) from the env file on the Mac. It is kept in this phone's keychain." · "Test the speed times five requests there and back, 2 MB from the Mac and 1 MB to it, ..." (45) · "Before this hour, capture, today's note and the streaks still belong to the day before. ..." (35) · page photographs (70) · "Let Claude look again without asking" footer (98) · Exercise ring (69) · "On: iOS divides the page beside the rail into two equal halves ..." (78) · backup (26) · lend a camera (38 on the Mac, 26 on the iPad)
- [ ] **Why crowded:** a footer under almost every row (12 footers, 17 small grey blocks). Three footers are longer than a screen's width can carry in four lines. The footers explain how things work inside, not what the switch does when on. The token footer names an old file variable
- [ ] **What could become of each:**

| Block | Fate |
|---|---|
| Mac address footer (10) | keep, shorten |
| Token footer (24) | shorten, details to manual |
| Test the speed footer (45) | shorten |
| New day hour footer (35) | shorten; the carry-over rule to manual |
| When notices are said footer (24) | cut (the row's name says it) |
| Highlight colour footer (25) | shorten |
| Page photographs footer (70) | shorten; privacy line keep |
| Let Claude look again footer (98) | shorten; the full rule to manual |
| Exercise ring footer (69) | shorten; history fill to manual |
| Halves of the open phone footer (78) | shorten; "Show the halves' measures" belongs to a debug menu |
| Backup footer (26) | keep, shorten |
| Lend a camera footer (38 / 26) | shorten |

### 2. When notices are said (`NoticeSettingsView`): 372 at most, 170 always, 20 blocks, longest 42

- [ ] **For:** choose how and when the Mac's notices reach this device
- [ ] **Picture:** P-06-sheet-2, row 1, column 8 (notice-settings). The first grey block (39 words) sits under two rows, before the digest times
- [ ] **Text:** "Your Mac cannot wake this device, so a notification goes out when the app checks in with it ..." (39) · "Topics set to the digests are gathered and said together at these times. ..." (25) · quiet hours (17) · day's limit (13) · new topics (27) · "To have each digest bring everything up to its time, add an automation in the Shortcuts app ..." with three numbered steps · "Anything that can reach your Mac can post a notice. ... a JSON file in this folder" (39)
- [ ] **Why crowded:** 10 footers. The Shortcuts recipe (about 60 words with its steps) is set-up help that is read once. The JSON folder is for programs, not people. The push or no-push footer explains the transport
- [ ] **Fates:** push footer: shorten to one line; digest times: shorten; quiet hours: keep; day's limit: keep; new topics: shorten; Shortcuts recipe: manual, with an info button; JSON folder: manual; "same device before?" block: keep while it is a rare state, shorten

### 3. Progress tab (`StreaksView` with Decks, Terrain, Words): 351 at most, 39 blocks in all

- [ ] **For:** streaks, Anki's decks, the terrain of known words and the vocabulary estimate
- [ ] **Picture:** P-06-sheet-3, row 1, columns 5 and 6 (streaks, terrain); P-06-sheet-4, row 2, column 1 (words); P-06-sheet-1, row 3, column 8 (decks)
- [ ] **Text:** "A day counts when two of the day's pieces are read: each opened from the app, a few minutes spent with it, and a line written about it." (28, under a streak card) · totals footer "The week starts on Monday. Pages are those marked on the page grid ..." (45) · growth "The line is today's number less the words learned in Anki ..." (26) · "When a word you did not know came up in a book, the record suggests you captured it about ..." (50) · test card "Nothing on record says how never-met words compare with met ones ..." (35, seen in the words picture as five grey lines) · test intro (53)
- [ ] **Why crowded:** the number is the largest segment, not all four at once. Still, Words shows about 90 grey words around three numbers, and each card on Streaks carries its own rule. The method behind the estimate is explained in small grey type on the page itself
- [ ] **Fates:** streak rule: info button on the card; totals footer: manual; growth line: info; record method (50): manual; test card method (35): info; test intro (53): keep but shorten, it is shown before a test

### 4. Scan with Claude (`ScanAsYouGoView`): 335 at most, 27 always, 25 blocks, longest 73

- [ ] **For:** photograph the pages a reading note names, while Claude finds the words
- [ ] **Picture:** not pictured
- [ ] **Text:** three alternative introductions, one per camera: "Photograph each page, or each open spread, that the note names, in any order, with the camera the Mac lends: tap the shutter or press a volume button here, or ⌘↩ on the Mac. ..." (73) · "Choose a scan that CZUR's software, or any scanner's, saved in the Mac's scans folder ..." (55) · "Photograph each page ... Tap Done to look over what was found." (51) · per word: "Its sentence runs on both sides of this photograph." · "Not found. Photograph its page again, or find it on the note's screen."
- [ ] **Why crowded:** a paragraph above the first control, as long as a page of help. It says how the camera works, where pictures go and what to tap last, all at once
- [ ] **Fates:** introduction: shorten to one line and a tip; per word lines: keep (they say what to do)

### 5. Review by senses, start and sitting (`CardsSittingStartView`): 321 at most by the script; about 120 words before Begin in the picture

- [ ] **For:** start a sitting of Anki's due cards, answered sense by sense
- [ ] **Picture:** P-06-sheet-1, row 3, columns 1 and 2 (cards-start-weakest, cards-start); row 2, columns 7 to 10 and row 1, columns 9 to 10 (the error states). In cards-start, seven blocks stand between the title and Begin, four of them grey
- [ ] **Text:** "Anki says: 34 to review · 3 learning. Reviewed today: 12." · "6 cards to begin with, asked afresh from Anki as you go." · "In Anki's own order, as its review would show them. “The weakest first” is a choice in the cog." · "Answers in this sitting go to Anki: each card's answer is the worst of its senses, and goes once the card after it is answered, or when you stop." (31) · "Every sense of a card answered: Send gives Anki the card's answer, or Clear to answer it again." · "New cards are not in it: they stay in Anki." · "2 due cards are left for Anki: they cannot be answered by senses here." · "Undo reaches the card not yet sent, and no further: Anki cannot take a review back." Error states add "Your answers wait on this phone ..." to each of six messages
- [ ] **Why crowded:** every rule of the sitting is told before the first card, in small grey type. The script also folds the try-out screens in, so its number is high; the picture alone is enough to place it here
- [ ] **Fates:** Anki's counts: keep; "6 cards to begin with": keep, shorten; order line: cut (the cog shows it); worst of its senses: tip on the first Send; Send or Clear: tip; new cards: cut or manual; left for Anki: keep; Undo floor: show when Undo reaches it (it already has its own state, cards-undo-floor)

### 6. A book's page (`BookHubView`): 310 at most, 58 always, 17 blocks, longest 38

- [ ] **For:** a book's details, reading mark, stars and place on a shelf
- [ ] **Picture:** P-06-sheet-1, row 1, columns 1 to 6 (book-finished-back, -day, -unknown, -year, book-stars, book-to-check). Every one shows two grey footers of three lines each under the first two sections
- [ ] **Text:** "The length is the last numbered page: it sets how far the page grid runs and where the last chapter ends. A publisher's page count can be a little more than that." (32) · "Finished: marked on 25 November, when the shelves became your marks alone, from the shelf it stood on." · "Kept on your Mac with the Reading and Finished marks, for ordering your books. A tap on the star already given takes them away." (24) · "For a book added by mistake. Its scanned pages, chapters, characters, reading records and Bear note are left as they are ..." (38) · "A book's title cannot be changed here yet: too much is kept under it."
- [ ] **Why crowded:** a footer under each section; the length footer repeats the one in Add a book; the history of a mark ("when the shelves became your marks alone") is a one-off migration note
- [ ] **Fates:** length: info; marked-on history: cut once the migration is old; stars footer: shorten to "Tap the same star to clear."; remove book: keep in the confirmation only; title cannot be changed: shorten

### 7. Batch note (`BatchNoteView`): 301 at most, 133 always, longest 118

- [ ] **For:** turn a reading note (page numbers and words) into captures
- [ ] **Picture:** not pictured
- [ ] **Text:** "A page number on a line of its own, then the words met on that page, one to a line or with commas between. A page number with no words asks for that page's suggestions. “31 gloaming, stymie” on one line works too. A word with no page number is looked for on every scanned page of the book. ..." (118, a footer)
- [ ] **Why crowded:** the longest footer in the app, always shown, under the text field. Per page lines repeat ("These had no page number in the note, ..." under every such group)
- [ ] **Fates:** format footer: shorten to an example and an info button; "Captured from the photographs Claude read." keep; per row "not found" lines: keep

### 8. Today tab (`TodayView`): 271 at most, but 0 always

- [ ] **For:** the day: timetable, reading, word of the day, closeout
- [ ] **Picture:** P-06-sheet-3, row 1, column 7 (today); P-06-sheet-2, row 2, column 6 (reading)
- [ ] **Why the rank is high:** the script adds the empty or error line of every card. In the picture Today is dense with data, not with explanation. The day's reading (P-06-sheet-2, row 2, column 6) has a grey line under each piece, which is data too
- [ ] **Fates:** keep; only the closeout line "A few lines on the day, and what goes on to tomorrow. A day closed out counts for the Daily review streak." (22) could become a tip

### 9. Chapters of a book (`ChaptersView`): 270 at most, 235 always, longest 75

- [ ] **For:** list a book's chapters and their first pages
- [ ] **Picture:** not pictured
- [ ] **Text:** "Each chapter with the page it starts on, as printed: 31, or xiv for front matter. Swipe to remove one; Clear takes them all off. ..." (75, footer) · "A chapter to a line, each ending in its page: “The Desert 31”. A photograph of the contents page is read on this phone ..." (48, footer) · "Claude reads them all at once, with the chapters already listed, ... It uses a little of your API credit ..." (73, confirmation)
- [ ] **Why crowded:** two long footers always shown; the gestures (swipe, Clear) are explained in words; "Undo puts it back" appears five times in its messages
- [ ] **Fates:** list footer: shorten to the example; typing footer: shorten; Claude confirmation: shorten, the privacy line keep

### 10. Scan pages (`PageScanView`): 264 at most, 137 always, longest 80

- [ ] **For:** photograph pages of a paper book and keep their text
- [ ] **Picture:** not pictured
- [ ] **Text:** "Take as many photographs as you like in one go, each of one page or of an open book's two facing pages. They are all read first, then shown one after another ..." (80, footer) · "Pages are kept on your Mac under this book. Batch capture and lists to tick are made from them." · "With no book chosen, pages can be read now but are not kept." · Claude confirmation (70)
- [ ] **Why crowded:** a how-to paragraph as a footer; two footers for the book choice say the same thing from two sides
- [ ] **Fates:** how-to: tip; book footers: keep one, shorten; Claude confirmation: shorten

### 11. Scan station (`ScanStationView`, Mac): 256 at most, 134 always, longest 70

- [ ] **For:** scan pages with a camera on a stand, on the Mac
- [ ] **Picture:** not pictured
- [ ] **Text:** "No camera is running. An iPhone shows up here when it is locked, still and near this Mac ..." (32) · "Command and Return takes a picture, then keeps the page once you have looked at it." · keep-at-once footer (30) · "For a picture that has been read badly. It goes to your Mac service and on to Claude ..." (70)
- [ ] **Why crowded:** shortcut hints in text where a menu item would carry them; a 70-word confirmation
- [ ] **Fates:** empty page: keep, shorten; shortcut line: move to the menu; keep-at-once footer: shorten; Claude confirmation: shorten

### 12. Add a book (`BookFinder`): 247 at most, 163 always, longest 59

- [ ] **For:** add a book by its cover, barcode or ISBN
- [ ] **Picture:** not on P-06 (the "Add a book" row is at P-06-sheet-2, row 1, column 5)
- [ ] **Text:** "The front cover gives the title and author. The barcode, usually on the back, names the exact edition, so the Mac can also ask how its pages are numbered. Both are read on this phone, and only text is sent to your Mac. ..." (59) · "Check the title is written the way you want it kept ..." (31) · "Open Library's figure for a title is the usual length of its editions ..." (41)
- [ ] **Why crowded:** a paragraph above the two buttons; the page count is explained in three alternatives here and again on the book's page
- [ ] **Fates:** cover/barcode paragraph: shorten to one line; page count notes: one line plus info

### 13. Record in the knowledge base (`FinishView`): 244 at most, 120 always

- [ ] **For:** record captured words in the knowledge base
- [ ] **Picture:** P-06-sheet-2, row 2, column 8 (record). Under the title, a grey block of five lines comes before the first word
- [ ] **Text:** "Check the word each will be filed under. The dictionary's headword is proposed; ..." (37) · "The knowledge base is backed up first, once a day. ..." (33) · "Each word's page photograph goes to your Mac and on to Claude ... Each uses a little of your API credit." (36) · "The phone misreads quotation marks, stops, old-style figures and names ..." (38)
- [ ] **Fates:** filing footer: shorten; backup line: manual; Claude lines: one line with the credit note, rest to manual

### 14. A character (`CharacterEditor`): 238 at most, 99 always, 8 footers

- [ ] **For:** keep a person from a book with their names, relations and note
- [ ] **Picture:** not pictured
- [ ] **Text:** "Write your own below, or ask Claude. Claude is given only the passages kept with this person and the passage on screen, ..." (56) · "A name that shares its words with one already kept is most often the same person ..." (32) · relations footer (34)
- [ ] **Fates:** Claude note footer: shorten, keep "can be wrong: read it before saving"; same person footer: keep in that state only; relations footer: shorten

### 15. Read tab, Passage and Library (`ReadTabRoot`): 237 at most, 47 blocks in all

- [ ] **For:** read a passage and tap words; browse the library
- [ ] **Picture:** P-06-sheet-2, row 2, columns 1 to 4 (passage-empty, passage-queue, passage-up, passage); row 1 (library-*). In passage, the legend under the text is four grey lines
- [ ] **Text:** "Copy a passage from what you are reading and paste it here. Each word becomes tappable, ..." (27) · legend "May be new to you. Rarer words are stronger." · "Tap any word to look it up and select it. Tap it again to unselect. The colour is chosen in Settings." (21) · "With a source, a capture can go to your knowledge base as it is. ..." (35) · library footers "Every book: added in the app, met in your reading, or read from a bookcase. ..." (25)
- [ ] **Fates:** empty page line: keep; legend: keep the colour key, cut the tap instruction after first use (tip); source line: tip; library footers: shorten

### 16. A paper book's scanned pages (`PaperView`): 234 at most, 180 always, longest 70

- [ ] **For:** the pages scanned from one paper book, and the tick sheet
- [ ] **Picture:** not pictured
- [ ] **Text:** "Tap a page to read it and tap its words. The pencil changes its number or note; ..." (55) · "A list holds every word the scanned pages suggest, numbered, with a box. Print it, tick as you read, ..." (70) · "None yet. A picture is read on this device, and only its text is sent to your Mac. ..." (38)
- [ ] **Fates:** gestures footer: tip; tick-sheet footer: info; empty page: keep the first sentence, shorten

### 17. Make cards (`CardsView`): 229 at most, 107 always

- [ ] **For:** have Claude write Anki cards for recorded words
- [ ] **Picture:** P-06-sheet-1, row 3, column 6 (cards). Several grey lines between groups; the footer at the bottom is three lines
- [ ] **Text:** "On your Mac, Claude writes each card by your authoring spec. ... It uses a little of your API credit." (48) · "You can leave this screen: the Mac carries on, ..." (20) · "These wait until you try them again, or deal with them in a chat on the Mac." (17)
- [ ] **Fates:** how-it-works: info; leave-this-screen: keep while working; waiting footer: keep

### 18. Answering by senses, try-out (`TryoutView`): 213 at most, 12 always

- [ ] **For:** try answering cards sense by sense, without touching Anki
- [ ] **Picture:** P-06-sheet-3 and P-06-sheet-4, row 1 (tryout-*); tryout-ways at P-06-sheet-4, row 1, column 9: three ways, each with a five-line grey description
- [ ] **Text:** "Marks and flags stay in the try-out. Nothing is sent to Anki." · "Nothing records yet which senses you know: this dims the last sense ..." (26) · the done page summary lines
- [ ] **Why crowded:** the card itself is light. The ways page and the done page carry most of it. "Nothing is sent to Anki" is said three times
- [ ] **Fates:** ways descriptions: shorten each to one line; dims note: tip; Anki line: keep once

### 19. Edit a streak (`StreakEditor`): 176 at most, longest 73

- [ ] **Text:** "A day counts when a block of this activity is ticked on the day's timetable. A block is one of its blocks when it has these words in its name, ..." (73) · "Sources listed here are kept, but they no longer decide the day. ..." (40)
- [ ] **Picture:** not pictured
- [ ] **Fates:** matching rule: shorten plus info; old sources line: cut once nobody has old sources

### 20. Source of a passage (`SourceEditor`): 163 at most

- [ ] **Picture:** P-06-sheet-2, row 3 and P-06-sheet-3, row 1, columns 1 to 3 (source-*). The grey line under "Use … as typed" repeats under every suggestion
- [ ] **Text:** "A book used as typed joins your books, with a Bear note of that title." (per row) · "Paste the share link: the title, the paper and the day come by themselves. ..." · "Your Mac could not read the page, so the title is made from the link's own words ..." (29)
- [ ] **Fates:** per-row line: show once; link footer: keep, shorten

### 21. Scan a bookcase (`BookcaseScanView`): 161 at most

- [ ] **Picture:** not pictured
- [ ] **Text:** "Stand back far enough for the whole bookcase. ..." (28) and again "Stand back far enough for the whole bookcase, square to it." · "Fill the photo with the shelf, from one upright to the other. ..." (34)
- [ ] **Fates:** keep one "stand back"; shelf footer: shorten

### 22. Lend this camera (`CameraLendingView`): 150 at most, 136 always, longest 128

- [ ] **Picture:** not pictured
- [ ] **Text:** "While this is open, the camera is lent: Scan with Claude on the phone can use it, ... The phone's shutter and its volume buttons ask for a picture, and ⌘↩ here takes one too; ..." (128)
- [ ] **Why crowded:** the second-longest block in the app, in grey, on a small utility window. It also repeats the Settings footer and the Scan with Claude introduction
- [ ] **Fates:** shorten to two lines; the rest to the manual

### 23. Reading record (`ReadingRecordEditor`): 140 always

- [ ] **Picture:** not pictured
- [ ] **Text:** three alternative footers, one per way of recording: pages (43), percent bar (42), typed (51). Two end with "Choose the book first."
- [ ] **Fates:** each footer: shorten to one line; "Choose the book first" belongs to the empty state, not the footer

### 24. A streak's day (`DayDetail`): 108 at most, 5 footers

- [ ] **Picture:** P-06-sheet-3, row 1, column 4 (streak-day)
- [ ] **Text:** "The usual way is to tick its block on the day's timetable. A day with no such block is credited with a line saying what was done." (27) · "A day already past is credited only with a line ..." · "Only a tick made by hand is taken away. ..."
- [ ] **Fates:** shorten to one footer per state; the crediting rule to manual

### 25. Notices (`NoticesView`): 103 at most, 43 always

- [ ] **Picture:** P-06-sheet-2, row 1, column 9 (notices)
- [ ] **Text:** "What your Mac has to tell you comes here: Make cards when a run ends, a backup that failed, and whatever a source you add finds. ..." (43, the empty page)
- [ ] **Fates:** empty page: keep, shorten (it does say what comes here); "not allowed on this device" line: keep (it says what to do)

## Proposed shorter text for the 10 worst

Words before and after are in brackets. These are drafts for us to look at together; the other helper's word list may change the words.

**1. Settings**

| Now | Proposed |
|---|---|
| Mac address footer (10) | The address from “tailscale serve status” on your Mac. (8) |
| Token footer (24) | From the env file on your Mac. Kept in this device's keychain. (12) |
| Test the speed footer (45) | Times pictures to and from your Mac. (7) |
| New day hour footer (35) | Until this hour, the app counts it as the day before. (11) |
| Notices row footer (24) | (cut) |
| Highlight colour footer (25) | The colour of words that may be new. (8) |
| Keep page photographs footer (70) | Keeps each page's photograph on this device, to see the page as printed. Not sent anywhere. (16) |
| Let Claude look again footer (98) | When on, doubtful pages go to Claude without asking. Uses a little API credit. (14) |
| Exercise ring footer (69) | Counts a day for Exercise when the ring closes. Only minutes and goal go to your Mac. (17) |
| Halves footer (78) | When on, the two panes follow the fold. (8) |
| Backup footer (26) | A copy of what your Mac keeps for the app. (10) |
| Lend a camera footer (38) | Lets the phone use this Mac's camera while the window is open. (12) |

About 673 words down to about 125, under 40 seconds.

**2. When notices are said**

- [ ] Push footer (42/39) to: "Notices arrive at once." or "Notices arrive when the app opens." (5 or 6)
- [ ] Digest times (25) to: "Topics set to digests arrive together at these times." (9)
- [ ] New topics (27) to: "New topics start in the inbox only." (7)
- [ ] Shortcuts recipe (about 60) to an info button: "Digests on time" opening the three steps
- [ ] JSON folder (39) to the manual

**3. Progress**

- [ ] Streak rule (28) to info button "How a day counts"
- [ ] Totals footer (45) to: "Weeks start on Monday." (4), the rest to the manual
- [ ] Record method (50) and test method (35) to one info button: "How this is worked out"

**4. Scan with Claude**

- [ ] Introduction (73/55/51) to: "Photograph the pages your note names, in any order. Tap Done when finished." (13) and a tip on first use: "Claude finds your words while you turn the page."

**5. Review by senses, start**

- [ ] Keep: "Anki: 34 to review, 3 learning. Reviewed today: 12." and "6 cards to begin with."
- [ ] Order line: cut (the cog shows it)
- [ ] "Answers in this sitting go to Anki ..." (31) to: "Each card goes to Anki with its worst sense." (9)
- [ ] Send or Clear, New cards, Undo floor: tips at the moment they apply

About 120 words before Begin down to about 30.

**6. A book's page**

- [ ] Length footer (32) to: "The last numbered page." (4) with info
- [ ] Stars footer (24) to: "Tap the same star to clear." (6)
- [ ] Marked-on history (17): cut

**7. Batch note**

- [ ] Format footer (118) to: "Page number, then its words: “31 gloaming, stymie”." (8) with info "How to write the note"

**8. Chapters**

- [ ] List footer (75) to: "Each chapter and the page it starts on." (8)
- [ ] Typing footer (48) to: "One chapter a line: “The Desert 31”." (6)
- [ ] Claude confirmation (73) to: "Claude reads all the photographs together. Uses a little API credit. Undo puts the list back." (16)

**9. Scan pages**

- [ ] How-to footer (80) to a tip: "Take several photographs, then keep the pages you want." (9)
- [ ] Two book footers (19 + 13) to one: "Pages are kept under the book chosen." (7)

**10. Scan station**

- [ ] No camera (32) to: "No camera. Plug one in, or bring an iPhone near this Mac." (12)
- [ ] Shortcut line (16): into the menu item
- [ ] Claude confirmation (70) to: "Claude reads the page afresh. Uses a little API credit." (10)

(Today, rank 8 by the script, is left out of this list: its count is empty and error lines that do not show together.)

## Texts that repeat on several screens

| Explanation | Where |
|---|---|
| "... uses a little of your API credit" | Make cards (CardsView.swift:53), Chapters (ChaptersView.swift:137), Record (FinishView.swift:66), Scan pages (PageScanView.swift:115), Scan station (ScanStationView.swift:267), Settings (SettingsView.swift:190) |
| Photographs go to your Mac and on to Claude, which does not keep them | ChaptersView.swift:137, PageScanView.swift:115, ScanStationView.swift:267, FinishView.swift:66 |
| Read on this phone, only its text is sent to your Mac | BookFinder.swift:74, ChaptersView.swift:251, PaperView.swift:195, ReadTab passage (ReadView.swift:392) |
| "The service on your Mac is older than this ..., needs version ..." | 14 places in Model/ (BackupLogic, BookcaseLogic ×3, ClaudeUse, DayLogic, DeckLogic, HabitModel ×2, ReadingDayLogic, TerrainLogic, VocabLogic, WordMeaning, ArticlesShelf) |
| "This device has no camera that can scan." | BatchNoteView.swift:162, BookFinder.swift:58, ChaptersView.swift:264, PageScanView.swift:412, SheetView.swift:109 |
| "Pull down to ... again" | DayReadingCard.swift:56, DecksPanel.swift:63, TerrainPanel.swift:48, LibraryView.swift:1119, Model ArticlesShelf ×2, BookcaseLogic, HabitModel |
| "Open Anki on your Mac ..." | DecksPanel.swift:63, TerrainPanel.swift:48, Model/CardsSitting.swift:279 |
| "Your answers wait on this phone" | Model/CardsSitting.swift:279 to 289 (5 messages), :370, CardsSittingStart.swift:98 |
| "Nothing is sent to Anki" (try-out) | TryoutStart.swift:16, TryoutStart.swift:68, TryoutView.swift:419 |
| How a reading day counts | StreaksView.swift:281 (card) and :976 (editor) |
| A day credited with a line saying what was done | StreaksView.swift:783, :784, :946 |
| "Stand back far enough for the whole bookcase" | BookcaseScanView.swift:197, :231, BookcaseView.swift:271 |
| "No text was found ... filling the frame" | BookFinder.swift:424, PageScanView.swift:492, ScanStationView.swift:382 |
| "... could not be made ready to send" | BookcaseScanView.swift:476, BookcaseView.swift:344, CameraLendingView.swift:270, ScanStationView.swift:484, :524 |
| Name a book from its barcode, its cover or its title | BookFinder.swift:500, HabitsCard.swift:251, LibraryView.swift:309, :817, :819, PaperView.swift:58 |
| Publisher's page count against the last numbered page | BookFinder.swift:255, LibraryView.swift:766 |
| Lending a camera to the phone | SettingsView.swift:294, :305, CameraLendingView.swift:119, ScanAsYouGoView.swift:664 |
| The Exercise ring explained | SettingsView.swift:213, StreaksView.swift:587 and others (10 places in all) |
| "Choose the book first." | HabitsCard.swift:273, :286 |
| "Undo puts it back" | ChaptersView.swift:90, :137, :364, :485, :540 |

One shared sentence per idea (in the word list) and one place in the manual would replace most of these.

## Screens that are well balanced, as models

- [ ] **Visuals** (P-06-sheet-4, row 1, column 10): a title, a one-line grey subtitle per row, no footers. 15 words of explanation
- [ ] **Claude's use** (P-06-sheet-1, row 3, column 7): a table of figures with one grey line at the foot. 29 words at most
- [ ] **Articles and notes** (P-06-sheet-2, row 1, column 6): one footer of one line
- [ ] **Capture** (P-06-sheet-1, row 1, column 8): one grey line under the field and one under the choices. 50 words at most
- [ ] **Captured words, queue** (P-06-sheet-2, row 2, column 5): the rows are the content; explanation only when empty
- [ ] **A try-out card** (P-06-sheet-3, row 2, tryout-first): the card itself has no explanation at all; the colours and buttons carry it

## Questions for Chen

1. Should explanations of how a thing works inside (privacy, API credit, where photographs go) move to one place, such as a "How Gofrado uses Claude" page in the manual, and leave one short line on each screen? **Asked once: this is question 3 of [[Gofrado - the interface a first review and a way of working 28 November 2026|Gofrado: the interface, a first review and a way of working (28 November 2026)]]. Answer there, and leave this one empty.**
   Your answer:
   My suggestion: yes. Keep one line where the user decides (for example "Uses a little API credit"), and the rest in the manual.

2. Should the app use tips shown once (TipKit) for gestures and first-use help (swipe to remove, tap again to unselect, how a sitting works)? **Asked once: the same question 3 of [[Gofrado - the interface a first review and a way of working 28 November 2026|Gofrado: the interface, a first review and a way of working (28 November 2026)]]. The tips themselves are in [[Gofrado - tutorials in the app and online a plan 28 November 2026|Gofrado: tutorials in the app and online, a plan (28 November 2026)]].**
   Your answer:
   My suggestion: yes, as Apple's onboarding guidance says; it removes about a quarter of the words in the top 25.

3. Is a footer under every Settings row wanted, or only where a switch's effect is not plain from its name?
   Your answer:
   My suggestion: only where needed, at most one line, saying what the switch does when on.

4. Can the migration notes go ("when the shelves became your marks alone", "DUO_TOKEN in an older file", "Sources listed here are kept, but they no longer decide the day")? **Goes with question 7 of [[Gofrado - the words on screen 28 November 2026|Gofrado: the words on screen (28 November 2026)]] (texts for the builder leave the user's screens).**
   Your answer:
   My suggestion: yes, now that you are the only user and the migration is done.

5. Should "The service on your Mac is older than this ..." become one shared message with the version in it, shown the same way everywhere? **Asked once: answer it in [[Gofrado - the words on screen 28 November 2026|Gofrado: the words on screen (28 November 2026)]], question 6, and leave this one empty.**
   Your answer:
   My suggestion: yes, one sentence and one place to update the service from.

6. Is the start of Review by senses meant to teach the rules every time, or only the first time?
   Your answer:
   My suggestion: the first time, as tips; after that only the counts and Begin.

7. Should Mac-only help (keyboard shortcuts such as ⌘↩) live in menus rather than in text?
   Your answer:
   My suggestion: yes, the menu shows the shortcut by itself.

8. Is a word count limit per screen useful as a rule for the clean-up, for example no more than 60 words of explanation at once and no block over 25 words?
   Your answer:
   My suggestion: yes, as a check; the script can be run again after each change.

## What I verified and what I did not

- [ ] Verified: every count comes from the script over the source of today; the top blocks of the pictured screens match the pictures
- [ ] Not verified: Model text reached through plain names (`line`, `title`) is partly missed; Mac-only and iPad-only text is counted together with the phone's; the pictures cut off the lower part of long screens, so totals rest on the source alone; the app was not run

## Sources

- Source: `/home/claude/work/ui/Gofrado/Views/`, `/home/claude/work/ui/Gofrado/Model/`, `/home/claude/work/ui/strings.json`
- Pictures: `/home/claude/team/pictures/P-06-sheet-1.jpg` to `P-06-sheet-4.jpg`, `P-05-sheet.jpg`
- Script and data: `/home/claude/work/ui/out/crowding.py`, `crowding.json`, `crowding.tsv`

## The whole ranking

Reading time at 200 words a minute. "Words at once, at most" is an upper bound (see How I measured). "Per row" counts blocks repeated under each row of a list.

| Rank | Screen | View (file) | Words at once, at most | Reading time at once | Words always shown | Blocks at once | Blocks always | Blocks in all states | Words in all states | Longest text (words) | Footers | Small grey | Per row | Picture |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Settings | `SettingsView` (SettingsView.swift) | 673 | 3 min 22 s | 129 | 27 | 6 | 31 | 703 | 98 | 12 | 17 | 0 | P-06-sheet-2, row 2, col 9 (settings) |
| 2 | When notices are said | `NoticeSettingsView` (NoticeSettingsView.swift) | 372 | 1 min 52 s | 170 | 20 | 8 | 21 | 411 | 42 | 10 | 14 | 1 | P-06-sheet-2, row 1, col 8 (notice-settings) |
| 3 | Progress tab (Streaks, Decks, Terrain, Words) | `StreaksView` (StreaksView.swift) | 351 | 1 min 45 s | 0 | 22 | 0 | 39 | 571 | 53 | 0 | 27 | 2 | P-06-sheet-3 row 1 cols 5-6 (streaks, terrain); P-06-sheet-4 row 2 col 1 (words); P-06-sheet-1 row 3 col 8 (decks) |
| 4 | Scan with Claude (scan as you go) | `ScanAsYouGoView` (ScanAsYouGoView.swift) | 335 | 1 min 40 s | 27 | 19 | 2 | 25 | 379 | 73 | 0 | 8 | 0 | not pictured |
| 5 | Review by senses: start and sitting | `CardsSittingStartView` (CardsReview/CardsSittingStart.swift) | 321 | 1 min 36 s | 0 | 30 | 0 | 32 | 334 | 26 | 0 | 17 | 3 | P-06-sheet-1 row 2 cols 7-10 and row 3 cols 1-2 (cards-start-*) |
| 6 | A book's page | `BookHubView` (LibraryView.swift) | 310 | 1 min 33 s | 58 | 17 | 3 | 17 | 310 | 38 | 7 | 10 | 0 | P-06-sheet-1 row 1 cols 1-6 (book-*) |
| 7 | Batch note (words from a reading note) | `BatchNoteView` (BatchNoteView.swift) | 301 | 1 min 30 s | 133 | 16 | 3 | 30 | 457 | 118 | 2 | 11 | 2 | not pictured |
| 8 | Today tab | `TodayView` (TodayView.swift) | 271 | 1 min 21 s | 0 | 29 | 0 | 29 | 247 | 22 | 0 | 22 | 0 | P-06-sheet-3 row 1 col 7 (today); P-06-sheet-2 row 2 col 6 (reading) |
| 9 | Chapters of a book | `ChaptersView` (ChaptersView.swift) | 270 | 1 min 21 s | 235 | 11 | 7 | 21 | 388 | 75 | 2 | 3 | 0 | not pictured |
| 10 | Scan pages (photographs) | `PageScanView` (PageScanView.swift) | 264 | 1 min 19 s | 137 | 14 | 7 | 21 | 332 | 80 | 3 | 7 | 0 | not pictured |
| 11 | Scan station (Mac camera) | `ScanStationView` (ScanStationView.swift) | 256 | 1 min 17 s | 134 | 17 | 9 | 27 | 368 | 70 | 5 | 9 | 0 | not pictured |
| 12 | Add a book (cover, barcode, ISBN) | `BookFinder` (BookFinder.swift) | 247 | 1 min 14 s | 163 | 11 | 6 | 18 | 307 | 59 | 3 | 5 | 1 | not pictured |
| 13 | Record in the knowledge base | `FinishView` (FinishView.swift) | 244 | 1 min 13 s | 120 | 13 | 5 | 15 | 260 | 38 | 3 | 7 | 0 | P-06-sheet-2 row 2 cols 7-8 (record-working, record) |
| 14 | A character (person in a book) | `CharacterEditor` (CharactersView.swift) | 238 | 1 min 11 s | 99 | 16 | 6 | 17 | 247 | 56 | 8 | 11 | 2 | not pictured |
| 15 | Read tab (Passage and Library) | `ReadTabRoot` (ReadTab.swift) | 237 | 1 min 11 s | 0 | 21 | 0 | 47 | 546 | 35 | 5 | 22 | 4 | P-06-sheet-2 row 1 cols 1-4, 7 (library-*); row 2 cols 1-4 (passage-*) |
| 16 | A paper book's scanned pages | `PaperView` (PaperView.swift) | 234 | 1 min 10 s | 180 | 9 | 6 | 9 | 234 | 70 | 5 | 8 | 1 | not pictured |
| 17 | Make cards | `CardsView` (CardsView.swift) | 229 | 1 min 9 s | 107 | 13 | 4 | 13 | 229 | 48 | 4 | 7 | 0 | P-06-sheet-1 row 3 col 6 (cards) |
| 18 | Answering by senses (try-out) | `TryoutView` (CardsReview/TryoutView.swift) | 213 | 1 min 4 s | 12 | 22 | 1 | 24 | 226 | 26 | 0 | 13 | 3 | P-06-sheet-3 rows 1-3; P-06-sheet-4 row 1 (tryout-*) |
| 19 | Edit a streak | `StreakEditor` (StreaksView.swift) | 176 | 53 s | 0 | 7 | 0 | 7 | 176 | 73 | 4 | 4 | 0 | not pictured |
| 20 | Source of a passage | `SourceEditor` (SourceEditor.swift) | 163 | 49 s | 7 | 13 | 1 | 13 | 163 | 29 | 5 | 6 | 2 | P-06-sheet-2 row 3; P-06-sheet-3 row 1 cols 1-3 (source-*) |
| 21 | Scan a bookcase | `BookcaseScanView` (Bookcases/BookcaseScanView.swift) | 161 | 48 s | 49 | 12 | 2 | 14 | 180 | 34 | 5 | 10 | 0 | not pictured |
| 22 | Lend this camera (Mac/iPad) | `CameraLendingView` (CameraLendingView.swift) | 150 | 45 s | 136 | 3 | 2 | 9 | 200 | 128 | 0 | 1 | 0 | not pictured |
| 23 | Reading record | `ReadingRecordEditor` (HabitsCard.swift) | 140 | 42 s | 140 | 4 | 4 | 4 | 140 | 51 | 3 | 4 | 0 | not pictured |
| 24 | A streak's day | `DayDetail` (StreaksView.swift) | 108 | 32 s | 0 | 7 | 0 | 7 | 108 | 27 | 5 | 7 | 0 | P-06-sheet-3 row 1 col 4 (streak-day) |
| 25 | Notices | `NoticesView` (NoticesView.swift) | 103 | 31 s | 43 | 6 | 1 | 6 | 103 | 43 | 3 | 6 | 0 | P-06-sheet-2 row 1 col 9 (notices) |
| 26 | A kept page | `KeptPageEditor` (PaperView.swift) | 101 | 30 s | 63 | 6 | 3 | 10 | 132 | 35 | 2 | 2 | 0 | not pictured |
| 27 | Page range | `PageRangeView` (PageRangeView.swift) | 101 | 30 s | 19 | 7 | 1 | 7 | 101 | 31 | 0 | 6 | 0 | not pictured |
| 28 | A shelf item | `ShelfItemSheet` (Bookcases/ShelfView.swift) | 96 | 29 s | 0 | 7 | 0 | 7 | 96 | 28 | 3 | 5 | 0 | not pictured |
| 29 | A shelf by a rule | `RuleShelfForm` (Bookcases/RuleShelfForm.swift) | 93 | 28 s | 29 | 11 | 4 | 13 | 117 | 16 | 5 | 9 | 0 | (rule-form: not on the P-06 sheets) |
| 30 | The day's reading plan | `ReadingPlanSheet` (DayReadingCard.swift) | 85 | 26 s | 63 | 6 | 5 | 6 | 85 | 23 | 3 | 5 | 0 | not pictured |
| 31 | Tick sheet | `SheetView` (SheetView.swift) | 83 | 25 s | 25 | 6 | 2 | 8 | 97 | 25 | 1 | 2 | 0 | not pictured |
| 32 | Read side pane (open phone) | `ReadSidePane` (ReadView.swift) | 74 | 22 s | 0 | 6 | 0 | 20 | 252 | 59 | 1 | 11 | 2 | not pictured |
| 33 | Captured words (queue) | `QueueView` (QueueView.swift) | 71 | 21 s | 0 | 3 | 0 | 3 | 71 | 59 | 1 | 2 | 0 | P-06-sheet-2 row 2 col 5 (queue) |
| 34 | Choose a PDF | `PDFChooser` (BatchNoteView.swift) | 69 | 21 s | 62 | 3 | 2 | 3 | 69 | 58 | 1 | 3 | 1 | not pictured |
| 35 | Move pages | `MovePagesView` (PaperView.swift) | 67 | 20 s | 0 | 5 | 0 | 5 | 67 | 37 | 2 | 4 | 0 | not pictured |
| 36 | A bookcase | `BookcaseView` (Bookcases/BookcaseView.swift) | 61 | 18 s | 23 | 5 | 1 | 5 | 61 | 23 | 2 | 3 | 0 | P-06-sheet-1 row 1 col 7 (bookcase) |
| 37 | Reading shelf | `ReadingShelfView` (Bookcases/ReadingShelvesView.swift) | 61 | 18 s | 0 | 7 | 0 | 7 | 61 | 17 | 2 | 7 | 0 | not pictured |
| 38 | The day's closeout | `CloseoutSheet` (DayParts.swift) | 58 | 17 s | 27 | 3 | 2 | 3 | 58 | 31 | 3 | 3 | 0 | not pictured |
| 39 | Bookcase, whole | `BookcaseWholeView` (Bookcases/BookcaseView.swift) | 58 | 17 s | 11 | 5 | 1 | 5 | 58 | 20 | 2 | 4 | 0 | not pictured |
| 40 | E-book stretches | `EbookBarView` (EbookBarView.swift) | 56 | 17 s | 39 | 3 | 2 | 3 | 56 | 20 | 0 | 1 | 0 | not pictured |
| 41 | Shelf as a list | `FrontShelfList` (Bookcases/FrontShelfList.swift) | 55 | 16 s | 0 | 7 | 0 | 8 | 61 | 12 | 0 | 5 | 2 | P-06-sheet-1 row 3 col 9 (library-as-list) |
| 42 | Section editor | `SectionEditor` (SectionEditor.swift) | 54 | 16 s | 38 | 3 | 2 | 3 | 54 | 19 | 2 | 2 | 0 | not pictured |
| 43 | Try-out start | `TryoutStartView` (CardsReview/TryoutStart.swift) | 54 | 16 s | 0 | 3 | 0 | 3 | 54 | 29 | 0 | 2 | 0 | P-06-sheet-4 row 1 col 1 (tryout-start) |
| 44 | Characters | `CharactersView` (CharactersView.swift) | 52 | 16 s | 0 | 3 | 0 | 3 | 52 | 26 | 2 | 2 | 0 | not pictured |
| 45 | Capture tab | `CaptureView` (CaptureView.swift) | 50 | 15 s | 17 | 4 | 1 | 5 | 57 | 17 | 0 | 3 | 0 | P-06-sheet-1 row 1 col 8 (capture) |
| 46 | A shelf | `ShelfView` (Bookcases/ShelfView.swift) | 48 | 14 s | 22 | 5 | 1 | 5 | 48 | 22 | 1 | 4 | 0 | not pictured |
| 47 | A piece's line | `PieceLineSheet` (DayReadingCard.swift) | 45 | 14 s | 45 | 4 | 4 | 4 | 45 | 23 | 2 | 3 | 0 | not pictured |
| 48 | Correct the author or length | `BookDetailsEditor` (LibraryView.swift) | 41 | 12 s | 31 | 2 | 1 | 2 | 41 | 31 | 1 | 1 | 0 | not pictured |
| 49 | Finished day | `FinishedDaySheet` (FinishedDaySheet.swift) | 41 | 12 s | 21 | 3 | 1 | 3 | 41 | 21 | 1 | 2 | 0 | not pictured |
| 50 | A notice topic | `NoticeTopicView` (NoticeSettingsView.swift) | 35 | 10 s | 17 | 4 | 2 | 4 | 35 | 13 | 3 | 4 | 0 | not pictured |
| 51 | Anki review | `AnkiReviewView` (AnkiView.swift) | 31 | 9 s | 12 | 5 | 2 | 6 | 37 | 7 | 0 | 1 | 0 | not pictured |
| 52 | Claude's use | `ClaudeUseView` (ClaudeUseView.swift) | 29 | 9 s | 0 | 2 | 0 | 2 | 29 | 18 | 0 | 0 | 0 | P-06-sheet-1 row 3 col 7 (claude-use) |
| 53 | Bookcase layout | `LayoutEditor` (Bookcases/BookcaseView.swift) | 27 | 8 s | 27 | 1 | 1 | 1 | 27 | 27 | 1 | 1 | 0 | not pictured |
| 54 | Articles and notes | `LibraryNotesView` (LibraryView.swift) | 24 | 7 s | 0 | 3 | 0 | 3 | 24 | 12 | 1 | 3 | 0 | P-06-sheet-2 row 1 col 6 (library-notes) |
| 55 | Edit a capture | `CaptureEditor` (QueueView.swift) | 23 | 7 s | 23 | 1 | 1 | 1 | 23 | 23 | 1 | 1 | 0 | not pictured |
| 56 | Vocabulary test | `VocabTestView` (VocabularyPanel.swift) | 23 | 7 s | 0 | 3 | 0 | 3 | 23 | 9 | 0 | 1 | 0 | not pictured |
| 57 | A journal (articles) | `JournalView` (Bookcases/ArticlesViews.swift) | 21 | 6 s | 0 | 1 | 0 | 2 | 31 | 21 | 0 | 1 | 0 | not pictured |
| 58 | Chosen shelf books | `ChosenShelfBooks` (Bookcases/ChosenShelfBooks.swift) | 17 | 5 s | 0 | 2 | 0 | 2 | 17 | 11 | 0 | 2 | 0 | not pictured |
| 59 | Page photograph | `PagePhotoView` (PagePhotoView.swift) | 16 | 5 s | 0 | 2 | 0 | 2 | 16 | 9 | 0 | 0 | 0 | not pictured |
| 60 | Visuals tab | `VisualsView` (VisualsView.swift) | 15 | 4 s | 0 | 2 | 0 | 2 | 15 | 11 | 0 | 1 | 0 | P-06-sheet-4 row 1 col 10 (visuals) |
| 61 | Imagined colours | `ImaginedColours` (Bookcases/LibraryFront.swift) | 10 | 3 s | 10 | 1 | 1 | 1 | 10 | 10 | 1 | 1 | 0 | not pictured |
| 62 | Visuals row | `VisualRow` (VisualsView.swift) | 4 | 1 s | 0 | 1 | 0 | 1 | 4 | 4 | 0 | 1 | 0 | not pictured |
| 63 | A visual page | `VisualPageView` (VisualPage.swift) | 0 | 0 s | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | not pictured |
| 64 | Tick sheet, printed | `SheetPrintView` (SheetView.swift) | 0 | 0 s | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | not pictured |
| 65 | Book source picker | `BookSourcePicker` (SourcePickers.swift) | 0 | 0 s | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | not pictured |
| 66 | Library warnings | `LibraryWarningsView` (LibraryView.swift) | 0 | 0 s | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | not pictured |
| 67 | Library search | `LibrarySearchField` (LibraryView.swift) | 0 | 0 s | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | not pictured |
| 68 | Change an article | `ChangeArticleSheet` (Bookcases/ArticlesViews.swift) | 0 | 0 s | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | not pictured |
| 69 | Articles list | `ArticlesListView` (Bookcases/ArticlesViews.swift) | 0 | 0 s | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | not pictured |
| 70 | Add an article | `AddArticleSheet` (Bookcases/ArticlesViews.swift) | 0 | 0 s | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | not pictured |
| 71 | Bookcase drawing | `CaseFigure` (Bookcases/BookcaseDrawing.swift) | 0 | 0 s | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | not pictured |
| 72 | Shelf picture | `ShelfPictureView` (Bookcases/BookcaseDrawing.swift) | 0 | 0 s | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | not pictured |
| 73 | Tab frame | `ContentView` (ContentView.swift) | 0 | 0 s | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | not pictured |
