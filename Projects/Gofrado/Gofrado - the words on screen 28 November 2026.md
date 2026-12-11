# Gofrado: the words on screen (28 November 2026)
#gofrado/interface

**The chat that reads this note is the lead's: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw**

From the lead's helper, 28 November 2026, 19:09, for Chen's word of 18:47 to 18:52.

Your ask: "go through all the text parts that [the user] can see, and guess if they are easy enough to understand, or if the wording can be improved." These are proposals only. No word in the app has changed. The full work is also in `/home/claude/work/ui/out/words.md`. The long table of proposals (part 3) is last.

## How this was done

- [x] **Read every line** of `strings-by-file.txt` (3,410 lines, 2,886 distinct strings), and the Swift code wherever I needed to know when a text shows
- [x] **Left out:** `Debug/`, link paths (`v1/...`), date formats, regular expressions, colour names in code, the halves' measures, and accessibility identifiers. About 2,620 lines remain that a person may see
- [x] **Counted with grep:** case-insensitive, whole words, on one line per string occurrence in `strings-by-file.txt` (file headers and `v1/` lines removed). A count is "strings that contain the word", not every use of it. Counts of patterns came from small Python scripts with regular expressions, named in each row
- [x] **Read the lead's first note** in Bear, so as not to repeat it
- [ ] **Not done:** the texts the service on the Mac sends back (most errors show the Mac's own words via `\(message)` or `\(error.localizedDescription)`). Those are not in the strings file. Also not seen: how long a text looks on the phone, since I judged from code, not from pictures
- [ ] **Judged by reading, not tested on people.** "A new user would not know this" is my guess as a careful reader, not a finding from a test

## The five things that matter most

- [ ] **One name for each thing.** Eleven things have two to five names each today. The worst: an image is a photograph, picture, photo or scan (about 280 strings between them); the Mac is "your Mac", "the Mac", "the service on your Mac", "the Mac service", "the vocabulary server" and "duo-service"
- [ ] **Errors that only say what broke.** Of the 181 error rows in part 3, 73 give no next step. Thirteen tell the user a version number ("needs version 0.20.0 or later"); none says how to update
- [ ] **Explanations of the machinery where a user wants an instruction.** 116 texts of 20 words or more contain no instruction at all. They say what the app does inside ("goes through your Mac to Claude and is not kept there") rather than what to do
- [ ] **Words no newcomer can know:** knowledge base (33), token, Tailscale, GOFRADO_TOKEN, API credit, FSRS, frequency band, word family, plan hub, check in, push, front matter, and "said" for a notification (24)
- [ ] **Passive sentences with no one acting** (206 strings), and **40 sentences over 25 words**, the longest over 90. They make the app read like a careful legal note: exact, but slow

---

## 1. The word list

**How the counts were made:** `grep -ciE '<pattern>'` on the visible lines of `strings-by-file.txt` (headers and `v1/` paths removed, Debug excluded). Patterns are whole-word, with plurals and verb forms (`\bphotograph(s|ed|ing)?\b`). A count is the number of strings holding the word.

### Things with two or more names

| Thing | Keep | Retire | Counts today | Why |
|---|---|---|---|---|
| An image the camera takes | **photo** (verb: take a photo) | photograph (136), picture (57) | photo 34 | Shortest, and the word iOS uses (Photos, Camera's Photo mode). Easier for a learner. "Picture" stays only for a picture on an Anki card |
| A page turned into text and saved | **page** ("scanned page") | scan as a noun for a page | scan 51, page 320 | "Scan" stays as the button verb (Scan the cover) and for files a scanner makes (the Scans folder) |
| The computer the app talks to | **your Mac** | the Mac (51), the Mac's (21), the service on your Mac (21), the Mac service, the vocabulary server (3), duo-service | your Mac 124 | One owner, one name. When the program on the Mac is meant (updates), say **Gofrado on your Mac**. On the Mac's own screen, **this Mac** |
| Put away for later | **saved** | kept (79), keeps (51), stored (0) | saved 33 | "Save" is the button already. "Kept" and "keep" read as a choice, and are also the scan-review buttons. Keep "Keep" only where it is the opposite of "Leave out", or drop both for Save / Leave out |
| Words sent into the word store | **add to your word bank** (see question 2) | record (53, in this sense about 30), recorded in the knowledge base | knowledge base 33 | "Record" also means a reading record and a voice recording. A newcomer does not know what a knowledge base is |
| Pages read on a day | **reading log**, verb **log** | reading record (6), record | log 2 | "Log these pages" is already on the Streaks page |
| A message from the Mac | **notification** | notice (21), notify (6) | notification 17 | Apple's word, and the one the user sees in Settings. Two words make the user think there are two things |
| Messages gathered and sent at set times | **summary** (Scheduled summary) | digest (16) | | iOS calls the same idea "Scheduled Summary" |
| Sending a notification | **sent**, **shown** | said (24 strings in the notice pages) | | "Said" suggests sound. It confuses a learner most of all |
| A run through due cards | **review** | sitting (11), session (1), batch (4) | review 24 | Anki's own word; the user knows it from Anki |
| What the Read tab holds | **passage** | text (as a noun for it) | passage 28 | Clear, already common |
| Something from a newspaper or journal | **article** | piece (13), "the day's pieces" | article 38 | One thing, one name. "The day's articles" |
| A newspaper or journal | **publication** | paper (22) | publication 1 | "Paper" also means a paper book ("From paper"). Two meanings on the same tab |
| One meaning of a word | **meaning** (see question 3) | sense (36), gloss (1) | meaning 4 | "Sense" is a dictionary-maker's word. "Review by meanings" is plainer. Your call: "senses" is at the heart of the design |
| A flashcard | **card** | | card 106 | Fine as it is |
| Something written in Bear or by the user | **note**, always with what kind: daily note, your note on a page | "the note" for the reading list of pages and words | note 65 | "Note" names six things: Bear's daily note, the week's note, a page's note, a timetable block's note, a character's note, and the list of pages and words. Name the last one **reading notes** |
| All of the user's books | **library** | | library 19 | Fine |
| A real piece of furniture photographed | **bookcase** | | bookcase 55 | Fine |
| A row in a bookcase, or a list drawn as one | **shelf** | Imagined shelves (1) | shelf 131 | Keep. Where both kinds are on one screen, say "bookcase shelf" |
| Taking a word from a passage | **capture** | collect (0), "Mark words" for finding new words | capture 77 | Already the main word. "Mark" means four things (finished, read pages, tryout marks, highlight) |
| Checking an item on paper or on the timetable | **tick** | | tick 42 | Fine. "Select" stays for the queue's checkmarks, as iOS does |
| Days in a row | **streak** | run (12, "No run at the moment", "best run") | streak 22 | "Run" also means a Make cards run |
| Apple's Exercise ring and its goal | **ring**, **goal** | | ring 11, goal 6 | Apple's words. Keep |
| Taking something out | **Remove** (from a list or shelf), **Delete** (gone for good) | take away, take off, take out (15), discard (1), clear (for a list) | remove 36, delete 3 | iOS uses Remove and Delete this way. "Take it off the shelf" and "Take this book off the shelf" do different things today (see part 3) |
| Putting a streak aside | **Archive**, **Restore** | retire (5), bring back | | "Retire" in this sense is rare English |
| The waiting list of captured words | **Captured words** (its title already) | queue (11) | | One name for one screen |
| Telling the Mac you are there | **contacts your Mac** | checks in, checked in (16) | | "Check in" is hotel and airport English |
| For the next day | **for tomorrow** | carry-over, carried (8) | | Plainer |
| Writing up the day at its end | **End the day** (see question 5) | close out, closeout (8) | | A phrasal noun a learner will not know |
| A span read in an e-book | **part** | stretch (11) | part 23 | The page grid already says "parts" |
| What Claude made of a photo | **what Claude read** | Claude's reading (10), second look, look closer, look again | | Four names for asking Claude to read a photo |
| Things to read on a day | **today's reading** | the day's reading | | Small, but both appear on Today |

### Words a new user will not know at all

| Word | Where | Count | What to do |
|---|---|---|---|
| knowledge base | Read, Finish, Cards, Library | 33 | **Replace** with "word bank" (question 2), and **explain once** on first use |
| token, access token, GOFRADO_TOKEN, DUO_TOKEN, env file | Settings | 8 | **Move to the manual.** On screen: "Pairing code" and a link to the manual's set-up page |
| "tailscale serve status", Tailscale | Settings, speed test | 2 | **Move to the manual** |
| GOFRADO_SCANS_DIR, GOFRADO_VISUALS_DIR, "the language folder's books/pdfs", "a JSON file in this folder" | Scans, Visuals, PDFs, Notices | 5 | **Move to the manual.** On screen: "Your Mac has no scans folder. See Set-up in the manual" |
| version 0.14.0 to 0.41.0 | 13 error texts | 13 | **Replace** with "Gofrado on your Mac needs an update" and keep the number in small type |
| service, server, duo-service, vocabulary server | errors | 24 | **Replace** with "Gofrado on your Mac" |
| API credit, API, content filter | Claude actions | 7 | **Replace** with "This uses Claude, which costs a little" (question 9) |
| authoring spec | Make cards | 1 | **Move to the manual** |
| FSRS, Stability, Recall, Difficulty, Interval | Terrain | 5 | **Explain once** (the four lines exist: keep them, drop "as FSRS reckons it") |
| word family, frequency band, band 6 and rarer | Read, Vocabulary, Terrain | 24 | **Explain once**, the first time the menu opens: "Band 1 holds the commonest 1,000 word families; band 25 the rarest" |
| plan hub, hub | Capture, Streaks | 11 | **Explain once**, or replace with "project note" (question 11) |
| push, "has never given your Mac a token for push", identifier | Notification settings | 4 | **Replace** with plain words; detail to the manual |
| check in | Notifications | 16 | **Replace**: "contacts your Mac" |
| headword, occurrence, derived form | Finish | 3 | **Replace**: "dictionary form", "example" |
| front matter | Chapters, page grid | 6 | **Explain once**: "the opening pages, numbered i, ii, iii" |
| spine | Bookcases | 15 | **Keep, explain once**: "the edge with the title on it" |
| running head | Scanning | 2 | **Replace**: "the line at the top of the page" |
| Terrain, Visuals | tab and page names | 8 | **Explain once** in the page's empty state; question 12 |
| Scan station, desk rig, CZUR, hand button, foot pedal | Mac lending | 4 | **Move to the manual** (they describe your set-up) |
| Command and Return, ⌘↩ | Mac screens | 3 | **Keep**, written as the symbols the Mac menu uses |
| localizedDescription, "(code 404)" | many errors | about 20 | **Keep the system's text, but after a plain sentence** that says what to do |
| Young, Mature, Suspended, Again, Hard, Good, Easy | Anki pages | 8 | **Keep**: they are Anki's, and the user will meet them in Anki |

---

## 2. Patterns that make the text hard

Counts are from regular expressions over the visible strings (method in each row). A count says "strings that match"; not every match is a fault.

| Pattern | Count | Three examples | The rule that fixes it |
|---|---|---|---|
| **A passive with nobody acting** (`is/are/was/be + said/kept/read/taken/given/...`) | 206 strings; 12 use "said" for notifications | NoticeSettingsView.swift:164 "Topics set to the digests are gathered and said together at these times."; ArticleSearch.swift:94 "Your saved articles could not be had from the Mac."; StreaksView.swift:784 "A day already past is credited only with a line saying what was done." | Name who acts: you, your Mac, Claude, the phone. "Your Mac sends these together at these times." |
| **Explains how the app works where the user needs to know what to do** (20+ words, no instruction verb at the start of any sentence) | 116 strings | ChaptersView.swift:137 "Claude reads them all at once, with the chapters already listed..."; CardsView.swift:53 "On your Mac, Claude writes each card by your authoring spec..."; ClaudeUse.swift:56 "The Mac keeps a count and a cost for each call to Claude, and no text..." | Start with what the user can do or will get. One line on screen; the how goes to the manual |
| **An error with no next step** (the [Error] rows of part 3, read one by one for a next step) | 73 of 181 error rows in part 3 | LiveCamera.swift:113 "The camera's picture could not be used."; ServiceClient.swift:266 "The service on your Mac isn't running."; VocabularyPanel.swift:43 "Your Mac could not work it out." | Every error says what happened in a few words, then the one thing to do: "Try again", "Open Gofrado on your Mac", "Check Settings" |
| **A button whose label is not a verb** (`Button("...")` labels and button `Label`s, first word not a verb) | 18 of 166 `Button("…")` labels; about 25 more among button `Label`s | ReadingShelvesView.swift:84 "Finished" (a swipe action); ReadView.swift:41 "New"; ShelfView.swift:367 "It is not a book" | A button starts with a verb: "Mark finished", "New passage", "Mark as not a book". Answers to a question ("Yes, that one") are fine |
| **A setting whose line does not say what happens when it is on** (24 toggles read one by one) | 8 of 24 | SettingsView.swift:218 "Follow the fold" (the line says how iOS divides the page); TryoutView.swift:421 "Hide senses until their turn" (no line); LibraryView.swift:834 "Off its shelf while I read it" (no line; "shadow" elsewhere) | The footer's first words: "When on, ..." |
| **Chains held by colons and semicolons** (2 or more `:`/`;` in one string, or any `;`) | 24 strings with 2+; 31 with a semicolon | CardsTryout.swift:571 "Every sense counts as known: tap the ones you missed, then send with the right half or Good (Hard or Easy for the rest; Again for all missed)."; SettingsView.swift:190; ChaptersView.swift:236 | One idea per sentence. A colon only before a list or an example. No semicolons |
| **Double negatives** (two of not/no/never/nothing/none/cannot/without in one sentence) | 27 strings | PageScanView.swift:81 "Pages not kept are not saved anywhere."; EveryBook.swift:29 "1 spine not read yet, so not listed."; ScanAsYouGoView.swift:1006 "The phone found no text in it, so its pages are not kept." | Say it positively: "Only ticked pages are saved." |
| **A text that names something the screen does not show** (read by hand) | 14 found | CardsSitting.swift:50 "a choice in the cog" (the cog is not on that screen and is not called a cog anywhere); RuleShelves.swift:233 "from + → A shelf by a rule → Being read"; NoticeSettingsView.swift:125 "when the Check Gofrado notices action runs" (an action in Shortcuts) | Link to the place, as Apple advises, or name it exactly as it is labelled. Never "the cog", "the pencil", "the circle" |
| **Sentences over 25 words** (split at `. ! ?`) | 40 sentences in 39 strings | CameraLendingView.swift:119 (148 words in all); SettingsView.swift:190 "When the phone is unsure of a page's number or text, Gofrado offers to send the photographs in doubt to Claude, and before words are recorded Claude reads each one's sentence..."; StreaksView.swift:946 | Under 20 words a sentence; under 3 sentences on a screen |
| **Old or rare English** (read by hand: "could not be had", "a slip can be put right", "so", "afresh", "mends", "leave to read") | about 20 | ArticlesShelf.swift:332 "so that a slip can be put right there"; HabitModel.swift:178 "refused leave to read Activity"; CameraLending.swift:204 "often mends that" | Everyday words: "could not be loaded", "so you can undo a mistake", "fixes it" |
| **Costs in the text** (cents, $, API credit) | 14 | BookcaseScanView.swift:174 "A shelf costs about 25 to 35 cents."; CardsView.swift:53 "It uses a little of your API credit."; ScanAsYouGoView.swift:420 | One symbol for "uses Claude", with cost on Claude's use page only (question 9) |
| **Developer texts on the user's screen** (read by hand) | 6 | ExerciseRing.swift:41 and :127 (Xcode steps); SettingsView.swift:219 "Show the halves' measures"; SettingsView.swift:101 (MB sent, the Mac's log) | Move to the log or behind a hidden developer switch |

---

## 4. What is good and should stay

The app has a voice: calm, exact, polite, and honest about what it cannot do. A clean-up should shorten it, not flatten it into "Oops! Something went wrong".

- **It says what it does with your data, plainly.** "The photograph is read on this phone. Only its text is sent to your Mac." (ReadView.swift:392). Keep this kind of line, once, where the photo is taken
- **Short, human labels.** "What's on your mind?", "Nothing captured yet", "Word of the day", "Show the answer", "I know it" / "I don't", "Back one", "Another twenty", "Looks right: photograph the shelves", "It is a book after all"
- **Errors that already give the next step.** "No text was found. Try again with the cover filling the frame." (BookFinder.swift:424). "Anki is not open on your Mac. Open it before making cards." (CardsView.swift:240). These are the model for the rest
- **Empty pages that say what will come.** "Words you capture from a passage wait here." (QueueView.swift:30). "None yet. Three days running of any streak earns one." (StreaksView.swift:627)
- **Honesty about doubt.** "Read from the photograph of its shelf, not quite sure." "What it writes ... can be wrong: read it before saving." Keep this candour; shorten the sentences around it
- **Respect for the reader's book.** The characters note "cannot give away what comes later". That is a promise worth one line on screen
- **No exclamation marks, no hype, no "Oops".** I found none. Keep it so
- **British spelling throughout** (colour, centre, catalogue). Keep

---

## 5. Questions for Chen

**Synchronised by the lead, 29 November, 00:17.** Four questions asked in other notes have their one home here, and those notes link to this one: the word pairs (questions 1 to 5 and 8; the manual's question 11 points here), one message for an out-of-date Mac (question 6; the crowded-screens note's question 5), texts for the builder leaving the user's screens (question 7; the audit's question 2 and the crowded-screens note's question 4), and how Claude's cost shows (question 9; the manual's question 16 follows from it). The evening's index is [[Gofrado - where to start at 23 -00 28 November 2026|Gofrado: where to start at 23:00 (28 November 2026)]].

1. **Photo or photograph?** "Photograph" is your word today (136). "Photo" is shorter and is what iOS says. My suggestion: photo, everywhere, as noun and in "take a photo".

   Your answer: As suggested.

   **Lead's reply, 29 November, 02:13:** Photo, everywhere. "Picture" stays only for a picture on an Anki card. Piece W-02.

2. **What should the knowledge base be called on screen?** It holds your words and their sentences. My suggestion: "word bank", with "Add to word bank" for the Record button. Other options: "your words", "word store". Not "collection" (Anki uses it for something else).

   Your answer: As suggested.

   **Lead's reply, 29 November, 02:13:** "Word bank", and the Record button becomes "Add to word bank". In the code and the manual it stays the knowledge base. Piece W-04.

3. **"Senses" or "meanings"?** "Review by senses" is central, and "sense" is the right dictionary term. A learner knows "meaning". My suggestion: "meanings" on screen ("Review by meanings"), "sense" in the manual and the code.

   Your answer: As suggested.

   **Lead's reply, 29 November, 02:13:** "Meanings" on screen ("Review by meanings"), "sense" in the manual and the code. Piece W-04, built after tonight's cards pieces, which still say "senses".

4. **Notices become notifications, and digests become summaries?** My suggestion: yes, both, and "said" becomes "sent" everywhere. The Notices page would be titled "Notifications".

   Your answer: As suggested.

   **Lead's reply, 29 November, 02:13:** Notifications, summaries, and "sent" for "said". The page's title becomes "Notifications". Piece W-03.

5. **"Close out the day" becomes "End the day"?** My suggestion: yes; the sheet's title "End the day", the streak "Daily review" unchanged.

   Your answer: As suggested.

   **Lead's reply, 29 November, 02:13:** "End the day". Piece W-05.

6. **One message for an out-of-date Mac?** Thirteen texts say "The service on your Mac is older than this page, which needs version 0.x". My suggestion: one shared text, "Gofrado on your Mac needs an update for this. Update it, then pull down to try again.", with the version in small type below.

   Your answer: As suggested.

   **Lead's reply, 29 November, 02:13:** One shared text for all thirteen, the version in small type under it. Piece W-05.

7. **May developer-only texts leave the user's screens?** The HealthKit and Xcode instructions, "Show the halves' measures", the speed test's MB figures, Tailscale, GOFRADO_TOKEN. My suggestion: into the log or a hidden developer section, and the set-up steps into the manual.

   Your answer: As suggested.

   **Lead's reply, 29 November, 02:13:** They leave the user's screens for a section named "Developer", the last row of Settings, shown only when a switch there is on (off by default). The set-up steps go into the manual's draft. Piece W-06.

8. **"Retire" a streak becomes "Archive"?** My suggestion: Archive and Restore, as iOS Mail does.

   Your answer: As suggested.

   **Lead's reply, 29 November, 02:13:** Archive and Restore. Piece W-05.

9. **How should Claude's cost show?** Today: "about 25 to 35 cents", "a little of your API credit", "$0.12" in several places. For a public release, users may not have API credit at all. My suggestion: a small Claude symbol on every button that uses Claude, costs only on the Claude's use page. This touches pricing for others later: a question for an accountant if you charge for it.

   Your answer: As suggested.

   **Lead's reply, 29 November, 02:13:** A small Claude symbol on each button that uses Claude, and the costs only on the Claude's use page. Piece W-07. The pricing question stays noted for an accountant, for the day others use the app.

10. **Rows where I could not be sure of the meaning from the code.** Please check these before any change: BookcasesModel.swift:302 ("keep the cases moved"), ScanStationView.swift:215 ("a key for each picture"), LibraryView.swift:946 ("Take this book off the shelf" seems to remove the book from the library, not from a shelf), CardsSitting.swift:379 ("kept on your Mac so"), BookcaseLogic.swift:952 ("which keeps its shadow"). My suggestion: confirm each in a word, and I will fix the proposals.

    Your answer: As suggested.

    **Lead's reply, 29 November, 02:13:** You left the checking to me, so I read the five in the code. Each goes into W-05 as below unless you correct one here.

    - **"keep the cases moved":** your Mac is too old to save the new order of the bookcases after you move one. Proposal: "Gofrado on your Mac needs an update to save the new order of your bookcases."
    - **"a key for each picture":** with the switch on, one key press takes the photo and saves the page. Proposal: "A page that comes with its printed number is saved at once: one key press a page."
    - **"Take this book off the shelf":** it removes a book added by mistake from the library's list. Its pages, chapters and notes are left. Proposal: "Remove this book from the library".
    - **"kept on your Mac so":** your Mac has a record of each answer Anki refused. Proposal: "2 were refused by Anki. Your Mac has a record of each."
    - **"which keeps its shadow":** a book being read is off its shelf, and an outline marks its place. Proposal: "It is off its shelf while you read it. An outline marks its place."

11. **"Plan hub": keep, explain, or rename?** It is a Bear structure of yours; a new user will not have one. My suggestion: "project note" on screen, and the Capture choices offered only when the Mac has any.

    Your answer: As suggested.

    **Lead's reply, 29 November, 02:13:** "Project note" on screen, and the Capture choices shown only when your Mac has any. Piece W-05.

12. **Tab and page names "Terrain" and "Visuals".** Neither says what is inside. My suggestion: "Card map" for Terrain and "Claude pages" for Visuals, or keep the names and give each page a one-line empty state.

    Your answer: **Updated answer at 2:20.** “Terrain” -> “Map”; “Visuals” -> “References”. I will need to rethink about this later, as these pages may not retain its current structures in the next design overhaul.

    **Lead's reply, 29 November, 02:13:** The suggestion had two halves joined by "or". I read your answer as the first: "Card map" for Terrain and "Claude pages" for Visuals, and I give each a one-line empty state as well. Piece W-05. If you meant to keep the two names, write so here and only the empty-state lines are made.

    **Lead's reply, 29 November, 02:24, to your updated answer:** Understood, and it replaces my reading above. The tab "Terrain" becomes **"Map"** and "Visuals" becomes **"References"**. Names only: I add no empty-state line and change nothing else on those two pages, since you mean to rethink them. Piece W-05.

### What follows from your twelve answers (the lead, 29 November, 02:13)

Seven workshop pieces, each built on the one before, after tonight's cards pieces. Each has its own Must try in the release note.

- [ ] **W-01** the word list kept in the repository, and a check that fails when a retired word is in a text a person can see. It starts with a list of today's offenders and every later piece shortens it, down to none
- [ ] **W-02** photo
- [ ] **W-03** notifications, summaries, "sent"
- [ ] **W-04** word bank and "Add to word bank"; meanings
- [ ] **W-05** the small ones: End the day; Archive and Restore; project note; "Map" for Terrain and "References" for Visuals (your answer of 02:20); one message for an out-of-date Mac; the five rows of question 10
- [ ] **W-06** the developer's texts out of the user's screens
- [ ] **W-07** the Claude symbol on each button that uses Claude; costs only on the Claude's use page

**One more question, and its home is here.** The table "Things with two or more names" above has about twenty pairs that were not among the twelve questions: saved for kept, your Mac for its five other names, review for sitting, article for piece, publication for paper, streak for run, Remove and Delete, Captured words for queue, and the rest. May they all go as listed? My suggestion: yes, all as listed, except "review" for "sitting", which I would hold until tonight's cards pieces are merged and you have used them.

Your answer: As suggested. 

**Lead's reply, 29 November, 02:24:** Then the whole table is the word list, with "sitting" kept for now. The pairs not covered by W-02 to W-05 go into one more piece, **W-08**, after W-05: saved for kept, your Mac, article and publication, streak, Remove and Delete, Captured words, and the rest. The check of W-01 counts every retired word from the start, so each piece shows its share going to none.

## Sources

- Apple, Human Interface Guidelines, "Writing": https://developer.apple.com/design/human-interface-guidelines/writing
- Apple, Human Interface Guidelines, "Designing for iPhone Duo": https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo
- The lead's note in Bear, "Gofrado: the interface, a first review and a way of working (28 November 2026)", read today
- The app's strings: `/home/claude/work/ui/strings-by-file.txt`; the code: `/home/claude/work/ui/Gofrado/`

---

## 3. Proposals, screen by screen

Each row: where, the text today, what is wrong, a proposed text. **[Error]** marks an error message; **[Empty]** an empty-page or nothing-yet text. Where my verdict is "fine as it is", the last column says so. `\(...)` is a value the app fills in; I keep it as it is. Proposals use the word list above (photo, saved, your Mac, notification, word bank). If you reject a word in part 1, the rows change only in that word.
### 3.1 Connecting to your Mac, Settings, backups

| Where | Today | What is wrong | Proposed |
|---|---|---|---|
| ServiceClient.swift:13 | Add your Mac's address and token in Settings. | [Error] Fine, except "token" | Add your Mac's address and pairing code in Settings. |
| ServiceClient.swift:15 | Your Mac can't be reached. \(detail) | [Error] No next step before the system's detail | Can't reach your Mac. Check that it is on and Gofrado is running there. \(detail) |
| ServiceClient.swift:19 | The Mac sent a reply this app doesn't understand. | [Error] No next step; likely an out-of-date Mac | Your Mac sent a reply this app can't read. Update Gofrado on your Mac, then try again. |
| ServiceClient.swift:265 | The Mac rejected the token. Check it in Settings. | [Error] Fine but for "token" | Your Mac did not accept the pairing code. Check it in Settings. |
| ServiceClient.swift:266 | The service on your Mac isn't running. | [Error] No next step; "service" | Gofrado isn't running on your Mac. Start it there, then try again. |
| ServiceClient.swift:267 | The Mac refused the request (code \(status)). | [Error] No next step; a code means nothing | Your Mac refused this (code \(status)). Try again; if it goes on, update Gofrado on your Mac. |
| SettingsView.swift:48 | The address printed by "tailscale serve status" on the Mac. | A command the user does not know | The address of your Mac. The manual's Set-up page shows where to find it. |
| SettingsView.swift:52, :58 | Token / Access token | Machinery word | Pairing code |
| SettingsView.swift:60 | The GOFRADO_TOKEN value (DUO_TOKEN in an older file) from the env file on the Mac. It is kept in this phone's keychain. | Names files and variables | The code from Gofrado on your Mac. It is saved securely on this phone. |
| SettingsView.swift:101 | Test the speed times five requests there and back, 2 MB from the Mac and 1 MB to it, and says how long a picture from the Mac's camera and a photograph to Claude would take. What it finds goes into the Mac's log too. | 44 words; how it works, not why | Shows how long a photo takes between this phone, your Mac and Claude. |
| SettingsView.swift:120 | Before this hour, capture, today's note and the streaks still belong to the day before. A thought about the coming morning goes to tomorrow's carry-over whatever the hour. The choice is kept on your Mac. | Fair, but three ideas | Until this hour, what you do counts for the day before. Late nights then count for the right day. |
| SettingsView.swift:128 | When your Mac's notices are said: at once, in the digests or in the inbox only, topic by topic; quiet hours; the devices notified. | A list held by colons and semicolons; "said" | When notifications arrive, quiet hours, and which devices get them. |
| SettingsView.swift:154 | The colour that words which may be new are washed in, and more strongly once tapped. The names of a book's characters are always mauve. | "washed in" is rare; good otherwise | The colour of words that may be new to you. It grows stronger when you tap one. Characters' names are always mauve. |
| SettingsView.swift:158 | Keep the photographs of pages you keep | "keep ... keep" | Save a photo of each scanned page |
| SettingsView.swift:175 | The pages' text on your Mac is not touched, and neither is anything in Photos. | Double negative | The pages' text on your Mac and your Photos library stay as they are. |
| SettingsView.swift:180 | When a scanned page is kept, the photograph it was read from is kept too, ... which Gofrado asks only to add to and never reads. | 70 words; machinery | When on, Gofrado saves the photo of each page you scan, on this phone only, so you can see the printed page again. Tap the picture beside a scanned page. |
| SettingsView.swift:186 | Let Claude look again without asking | Unclear what "look again" is | Send unclear photos to Claude without asking |
| SettingsView.swift:190 | When the phone is unsure of a page's number or text, ... Claude's reading of a page can be undone page by page. | 95 words; the "on" line is buried in sentence 4 | When on, photos the phone could not read well go to Claude straight away, without asking you first. Each use costs a little. You can undo Claude's version page by page. |
| SettingsView.swift:213 | This device reads the Exercise ring from Health: each day's minutes and the goal. ... | 75 words, five ideas | When on, a day counts for the Exercise streak when your Exercise ring closes. Only the minutes and the goal go to your Mac. |
| SettingsView.swift:218 | Follow the fold | The line explains iOS, not the effect | Split the screen at the fold |
| SettingsView.swift:224 | On: iOS divides the page beside the rail into two equal halves, and the line between them is not on the crease. Off: ... | Machinery; second paragraph is for a developer | When on, the two halves of the open phone meet at the fold. When off, they are equal in width. (Move "Show the halves' measures" to a developer section.) |
| SettingsView.swift:219 | Show the halves' measures | Developer-only | Move out of Settings (question 7) |
| SettingsView.swift:294 | Opens the window that lends a camera plugged into this Mac, such as the CZUR, to Scan with Claude on the phone. ... | "lends" is fine; CZUR is your device | Lets your phone use a camera plugged into this Mac. The camera is shared while the window is open. |
| SettingsView.swift:343 | The Mac could not be asked: \(error.localizedDescription) | [Error] No next step | Couldn't reach your Mac. Check the address, then try again. \(error.localizedDescription) |
| SettingsView.swift:352 | Set. The day in progress is \(reply.day). | Fine | Saved. Today counts as \(reply.day). |
| SettingsView.swift:364, :386 | Enter both an address and a token first. | [Error] Fine but for "token" | Enter the address and the pairing code first. |
| SettingsView.swift:392 | Connected to duo-service \(health.version). Found \(hubs.count) plan hubs. | Old name of the service; "plan hubs" | Connected to Gofrado on your Mac (\(health.version)). |
| BackupLogic.swift:18 | Backups are off on your Mac. | [Empty] No next step | Backups are off on your Mac. Turn them on there. (Unsure how: the manual should say) |
| BackupLogic.swift:19 | None made yet. | [Empty] Fine | No backups yet. |
| BackupLogic.swift:26 | A copy of what the app keeps on your Mac: captures waiting to be recorded, reading records, ... | Long list; "kept", "records" | A copy of everything Gofrado saves on your Mac. |
| BackupLogic.swift:40 | The service on your Mac is older than this, which needs version 0.20.0 or later. | [Error] Version; no step | Gofrado on your Mac needs an update for backups (0.20.0 or later). |
| CaptureView.swift:88, StreaksView.swift:119 etc. | Settings | Fine | Fine as it is |

### 3.2 Capture

| Where | Today | What is wrong | Proposed |
|---|---|---|---|
| CaptureView.swift:20 | What's on your mind? | Good | Fine as it is |
| CaptureView.swift:69 | Tap one to send the thought there, and tap it again to leave the choice to Claude. | Fine | Fine as it is |
| CaptureChips.swift:43 | Claude will choose where it goes, and ask if unsure. | Fine | Fine as it is |
| CaptureChips.swift:45 | Goes to tomorrow's carry-over. | "carry-over" | Goes to tomorrow's list. |
| CaptureChips.swift:47 | Goes to the Inbox of Compare words. Write the words, with commas between. | Fine | Goes to Compare words. Write the words with commas between them. |
| CaptureChips.swift:49 | Goes to the \(name) hub. | "hub" | Goes to the \(name) project note. (question 11) |
| CaptureView.swift:203 | Saved on this phone | Fine | Fine as it is |
| CaptureView.swift:205 | It will be sent when your Mac can be reached. \(reason) | Passive | It goes to your Mac as soon as it can. \(reason) |
| CaptureView.swift:210 | Not captured | [Error] No reason or step on its own | Not captured. Try again. |
| CaptureView.swift:235 | Claude wasn't available, so it went to the inbox | Fine | Fine as it is |
| CaptureView.swift:272 | Discard | Retired word | Delete |
| AppModel.swift:367 | There was nothing to capture. | [Error] Fine; could say what to do | Write something first. |
| AppModel.swift:376 | Your Mac can't be reached. The thought is saved on this phone and will be sent when it can. | [Error] Good; passive end | Can't reach your Mac. Your thought is saved on this phone and goes when your Mac is back. |
| GofradoIntents.swift:58 | Sends a thought to your Mac, which puts it in today's note, a plan hub, tomorrow's carry-over or the inbox. ... | Long; words | Sends a thought to your Mac, for today's note, a project, tomorrow or the inbox. If your Mac is away, it waits on this phone. |
| GofradoIntents.swift:86 | ... With a link, the passage is treated as an article and the Mac reads its title. | Passive | ... With a link, your Mac saves it as an article and finds its title. |
| GofradoIntents.swift:160 | Asks your Mac for its notices: shows what is due now and schedules the coming digests ... | 45 words; machinery | Gets new notifications from your Mac. Run it from an automation a few minutes before each summary time. |

### 3.3 Today

| Where | Today | What is wrong | Proposed |
|---|---|---|---|
| TodayView.swift:29, :172 | Can't load today | [Error] Fine as a title; the line below is the Mac's | Fine as it is, if the line below says what to do |
| TodayView.swift:166 | No daily note | [Empty] Fine | Fine as it is |
| TodayView.swift:168 | There is no daily note for today. | [Empty] No next step | There is no daily note for today yet. It appears when your Mac writes it in Bear. (Unsure: check when the note is made) |
| AppModel.swift:291 | Today's note hasn't been written yet. This is \(previous.title). | [Empty] Good | Fine as it is |
| TodayView.swift:76 | \(what) could not be opened: the link is not one this device understands. | [Error] No step; usually the app is not installed | \(what) could not be opened. Is the app installed on this device? |
| TodayView.swift:82 | \(what) could not be opened from here. | [Error] No step | \(what) could not be opened from here. Open it yourself. |
| DayLogic.swift:95, DayParts.swift:124 | No timetable today | [Empty] Fine | Fine as it is |
| DayParts.swift:124 | No plan for today | [Empty] Fine | Fine as it is |
| DayParts.swift:126 | Between blocks / The day's timetable is over | Fine | Fine as it is |
| DayParts.swift:163 | The day's note has no timetable. | [Empty] No step | Today's note has no timetable. Add one in Bear to see it here. |
| DayParts.swift:163 | There is no daily note in Bear for this day. | [Empty] Fine | Fine as it is |
| DayLogic.swift:114 | Nothing beyond the routine | [Empty] Fine | Fine as it is |
| DayParts.swift:69 | Done. Tap to clear | Fine | Fine as it is |
| DayParts.swift:228 | Neither | A menu choice, not a verb | Clear the tick |
| DayParts.swift:384 | No longer pieces were picked today. | [Empty] "longer pieces" reads as a comparison | No long reads were chosen today. |
| DayParts.swift:432 | No reading was picked: there is no daily note. | [Empty] Fine | No reading today: there is no daily note. |
| DayParts.swift:432 | The day's note has no news digest. | [Empty] "digest" here means something else again | Today's note has no news section. |
| DayParts.swift:457 | Nothing was written of the day. | [Empty] Archaic "of" | You wrote nothing about this day. |
| DayParts.swift:480 | A few lines on the day, and what goes on to tomorrow. A day closed out counts for the Daily review streak. | "closed out" | Write a few lines on the day and what is for tomorrow. Each day you end counts for the Daily review streak. |
| DayParts.swift:484, :554, TodayView.swift:61 | Close out the day | Phrasal verb | End the day (question 5) |
| DayParts.swift:519 | A block with no tick is taken as not done. Tick or skip blocks on the Today page before closing out; ... | Double negative; semicolon | Blocks you have not ticked count as not done. Tick or skip them on Today before you end the day. |
| DayParts.swift:545 | This list replaces what the day's note carries over. Tomorrow morning's note picks it up. | Fine | This list replaces what today's note passes on. Tomorrow's note starts with it. |
| DayLogic.swift:132 | and kept on your Mac / and written into the day's note in Bear | "kept" | and saved on your Mac / and written into today's note in Bear |
| DayLogic.swift:148 | The service on your Mac is older than this page, which needs version 0.18.0 or later. Until then the day's note is shown as before. | [Error] Version; no step | Gofrado on your Mac needs an update for this page (0.18.0 or later). Until then, today's note shows as before. |
| DayModel.swift:49 | That could not be recorded. \(error.localizedDescription) | [Error] No step | That was not saved. Try again. \(error.localizedDescription) |
| DayReadingCard.swift:56 | No pieces are chosen yet. Pull down to try again. | [Empty] "pieces" | No articles chosen yet. Pull down to try again. |
| DayReadingCard.swift:239 | A piece counts when it was opened from here, a few minutes were spent with it, and a line is written about it. | Three passives | An article counts when you open it from here, spend a few minutes with it, and write a line about it. |
| DayReadingCard.swift:257 | Not yet | A cancel button, not a verb | Later |
| DayReadingCard.swift:262 | It counts | A status as a button | Fine if it is a status; if a button: Count it (unsure from the code) |
| DayReadingCard.swift:304 | A few lines in your own words. Claude follows them when it chooses each day's pieces. They take effect at the next choice. | "pieces" | A few lines in your own words. Claude follows them when it chooses tomorrow's articles. |
| DayReadingCard.swift:367 | The pages are something to aim at. The Reading streak still counts any reading you log, whether or not they are reached. | Fine | The pages a day are a target. The Reading streak counts any reading you log. |
| DayReadingCard.swift:378 | Read from each paper's public feed by your Mac. Which papers give a piece is set in a file on the Mac. | Passive; a file | Your Mac reads each publication's public feed. The manual says how to choose the publications. |
| ReadingDayLogic.swift:48 | None read yet. \(...) count the day for News. | [Empty] Fine | Nothing read yet. Read \(...) to count the day for News. |
| ReadingDayLogic.swift:108 | The service on your Mac is older than this card, which needs version 0.20.0 or later. | [Error] Version | Gofrado on your Mac needs an update for this card (0.20.0 or later). |
| ReadingDayModel.swift:51 | That could not be noted as opened, so it will not count yet. \(error...) | [Error] No step | That was not saved as opened, so it does not count yet. Open it again. \(error...) |
| HabitsCard.swift:465 | The dictionary has no entry for this, and it has no card yet. | [Empty] Fine | The dictionary has no entry for this word, and you have no card for it. |
| WordMeaning.swift:52 | The service on your Mac is older than this and cannot ask Claude about the day's word. It needs version 0.17.0 or later. | [Error] Version | Gofrado on your Mac needs an update to explain the word of the day (0.17.0 or later). |
| WordMeaning.swift:28 | Claude's reading of it in this sentence. Neither the dictionary nor a card of yours had it. | "Neither ... nor" is hard | Claude's explanation for this sentence. It is not in the dictionary or your cards. |

### 3.4 Read, the word panel and captured words

| Where | Today | What is wrong | Proposed |
|---|---|---|---|
| ReadView.swift:354 | Copy a passage from what you are reading and paste it here. Each word becomes tappable, and the ones that may be new to you are highlighted. | [Empty] Good | Fine as it is |
| ReadView.swift:373 | Mark words | "Mark" has four meanings | Find new words |
| ReadView.swift:41, :48 | New | A button that is not a verb | New passage |
| ReadView.swift:88 | Options | Fine, but its symbol is the ellipsis (lead's note) | Fine as it is |
| ReadView.swift:392 | The photograph is read on this phone. Only its text is sent to your Mac. | Good | The photo is read on this phone. Only its text goes to your Mac. |
| ReadView.swift:522 | May be new to you. Rarer words are stronger. | "stronger" = darker colour | May be new to you. The rarer the word, the darker the colour. |
| ReadView.swift:526 | Tapped, and waiting to be captured. | Fine | Fine as it is |
| ReadView.swift:546 | Tap any word to look it up and select it. Tap it again to unselect. The colour is chosen in Settings. | Fine | Fine as it is |
| ReadView.swift:548 | The dictionary is not loaded on the Mac, so suggestions are rougher and entries are missing. | [Error] No step | The dictionary isn't loaded on your Mac, so suggestions are rougher and some words have no entry. Restart Gofrado on your Mac. (Unsure that a restart loads it) |
| ReadView.swift:126 | Band 6 and rarer (more) / Band 12 and rarer (fewer) | "band" unknown | More suggestions / Fewer suggestions, with "band 6+" in small type |
| ReadView.swift:325, WordPanel.swift:58 | Not captured | [Error] No reason or step | Not captured. Try again. |
| WordPanel.swift:19 | Tap a word in the passage to look it up. The words you tap wait here until you capture them. | [Empty] Good | Fine as it is |
| WordPanel.swift:48 | They are in the queue on your Mac. Nothing has been added to your knowledge base. | "queue", "knowledge base" | They are in Captured words on your Mac. Nothing is in your word bank yet. |
| WordPanel.swift:114 | Yes, capture | An answer; fine | Fine as it is |
| WordPanel.swift:118 | From something else | Not a verb | Choose another source |
| WordPanel.swift:133 | With a source, a capture can go to your knowledge base as it is. Without one, you will be asked for it later. Once a source is chosen, the words are captured without another tap. | Three passives | Choose where the passage is from, and the words are captured at once. Without a source, Gofrado asks you later. |
| WordPanel.swift:233 | Now tap the word at the other end of the phrase, before or after this one. | Good | Fine as it is |
| WordPanel.swift:419 | Capturing it adds this sentence as another example. | Good | Fine as it is |
| WordPanel.swift:509 | Frequency band \(band) of 25 | Unknown term | How common: \(band) of 25 (1 is the commonest) |
| WordPanel.swift:511 | Too rare to be on the frequency list | Fine | Too rare to be on the list of common words |
| WordPanel.swift:568 | You will be asked when you capture. | Passive | Gofrado asks you when you capture. |
| QueueView.swift:28 | Nothing captured yet | [Empty] Good | Fine as it is |
| QueueView.swift:30 | Words you capture from a passage wait here. | [Empty] Good | Fine as it is |
| QueueView.swift:58 | Selected captures are the ones that will go to your knowledge base. ... A recorded capture stays listed, marked as in the knowledge base. | 65 words; how it works | Selected words go to your word bank when you tap Add. You see what will be added before anything is saved. |
| QueueView.swift:110 | Record 1 word / Record \(count) words | "Record" | Add 1 word to word bank / Add \(count) words |
| QueueView.swift:143 | in the knowledge base | Term | in your word bank |
| QueueView.swift:216 | Widen it to a phrase if the phrase is what you want to learn. It must appear in the sentence as written here. | Fine | Fine as it is |
| ReviewSession.swift:140 | Nothing chosen to record. / Nothing is waiting to be recorded. | [Empty] "record" | No words selected. / No words are waiting. |
| ReadModel.swift:781 | 1 captured before this went wrong. | [Error] No step | 1 word was captured before the problem. Try again for the rest. |
| FinishView.swift:53 | Record these in your knowledge base? | Term | Add these to your word bank? |
| FinishView.swift:58 | The knowledge base is backed up first, once a day. Each word then goes in as an occurrence, the way the capture rig records them. Their cards are made next, with Make cards. | "occurrence", "capture rig" | Gofrado backs up your word bank first, once a day. Then each word goes in with its sentence. Make cards turns them into cards. |
| FinishView.swift:66 | Each word's page photograph goes to your Mac and on to Claude, which copies just the sentence the word stands in. Your Mac does not keep the photographs. Each uses a little of your API credit. | Long; cost words | Claude copies each word's sentence from the photo of its page. Your Mac does not save the photos. This uses Claude. |
| FinishView.swift:129 | Check the word each will be filed under. The dictionary's headword is proposed; ... Tap the circle to leave one out for now. | "headword"; "the circle" | Check the form each word is saved under. The dictionary form is filled in; change it for a phrase or a name. Untick a word to leave it out for now. |
| FinishView.swift:167 | The phone misreads quotation marks, stops, old-style figures and names where nothing can tell; Claude copies each sentence as printed ... | Hard to parse | The phone can misread quotes, full stops, old-style numbers and names. Claude copies each sentence as printed. Tap Claude to send the photos. |
| FinishView.swift:270 | Not recorded | [Error] No step on its own; :272 gives it | Fine with :272 below it |
| FinishView.swift:272 | These are still in the queue. Correct the sentence or the source there and try again. | [Error] Good; "queue" | These are still in Captured words. Correct the sentence or the source there, then try again. |
| FinishView.swift:402 | A photograph could not be read on this device. | [Error] No step | This device could not read a photo. Take it again. |
| CharactersView.swift:92 | In the order you met them. On the Read tab, tapping a name in a passage offers to keep it here with its sentence and page. | [Empty] Fine | In the order you met them. To add someone, tap their name in a passage on the Read tab. |
| CharactersView.swift:225 | The passage has no book as its source, so say which book this person is in. | Fine | Fine as it is |
| CharactersView.swift:253 | A name that shares its words with one already kept is most often the same person: Smith, John and John Smith. If this is someone else, fill in the rest and save. | Long | This may be someone you already have (John Smith and Smith, John). If not, fill in the rest and save. |
| CharactersView.swift:279 | The passage came with no page, so none is filled in. It can be left empty. | Double negative | The passage has no page number. You can leave this empty. |
| CharactersView.swift:361 | Write your own below, or ask Claude. Claude is given only the passages kept with this person ... read it before saving. | 60 words; keep the spoiler promise | Write your own, or ask Claude. Claude sees only the passages you saved for this person, so it cannot give away what comes later. Read it before saving: it can be wrong. |
| CharactersView.swift:163 | No place recorded | [Empty] Fine | No page saved |
### 3.5 From paper: scanning, reading notes, lists, chapters, page grid

| Where | Today | What is wrong | Proposed |
|---|---|---|---|
| PaperView.swift:58 | Choose the book the pages are from. A book that is not listed can be added from the same menu: by its cover, its barcode, or by typing it. | Passive | Choose the book the pages are from. If it is not listed, add it from the same menu. |
| PaperView.swift:81 | Type or photograph the note you made while reading. Each word is found on its page and given its sentence. | Good; passive end | Type or take a photo of your reading notes. Gofrado finds each word on its page, with its sentence. |
| PaperView.swift:195 | None yet. A picture is read on this device, and only its text is sent to your Mac. A camera on a stand can be an iPhone used as this Mac's camera, or a document camera plugged in. | [Empty] No step first | No scanned pages yet. Tap Photograph pages to start. Only the text goes to your Mac. |
| PaperView.swift:196 | Tap a page to read it and tap its words. The pencil changes its number or note; ... | "the pencil" names a symbol | Tap a page to read it and tap its words. Swipe to remove a page. (The rest to tips) |
| PaperView.swift:235 | A list holds every word the scanned pages suggest, numbered, with a box. ... uses a little API credit. | 70 words | Print a list of the suggested words, tick them as you read, then take a photo of the sheet. |
| PaperView.swift:457 | Reading again reads the photograph on this device and asks Claude for its page numbers, then keeps its pages in place of this one: ... | Machinery first | For a page saved with the wrong number or none: Gofrado reads the photo again and asks Claude for the number. |
| PaperView.swift:474 | The photograph could not be opened. | [Error] No step | The photo could not be opened. Take it again. |
| PaperView.swift:485 | The phone found no text in the photograph, so the page is left as it was. | [Error] Fine | Fine as it is |
| PaperView.swift:498 | Nothing in it could be kept. / The page is left as it was. | [Error] No step | Nothing in it could be saved. The page is unchanged. |
| PaperView.swift:584 | Page \(refused.page): \(refused.message) | [Error] The Mac's words | Fine, if the Mac's message gives a step (not checked) |
| PaperView.swift:637 | Words still waiting in the queue that were captured from these pages after they were scanned are given the new book as their source. ... | Long passive | Words captured from these pages and still waiting move with them. Words already in your word bank stay as they are. |
| PageScanView.swift:81 | Pages not kept are not saved anywhere. | Double negative | Only the pages you save are kept. |
| PageScanView.swift:115 | The photographs go to your Mac and on to Claude; ... each page can be put back as the phone read it. | 70 words | Claude fixes the page numbers and the misread lines. This uses Claude. You can undo it page by page. |
| PageScanView.swift:132 | With no book chosen, pages can be read now but are not kept. | Fine; passive | With no book chosen, you can read the pages but they are not saved. |
| PageScanView.swift:156 | Take as many photographs as you like in one go, ... hold the phone square to the page when taking them. | 90 words | Take as many photos as you like, one page or two facing pages each. Then swipe through, untick any you don't want, and save the rest. |
| PageScanView.swift:412, BatchNoteView.swift:162, BookFinder.swift:58, ChaptersView.swift:264, SheetView.swift:109 | This device has no camera that can scan. | [Error] Fine: nothing to do but use Photos | This device has no camera for scanning. Choose a photo from Photos instead. |
| PageScanView.swift:482, BookFinder.swift:410, ScanAsYouGoView.swift:914 | The photograph could not be used. | [Error] No step | That photo could not be used. Take it again. |
| PageScanView.swift:492 | No text was found. Take it again with the page filling the frame. | [Error] Good | Fine as it is |
| PageScanView.swift:578 | The pages are kept, but a photograph could not be: \(error...) | [Error] Fine | The pages are saved, but a photo was not. \(error...) |
| PageScanView.swift:616 | Claude saw a different number of pages here from the phone. Type the numbers in. | [Error] Good | Fine as it is |
| PageScanView.swift:624 | Claude saw a different number of pages here from the phone. Correct the text by hand, or take the photograph again. | [Error] Good | Fine as it is |
| PageScanView.swift:646 | \(withheld) withheld by the content filter | [Error] Machinery; no step | Claude could not read \(withheld): it does not copy whole pages of some books. |
| PageScanView.swift:648 | Claude found nothing to change. | Fine | Fine as it is |
| PageScanView.swift:306, ScanStationView.swift:289 | Left out as a running head: \(page.header) | "running head" | Left out (the line at the top of the page): \(page.header) |
| PageScanView.swift:369 | Claude / Claude \(doubtful) | A name as a button | Ask Claude (\(doubtful)) |
| PageScanView.swift:365 | Keep & read / Read | Fine | Save and read / Read |
| ScanStationView.swift:159 | No camera is running. An iPhone shows up here when it is locked, still and near this Mac or plugged into it. A document camera shows up when it is plugged in. | [Empty] Good | Fine as it is |
| ScanStationView.swift:161 | No camera is running. Choose this device's camera below, or plug one in. | [Empty] Good | Fine as it is |
| ScanStationView.swift:143 | Command and Return takes a picture, then keeps the page once you have looked at it. | Fine | Press ⌘↩ to take a photo, and again to save the page. |
| ScanStationView.swift:215 | A page that comes with its printed number is kept without waiting for you: a key for each picture. ... | Unclear "a key for each picture" (unsure of meaning) | When on, a page with a printed number is saved straight away: one key press a page. A page with no number waits for you to give it one. |
| ScanStationView.swift:267 | For a picture that has been read badly. It goes to your Mac service and on to Claude, ... the API can withhold a whole page of a published book. Either uses a little of your API credit. | 70 words; API | For a page read badly. Page numbers only: Claude fixes the numbers. Whole page: Claude reads it again, but may refuse a page of a published book. Both use Claude. |
| ScanStationView.swift:382 | No text was found. Check that the page fills the picture and is the right way up. | [Error] Good | Fine as it is |
| ScanStationView.swift:484, :524, CameraLendingView.swift:270 | The picture could not be made ready to send. | [Error] No step | The photo could not be prepared. Take it again. |
| ScanStationView.swift:496 | Claude sees ... here, which is not how the picture was read. Type the number in. | [Error] Fine | Fine as it is |
| ScanStationView.swift:509 | Claude could not read a page number here either. Type it in. | [Error] Good | Fine as it is |
| ScanStationView.swift:259, :262 | For the page numbers only / For the whole page | Answers to a question; fine | Fine as it is |
| ScanAsYouGoView.swift:664 | Photograph each page, or each open spread, that the note names, ... Tap Done to look over what was found. | 75 words | Take a photo of each page in your notes, in any order. Claude finds your words while you turn the page. Tap Done to see what it found. |
| ScanAsYouGoView.swift:666 | Choose a scan that CZUR's software, or any scanner's, saved in the Mac's scans folder, ... | Your device's name | Choose a scan from your Mac's Scans folder, or a PDF or photos from Files. Tap Done to see what Claude found. |
| ScanAsYouGoView.swift:668 | Photograph each page, or each open spread, that the note names, in any order. ... | Long | Take a photo of each page in your notes, in any order. Claude finds your words and their sentences while you take the next. Tap Done to see what it found. |
| ScanAsYouGoView.swift:432 | Tick any you meant to note, then Look up: Claude finds their sentences in the same photographs. | Fine | Fine as it is |
| ScanAsYouGoView.swift:469 | Could not join it: \(trouble) | [Error] No step | Could not join the sentence. Take a photo of the next page too. \(trouble) (unsure that this is the remedy) |
| ScanAsYouGoView.swift:482 | Not found yet. | [Empty] Fine | Fine as it is |
| ScanAsYouGoView.swift:482 | Not found. Photograph its page again, or find it on the note's screen. | [Error] Good | Not found. Take a photo of its page again, or find it on the notes screen. |
| ScanAsYouGoView.swift:568 | The Mac's camera did not send the picture. Try again. | [Error] Good | Fine as it is |
| ScanAsYouGoView.swift:622 | A picture from the Mac's camera could not be used. | [Error] No step | A photo from your Mac's camera could not be used. Try again. |
| ScanAsYouGoView.swift:881 | This device has no back camera. | [Error] No step | This device has no back camera. Use your Mac's camera, or choose a scan. |
| ScanAsYouGoView.swift:947 | Claude could not read a photograph: \(error...) | [Error] No step | Claude could not read a photo. Take it again. \(error...) |
| ScanAsYouGoView.swift:961 | A photograph to join it with is missing. | [Error] No step | The next page's photo is missing. Take a photo of it to join the sentence. |
| ScanAsYouGoView.swift:1006 | The phone found no text in it, so its pages are not kept. | [Error] Double negative; no step | No text found, so nothing was saved. Try a sharper scan. |
| ScanAsYouGoView.swift:1022 | Its pages could not be kept: \(error...) | [Error] No step | Its pages were not saved. Try again. \(error...) |
| ScanAsYouGo.swift:59 | The note is \(size) characters, and Claude takes one of at most \(longest) with each photograph. Keep only the pages and the words to look for. | [Error] Good step; odd first sentence | Your notes are too long for Claude (\(size) of at most \(longest) characters). Keep only the pages and the words. |
| ScanAsYouGo.swift:62 | The note names no words to look for: a page number on a line of its own, then the words met on that page. | [Error] Good | Your notes have no words to look for. Write a page number on its own line, then the words from that page. |
| ScanAsYouGo.swift:574 | Not kept: the phone ran \(pages) together, so their text would be the two pages' lines mixed. Claude's reading of them stands. | [Error] Hard | Not saved: the phone mixed the lines of \(pages). Claude's version is kept. |
| ScanFile.swift:185 | The Mac has no scans folder set: GOFRADO_SCANS_DIR, in the service's settings. | [Error] Variable name | Your Mac has no Scans folder yet. The manual's Set-up page shows how to choose one. |
| ScanFile.swift:188 | The Mac's scans folder, \(place), is not there and could not be made. | [Error] No step | Your Mac's Scans folder (\(place)) is missing. Choose another in the set-up. |
| ScanFile.swift:190 | Nothing in \(place) yet. In CZUR's software, save the pages there as one PDF, or as a picture a page; it shows here within a few seconds. | [Empty] Good step; your device | Nothing in \(place) yet. Save scans there from your scanner, as a PDF or as one picture a page. They show here in a few seconds. |
| ScanFile.swift:75, :76 | Page \(numbers) of the file could not be drawn. | [Error] "drawn"; no step | Page \(numbers) of the file could not be opened. Save the file again and retry. |
| PageFile.swift:14 | "\(name)" could not be opened as a PDF or a picture. If it was saved a moment ago, it may not be finished: try again. | [Error] Good | Fine as it is |
| PageFile.swift:16 | "\(name)" has no pages. | [Error] Fine | Fine as it is |
| TextReading.swift:12 | The photograph could not be read. | [Error] No step | The photo could not be read. Take it again. |
| LiveCamera.swift:78 | The camera gave no picture within \(Int(timeout)) seconds. | [Error] No step | The camera sent nothing for \(Int(timeout)) seconds. Check it, then try again. |
| LiveCamera.swift:113 | The camera's picture could not be used. | [Error] No step | The camera's photo could not be used. Try again. |
| LiveCamera.swift:188 | That camera is no longer there. | [Error] No step | That camera is gone. Choose another. |
| LiveCamera.swift:198 | \(camera) could not be set up: \(error) | [Error] No step | \(camera) could not start. Unplug it and plug it in again. \(error) |
| LiveCamera.swift:216 | \(camera) could not be used as a camera here. | [Error] No step | \(camera) does not work as a camera here. Choose another. |
| LiveCamera.swift:230 | \(camera) gives no pictures that can be read. | [Error] No step | \(camera) sends nothing Gofrado can read. Choose another. |
| LiveCamera.swift:316 | Gofrado is not allowed to use the camera. Allow it in Settings, under Privacy and Security, Camera. | [Error] Good; link would be better | Fine as it is (better: a button that opens Settings) |
| LiveCamera.swift:325 | \(running.name) has gone. Starting it again takes a few seconds once it is back. | [Error] Fine | \(running.name) was disconnected. It starts again a few seconds after it is back. |
| LiveCamera.swift:393 | No camera is running. | [Error] No step | No camera is running. Choose one above. |
| BookFinder.swift:400 | Gofrado may not use the camera. Allow it in Settings, Privacy & Security, Camera, or type the number instead. | [Error] Good | Fine as it is |
| PhotoChooser.swift:100 | The picture could not be fetched from Photos. | [Error] No step | The photo could not be loaded from Photos. Try again. |
| PhotoChooser.swift:101, :105 | The pictures could not be fetched from Photos. / \(missing) of the \(n) pictures could not be fetched from Photos. | [Error] No step | The photos could not be loaded from Photos. Try again. / \(missing) of \(n) photos could not be loaded. Try them again. |
| PagePhotoView.swift:35 | The photograph is not on this device | [Error] Fine with :37 | Fine as it is |
| PagePhotoView.swift:37 | Photographs are kept on the device that took them. | Fine | Photos are saved on the device that took them. |
| PagePhotoView.swift:93 | Gofrado may not add to Photos. Allow it in Settings, Privacy & Security, Photos, or turn the choice off in Gofrado's settings. | [Error] Good | Fine as it is |
| PagePhotoView.swift:101 | The photograph could not be added to Photos: \(error) | [Error] No step | The photo was not added to Photos. Try again. \(error) |
| BatchNoteView.swift:76 | A page number on a line of its own, then the words met on that page, ... Find looks for each word on pages already scanned. | 120 words; describes five buttons | Write a page number on its own line, then the words from that page ("31 gloaming, stymie"). Then choose where the pages come from below. |
| BatchNoteView.swift:142 | Captured from the photographs Claude read. Record them from the queue. | "queue", "record" | Captured from Claude's photos. Add them to your word bank from Captured words. |
| BatchNoteView.swift:244 | No words were noted for this page. These are the ones it suggests: tap any to keep. | [Empty] Good | Fine as it is |
| BatchNoteView.swift:236 | Not photographed yet. | [Empty] Fine | No photo yet. |
| BatchNoteView.swift:255 | These had no page number in the note, so each was looked for on every scanned page of the book. | Passive | These had no page number, so Gofrado looked for them on every scanned page. |
| BatchNoteView.swift:274 | Noted as "\(word)": found by a near spelling, so check it. | Good | Fine as it is |
| BatchNoteView.swift:295 | Not found on this page. Check the spelling, or open the page and tap the word. | [Error] Good | Fine as it is |
| BatchNoteView.swift:296 | Not found on this page of the PDF or beside it. Check the spelling. | [Error] Good | Fine as it is |
| BatchNoteView.swift:297 | Its page has not been photographed. / The PDF does not have this page: photograph it. | [Error] First has no step | Its page has no photo yet: take one. / The PDF does not have this page: take a photo of it. |
| BatchNoteView.swift:316 | Also on ..., so it is left unticked: tick it if this is the place you met it. | Fine | Fine as it is |
| BatchNoteView.swift:370 | Your Mac did not say which PDFs it has. Its service may need updating (0.27.0 reads PDFs). | [Error] Version | Your Mac did not list its PDFs. Update Gofrado on your Mac (0.27.0 or later). |
| BatchNoteView.swift:426 | \(n) more were past what one look takes: ask again after capturing these. | Odd phrase | \(n) more did not fit: ask again after capturing these. |
| BatchNoteView.swift:467 | Taken from Bear. Lines before the first page number are passed over. | Passive | Taken from Bear. Lines before the first page number are skipped. |
| BatchNoteView.swift:474 | Bear has no note titled "\(title)". | [Error] No step | Bear has no note titled "\(title)". Make one, or type your notes here. |
| BatchNoteView.swift:526 | No writing was found. Try again with the note filling the frame. | [Error] Good | Fine as it is |
| BatchNoteView.swift:578 | The PDFs in the language folder's books/pdfs on your Mac. ... A PDF whose text has your sentences from another book cannot be chosen. | Folder path; 60 words | PDFs on your Mac. Choose this book's PDF: any edition with the same text works. |
| SheetView.swift:88 | Read from the lines at the foot of the sheet. Handwriting is read as well as the phone can manage: check it in the note. | Fine | Read from your writing at the foot of the sheet. Check it: handwriting is hard to read. |
| SheetView.swift:135 | Words already captured from it stay in the queue. A printed copy of it can no longer be read. | "queue" | Words captured from it stay in Captured words. A printed copy can no longer be scanned. |
| SheetView.swift:337 | None of this list's numbers were found. Is it list \(code), and does the sheet fill the frame? | [Error] Good | Fine as it is |
| PaperLogic.swift:142 | The note names no pages. Start each group of words with its page number. | [Error] Good | Your notes have no page numbers. Start each group of words with its page number. |
| PaperLogic.swift:268 | No number was read: type it | [Error] Good | Fine as it is |
| ScanBatch.swift:186 | No page number was read | [Error] No step | No page number found: type it |
| ScanBatch.swift:187 | Its number does not follow the pages either side | Fine | Fine as it is |
| ChaptersView.swift:90 | To read the contents again from the start. The list on your Mac is emptied too; Undo puts it back. | Fragment | Starts the contents again. You can undo this. |
| ChaptersView.swift:137 | Claude reads them all at once, ... turn on "Let Claude look again without asking" in Settings. | 85 words | Claude reads them together and makes one list of chapters in place of the phone's. This uses Claude. You can undo it. |
| ChaptersView.swift:236 | Each chapter with the page it starts on, as printed: 31, or xiv for front matter. ... Undo takes back the last. | 85 words; semicolons | Each chapter with the page it starts on, as printed. Swipe to remove one. Changes save as you go. |
| ChaptersView.swift:251 | A chapter to a line, each ending in its page: "The Desert 31". ... | Long | One chapter a line, ending with its page: "The Desert 31". |
| ChaptersView.swift:342 | Not kept yet: \(error) | [Error] No step | Not saved. Try again. \(error) |
| ChaptersView.swift:364 | The list is empty: photograph the contents pages again. Undo puts the old list back. | [Empty] Good | Fine as it is |
| ChaptersView.swift:338 | The book has no chapters now. | [Empty] Fine | Fine as it is |
| ChaptersView.swift:415 | Claude could not read the photographs (\(failure)), so the phone's reading is shown. Tap Claude to try again. | [Error] Good | Fine as it is |
| ChaptersView.swift:465 | There are no photographs of the contents to send. | [Error] No step | Take a photo of the contents page first. |
| ChaptersView.swift:478 | Claude found no chapters in the photographs; the list is as it was. | [Error] No step | Claude found no chapters. The list is unchanged. Try a sharper photo. |
| ChaptersView.swift:533 | The PDF gave no chapters; the list is as it was. | [Error] No step | The PDF has no chapter list. The list is unchanged. Type them, or take a photo of the contents. |
| ChaptersView.swift:586 | No chapters were found. A chapter is a line that ends in its page number. | [Error] Good | Fine as it is |
| PageMarks.swift:374 | No pages marked for today | [Empty] Fine | No pages read today |
| PageMarks.swift:386 | Tap the first page of a part you read today, then its last page. Add as many parts as you like. | [Empty] Good | Fine as it is |
| PageMarks.swift:495 | Give the section a name. | [Error] Good | Fine as it is |
| PageMarks.swift:498, :502 | The first page is not a number in this numbering. | [Error] Unclear | The first page must be a number of this kind (such as xiv). |
| PageMarks.swift:505 | The last page comes before the first. | [Error] No step, but clear | The last page must come after the first. |
| PageRangeView.swift:72 | Also recorded today: ... The book has no section numbered that way, so these are not on a grid and are left as they are. | Double negative | Also logged today: ... These pages are not on the grid: the book has no section numbered that way. |
| PageRangeView.swift:219 | Tick a chapter to mark all of its pages as read today, and tick it again to take them away. Tap its name to fold its pages or show them again. | Fine | Fine as it is |
| SectionEditor.swift:66 | Pages already recorded in it stay in today's reading, but are no longer on a grid. | Fine | Pages you logged in it stay in today's reading, off the grid. |
| SectionEditor.swift:107 | Type in these numerals or in ordinary digits. Leave the last page empty if you do not know it. | Good | Fine as it is |
| EbookStretches.swift:87 | Nothing marked yet. Drag the ends of the stretch along the bar. | [Empty] Good; "stretch" | Nothing marked yet. Drag the ends of the part along the bar. |
| EbookBarView.swift:89 | You left this book at \(n)%..., so the stretch starts there. Drag its end to where you stopped. | Good | Fine as it is, with "part" |
| CameraLendingView.swift:119 | While this is open, the camera is lent: ... two programs setting one camera's size fight. | 148 words, the longest text in the app | While this window is open, your phone can take photos with this camera. Close it to stop. (The rest to the manual) |
| CameraLendingView.swift:201 | Not lent: enter the Mac's address and the token in Gofrado's Settings here first. | [Error] Good | Not shared: enter the address and pairing code in Settings first. |
| CameraLendingView.swift:213 | Not lent yet: waiting for the camera. | Fine | Fine as it is |
| CameraLendingView.swift:225 | Not lent: the Mac service could not be reached. | [Error] No step | Not shared: Gofrado isn't running on this Mac. Start it, then try again. |
| CameraLending.swift:140 | No camera is lent. On the Mac, open Gofrado and choose Window, then "Lend this camera". | [Error] Good | Fine as it is |
| CameraLending.swift:144 | The camera on \(device) is not running. Start it in Gofrado there. | [Error] Good | Fine as it is |
| CameraLending.swift:193 | Nothing could be measured. | [Error] No step | Nothing could be measured. Check that your Mac is reachable, then try again. |
| CameraLending.swift:204 | ...: slow, and Scan with Claude will wait on the link. If the phone and the Mac are on the same Wi-Fi, Tailscale may be relaying ... often mends that. | Machinery | Slow: Scan with Claude will wait. If both are on the same Wi-Fi, turn your VPN off and on again on the phone. (Unsure: Tailscale may not be what the public uses) |
### 3.6 Library, bookcases, shelves, articles, adding a book

| Where | Today | What is wrong | Proposed |
|---|---|---|---|
| LibraryView.swift:465, :591 | No books yet | [Empty] Good | Fine as it is |
| LibraryView.swift:467, :593 | Add one from its cover or its barcode. | [Empty] Good | Fine as it is |
| LibraryView.swift:325, :494 | Every book: added in the app, met in your reading, or read from a bookcase. ... | Fine | Fine as it is |
| LibraryView.swift:586 | Books the knowledge base has sentences from, and books named only by a reading record or a capture. | Terms | Books you have saved words from, or logged reading in. |
| LibraryView.swift:1282 | No articles yet: they are listed from the words captured from them. | [Empty] No step | No articles yet. Capture a word from an article, or add one with +. |
| LibraryView.swift:787 | No picture of its spine: photograph its shelf again to see it here. | [Empty] Good | Fine as it is |
| LibraryView.swift:817 | Read from the photograph of its shelf, not quite sure. If the title is right, say so and the mark goes; ... | Long | Claude is not sure of this title. Tap The title is right, or name the right book. |
| LibraryView.swift:834 | Off its shelf while I read it | Toggle with no line; "shadow" elsewhere | Show a gap on the shelf while I read it |
| LibraryView.swift:889 | Kept on your Mac with the Reading and Finished marks, for ordering your books. A tap on the star already given takes them away. | Passive | Saved on your Mac, to sort your books. Tap the same star again to clear the stars. |
| LibraryView.swift:946 | Take this book off the shelf | Names a shelf, but removes the book from the library (unsure; question 10) | Remove this book |
| LibraryView.swift:955 | For a book added by mistake. Its scanned pages, chapters, characters, reading records and Bear note are left as they are, and it stays listed ... | Long | For a book added by mistake. Its pages, notes and words stay. It stays in the list while anything still names it. |
| LibraryView.swift:958 | A book's title cannot be changed here yet: too much is kept under it. | [Error] Fine | You can't change a book's title here yet. |
| LibraryView.swift:1002 | Only its place on the shelf goes. What the app keeps of the book itself is left as it is. | Fine | Only its place on the shelf goes. The book stays in your library. |
| LibraryView.swift:1119 | The book is no longer where it stood. Pull down to read the shelves again. | [Error] Good | The book has moved. Pull down to refresh the shelves. |
| LibraryView.swift:1232 | The length is a number of pages, such as 288. | [Error] Good | Fine as it is |
| LibraryView.swift:766, :1195 | The length is the last numbered page: ... | Fine | Fine as it is |
| LibraryView.swift:1257, :1297 | What could not be read | [Error] A heading; fine | Fine as it is |
| BookFinder.swift:74 | The front cover gives the title and author. The barcode, usually on the back, names the exact edition, ... | 60 words | Scan the cover for the title, or the barcode on the back for the exact edition. Only text goes to your Mac. |
| BookSearch.swift:199 | Not found in Open Library. | [Empty] No step | Not found in Open Library. Type the title and author yourself. |
| BookFinder.swift:253 | Check the title is written the way you want it kept: it need not be the way Open Library has it. The page count sets the length of the page grid. | Fine | Write the title the way you want it. The page count sets the length of the page grid. |
| BookFinder.swift:257 | Open Library's figure for a title is the usual length of its editions ... | Long | This is a usual length, and may not match your copy. Type the last numbered page if you know it. |
| BookFinder.swift:396 | This device cannot read barcodes with its camera. Type the number instead. | [Error] Good | Fine as it is |
| BookFinder.swift:424 | No text was found. Try again with the cover filling the frame. | [Error] Good | Fine as it is |
| BookFinder.swift:435 | No barcode was seen in this photograph. | [Error] No step | No barcode found. Try again closer, or type the number. |
| SourceEditor.swift:695 | Open Library could not be asked: \(error) | [Error] No step | Couldn't reach Open Library. Try again, or type the book yourself. \(error) |
| SourceEditor.swift:183 | Give the paper's name. | [Error] "paper" | Enter the publication's name. |
| SourceEditor.swift:186 | Paste the share link: the title, the paper and the day come by themselves. Check them before you tap Done. | Fine | Paste the link: the title, publication and date fill in. Check them, then tap Done. |
| SourceEditor.swift:187 | Title from the link is off: nothing is asked for, and the fields are yours. | Unclear | Title from the link is off: fill in the fields yourself. |
| PastedLink.swift:41 | No link in what was pasted | [Error] No step | No link found. Paste a link that starts with https. |
| BookcaseLogic.swift:1052 | Your Mac could not read the page, so the title is made from the link's own words ... Correct either if it is wrong. | [Error] Good step | Your Mac couldn't open the page, so the title and date come from the link. Correct them if wrong. |
| BookcaseLogic.swift:1063 | Your Mac could not read a title from the page, so it is made from the link's own words. Correct it if it is not the headline. | [Error] Good | Fine as it is |
| BookcaseLogic.swift:1064 | The page would not open for your Mac, and the link has no words to make a title from. Please type it. | [Error] Good | Your Mac couldn't open the page. Please type the title. |
| BookcaseLogic.swift:1065 | That page gave no title. Please type it. | [Error] Good | Fine as it is |
| ArticleSearch.swift:93 | Asking the Mac for your saved articles… | Fine | Getting your saved articles… |
| ArticleSearch.swift:94 | Your saved articles could not be had from the Mac. A link can still be pasted below. | [Error] "could not be had" | Couldn't get your saved articles from your Mac. You can still paste a link below. |
| ArticleSearch.swift:95 | An article is saved when a word is captured from it. | [Empty] Passive | Capture a word from an article and it is saved here. |
| ArticleSearch.swift:96 | No saved article matches. | [Empty] Fine | Fine as it is |
| ArticlesShelf.swift:54 | Articles you add, or capture words from, stand here: one spine for each paper. | [Empty] "paper" | Articles you add or capture words from stand here, one spine for each publication. |
| ArticlesShelf.swift:181 | no words yet | [Empty] Fine | Fine as it is |
| ArticlesShelf.swift:210, :223 | No articles / No articles yet | [Empty] Fine | Fine as it is |
| ArticlesShelf.swift:214 | Mac not asked | Unclear | Not checked with your Mac |
| ArticlesShelf.swift:232 | The Mac could not be asked | [Error] No step | Couldn't reach your Mac |
| ArticlesShelf.swift:233 | \(notAsked) · pull down to ask again | [Error] Good | Fine as it is |
| ArticlesShelf.swift:234 | May be out of date: the Mac could not be asked | [Error] Fine | May be out of date: couldn't reach your Mac |
| ArticlesShelf.swift:332 | It goes from the Articles shelf. The Mac keeps a copy aside, so that a slip can be put right there. | Rare English | It leaves the Articles shelf. Your Mac keeps a copy, so a mistake can be undone there. |
| ArticlesShelf.swift:335 | Only an empty field is filled from the link: what the article has already stays as it is. | Fine | Only empty fields fill from the link. |
| ArticlesShelf.swift:348 | The service on your Mac is older than this: it cannot change or remove an article yet. Once the newer one is running, try again. | [Error] Version wording | Gofrado on your Mac needs an update to change or remove articles. Update it, then try again. |
| ArticlesShelf.swift:366 | Every shelf is hidden and there is no bookcase. Show a shelf again from "+", or scan a bookcase. | [Empty] Good | Fine as it is |
| ArticlesViews.swift:40 | No article of this paper is on the shelf now. | [Empty] "paper" | No article from this publication is on the shelf now. |
| BookcaseLogic.swift:152 | Claude could not make out the shelves. | [Error] No step | Claude couldn't find the shelves. Take the photo again, or count them yourself. |
| BookcaseLogic.swift:279, :292, :887 | No books / Nothing on it | [Empty] Fine | Fine as it is |
| BookcaseLogic.swift:311 | The reading failed | [Error] No step | Claude couldn't read it. Take the photo again. |
| BookcaseLogic.swift:313, :863 | Not photographed yet | [Empty] Fine | No photo yet |
| BookcaseLogic.swift:862 | Its reading failed. Photograph it again. | [Error] Good | Claude couldn't read it. Take the photo again. |
| BookcaseLogic.swift:863 | Claude found nothing on it. | [Empty] Fine | Fine as it is |
| BookcaseLogic.swift:872 | Imagined shelves | Odd name | Your shelves |
| BookcaseLogic.swift:932 | On the Reading shelf as a book added in the app. Not marked as being read. | Fine | Fine as it is |
| BookcaseLogic.swift:942 | \(what): marked on \($0), when the shelves became your marks alone, from the shelf it stood on. | Refers to a past change in the app's design | \(what): marked on \($0), from the shelf it stood on. |
| BookcaseLogic.swift:952 | It is off its shelf while it is read, which keeps its shadow. | "shadow" unexplained (question 10) | It leaves a gap on its shelf while you read it. |
| BookcaseLogic.swift:479 | The service on your Mac is older than the bookshelves, which need version 0.32.0 or later. Once the newer one is running, pull down here. | [Error] Version | Gofrado on your Mac needs an update for bookcases (0.32.0 or later). Update it, then pull down here. |
| BookcaseLogic.swift:652 | The service on your Mac is older than the colours of bookcases. Once a newer one is running, choose again. | [Error] Version | Gofrado on your Mac needs an update for bookcase colours. Update it, then choose again. |
| BookcaseLogic.swift:974 | The service on your Mac is older than the Reading and Finished shelves, which need version 0.33.0 or later. ... | [Error] Version | Gofrado on your Mac needs an update for these shelves (0.33.0 or later). Update it, then try again. |
| BookcasesModel.swift:302 | Your Mac's Gofrado is too old to keep the cases moved. Update it, then try again. | [Error] "keep the cases moved" is unclear (question 10) | Gofrado on your Mac needs an update to save the new order of your bookcases. Update it, then try again. (Unsure of meaning) |
| BookcaseScanView.swift:171 to :174 | Stand square to the bookcase ... A shelf costs about 25 to 35 cents. | Good tips; cost | Keep the first three. Last: Claude reads each shelf while you take the next. |
| BookcaseScanView.swift:197 | Stand back far enough for the whole bookcase. If it does not fit, take the photo with the Camera app at 0.5× and choose it from Photos. | Good | Fine as it is |
| BookcaseScanView.swift:261, BookcaseView.swift:378 | Count every shelf, those behind doors too. A section is a column of shelves between two uprights; most bookcases have one. | Good; semicolon | Count every shelf, including those behind doors. A section is a column of shelves between two uprights. Most bookcases have one. |
| BookcaseScanView.swift:401 | This bookcase is no longer on your Mac. | [Error] No step | This bookcase was removed. Scan it again if you need it. |
| BookcaseScanView.swift:476, BookcaseView.swift:344 | The photo could not be made ready for sending. | [Error] No step | The photo could not be prepared. Take it again. |
| BookcaseView.swift:34 | This bookcase is no longer on your Mac | [Error] Same | Same as above |
| BookcaseView.swift:77 | Its shelves, the books on them and its photographs go from your Mac. The books' own notes, pages and words are not touched. | Fine | Its shelves, books and photos are deleted from your Mac. Your books' notes, pages and words stay. |
| BookcaseView.swift:66, :67 | Take this bookcase away? / Take it away | Phrasal; "Delete" | Delete this bookcase? / Delete |
| BookcaseView.swift:246 | Shelves that hold books keep their places. If the count is wrong, change it under Change the number of shelves. | Good | Fine as it is |
| BookcaseDrawing.swift:506 | The photograph could not be had from your Mac. | [Error] Rare English | Couldn't load the photo from your Mac. Pull down to try again. |
| FrontShelfList.swift:226, :372, LibraryFront.swift:395 | No shelf at this height in this section. | [Empty] Fine | Fine as it is |
| FrontShelfList.swift:326, LibraryFront.swift:335, ReadingShelvesView.swift:38, RuleShelves.swift:224 | No book is on this shelf. | [Empty] No step | No books on this shelf yet. Add some from the shelf's menu. |
| FrontShelfList.swift:346, LibraryFront.swift:364 | This bookcase has no shelves yet: photograph it whole from its page. | [Empty] Good | Fine as it is |
| ReadingShelvesView.swift:37 | No book is being read. / No book is marked finished. | [Empty] No step | No book is being read. Mark one on its page. / No book is marked finished yet. |
| ReadingShelvesView.swift:84 to :102 | Finished / Not being read / Reading again / Not finished | Swipe buttons as states | Mark finished / Stop reading / Read again / Mark not finished |
| RuleShelves.swift:94 | Put books on it yourself, from the shelf or from a book's page. It moves nothing on a bookcase, and a book can stand on several such shelves. | Fine | Fine as it is |
| RuleShelves.swift:104 | Filled by its rule: books cannot be put on it by hand. | [Error] Fine | Its rule fills it: you can't add books by hand. |
| RuleShelves.swift:152 | 1 book put on it is no longer in your library. | [Error] Fine | Fine as it is |
| RuleShelves.swift:215 | Nothing on it yet. | [Empty] Fine | Fine as it is |
| RuleShelves.swift:218 to :223 | No book is being read. / No book is finished yet. / No book was finished in ... / No book was read in ... / No book has ... / No book by ... | [Empty] Fine | Fine as they are |
| RuleShelves.swift:233, :236 | ... You can bring the shelf back from + → A shelf by a rule → Being read. | Names a path of menus | ... To bring it back: +, then New shelf, then By a rule. (Better: a button) |
| RuleShelfForm.swift:111 | No book has a day in any year yet. | [Empty] Unclear | No book has a finishing date yet. |
| RuleShelfForm.swift:162 | Choose the year. / Give the author's name. | [Error] Good | Fine as they are |
| RuleShelfForm.swift:296, :305 | A shelf's name is at most 60 letters. | [Error] Fine | Shorten the name to 60 letters or fewer. |
| ShelfView.swift:36 | This shelf is no longer on your Mac | [Error] No step | This shelf was removed. Go back to the bookcase. |
| ShelfView.swift:104 | Claude found nothing on this shelf. / This shelf has not been photographed yet. / This shelf is behind doors. | [Empty] No step in the second | ... / This shelf has no photo yet. Tap Photograph this shelf. / ... |
| ShelfView.swift:198 | A shelf photographed again keeps the books you named on it. A book put on by hand goes at the right-hand end. | Fine | Fine as it is |
| ShelfView.swift:367 | It is not a book | A statement as a button | Mark as not a book |
| ShelfView.swift:381 | Books may stand behind it. Move it and photograph the shelf again: ... | Good | Fine as it is |
| ShelfView.swift:398 | It is no longer on the shelf. | [Empty] Fine | Fine as it is |
| ShelfView.swift:486 | Claude is looking at it again. The shelf shows what was read in a moment. | Fine | Claude is looking again. The shelf updates in a moment. |
| ChosenShelfBooks.swift:188 | Shelves of books you choose. Putting the book on one moves nothing on a bookcase, and it can stand on several. | Fine | Fine as it is |
| EveryBook.swift:29 | 1 spine not read yet, so not listed. | [Empty] Double negative | 1 title still to read from its spine. |
| FinishedDay.swift:90 | \(n) finished books have no day of finishing, and so are in no year. Give a day or a year on a book's page. | [Empty] Good | Fine as it is |
| FinishedDaySheet.swift:55 | Kept on your Mac with the mark. Shelves of books finished in a year go by this day or year alone. | Hard | Saved on your Mac. "Finished in a year" shelves use this date. |

### 3.7 Cards, Anki, the review and the try-out

| Where | Today | What is wrong | Proposed |
|---|---|---|---|
| CardsView.swift:53 | On your Mac, Claude writes each card by your authoring spec. ... It uses a little of your API credit. | Machinery; "authoring spec" | Claude writes a card for each word, checks it, and adds it to Anki. Words it can't do well are set aside with the reason. This uses Claude. |
| CardsView.swift:60 | They go to Claude again, with any words that are ready. A word the dictionary does not have stays set aside: its meaning has to be written in a chat on the Mac. | Fine | Fine as it is |
| CardsView.swift:155 | You can leave this screen: the Mac carries on, and what came of it is here when you come back. | Good | You can leave this screen. Your Mac carries on, and the results are here when you come back. |
| CardsView.swift:201 | Claude would give these cards a picture. Pictures are added in a chat on the Mac, where each can be looked at first. | Fine | Fine as it is |
| CardsView.swift:240 | Anki is not open on your Mac. Open it before making cards. | [Error] Good | Fine as it is |
| CardsView.swift:249, :250 | 1 word in the queue is not recorded yet. Record it first: ... | [Error] Good step; terms | 1 captured word is not in your word bank yet. Add it first: its card is made from there. |
| CardsView.swift:259 | Nothing waits for a card | [Empty] Fine | No words waiting for a card |
| CardsView.swift:261 | A word you record waits here until its card is made. | [Empty] "record" | Words you add to your word bank wait here for their card. |
| CardsView.swift:292 | These wait until you try them again, or deal with them in a chat on the Mac. | Fine | Fine as it is |
| CardsLogic.swift:15 | Nothing waits for a card. | [Empty] Fine | No words waiting for a card. |
| CardsLogic.swift:17 | Nothing is ready; ... set aside. | [Empty] Semicolon | None ready. \(n) set aside. |
| CardsSitting.swift:50, :51 | ... "The weakest first" is a choice in the cog. | Names a "cog" | ... You can choose "The weakest first" in the review settings. |
| CardsSitting.swift:231 | Anki did not take the answer. | [Error] No step | Anki didn't accept the answer. Try again. |
| CardsSitting.swift:253 to :259 | Anki is not open on your Mac / ... / The vocabulary server on your Mac did not answer / ... | [Error] Titles; steps follow in :279 to :289 | Fine, except: "Gofrado on your Mac did not answer" for the vocabulary server |
| CardsSitting.swift:266 to :271 | ...: your answers wait here. | [Error] Good | Fine as they are; :269 as above |
| CardsSitting.swift:270 | Anki's review screen is open: go back to its deck list. Your answer is kept. | [Error] Good | Fine as it is ("saved") |
| CardsSitting.swift:279 to :283 | Open Anki on your Mac, then go on. ... | [Error] Good | Fine as they are |
| CardsSitting.swift:285 | The service on your Mac could not run the vocabulary server. Try again; if it goes on, look at the service's log on your Mac. Your answers wait on this phone. | [Error] Machinery | Gofrado on your Mac hit a problem. Try again. If it goes on, restart Gofrado on your Mac. Your answers wait on this phone. |
| CardsSitting.swift:287 | Go back to Anki's deck list on your Mac, then go on. Your answer is kept and goes then: Anki and Gofrado must not answer the same card. | [Error] Good | Fine as it is |
| CardsSitting.swift:328 | Answers in this sitting go to Anki: each card's answer is the worst of its senses, and goes once the card after it is answered, or when you stop. | 30 words | Your answers go to Anki. A card gets the answer of its weakest meaning, and goes when you answer the next card. |
| CardsSitting.swift:330 | Marks and flags stay on your Mac. Nothing of them is sent to Anki. | Odd "Nothing of them" | Marks and flags stay on your Mac. Anki does not get them. |
| CardsSitting.swift:331 | Anki has that card's answer, and a review cannot be taken back: undo goes back no further. | Fine | Anki has that card's answer, and Anki can't undo a review. |
| CardsSitting.swift:332 | To go on in Anki on another device, sync Anki on the Mac first. | Good | Fine as it is |
| CardsSitting.swift:333, :382 | Nothing is due in Anki now. / Nothing more is due in Anki now. | [Empty] Good | Fine as they are |
| CardsSitting.swift:379 | ... refused by Anki, and kept on your Mac so. | [Error] "so" (question 10) | ... refused by Anki. Your Mac saved the answers. |
| CardsSitting.swift:390, :391 | 1 due card is left for Anki: it cannot be answered by senses here. | Fine | 1 due card can only be reviewed in Anki. |
| CardsSittingStart.swift:71 | 1 card to begin with, asked afresh from Anki as you go. | "afresh" | 1 card to start. More come from Anki as you go. |
| CardsSittingStart.swift:79 | Every sense of a card answered: Send gives Anki the card's answer, or Clear to answer it again. | A fragment | When every meaning is answered, tap Send, or Clear to start the card again. |
| CardsSittingStart.swift:84 | Undo reaches the card not yet sent, and no further: Anki cannot take a review back. | Fine | Undo works on the card not yet sent. Anki can't undo a review. |
| CardsSittingStart.swift:203 | Gofrado cannot ask Anki to sync: do it in Anki on your Mac. | [Error] Good | Fine as it is |
| AnkiView.swift:52 | Nothing due | [Empty] Fine | Fine as it is |
| AnkiView.swift:54, :232 | Anki is not open on your Mac. | [Error] No step | Anki is not open on your Mac. Open it, then try again. |
| AnkiView.swift:115 | Not recorded | [Error] No step | Not sent to Anki. Try again. |
| AnkiView.swift:217 | Nothing is due in this deck. | [Empty] Good | Fine as it is |
| AnkiView.swift:246 | Anki did not take the rating. | [Error] No step | Anki didn't accept the answer. Try again. |
| AnkiView.swift:211, :219 | Anki · \(n) in this batch / \(n) cards rated in this sitting. | "batch", "sitting" | Anki · \(n) left / \(n) cards answered in this review. |
| DecksPanel.swift:61 | Nothing read from Anki yet | [Empty] Fine with :63 | Fine as it is |
| DecksPanel.swift:63 | Open Anki on your Mac, then pull down to read its decks. | [Empty] Good | Fine as it is |
| DecksPanel.swift:84 | AnkiMobile could not be opened: the link is not one this device understands. | [Error] No step | AnkiMobile could not be opened. Is it installed on this device? |
| DecksPanel.swift:90 | AnkiMobile could not be opened from here. | [Error] No step | AnkiMobile could not be opened from here. Open it yourself. |
| DeckLogic.swift:100 | Anki did not say what is due | [Error] No step | Anki didn't say what is due. Pull down to try again. |
| DeckLogic.swift:106 | Nothing due today | [Empty] Fine | Fine as it is |
| DeckLogic.swift:135, :138 | Not studied in the last year / ... 30 days | [Empty] Fine | Fine as they are |
| DeckLogic.swift:148 | no cards answered | [Empty] Fine | Fine as it is |
| DeckLogic.swift:172 | The service on your Mac is older than this page, which needs version 0.19.0 or later. | [Error] Version | Gofrado on your Mac needs an update for this page (0.19.0 or later). |
| TerrainPanel.swift:46 | No cards read yet | [Empty] Fine with :48 | Fine as it is |
| TerrainPanel.swift:48 | Open Anki on your Mac, then pull down. | [Empty] Good | Fine as it is |
| TerrainPanel.swift:144 | No card for "\(query)" among the decks shown. | [Empty] Fine | Fine as it is |
| TerrainPanel.swift:152 | "\(word)" has a card, but is not on the list of families, so it has no cell. | Double negative; "families" | "\(word)" has a card, but it is not on the word list, so the map has no square for it. |
| TerrainPanel.swift:334, :365 | No card of yours in this family, among the decks shown. / None among the decks shown. | [Empty] Fine | Fine as they are |
| TerrainLogic.swift:23 | How hard the card is for you, as FSRS reckons it. | Term | How hard the card is for you, as Anki works it out. |
| TerrainLogic.swift:343 | The service on your Mac is older than this page, which needs version 0.20.0 or later. | [Error] Version | Gofrado on your Mac needs an update for this page (0.20.0 or later). |
| TryoutStart.swift:53 | There are no cards to try. | [Empty] No step | No cards to try. Review some in Anki first. (Unsure: check the source of the try-out's cards) |
| TryoutStart.swift:68 | A try-out, to choose how senses are answered. Nothing is sent to Anki: ... | Fine | A practice run, to choose how you answer meanings. Nothing goes to Anki. |
| CardsTryout.swift:567, :569, :571 | Three descriptions of the ways of answering; :571 has 60 words with brackets and a semicolon | Hard; :571 the hardest | :571: Every meaning counts as known. Tap the ones you missed, then Send. Fewest taps, but less is recorded. |
| CardsTryout.swift:1265, :1266 | 1 answer could not be sent: it is lost when you close this. | [Error] No step | 1 answer was not sent. Keep this open and tap Try again, or it is lost. |
| CardsTryout.swift:1273 | No card of several senses with one of them missed yet. | [Empty] Hard | No card yet where you missed one of several meanings. |
| CardsTryout.swift:1289, TryoutView.swift:944, :953 | No more cards of this day to try. | [Empty] Fine | No more cards from this day. |
| TryoutView.swift:421 | Hide senses until their turn | Toggle with no line | Keep "Hide meanings until their turn" and add: "When on, you see one meaning at a time." |
| TryoutView.swift:449 | Nothing records yet which senses you know: this dims the last sense of every second card ... | Developer-ish | Move to a developer section, or: "Shows how cards will look once Gofrado knows your meanings." |
### 3.8 Progress: streaks, the Exercise ring, the vocabulary estimate

| Where | Today | What is wrong | Proposed |
|---|---|---|---|
| StreakGrid.swift:132, HabitsCard.swift:196 | No run at the moment · best \(best) | [Empty] "run" | No streak now · longest \(best) |
| StreakGrid.swift:132, HabitsCard.swift:196 | Not started yet | [Empty] Fine | Fine as it is |
| StreakGrid.swift:155 | \(source) today: nothing yet | [Empty] Fine | Fine as it is |
| StreaksView.swift:281, :976 | A day counts when two of the day's pieces are read: each opened from the app, a few minutes spent with it, and a line written about it. | Passive; "pieces" | A day counts when you read two of the day's articles: open each from the app, spend a few minutes with it, and write a line about it. |
| StreaksView.swift:357 | Exercise ring: nothing read yet for this day | [Empty] Fine | Fine as it is |
| StreaksView.swift:587 | The week starts on Monday. Pages are those marked on the page grid ...; a share of an e-book counts once the book's length is known. ... | 50 words, semicolon | To the manual. On screen: The week starts on Monday. |
| StreaksView.swift:627 | None yet. Three days running of any streak earns one. | [Empty] Good | Fine as it is |
| StreaksView.swift:741 | \(streak) is counted by the app itself and cannot be ticked by hand. | Fine | Gofrado counts \(streak) for you, so you can't tick it. |
| StreaksView.swift:783, :784 | The usual way is to tick its block on the day's timetable. A day with no such block is credited with a line saying what was done. | Passive | Usually you tick its block on the timetable. With no block that day, write a line on what you did. |
| StreaksView.swift:809 | Reading is credited by what was read: the book and its pages. For an e-book, percentages do: 34% to 40%. | Odd "do" | Give the book and its pages. For an e-book, give percentages, such as 34% to 40%. |
| StreaksView.swift:828 | Only a tick made by hand is taken away. A day counted by what was done stays counted. | Fine | This removes only a tick you made by hand. |
| StreaksView.swift:946 | A day counts when a block of this activity is ticked ... With no activity chosen, the streak cannot be ticked. | 75 words | A day counts when you tick a timetable block whose name holds these words: Piano counts Piano practice. |
| StreaksView.swift:977 | Optional. With parts, each gets its own tick and the day counts when all are ticked. | Good | Fine as it is |
| StreaksView.swift:983 to :992 | Retire this streak / Retire \(title)? / It leaves the Today card and the tab. ... brought back from the foot of the tab. | "Retire" | Archive this streak / Archive \(title)? / It leaves Today and this tab. Its days and badges are saved. Restore it from the foot of this tab. |
| HabitsCard.swift:187 | Not tied to the timetable yet: choose its activity on the Progress tab. | Good | Fine as it is |
| HabitsCard.swift:297 | Pages (120, p. 151) are added up, counting both ends. ... | 55 words | Write pages (120 to 151), a percentage (34%), or a location (loc 1204). Anything else is saved as you wrote it. |
| HabitsCard.swift:273, :286 | Tap a first and a last page, ... Choose the book first. | Long | Choose the book, then tap the first and last page you read. |
| HabitModel.swift:178 | Health gave no Exercise ring. If Gofrado was refused leave to read Activity, it can be given in the Health app, under Gofrado. | [Error] "refused leave" | No Exercise ring from Health. To allow it, open the Health app, then Gofrado, and turn on Activity. |
| HabitModel.swift:197 | The ring is read, but the service on your Mac is older than this and cannot record it. It needs version 0.15.0 or later. | [Error] Version | The ring was read, but Gofrado on your Mac needs an update to save it (0.15.0 or later). |
| HabitModel.swift:275 | The service on your Mac is older than this tab, which needs version 0.14.0 or later. Once the newer one is running, pull down here. | [Error] Version | Gofrado on your Mac needs an update for this tab (0.14.0 or later). Update it, then pull down here. |
| ExerciseRing.swift:34 | This device keeps no Health data, so the Exercise ring cannot be read here. | [Error] Fine | This device has no Health data. Count Exercise from your iPhone. |
| ExerciseRing.swift:41, :127 | This build of Gofrado does not say why it reads Health ... In Xcode: ... | [Error] Developer-only | Leave out of the user's view (question 7) |
| ExerciseRing.swift:129 | Health could not be read: \(text) | [Error] No step | Couldn't read Health. Try again later. \(text) |
| VocabularyPanel.swift:41 | No estimate yet | [Empty] No step | No estimate yet. Take the test to get one. |
| VocabularyPanel.swift:43 | Your Mac could not work it out. | [Error] No step | Your Mac couldn't work it out. Pull down to try again. |
| VocabularyPanel.swift:209 | The line is today's number less the words learned in Anki after each day. What you knew before any learning is taken as the same throughout. | Hard | The line shows today's number, minus the words you learned in Anki since each day. |
| VocabLogic.swift:51, :59, :61 | When a word you did not know came up in a book, the record suggests you captured it about ... | 50 to 60 words each, statistics | To the manual, under "How the estimate works" |
| VocabLogic.swift:74 | Not taken yet. | [Empty] Fine | Fine as it is |
| VocabLogic.swift:94 | The service on your Mac is older than this page, which needs version 0.20.0 or later. | [Error] Version | Gofrado on your Mac needs an update for this page (0.20.0 or later). |
| VocabLogic.swift:212 | About forty words, one at a time. ... both keep a quick yes honest. | Good voice; long | About forty words, one at a time. Say whether you know each one. Some are not real words: they keep a quick yes honest. |
| VocabLogic.swift:140 | Not known, or not met | Fine | Fine as it is |

### 3.9 Notifications (today "Notices")

| Where | Today | What is wrong | Proposed |
|---|---|---|---|
| NoticesView.swift:53 | Notices | Second name | Notifications |
| NoticesView.swift:81 | Nothing yet | [Empty] Fine with :83 | Fine as it is |
| NoticesView.swift:83 | What your Mac has to tell you comes here: Make cards when a run ends, a backup that failed, ... Each topic is said at once, gathered for the digests, or kept here only, as you choose. | [Empty] "said", "digests" | Messages from your Mac come here, such as finished card runs and failed backups. Choose how each kind arrives in When notifications arrive. |
| NoticesView.swift:94 | Notifications from Gofrado are not allowed on this device, so notices wait here. Allow them in When notices are said. | [Error] Good step; words | Notifications are off for Gofrado on this device, so they wait here. Turn them on in When notifications arrive. |
| NoticesView.swift:97 | Your Mac does not notify this device, so notices wait here. Turn it on in When notices are said. | [Error] Good | Your Mac doesn't notify this device, so messages wait here. Turn it on in When notifications arrive. |
| NoticesView.swift:47 | When notices are said | "said" | When notifications arrive |
| NoticesView.swift:134 | No longer so: its source has said so since. | Hard | Out of date: its source has since updated it. |
| NoticesLogic.swift:19, :27 to :30 | In the digests / Gathered, and said together at the digest times. / Kept in the inbox. Never a notification. / Not kept at all. | "digest", "said" | In summaries / Sent together at summary times. / Shown in the inbox only. / Not saved. |
| NoticesLogic.swift:27 | A notification at the next check, outside quiet hours and within the day's limit. | Fine | Sent at the next check, outside quiet hours, up to the day's limit. |
| NoticesLogic.swift:178 to :189 | never checked in / checked in just now / ... | Hotel English | never in touch / in touch just now / last in touch \(n) minutes ago |
| NoticesLogic.swift:209 | That \(device) has push on, and this one has never given your Mac a token for push: it looks like the newer app. Taking its place ends push until that app checks in again. | Machinery | That \(device) gets instant notifications; this one doesn't. Taking its place stops them there until it opens Gofrado again. (Unsure: please check) |
| NoticesModel.swift:133 | A notification could not be shown: \(error) | [Error] No step | A notification could not be shown. Check Gofrado's notification settings. \(error) |
| NoticesModel.swift:142 | A digest could not be scheduled: \(error) | [Error] No step | A summary could not be scheduled. Open the app again later. \(error) |
| NoticesModel.swift:284 | The test is in the inbox, but this device does not allow notifications from Gofrado. | [Error] No step | The test is in the inbox, but notifications are off for Gofrado. Turn them on in Settings. |
| NoticesModel.swift:288 | It is said when the app checks in. | "said" | It appears when the app next contacts your Mac. |
| NoticeSettingsView.swift:83 | Allow them in System Settings, Notifications, Gofrado. | Good, but a link is better | Fine as it is, beside the existing button |
| NoticeSettingsView.swift:125 | Your Mac can reach this device by push: a test goes at once, even with Gofrado closed. Other notifications still go out when the app checks in ... | Machinery | Your Mac can notify this device at once, even with Gofrado closed. |
| NoticeSettingsView.swift:127 | Your Mac cannot wake this device, so a notification goes out when the app checks in with it: ... A test is said at once, whatever the rules. | Machinery; "said" | Notifications reach this device when you open Gofrado, or when the Check Gofrado notifications shortcut runs. |
| NoticeSettingsView.swift:164 | Topics set to the digests are gathered and said together at these times. A digest time in the quiet hours is said when they end. | Passive, "said" | Your Mac sends summaries at these times. A summary due in quiet hours comes when they end. |
| NoticeSettingsView.swift:191 | Nothing is said in the quiet hours (now ...): what comes in them waits until they end. | "said" | No notifications in quiet hours (now ...). They wait until the hours end. |
| NoticeSettingsView.swift:208 | Past the day's limit, topics said at once wait for the next digest. | "said" | After the day's limit, the rest wait for the next summary. |
| NoticeSettingsView.swift:238 | A topic a source names for the first time is kept in the inbox only, so that nothing new can sound on this device until you choose. | Long; passive | A new kind of message goes to the inbox only, until you choose how it arrives. |
| NoticeSettingsView.swift:265 | A device of this name checked in under another identifier: ... Taking its place gives this device its notifications and forgets the other. | Machinery | A device with this name was here before, probably this one before Gofrado was reinstalled. Take its place to get its notifications. |
| NoticeSettingsView.swift:281 | The Mac then notifies this device as it did the other, ... it is noted again, not notified, when it next checks in. | Long | Your Mac then notifies this device instead. |
| NoticeSettingsView.swift:330 to :337 | To have each digest bring everything up to its time, add an automation in the Shortcuts app ... | Fine as steps | Keep as numbered steps; move to the manual with a link here |
| NoticeSettingsView.swift:352 | Anything that can reach your Mac can post a notice. Anything that cannot, such as one of Claude's scheduled tasks, can leave one as a JSON file in this folder; ... | Machinery | To the manual |
| NoticeSettingsView.swift:386 | If its source posts again, the topic comes back, in the inbox only. | Fine | Fine as it is |
| NoticeSettingsView.swift:389 | No such topic | [Empty] No step | This kind of message no longer exists. Go back. |
| NoticeSettingsView.swift:480, :481 | Said in the general digests, at ... / Said at its own times, apart from the general digests. | "said" | Sent in the summaries, at ... / Sent at its own times. |

### 3.10 Visuals, Claude's use, odd places

| Where | Today | What is wrong | Proposed |
|---|---|---|---|
| VisualsView.swift:30 | Your Mac can't be reached. The pages kept on this phone still open. | [Error] Good | Can't reach your Mac. Pages saved on this phone still open. |
| VisualsView.swift:44 | No visuals yet | [Empty] Fine with :46 | Fine as it is |
| VisualsView.swift:46 | Pages put in the visuals folder on your Mac appear here. | [Empty] Passive; no how | Pages you save in the Visuals folder on your Mac appear here. |
| VisualsModel.swift:48 | Your Mac has no visuals folder set (GOFRADO_VISUALS_DIR). | [Error] Variable name | Your Mac has no Visuals folder yet. See Set-up in the manual. |
| VisualsModel.swift:49 | Your Mac's visuals folder is missing: \(folder) | [Error] No step | Your Mac's Visuals folder is missing: \(folder). Make it again, or choose another. |
| VisualsModel.swift:121 | Your Mac can't be reached, so \(item) can't be kept now. | [Error] No step | Can't reach your Mac, so \(item) can't be saved now. Try again later. |
| VisualsModel.swift:132 | \(item) was only partly kept: \(error) | [Error] No step | \(item) was only partly saved. Try again. \(error) |
| VisualsModel.swift:177 | The page sent changes the app can't keep. | [Error] Unclear | This page sent changes Gofrado can't save. |
| VisualsModel.swift:215 | A change made in a page could not be kept: \(message) | [Error] No step | A change on this page was not saved. Try again. \(message) |
| VisualPage.swift:283 to :301 | This page keeps no changes in the app. / The page asked for something the app does not know. / The page gave no changes. | [Error] These are answers to the page's script, likely not shown to a person (unsure) | Fine as they are if never shown |
| VisualPage.swift:100 | Not a file of this page. | [Error] As above | As above |
| VisualsView.swift:113, VisualPage.swift:50 | Keep on this phone | "keep" | Download to this phone |
| VisualsView.swift:107 | Remove from this phone | Fine | Fine as it is |
| ClaudeUse.swift:56 | The Mac keeps a count and a cost for each call to Claude, and no text: no prompt, no answer, no word, no title. | Good promise; "call" | Your Mac counts each use of Claude and its cost. It saves no text: no prompt, answer, word or title. |
| ClaudeUse.swift:99 | \(n) calls failed. | [Error] Fine: a count | Fine as it is |
| ClaudeUse.swift:105 | No calls. | [Empty] Fine | Claude was not used. |
| ClaudeUse.swift:110 | The service on your Mac is older than this page, which needs version 0.41.0 or later. | [Error] Version | Gofrado on your Mac needs an update for this page (0.41.0 or later). |
| CameraLending.swift:278 | No slowness seen. | [Empty] Odd | The link is fast enough. |
| ActionLayout.swift:123, BookFinder.swift:103 etc. | Working | Fine | Fine as it is |

### 3.11 Short status labels (empty values)

| Where | Today | What is wrong | Proposed |
|---|---|---|---|
| ArticlesShelf.swift:169, LibraryOrder.swift:104 | No day / No date it came in | [Empty] Fine; second is wordy | No date / No date added |
| FinishedDay.swift:14, LibraryView.swift:756, SectionEditor.swift:38 | Not known | [Empty] Fine | Fine as it is |
| LibraryOrder.swift:98 | No reading kept | [Empty] "kept" | No reading logged |
| LibraryView.swift:751 | Author not given | [Empty] Fine | No author |
| LibraryView.swift:846 | Give the day | A button: fine | Add the date |
| LibraryView.swift:930, :935 | Characters: none kept yet / Scanned pages: none yet | [Empty] Fine | Characters: none yet / Scanned pages: none yet |
| NoticesLogic.swift:49, :50 | Not known yet / Not asked yet | [Empty] Permission states | Not known yet / Not asked yet: fine |
| NoticesLogic.swift:145, :151 | no times / None | [Empty] Fine | Fine as they are |
| NoticesLogic.swift:161 | Off: not kept | [Empty] "kept" | Off: not saved |
| PagePhotos.swift:127 | None kept | [Empty] "kept" | None saved |
| PaperLogic.swift:202 | ... not found in the photographs ... | [Error] A count; fine | ... not found in the photos ... |
| PaperLogic.swift:277 | Not read from the page: the note's \(asked), filled in | Hard | Taken from your notes: \(asked) |
| FinishModels.swift:110, :121 | Nothing due | [Empty] Fine | Fine as it is |
| PaperModels.swift:214, PaperView.swift:516 | No page number / no number | [Empty] Fine | Fine as they are |
| BatchNoteView.swift:252, ScanAsYouGoView.swift:370 | No page noted | [Empty] Fine | No page given |
| BatchNoteView.swift:581, BookFinder.swift:154 | None of these | An answer; fine | Fine as it is |
| BookcaseScanView.swift:293 | Fill the photo with the shelf, from one upright to the other. Ornaments can stay; books behind them will be missing. Photos taken with the Camera app can be chosen together, top shelf first. | Good tips; semicolon | Fill the photo with the shelf, side to side. Books hidden behind ornaments will be missing. |
| ReadingShelvesView.swift:59, :60 | Swipe a book, or hold it, to ... | Good | Fine as they are |
| CardsSitting.swift:373 | ... already done in Anki: nothing was recorded for ... | Fine | ... already reviewed in Anki, so not sent again. |
| CardsTryout.swift:602, TryoutView.swift:342 | No flag | Fine | Fine as it is |
| TryoutStart.swift:16, TryoutView.swift:419 | A try-out. Nothing is sent to Anki. / Marks and flags stay in the try-out. Nothing is sent to Anki. | Good | Fine as they are ("Practice" if "try-out" goes) |
| EbookBarView.swift:111 | no length yet | [Empty] Fine | Fine as it is |
| PageScanView.swift:125 | No book: only read the pages | Fine | No book: read without saving |
| QueueView.swift:172, :229 | No source yet / Not set | [Empty] Fine | Fine as they are |
| TerrainPanel.swift:236 | not studied | Fine | Fine as it is |
| ArticlesShelf.swift:347 | Not Found | Not shown: the app compares the Mac's reply with it | Leave as it is |

---

**Counts in this table:** 522 rows in all, 181 tagged [Error] and 111 tagged [Empty] (`grep -c` on this file); 152 rows say "Fine as it is". A row that groups several lines counts once. My [Error] is wider than the lead's 84: it takes in form checks ("Give the section a name."), status lines ("Not lent yet") and the Mac-related warnings. To check coverage I matched every string a search for error and empty-page wording found (214 and 157 hits, many of them explanations) against the rows here; the ones left out are explanations, or short status labels listed in 3.11.
