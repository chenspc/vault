# Gofrado: release 0.48.0, your steps (2 December 2026)
#gofrado/releases

**The chat that reads this note is the lead's: https://claude.ai/code/session_01AyWSDbMdy611Yg3YsR3utc**

Begun by the lead of run 15, 1 December 2026, 21:42. **Not finished: run 15 is open until 10:30 on 2 December.** I add to this note as pieces pass. Your merge, test and deploy steps are written when the run closes; until then nothing below is merged, deployed or on your phone.

Before it: [[Gofrado - release 0.47.0 your steps 1 December 2026|Gofrado: release 0.47.0, your steps (1 December 2026)]], which you merged at 21:29 on 1 December. The rules and the state: [[Gofrado - the leads handover|Gofrado: the lead's handover]]. Your answers: [[Gofrado - questions for you 30 November 2026|Gofrado: questions for you (30 November 2026)]]. Every idea's row: [[Gofrado - ideas and plans the index from 30 November 2026|Gofrado: ideas and plans, the index (from 30 November 2026)]]. Every note: [[Gofrado - all the notes|Gofrado: all the notes]].

## Every piece, and where it stands

As of 13:23 on 2 December. **Every piece in the line is reviewed: 25 passed, and the release is cut at B-118-fix-1.** I bring this table up to date at every wake, about every 25 minutes while the run is open. The pieces are in the order they are built. "With the reviewer" means a second session is checking it; "Passed" means I have reviewed it and it is in this release.

| Piece | What it is | Where | Where it stands |
|---|---|---|---|
| N-04 | Books typed by hand on this iPhone: pages, stars, Reading and Finished; a book as a capture's source; `books.csv` | the app | Passed |
| B-110 | The Library is read again as soon as a book is removed | the app | Passed with its fix |
| B-110-fix-1 | A Debug-only name outside its fence, and what B-110's checks missed | the app | Passed, and with it B-110 and N-04 can be merged |
| B-109 | A note's file says its two times with the zone | your Mac | Passed |
| V-06 | The service and the app are 0.48.0 | both | Passed |
| S-15 | The five pages' bars: the titles in the middle, the cog in one place, a shelf's name once | the app | Passed, with one want open |
| S-17 | "Sent to …" leaves smoothly | the app | Passed by its checks and by reading |
| R-38 | The review's look: no grey strip under the bottom buttons, the card in the screen's middle when opened, a sign for a full entry | the app | Passed, with one small thing short of the brief |
| S-21 | Opened and upright, the half that goes on from the cover screen stands on top | the app | Passed on the stand-in |
| B-112 | The plan before "Add to word bank" says which page a cut sentence wants | your Mac | Passed |
| W-12 | The Mac's messages on the way to the word bank, in the app's words; and a check that holds the service to the list | your Mac | Passed |
| B-114 | A removed book leaves the Mac's lists and its shelves by a rule while it waits in Recently Deleted | your Mac | Passed |
| B-116 | An Apple News note's author is not its paper, and the link's look-up uses all that Apple's page gives | your Mac | Passed |
| Z-04 | The sweep of run 14, the service | your Mac | Passed, with one line left whole |
| N-05 | Pages read, logged on this iPhone; two streaks counted there, Reading and Word collection; `reading.csv` | the app | Passed, with one line short of the brief |
| S-18 | Capture's three buttons: Paste, Scan, Photos; a paste reads its note at once; Paste is there when the system's button is not | the app | Passed, with Paste's size to choose |
| B-113 | One tap from a cut sentence to the page it wants, and the check again by itself | the app | Passed |
| S-20 | From Capture, a barcode sets the passage's source | the app | Passed |
| B-115 | A removed book's blank place on the drawn shelf, and the Library read again after every removal | the app | Passed |
| B-117 | The phone reads an Apple News note as the Mac now does, and "Mark words" asks about the link too | the app | Passed |
| N-06 | The Exercise ring, read on this iPhone and saved nowhere; a word of the day from his own captures; `exercise.csv` | the app | Passed |
| N-07 | The finish. What this iPhone holds; Start afresh; a passage from Siri or Safari lands on the iPhone; the whole set of pictures | the app | Passed |
| B-118 | While this iPhone's space is shown, the Mac's mode reads no ring and sends none | the app | Passed with B-118-fix-1 |
| Z-03 | The sweep of run 14, the app | the app | Passed for what it did; eight of its lines wait for the next sweep |
| B-118-fix-1 | The swap reaches the model from the switch itself | the app | Passed |

## The run so far

- Opened at your word of 21:00 on 1 December, until 10:30 on 2 December, so that the workshop does not stand idle while you merge and try 0.47.0. Release 0.47.0 was cut at S-16 (the app) and B-111 (your Mac); everything built after that is in this note
- 21:02: **B-110 held** (the Library read again after Remove). It names a Debug-only helper in a file every build compiles, so a Release build would not compile. Its fix, B-110-fix-1, has been building since 21:27; B-110 and N-04 are merged only with it
- 21:42: **N-04 passed** (the space's books)
- 22:10: **B-109 passed** (a note's two times say their zone)
- 22:00, from your try of 0.47.0 (your comment under question 98): a book you removed stays on the Reading shelf, because your Mac builds that shelf from your reading marks and a removal never touches a mark. Two pieces come into tonight's line for it, **B-114** (your Mac) and **B-115** (the app): while a removed book waits in Recently Deleted it is off every list and off Reading, Finished and the shelves by a rule, with its place kept blank; Restore puts it back. They do not need your answers to 102 and 103: those two become pieces of their own when you answer
- 23:28: **B-110-fix-1 passed**, so B-110 and N-04 can be merged. **V-06 passed**: the app is 0.48.0 (4800), your Mac's service 0.48.0. No Release build was made by anyone: the workshop's settings do not allow one yet (question 106)
- 00:22 on 2 December: **S-15 passed** (the five pages' bars), with one want open: with the phone opened, the five cogs are not in one place on the workshop's stand-in (questions 107 and 108)
- 00:48: **S-17 passed** by its checks and by my reading of it; nobody has watched it move (the workshop may not record the simulator: question 109)
- 00:51, your comments on 0.47.0's Must try, and 00:55, your word on the opened phone held upright. Three pieces came into the line from them: **S-21** (upright, the half that goes on from the cover screen stands on top; building since 00:59), **B-116** (your Mac: an Apple News note's author is not its paper; the link's look-up uses all that Apple's page gives) and **B-117** (the app's half of it, and "Mark words" asks about the link too). My reply is under each of your comments in the 0.47.0 note; questions 110 and 111 ask you to try two things once more
- 02:09: **R-38 passed** (the review's look), with one small thing short: opened with the buttons at the bottom, the count at the top is still a little left of the screen's middle. S-21 was built by 01:48 and is with the reviewer; its builder found that a turn of the stand-in keeps the typed words and an open page
- 02:36: **S-21 passed** on the workshop's stand-in (upright, the half from the cover screen on top); the Duo itself is yours to try first. B-112 and W-12 are built, B-114 is building
- 03:03: **B-112 passed** (the preview says which page a cut sentence wants). **W-12 passed as built** (your Mac's sentences in the app's words), but it changed the sentences in `finish.py`, the word bank's writer, which by your rule needs your go-ahead: I briefed that without asking you, and the fault is mine. Twenty-six lines, all of them words shown to you and none of what the writer does: question 116. B-114 is built and with the reviewer; B-116 is building
- 03:10: your answers 116 and 117, both as suggested. **W-12 is ready to merge.** "Anthropic's content filter" goes into your Mac's sweep (Z-04), which now follows B-116 in the line
- 03:12: **B-114 passed** (your Mac's half of the removed book): while a removed book waits in Recently Deleted it is out of the library's list and off Reading, Finished and the shelves by a rule, each with a gap in its place. Three small things go to your Mac's sweep. B-116 was built in fifteen minutes and is with the reviewer; N-05 is building
- 03:29: **B-116 passed** (your Mac's half of the Apple News note): the author is no longer taken for the paper, and the link's look-up uses Apple's own line and the title's end before it says "Apple News". Whether it mends your own links nobody here can tell: no page of theirs was opened. N-05 has been building since 03:09; your Mac's sweep follows it
- 04:50: **N-05 passed** (pages read and the two streaks on this iPhone), with one line short of its brief: Settings does not yet say that a new day starts at 06:00. N-06 carries that line. Your Mac's sweep (Z-04) was built by 04:32 and is with the reviewer; S-18 (Capture's three buttons) has been building since 04:32
- 04:53: **Z-04 passed** (your Mac's sweep), with one line left whole: the check for "bring back" was to let a word stand between, and that would have meant changing a sentence of `finish.py`, which my brief rightly forbade. The fault is the brief's; question 118 asks you about that one sentence. Your Mac's side of this release is complete: 2,517 tests passed
- 06:37: **S-18 passed** (Capture's three buttons: Paste, Scan, Photos; a paste reads its note at once), at level 3: I read its code line by line. One thing is short of what I asked: the system's Paste button is about 40 by 33 points and cannot be made larger, so it is smaller than Scan and Photos (question 119). Nothing of it has been on a phone, and the camera cannot be driven in the workshop. B-113 and S-20 are built and wait for the reviewer, who is now the narrow place; B-115 has been building since 06:16
- 07:03: **B-113 passed** (one tap from a cut sentence to the page it wants). With B-112 on your Mac, a row of "Add to word bank" whose sentence was cut at a page's edge now has a button to photograph that page, and asks your Mac again by itself afterwards, keeping your ticks. The camera coming up at once is read in the code only. S-20 is with the reviewer; B-115 has been building since 06:16
- 07:30: **S-20 passed** (from Capture, a barcode sets the passage's source): touch and hold on Scan gives "Scan a page" and "Scan a barcode". The barcode's camera and all that follows it are read in the code only. B-115 was built at 07:10 and is with the reviewer; B-117 has been building since 07:10
- 08:22: **B-115 passed** (the app's half of the removed book): the drawn shelf keeps a blank place where a book in Recently Deleted stood, counts it in nothing, and fills it at Restore; the Library is read again after every removal. With B-114 on your Mac this answers your comment under question 98. B-117 was built at 08:18 and is with the reviewer; N-06 has been building since 08:18
- 08:28: **your word: run until 11:30.** The run's end is moved from 10:30 to 11:30 (set at 08:29). By today's session lengths that is enough for N-06 and N-07 to be built and reviewed, N-07's check coming at about 11:05. It is not enough for the app's sweep (Z-03): it would be built between about 11:05 and 11:40, and its review would run to about 12:20. At 11:30 the workshop stops starting sessions, and one under way finishes by itself
- 08:54: **your word: until 12:30.** The run's end is moved to 12:30 (set at 08:54). By the same estimate that is enough for everything in the line: the app's sweep (Z-03) built between about 11:05 and 11:40 and checked by about 12:20. A small fix piece fits only if a fault shows early
- 08:56: your question, whether your Mac's side can be deployed already. Yes: part 1 of "Your steps" below was written at 08:57
- 09:16: **B-117 passed** (the app's half of the Apple News note): the phone reads the note as your Mac now does, "Mark words" asks about the link in the background, and "Title from the link" no longer replaces what the note gave. All eight planted faults caught. It needs nothing changed on your Mac, so your deploy stands. N-06 was built at 09:10 and is with the reviewer; N-07 has been building since 09:10
- 09:31: **"Mac merged".** Your Mac's `main` on GitHub is `piece/Z-04` and your MacBook's folder holds the same files (part 1 of "Your steps")
- 09:45: **N-06 passed** (the Exercise ring and a word of the day on this iPhone). Beside it the builder and the reviewer found an older fault, there since 0.47.0: if "Exercise from your ring" is on under "On my Mac" and you switch to the try-out without closing the app, your Mac can still be told the ring's minutes while the space is shown. I read it in the code and wrote a piece for it at 09:44, **B-118**, which now stands after N-07 and before the sweep. Until it is on your phone: close the app and open it again after switching
- 10:22: **your word: run until 1:30 pm.** The run's end is moved to 13:30 (set at 10:22). N-07 was built at 10:10 and is with the reviewer; B-118 has been building since 10:11; the sweep follows it. By today's session lengths the sweep is built by about 12:10 and checked by about 12:50, so everything in the line is done before 13:30, with room for one small fix piece if a review asks for one
- 11:28: **N-07 passed** (the try-out's finish): what this iPhone holds in one sentence, Start afresh, and a passage from Siri or Safari landing on the iPhone. With it the try-out's seven pieces are all in. B-118 has been with the reviewer since 11:09; the sweep has been building since 10:34
- 12:44: **B-118 held** (the ring's watch). I was late to it: this chat stood still from 11:28 to 12:41, and B-118's check had been in since 11:32. Its rule and its checks are right, but the reviewer found, and I agree, that the app is most likely never told of a switch made while it is open: the telling hangs on a part of the screen that is itself swapped. If so, B-118 alone would make one thing worse than 0.47.0: an app opened in the try-out and then switched to "On my Mac" would leave the ring unread until it is next opened. So B-118 is merged only with its fix, **B-118-fix-1**, written at 12:43 and queued after the sweep: the switch itself tells the app. The sweep (Z-03) was built at 11:31 and is still with the reviewer
- **What else of "On my Mac" still asks your Mac while the try-out is shown** (B-118's builder listed it; none of it reads Health): the Mac's state, the thoughts that wait and the notices, which the try-out runs on purpose by your answer 1; a silent push's check-in and notices; the push token at each launch; Siri's "Check Gofrado notifications", which does not look at which mode is shown. The try-out's Home says "Nothing here is sent to your Mac": that is true of what you save in the try-out, and these are the exceptions on the Mac's side
- 13:05: **Z-03 passed for what it did** (the app's sweep): the checks that eight of tonight's reviews found missing are now there, with a few small changes you can see. Eight lines of its brief are left whole and open the next sweep: I had added a line to it from each review until it was too large for one session. B-118-fix-1 was built at 12:57 in thirteen minutes and is with the reviewer; I have read its change, three small edits, and it does what the brief asked
- 13:22: **B-118-fix-1 passed**, so B-118 and the sweep are in with it. All eight faults the reviewer planted were caught. **The run's line is finished: 25 pieces passed, none failed, and the release is cut at B-118-fix-1.** Part 2 of "Your steps", the app's, is written below
- The line at 01:01 on 2 December, in order: R-38 (built, with the reviewer), S-21 (building), B-112, W-12, B-114, B-116, Z-04, N-05, S-18, B-113, S-20, B-115, B-117, N-06, N-07, Z-03 (as changed at 03:10: your Mac's sweep moved up). N-07 and the app's sweep most likely fall out of this run

## What is in it

| Piece | What it does | Level | Verdict |
|---|---|---|---|
| N-04 | On this iPhone: books typed by hand, with pages, stars, Reading and Finished; a book as a capture's source, with nothing chosen for you; `books.csv` in the export. Clear on this iPhone now asks when tapped words are held | 2 | Passed |
| B-110 | After Remove, and after a book is added, the Library is read again at once | 2 | Passed with B-110-fix-1 |
| B-110-fix-1 | The Debug-only name B-110 left outside its fence is inside it, and a check now reads the source for such names. A removal stands when the reading after it fails. An older reading of the bookcases no longer puts an older Library back. The app: 5,918 checks pass (5,898 before) | 2 | Passed |
| V-06 | The app is 0.48.0 (4800); your Mac's service is 0.48.0 | 1 | Passed |
| S-15 | On the cover screen all five titles stand in the middle and the cog is first on the rail in one place on all five; Home and Notes gain the cog. Opened, Capture's cog leaves Thought and Passage and stands where Library's does. A shelf's list says its name once. The app: 5,966 checks pass (5,918 before) | 2 | Passed; opened, the cogs' place is question 107 |
| S-17 | On Capture's two boxes the card under them ("Sent to …") rises in and fades, and after its five seconds slides away while the boxes grow into its place, over a third of a second. With Reduce Motion it fades only. The app: 5,997 checks pass (5,966 before) | 2 | Passed; the movement seen by nobody yet |
| R-38 | In a review of cards, no grey strip under the four answer buttons. Opened with the buttons at the bottom, the card and the buttons stand in the screen's middle. On an answer, a card with a full entry shows a small sign beside its headword. The app: 6,098 checks pass (5,997 before) | 2 | Passed; the count at the top not yet in the middle |
| S-21 | Opened and held upright, on Capture and on Library the half that goes on from the cover screen (Capture's boxes, the Library's front) stands on top and the other half underneath. On its side, as before. A turn keeps what each half shows. The app: 6,128 checks pass (6,098 before) | 2 | Passed on the stand-in; nobody here has a Duo |
| B-112 | Before "Add to word bank", your Mac says for a sentence cut at a page's edge which page would make it whole: before or after, its printed number, the book. Nothing is written by it. Your Mac: 2,456 tests passed (2,419 before) | 2 | Passed; you see it with B-113 |
| W-12 | On the way to the word bank your Mac's sentences say "Captured words", "your word bank", "photo" and "saved", no longer "the queue", "the knowledge base", "photograph" and "kept". A check holds six files to the app's list of words. Your Mac: 2,465 tests passed (2,456 before) | 2 | Passed; the words in `finish.py` with your go-ahead of 03:10 (answer 116) |
| B-114 | While a removed book waits in Recently Deleted, your Mac leaves it out of the library's list and off Reading, Finished, the shelves by a rule and the shelves of chosen books, and says a gap where it stood. It stays listed only through a spine on a bookcase from a photo, and Remove's answer then says so. Restore puts it back in its place. Your Mac: 2,482 tests passed (2,465 before) | 2 | Passed; you see it with B-115 |
| B-116 | In an Apple News note the last line before the link is the paper and the lines before it the author; an issue in brackets is taken off the paper's name. The link's look-up takes the paper from the article's page, then Apple's own line, then the end of Apple's title, then the link's host, and says "Apple News" only when none names one. A paper the phone sends is kept. Your Mac: 2,503 tests passed (2,482 before) | 2 | Passed; you see it with B-117 |
| N-05 | On this iPhone: pages read today are logged on a book's page and can be removed; a marked passage counts once a day; Home shows Streaks (Reading and Word collection) by your Mac's rules, with the day turning at 06:00; Review shows the two maps of the year. The export gains `reading.csv`, and the app's folder shows in the Files app (the two keys of answer 101). The app: 6,784 checks pass (6,128 before) | 2 | Passed; the Settings line about 06:00 comes with N-06 |
| Z-04 | Your Mac's sweep. A note with a line too long is marked and its source left out, where your Mac answered with an error. The five sentences of a withheld reply say "Anthropic's content filter" (answer 117). A new shelf's preview and the years leave out a book that waits in Recently Deleted. A gap's pages are the photographed item's first. Two tests' published book is a made-up one. Your Mac: 2,517 tests passed (2,503 before) | 2 | Passed; "bring back" is question 118 |
| S-18 | On Capture, with the passage's box awake and empty, three buttons stand over it by their symbols: Paste, Scan, Photos. A paste reads on the phone the note that Apple Books or Apple News adds under copied text: the box holds the passage without the note, and the source's row names the book or the article as "read from the copied text". A source you set yourself stays. Nothing is marked until "Mark words". Scan opens the camera at once and Photos the photo chooser; the pages' review then comes without its top form, its book being the row's source. Where the system gives no Paste button, the app's own stands in its place. The app: 6,843 checks pass (6,784 before) | 3 | Passed; Paste's size is question 119 |
| B-113 | Before "Add to word bank", a row whose sentence was cut at a page's edge has a button under your Mac's words: "Take a photo of page 76", or "of the page before" or "after" when your Mac has no number. A tap opens the scanner on that book and page with the camera up; saving the page closes it, and your Mac is asked again by itself, with your ticks and typed words kept. Nothing is added to the word bank by it and no photo leaves the phone. With a Mac older than 0.48.0 there is no button. The app: 6,894 checks pass (6,843 before) | 2 | Passed; the camera's part is yours to try |
| S-20 | On Capture, touch and hold on Scan shows a small menu: "Scan a page" and "Scan a barcode". A plain tap is still the camera for pages. "Scan a barcode" opens the book finder already on its scanner; the book you choose there becomes the passage's source and you are back on Capture. A book you already have is not added again. Cancel changes nothing. The app: 6,931 checks pass (6,894 before) | 2 | Passed; the barcode's camera is yours to try |
| B-115 | The drawn shelf at the Library's top keeps a blank place, as wide as its spine, where a book in Recently Deleted stood. The place is in no count, no list and no search; Restore fills it, and "Delete now" closes it. The Library is read again at once after Restore, "Delete now", "Remove it from the bookcase" and "Remove it from the shelf". The question before a removal says what your Mac now does. With a Mac older than 0.48.0 all is as before. The app: 6,973 checks pass (6,931 before) | 2 | Passed; on your own shelves it is yours to try |
| B-117 | The phone reads an Apple News note as your Mac now does: the last line before the link is the paper, the lines before it the author, and an issue in brackets is taken off the paper's name. "Mark words" also asks your Mac about the link, in the background: the row gains the article's day, and a paper only when the note named none; the marking never waits for it. In the source's sheet "Title from the link" fills empty fields and replaces nothing, and one line under it says where the paper's name came from or why none was found. The app: 7,078 checks pass (6,973 before) | 2 | Passed; your own excerpts and links are yours to try |
| N-06 | On this iPhone: a switch "Exercise from your ring" in the space's Settings, off at first. Turned on, Home has an Exercise row and Review its map; the ring's minutes are read from Health when a page shows them, held only while the app is open, and written only into `exercise.csv` when you export. Home shows a word of the day from your own captures, the same all day. Every export is now left out of the phone's backups. Settings says that a new day starts at 06:00 (N-05's missing line). The app: 7,923 checks pass (7,078 before) | 2 | Passed; real Health is yours to try |
| N-07 | On this iPhone: Settings says what this iPhone holds in one sentence, and since when. "Start afresh" sets the whole space aside on the phone and opens an empty one; nothing is erased, and a line counts the earlier spaces (no page brings one back yet). "Read a passage" and "Read a page or screenshot", from Siri, Shortcuts or Safari's share sheet, land in this iPhone's Capture when the try-out is chosen, and nothing goes to your Mac. Home no longer says "soon" of what is there. The app: 7,999 checks pass (7,923 before) | 2 | Passed; Siri, Safari and a real Start afresh are yours to try |
| Z-03 | The app's sweep. On this iPhone: a thought Siri captured shows at once on the open page; a tick or a removal in Captured words that cannot be saved says "Not saved."; a captured word is bold in its sentence only as a whole word; Reading and Finished are ordered by the moment of the mark. With "On my Mac": the question before removing a book ends "Restore puts it back in its place." Under the hood: the checks eight reviews found missing, dead code gone, a fixture's published book made up. The app: 8,080 checks pass (8,032 before) | 2 | Passed for what it did; eight lines wait for the next sweep |
| B-118 | A fault of 0.47.0 mended: with "Exercise from your ring" on under "On my Mac", the app went on reading the ring and telling your Mac after a switch to the try-out, until it was closed. Now the Mac's side of the ring rests while the try-out is shown, and wakes when "On my Mac" comes back, reading and sending at once. The switch, your Mac's record and the days already sent are untouched. The app: 8,032 checks pass (7,999 before) | 2 | Passed with B-118-fix-1 |
| B-118-fix-1 | B-118 heard of a switch through a part of the screen that is itself swapped, and so most likely never heard. Now the switch itself tells the app, in the one place where the mode changes. The app: 8,098 checks pass (8,080 before) | 2 | Passed |
| B-109 | A note's file for Obsidian says `created` and `exported` with your Mac's offset from UTC, `…+00:00` in winter and `+01:00` in summer. The store, the file's name and files already written are as before. Your Mac: 2,419 tests passed (2,409 before) | 2 | Passed |

## Must try

> **"Your Mac asleep" (the lead, 2 December, 15:44, at your question):** it need not sleep. I wrote "asleep" for "out of reach of the phone". For the lines of N-04 to N-07 it is enough to turn Tailscale off on the phone. Turning off only the phone's WiFi is not enough: Tailscale goes on over mobile data. The one difference: with Tailscale off on the phone the app's askings fail at once; with the Mac silent and the phone's Tailscale on (the Mac asleep, or Tailscale or WiFi off on the Mac) each asking waits out its limit first, six seconds for the Mac's state. Once, if you like, try the try-out that way too and tell me if anything stands still.

- [x] **N-04.** With your Mac asleep, on this iPhone: Library, "Add a book", twice; give one four stars; mark one Reading and the other Finished with a day
> With Tailscale off on the Mac. I can’t add a book via “scan the cover” or “scan teh barcode”. So two books are manually added. Adding the book by typing in the title and author results in a hanging state. I see “Your Mac can’t be reached. The request timed out” 
> Please add quotation mark to “on this iPhone” or make the text bold next time. It’s so confusing and difficult to figure out that it needs to be in the mode “on this iPhone” to make any of the N-04 test work. I tried the test again once in this mode. I noticed two things for improvement. 
> 1. In the page, the choices are reading, finished, or neither. In the library, “reading” becomes “being read”. I think “reading” is fine even though grammatically “being read” aligns better with “finished”. 
> 2. For choosing a day, there is this silly inter face of “A day/A year/Not known”. I think we should just give it a calendar style choice (what we already have under then “A day” tab). And a clear button (“x”) once a day is chosen, which removes the need of “not know”. If we want to distinguish A day or a year, we just add an option to not input the day or month in the picking. Find a good design for this as opposed to a sloppy one like the one in place.
> **The lead, 2 December, 20:10:** Three things.
> - **My line was unclear, and that cost you a try.** "on this iPhone" was meant as the mode's name and read as "on the phone", so your first try ran in "On my Mac" with the Mac silent. From now on a Must-try line begins with its mode, in bold and in quotation marks. What you saw on that first try (no scanning, a typed book waiting and then "can't be reached") is the Mac's mode as built with the Mac silent. Whether it should do better is question 121.
> - **"Being read"** becomes "Reading" wherever a book's mark is shown, in both modes. A small piece of run 16.
> - **The finished day.** Agreed. The control is shared by both modes, so both gain. A piece of run 16 replaces the three tabs with one row: "Finished" with its day, or "Add a day". A tap opens the calendar you have under "A day", with one switch above it, "Only the year", which turns the calendar into a list of years. Once a day or a year is set, an "x" on the row clears it, and "Not known" goes. A month and a year without a day would need a new kind of value on your Mac: I leave it out unless you want it. You see pictures of it before the next Must try; say now if you want it otherwise. 
- [x] **N-04.** On Capture, mark a passage, tap two words, choose one of your books under Source, and capture: the words carry its title
> Without “On this iPhone” mode, the scan pages function doesn’t work. I guess this is due to Claude can’t be reached. But I think it would be better to directly fall back to iPhone’s text recognition when the server/internet is known to be unavailable – either the failue or waiting for a time-out is annoying. 
> If I try to type or paste in text, the Mark words function doesn’t work. So there’s no way I can tap words as selections. 
> After turning on “on this iPhone”, I could captured the two words with the offline books added in the previous step.
> **The lead, 2 December, 20:10:** That is the Mac's mode with the Mac silent: scanning a page, "Mark words" and capturing a word each ask your Mac and wait for its limit, and nothing of a captured word is kept for later (only a thought is). You ask that the phone carry on by itself at once when the Mac is known to be away. I agree that it is the better behaviour. It is more than a small mend, so it is question 121, with my suggestion. 
- [x] **N-04.** The space's Settings, "Export everything", and open `books.csv` in Numbers
- [x] **N-05.** With "On this iPhone (try-out)" and your Mac asleep: Library, open one of the books you typed, and under "Pages read today" log pages 1 to 12. Right: "pages 1 to 12" stands there with Remove, and on Home Reading has its tick and "12 pages"
- [x] **N-05.** The same mode: on Capture paste a passage, "Mark words", tap a word and capture it. Right: on Home Word collection has its tick and "1 word", and Reading's line counts the passage and the word
- [x] **N-05.** The same mode: Review. Right: two maps of the year, Reading and Word collection, with today filled
- [x] **N-06.** With "On this iPhone (try-out)" and your Mac asleep: Settings, turn on "Exercise from your ring". Right: Health asks once; Home then has an Exercise row with today's minutes against your goal, and its tick once the ring is closed
> I turned it on without, Health didn’t ask anything. I can see the Home Exercise row with minutes and it probably will tick once it’s closed. 
> **The lead, 2 December, 20:10:** Right as it is. iOS asks once for an app, and it asked when you turned the ring on in "On my Mac" (0.47.0). My line should have said "asks, if it never has".
- [x] **N-06.** The same mode: Review. Right: a third map, Exercise, for the year, with its minutes for the week, the month and the year
- [x] **N-06.** The same mode: Home. Right: "Word of the day" shows a word you captured on an earlier day, with its sentence, the same all day, and "Its meaning comes from your Mac."
> I can see “Its meaning comes from your Mac” without the actual meaning.
> **The lead, 2 December, 20:10:** As built: the try-out holds no meanings, and that sentence was meant to say so. It reads as a promise instead. A small piece of run 16 rewords it: "No meaning here yet: meanings are made on your Mac." Once Claude from the phone is in, a word explained there takes its place. 
- [x] **N-06.** The same mode: Settings, "Export everything", then Files. Right: `exercise.csv` is in the folder, in a file of its own, and the read-me says what it is. Settings also says "On this iPhone a new day starts at 06:00."
- [x] **N-07.** With "On this iPhone (try-out)" and your Mac asleep: Settings. Right: under "What this iPhone holds", one sentence counts your thoughts, words, books and days of reading here, and says since when
- [x] **N-07.** The same mode: "Export everything" first, then "Start afresh" and confirm. Right: the pages are empty, the sentence says "Nothing on this iPhone yet.", and a line says one earlier space is set aside. Nothing is erased, but no page brings the earlier space back yet
- [x] **N-07.** The same mode: from Safari, share a paragraph with your "Read a passage" shortcut. Right: Gofrado opens on this iPhone's Capture with the passage marked and the page's title in the Source row; nothing goes to your Mac
> The passage is in but no source detected.
> **The lead, 2 December, 20:10:** Not a fault of the app: my line promised too much. Your share-sheet shortcut hands over the text alone ([[Gofrado - the Shortcuts set up and tested 23 November 2026|Gofrado: the Shortcuts, set up and tested (23 November 2026)]], section 4: Text only, Title and Link left empty), so there is nothing to make a source from, in either mode. A source needs the page's link or name handed over with the passage. Whether Safari gives a shortcut both a selection and its page I do not know. I read Apple's documentation and give you steps to try under Try later of the next release. Row 89 in the index.
- [x] **N-05.** The same mode: Settings, "Export everything", then the Files app, On My iPhone › Gofrado. Right: the folder is there (the app's folder shows in Files from this release) and holds `reading.csv`

- [x] **B-110.** Add a book in the app, open it and remove it: its page closes and the Library is right at once, "Recently Deleted" there, with no pull and no change of tab. Then the same with the book opened from the shelf's drawing, where you saw the fault
- [x] **S-18.** With "On my Mac": Capture, tap "Or type a passage". Right: Paste, Scan and Photos stand over the box by their symbols, and they, the box and the source's row are all above the keyboard
> The Paste icon has been very inconsistent. Sometimes, it does appear when the box was first tapped when the app is freshly opened. Sometimes, after the app is freshly installed and openned and passage field is tapped for this time, the paste icon is smaller than the other two in size. I think this is due to that sometimes there is nothing in the clipboard. Once there is something to paste, the paste icon gets bigger and only then the size of the paste button is the same as the other two (camera and photos). I know you mentioned about the size problem during the implementation. I’m not sure if this is useful informaiton to help you solve it. One thing confusing is that regardless small or big, the paste button is bright as opposed to dimmed when nothing to paste and bright when there is something in the clipboard. (Or maybe it is considered there is always somthing in the clipboard given that I don’t know how to clear it. When I see a bright small paste button, something I can bring up the paste option after long press in the passage field, but the normal paste results in nothing)
> I later find a reproducible way to get the small and big paste icon. Close the app from the switcher. Open the app from fresh, tap the passage field, you get a small paste button. Swipe up to leave the app. Come back, you can see the small button becomes big. 
> An independent issue: I would like to move the Capture at the top from middle to left so that it stays in the same position as the title text of the other tabs on the cover screen, and the same position as the Library tab title when screen is open.
> **The lead, 2 December, 20:10:**
> - **Paste.** This is useful, and it unsettles what I told you in question 119. The builder found the small size (about 40 by 33 points) and nothing that enlarged it. The workshop's pictures are always of a fresh start, which is your small case, so nobody there saw the large one. Two readings fit what you saw, and I do not know which is true: the system's button drawn at two sizes, or two different buttons (the system's small one at a fresh start, and the app's own, which is 52 by 44, after you come back). A piece of run 16 has the builder reproduce your two steps and make it one button of one size from the first moment, with a tap that always pastes when there is something to paste. Why it is bright with nothing to paste is looked at in the same piece. If the system's button cannot be made steady, I come back to you with the choice of question 119.
> - **Capture's title to the left.** I need one thing from you first: question 122. In the workshop's pictures all five titles stand in the middle on the cover screen, so I cannot see the difference you see. 
- [x] **S-18.** The same mode: copy an excerpt in Apple Books or Apple News and tap Paste. Right: the box holds the passage without the note under it; the source's row names the book or the article, with "read from the copied text"; nothing is marked until "Mark words", and the marked page keeps that source
- [x] **S-18.** The same mode: tap Scan. Right: the camera is up at once with no form before it; after a page, the review comes with one line at its top where the form was. Cancel in the camera: you are back at the box, awake
- [x] **S-18.** Paste itself is smaller than its two neighbours: say whether it is easy enough to hit (question 119). If the place where Paste stands is ever empty again, tell me what you did just before: the app's own Paste should now stand there
> See previous answer on this. 
- [x] **S-20.** With "On my Mac": Capture, tap "Or type a passage", then touch and hold Scan. Right: a small menu of two, "Scan a page" and "Scan a barcode". A plain tap still opens the camera for pages at once
> The quick acces to “scan a barcode” is a great way to quickly add a book. (Can you add scan cover too as a third option in the dropdown?) However, I noticed that in the Library page there isn’t a quick way to add a book. The quickest I can find is to press “All books” and then there’s the “Add a book….” button. I think adding a “+” icon beneath the cog for adding a book would be a good solution for now.
> **The lead, 2 December, 20:10:** Both taken for run 16: "Scan a cover" as the third item under Scan's hold, and a "+" on the Library's rail under the cog that opens "Add a book…". 
- [x] **S-20.** The same mode: choose "Scan a barcode" and point at a book's barcode. Right: the scanner is up at once ("Point at the barcode"); your Mac's books for that code are listed; tap one, and you are back on Capture with the box awake and the source's row naming that book. A book you already have is not added a second time
> I noticed that adding a book (regardless by cover, barcode, or manual input) will create a Bear note. I don’t think this is the desired behaviour nor expected.
> **The lead, 2 December, 20:10:** It is by an old design, not a slip. Since the first reading capture, a book the app meets for the first time gets a Bear note with its title, and its author on the first line: the raw note of a book you are reading (`books.py` on your Mac). With a Library of every book you own, that is clutter. When the note should be made instead is question 120. The notes made for the books you added today are yours to trash: I delete nothing in Bear. 
- [x] **S-20.** The same, and Cancel in the scanner. Right: back on Capture, the source as it was
- [x] **B-115** (with B-114; your comment under question 98). With "On my Mac": Library, remove a book that stands on your Reading shelf. Right: its spine goes at once and its place stays blank; the shelf's count is one less; the book is in no list; "Recently Deleted" has it
- [x] **B-115.** The same mode: in Recently Deleted, Restore it. Right: back on the Library's front it stands in its place again, with no pull and no change of tab
- [x] **B-115.** The same mode: remove another, and "Delete now" in Recently Deleted. Right: the blank place closes
> The book leave a blank on the shelf after I “Remove this book from the library” and reappeared at the same position after I press “Delete now”. Now, it has no option to be deleted. Is this expected behaviour?
> There is no way to select multiple books in the Recently Deleted list to delete now together. I think we need a select option like in apple photos. once select is activated, there should be a select all option inside, then one can decide to delete now or restore all.
> **The lead, 2 December, 20:10:**
> - **It came back:** today's rule, and the very case of your answer 102. "Delete now" removes the app's own record of the book. A book that your word bank or a reading record still names is then listed again from those, and it has no "Remove" because the app holds no record of it to remove. My line ("the blank place closes") is right only for a book that nothing else names; I should have said so. The "Hidden books" piece of run 16 ends it: a removed book stays off the shelves whatever names it, and a book known only from your word bank gets "Hide", so this one can go too.
> - **Select in Recently Deleted:** taken for run 16: Select, Select All, then Restore or Delete Now for those chosen, as in Photos. 
- [x] **B-117** (with B-116; your comments under S-16, B-111 and B-108). With "On my Mac": Capture, paste your signed Apple News excerpt with its note. Right: the box holds the passage without the note, and the row names the article and its paper, not its author
- [x] **B-117.** The same mode: tap "Mark words". Right: the words are marked at once; a moment later the row gains the article's day, if your Mac finds it; the title and the paper stay as the note gave them
- [x] **B-117.** The same mode: open the row. Right: the sheet is on Article, the title whole, the paper right. Turn "Title from the link" on: nothing gets worse, and one line under the switch says where the paper's name came from or why none was found
- [ ] **B-118 and its fix.** With "Exercise from your ring" on under "On my Mac": switch to "On this iPhone (try-out)", move for a few minutes, and switch back to "On my Mac" without closing the app. Right: Exercise shows the new minutes at once, and your Mac has them a moment later. That the ring rested while the try-out was shown cannot be seen: it rests on the checks
> **The lead, 2 December, 20:10:** Not ticked and no comment: I take it as not tried yet. It stays open; it needs a few minutes of moving.
- [x] **V-06.** After the install, Settings shows 0.48.0 (4800), and Test connection names your Mac's service as 0.48.0
- [x] **S-15.** On the cover screen go through the five tabs: each title is in the middle, and the cog is first on the rail on each
- [x] **S-15.** Open the phone and go through the five again: where does the cog stand on each? (question 107)
> On the open screen, the cog position across pages is inconsistent. It’s the third on Capture and Home, first (alone) on the other three.
> **The lead, 2 December, 20:10:** That answers question 107: they differ on your Duo, and you want one place. Taken with your answer 108 as one piece of run 16: opened as on the cover, the cog stands first and alone on all five; Capture's Thought, Passage and Captured words make a group of their own, and so do Home's other buttons. Written under 107. 
- [x] **S-15.** Opened, Library, tap the Reading shelf: its list says "Reading" once
- [x] **S-17.** On Capture's two boxes, send a thought and watch: "Sent to …" rises in, and after five seconds slides away while the two boxes grow into its place. Say if anything jumps: nobody has seen it move before you
- [x] **R-38.** With "On my Mac", in Review, a review of cards with the buttons at the bottom, on the cover screen and opened: there is no grey strip under the four buttons
- [x] **R-38.** The same review, opened: the card and the four buttons stand in the middle of the screen. The count at the top ("1 of 6") stands a little left of the middle still: say if that bothers you
> It works. And yes, it bothers me a little. Can we centre that too?
> **The lead, 2 December, 20:10:** Yes: the count goes to the middle of the screen. It was on run 16's list as a maybe; now it is there at your word.
- [x] **R-38.** On an answer, a card that has a full entry shows a small sign beside its headword: swipe to the left and the entry is there
- [x] **S-21.** With "On my Mac", and "Follow the fold" on in Settings (it is on unless you switched it off): open the phone and hold it upright. On Capture the two boxes are on top and the words underneath; on Library the front is on top and the shelf's list underneath. Turned on its side: as before
> I think we need a new design for the Capture open screen. I realised that when typing a thought, there’s no need for a word captureing interface on the left or bottom. Make a note of this and we will come back at a later time when designing a better thought organisation system. 
- [x] **S-21.** Upright, type a few words in the thought's box and turn the phone: the words are still there and the box still has the keyboard. If the halves overlap, leave a gap or do not answer to touch, switch "Follow the fold" off and tell me
> I think it’s working as planned. However, I would like to try a new design soon. So make a note and we decide how to implement later.
> **The lead, 2 December, 20:10:** Noted for both comments, and no piece: row 88 in the index, "Capture opened: a new design; a thought needs no pane of words beside or under it", to be taken up with the plan for organising thoughts. The present layout stays as it is meanwhile. 
- [x] **W-12.** With "On my Mac": open "Add to word bank" with a word that has no source, and with one whose sentence begins on the page before. The red and orange lines say "Captured words", "word bank" and "photo", and no longer "queue", "knowledge base" or "photograph"
> The one with no source has no way to correct. I think we should add a button for adding a source similar to the scanning to add a page option given to the capture that started mid-sentence.
> **The lead, 2 December, 20:10:** Taken for run 16: a word with no source gets a button on its row, "Add its source", which opens the source's sheet. Once set, the red line goes and your ticks stay, as with the photo of a page. If setting a captured word's source after the fact needs a change in what your Mac's writer does (`finish.py`), I ask you first.
- [x] **B-113** (with B-112). With "On my Mac": capture a word from a sentence that begins on the page before one you have scanned, and open "Add to word bank". Right: under the orange line the row has a button "Take a photo of page N" (or "of the page before")
- [x] **B-113.** The same mode: tap that button. Right: the camera comes up at once; take the page and tap Keep; the scanner closes, the row says "Asking your Mac again, with the new page" for a moment, then shows the whole sentence with the orange line gone. Your ticks and any word you typed are as you left them. If the scanner's page comes without the camera, tell me
- [x] **B-109.** Capture a thought, let your Mac write its file, and open it in Obsidian: `created` and `exported` both end `+00:00` in the file's head, and Obsidian still shows each as a date and a time

> An independent issue: The Notes page shows “Your Mac can’t be reached. Thepages saved on this phone still open.” when I clearly have restored connection (tested in settings). I think this may have be an outdated result from earlier test that never get updated as there seems no way to trigger an update.
> **The lead, 2 December, 20:10:** A fault. There is a way out, but a hidden one: pulling the list down asks your Mac again. The page should not need it. A piece of run 16: Notes asks again by itself when the app comes to the front, when its tab is chosen, and when your Mac answers again after a silence. The other four pages are checked for the same. 

## Try later

- [ ] **B-110.** With the phone open and a book beside the Library's front, remove it: the front is right at once
- [ ] **S-17.** The same with Reduce Motion on (Settings, Accessibility, Motion): it fades and nothing slides. On the rail's Thought page the card still comes and goes at once: tell me if you want the same there
- [ ] **S-21.** With "On my Mac": open a book's page in the Library's front, then turn the phone: the page is still there
- [ ] **R-38.** With "On my Mac": the start page of a review and its end page look as before
- [ ] **N-04.** Add a book whose title is here already: no second book appears, and its page opens with a line saying so. Mark a finished book Reading, then Finished again: its day comes back
- [ ] **S-18.** With "On my Mac": Photos, choose a photo of a page. Right: the same review comes. Say if the keyboard flashes up before it
- [ ] **S-18.** The same mode, in dark mode: look at the three buttons. Nobody has seen them in dark
- [ ] **S-18.** The same mode: set a source yourself, then paste an excerpt that has a note. Right: your source stays, and the note is still cut from the box
- [ ] **B-113.** With "On my Mac": tap the page button and Cancel in the camera. Right: the scanner's own page stays, and Done takes you back with nothing changed
- [ ] **S-20.** With "On my Mac": a barcode your Mac does not know. Right: the finder's own page stays, with its search by title. Say whether you would rather have it as a sheet
- [ ] **B-115.** With "On my Mac": "Remove it from the bookcase" on a book from a photo. Right: "All books" is right at once. And a shelf with its covers facing out shows no blank for a removed book: say if you want one there
- [ ] **B-117.** With "On this iPhone (try-out)": paste the same excerpt. Right: the row names the paper, and nothing is asked of your Mac
- [ ] **B-117.** With "On my Mac", in a saved article's Change sheet: "Title from the link" now fills only empty fields, as in the source's sheet. To take the link's title, clear the field first. Say if you want the old way back, where the switch turned on by hand went over what was there
- [ ] **Z-03.** With "On this iPhone (try-out)" and its Capture open: say "Capture a thought" to Siri. Right: the thought is in the list at once. In Captured words, a word is bold in its sentence only as a whole word
- [ ] **Z-03.** With "On my Mac": the question before removing a book ends "Restore puts it back in its place."
- [ ] **Z-04.** With "On my Mac", when a page of a published book is refused: the line says "Anthropic's content filter", no longer "the API's content filter"
- [ ] **N-06.** With "On this iPhone (try-out)": turn the switch off and export again. Right: no `exercise.csv` in the new folder. Between midnight and 06:00 the Exercise row still shows the ring of the day before
- [ ] **N-07.** With "On this iPhone (try-out)": "Read a page or screenshot" with a photo of a page. Right: its text arrives in Capture the same way. A second Start afresh: the line counts two
- [ ] **N-05.** With "On this iPhone (try-out)": before 06:00 tomorrow the day is still today's. After 06:00 both rows have lost their tick and still say "1 day"; the run ends only if that whole day goes by without reading

## Not verified by anyone

- **N-04:** nothing of it on a phone. The day's sheet, Remove's question and the "was here already" line are in no picture
- **Z-03:** nothing on a phone and no picture of its four changes in the try-out: they are held by checks alone. Its lists of steps ran once each, not three times. One of its checks would not notice its line being commented out
- **N-07:** nothing on a phone: not Siri, not a shortcut from Safari, not the share sheet, not a real photo, not Start afresh on a real store, nor the app coming to the front on the try-out's Capture when it was already open. The Mac's mode opened, and its 47 screens that need a stand-in reply, were not compared before and after. An earlier space counted in the sentence, or the arrived passage's source lost, would pass the checks: the try-out's model cannot yet be run in them
- **N-06:** nothing on a phone. Real Health: its sheet, a refusal, an iPad without it. Whether a real backup leaves the exports out: the check only reads the mark back. How often Health is read on the phone. Two of its rules have checks that a second route slips past (the export with the switch off; a ring's day written to the store): B-118 adds them
- **B-118 and its fix:** a real switch between the two modes on a phone with the ring on. The path is run in the checks as far as the switch's teller and the watch's keeper; the app's own two lines that join them are read as text. Real Health and a watch that fires cannot be driven in the workshop
- **N-05:** nothing of it on a phone. The real Files app with the two new keys; a tap on a day of a map; the counts made again when the app comes back to the front; VoiceOver on the new rows. (Its missing Settings line and its missing check both came with N-06)
- **S-18:** nothing on a phone. The camera, the photo chooser, their Cancel and the review without its form cannot be driven in the workshop: read in the code only. Whether the app's own Paste really comes when the system gives no button: the rule is checked, but nobody can make the system's fault happen. The system's "Allow Paste" question, and Paste's real size to touch. No picture in dark, and none of the 18 screens that need a stand-in reply from your Mac. Each list of steps ran twice by the builder and once more by the reviewer, not three times each
- **S-20:** nothing on a phone. The barcode's camera cannot be driven in the workshop, so nobody has seen the scanner as the finder's first page, a code read, a book chosen, or Capture coming back with the book in its row. VoiceOver's two actions were not heard. If your list of books has not arrived when a code is read, the phone asks your Mac to add the book; your Mac does not keep two of one title, but may take the page count from the barcode's record
- **B-110 and its fix:** a Release build. The fence is proved by a check that reads the source and by my own scan, not by a compiler. If an archive for TestFlight fails, tell me the line. Also not tried: two readings racing with real timing (the stand-ins answer at once)
- **V-06:** the version as the phone shows it
- **S-17:** the movement itself, by anyone: no recording was made, since the rooms' rules forbid it and my brief had asked for one. Reduce Motion and VoiceOver were not tried. When the card comes, the boxes may begin a frame after it
- **B-116 and B-117:** what your Mac is really given for your links, and whether Apple's real title ends with the paper's name. Every note, page and answer in their tests and pictures is made up; nobody here has your excerpts. The look-up's timing on a real Mac: in the pictures the answer comes at once. Nothing on a phone
- **B-115 (and B-114 with it):** nothing on a phone and nothing against your own Mac and shelves: every shelf in its pictures is a stand-in's. VoiceOver itself. Two readings racing in real timing. The two lists of steps opened. A Release build. A new shelf by a rule no longer previews a removed book (Z-04, by its tests)
- **B-113 (and B-112 with it):** nothing on a phone and no real Mac: the rows in its pictures are a stand-in's. The camera coming up at once, Cancel in it, Keep closing the scanner, the "Asking your Mac again" line and the sentence made whole: read in the code only. The builder guesses that the camera comes after the sheet's own animation
- **W-12:** no changed sentence was followed to the phone's screen
- **S-21:** the Duo itself: opened upright, half open, and the turn. The keyboard's box and a scroll through a turn were not shown. VoiceOver reads the lower half first when upright (for the next run). Whether the room the system keeps at the fold still reaches the two halves is not known
- **R-38:** anything on the Duo: the workshop imitates its rail at the right as 84 points. A long card scrolled to its foot, and VoiceOver's reading of the sign, were not tried. Each list of steps ran once, not three times
- **S-15:** anything on the Duo. Opened, the workshop's stand-in is an iPad mini upright with the two panes one above the other; there Capture's and Library's cog is in the lower pane's bar and the other three in the window's top bar. An iPad in a narrow window, VoiceOver, and Reading's "As a list" on the cover screen: no picture
- **B-109:** how Obsidian shows a time with an offset. By Obsidian's forum its Properties panel shows it without the offset, and takes the offset away if you change the value there; the file itself has it

## Your steps

**Your Mac's part is written now (08:57 on 2 December), at your question of 08:56: its line ended with Z-04 at 04:52, and all seven of its pieces passed.** The app's part, part 2 below, was written at 13:23, when the last piece had passed. The run's branches on GitHub, 0.47.0's too, are deleted only then: run 15 builds on them.

I tried this merge in my own copy at 07:55, with nothing pushed: one fast-forward from `main`, of 19 commits, to `1ecc85b` (`piece/Z-04`). The new history carries no private address: counted, none shown.

**Three things to know before you begin:**

- **Nothing must be added to the env file, and nothing new is installed.** `pyproject.toml` changes its version line only
- **Your phone's app stays 0.47.0 until the close, and works with this Mac.** The release only adds to what your Mac answers: no route is gone and no field the app reads is gone (read in the diff of all its routes' models). "Test connection" will name your Mac's service as 0.48.0 beside the app's 0.47.0
- **The workshop goes on building while you do this.** Your merge does not touch it: it builds on its own branches, and none of the pieces still in the line changes your Mac

### 1. Your Mac: merge, test, deploy

- [x] Merge (one fast-forward of 19 commits, to `piece/Z-04`):
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git fetch origin && git merge --ff-only origin/piece/Z-04 && git push origin main
  ```
- [x] Test:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && pip install -e ".[dev]" && pytest
  ```
  Expect 2,518 tests in all and none failed. The workshop's count is 2,517 passed, 1 skipped (the one wants `zstandard`, which your venv has)
- [x] Deploy:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ./deploy/install.sh
  ```
  Expect "Version 0.48.0" and its checks passing
- [x] Tell me "Mac merged". I then read `main` on GitHub and compare the MacBook's folder with it by digest, with no git run there

**What you can already see with the app still at 0.47.0:**

- [x] Remove a book that stands on your Reading shelf: after a pull on the Library it is off the shelf and out of the lists, and Recently Deleted has it (B-114). The blank place and the reading at once come with the app (B-115, B-110)
> It worked as described. But I don’t understand why, when the phone screen is open, the visual updates on the shelf and the Recently Deleted weren’t instant after the confirmation but requires a pull.
- [ ] Paste your signed Apple News excerpt and tap "Mark words": the row names the paper, no longer the author as the paper (B-116)
- [ ] "Add to word bank": the red and orange lines say "Captured words", "word bank" and "photo" (W-12)

**If a later review finds a fault that needs your Mac changed**, a small second deploy follows; I would tell you at once. B-117, the app's half of the Apple News note, passed at 09:16 and needs nothing of your Mac changed; the three pieces still in the line (N-06, N-07, Z-03) are the app's alone.

Your notes:
**Merged, and read by me at 09:31** (2 December; you said "Mac merged" at 09:31).

- [x] `main` is 1ecc85b on GitHub, which is `piece/Z-04`: 19 new commits, a fast-forward with no merge commit, and no private address in them (counted, none shown)
- [x] The MacBook's folder holds the same files, compared by digest with no git run there: 110 source files, 146 files of tests, 24 of tools, the 2 deploy scripts, and `pyproject.toml`, the README and `.gitignore`: 285 files, one digest of the whole list on each side, the same. The env file was not opened
- [x] Its two version lines say 0.48.0
- You have ticked Test and Deploy above. I cannot reach the running service, so the tests' count (2,518 expected) and the deploy's "Version 0.48.0" rest on your word: tell me only if either differed

### 2. The app: merge, build, onto the phone

Written at 13:23 on 2 December. I tried this merge in my own copy at 13:21, with nothing pushed: one fast-forward from `main` (`5d106e4`), of 49 commits, to `1bb8f66` (`piece/B-118-fix-1`). The new history carries no private address: counted, none shown. All nineteen of the app's pieces of this release are in it (V-06 is in both the app and your Mac, which is why nineteen and seven make twenty-five).

**Four things to know before you begin:**

- **Your Mac is already at 0.48.0** (part 1), so the app and your Mac agree again once this is on the phone
- **`Info.plist` gains two rows**, the two you allowed in answer 101 (N-05): the Files app then shows Gofrado's folder, which holds the try-out's exports and nothing else. Nothing of yours to do. The project file, the entitlements and the bundle are untouched
- **No Release build was made by anyone** (question 106): the workshop's settings do not allow one yet. If an archive for TestFlight fails, tell me the line
- **Do not add the Anthropic package yet.** That step in Xcode makes a commit of your own, and it comes after you have told me "merged" and I have read `main` (the plan note [[Gofrado - Claude from the phone the plan 2 December 2026|Gofrado: Claude from the phone, the plan (2 December 2026)]])

- [ ] On the MacBook, in the watcher's Terminal window: Ctrl-C
- [ ] Merge (one fast-forward of 49 commits, to `piece/B-118-fix-1`):
  ```
  cd ~/Code/Duo && git fetch origin && git merge --ff-only origin/piece/B-118-fix-1 && git push origin main
  ```
- [ ] `cd ~/Code/Duo && sh Checks/version.sh` (it says 0.48.0 (4800))
- [ ] `cd ~/Code/Duo && sh Checks/build.sh mac clean` (it ends with 0 errors, 0 warnings)
- [ ] `cd ~/Code/Duo && sh Checks/build.sh watch` (the watcher again)
- [ ] In Xcode, run Gofrado on the phone. **If Xcode has changed the project file by opening it, tell me before you commit it**
- [ ] Tell me "merged". I then read `main` on GitHub, compare the MacBook's folder with it by digest, and read the build's status. The workshop's count of the app's checks at this tip is 8,098

Your notes:
**Merged, and read by me at 13:34** (2 December; you said "merged" at 13:33; your build for the Mac was at 13:28).

- [x] `main` is 1bb8f66 on GitHub, which is `piece/B-118-fix-1`: 49 new commits, a fast-forward with no merge commit, and no private address in them (counted, none shown)
- [x] The MacBook's folder holds the same files, compared by digest with no git run there: all 818 files the repository tracks (the 232 Swift files, the 573 files of `Checks`, `Info.plist` with its two new rows, both entitlements, the Settings page's file, the version file, the project file and its workspace, and the rest), one digest of the whole list on each side, the same. **So Xcode has not changed the project file.** The version file says 0.48.0 (4800)
- [x] The build: "mac (clean) compiled at 2026-12-02 13:28:55: 0 errors, 0 warnings", and "mac product says 0.48.0 (4800)"
- I have not seen the app on your phone: say if "Test connection" does not show 0.48.0 beside your Mac's 0.48.0
- A slip of mine to tell you: my first count on the MacBook also took in the files of `Bench/` that git does not track (your bench photos and results). Only a digest of each was made on your Mac, nothing was opened, shown or sent, and I ran the comparison again without them

### 3. On the phone

- [ ] "Must try" above. Begin with what nobody could try for you:
  - Capture's three buttons, the camera at once, and a paste that reads its note (S-18); a barcode from Capture (S-20)
  - your own Apple News excerpts and links (B-116, B-117)
  - a cut sentence's page button and the camera behind it (B-113)
  - a removed book's blank place on your own shelves (B-114, B-115)
  - the opened phone held upright (S-21), and the card that slides away on Capture (S-17)
  - the try-out with your Mac asleep: pages read and the streaks (N-05), the ring and the word of the day (N-06), Start afresh and a passage from Safari (N-07)
  - the ring across a switch of modes (B-118 and its fix)
- [ ] Write what you find under each line, as before, and tell me "see my comments"
- [ ] Open for you in [[Gofrado - questions for you 30 November 2026|Gofrado: questions for you (30 November 2026)]]: 107, 110 and 111. (You had answered 102 to 106, 108, 109, 118 and 119 during the run; I found them at 13:54 and my reply is under each)

### After "merged": the branches

Both `main`s are read (your Mac's at 09:31, the app's at 13:34), and the run is closed, so the branches of both releases can go. Every branch below is wholly inside its `main`: checked one by one at 13:34.

- [ ] The app (28 branches):
  ```
  cd ~/Code/Duo && git push origin --delete piece/B-104 piece/B-104-fix-1 piece/B-104-fix-2 piece/B-110 piece/B-110-fix-1 piece/B-113 piece/B-115 piece/B-117 piece/B-118 piece/B-118-fix-1 piece/N-01 piece/N-01-fix-1 piece/N-02 piece/N-03 piece/N-04 piece/N-05 piece/N-06 piece/N-07 piece/R-38 piece/S-15 piece/S-16 piece/S-17 piece/S-18 piece/S-20 piece/S-21 piece/V-05 piece/V-06 piece/Z-03
  ```
- [ ] Your Mac (12 branches):
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git push origin --delete piece/B-106 piece/B-107 piece/B-108 piece/B-109 piece/B-111 piece/B-112 piece/B-114 piece/B-116 piece/V-05 piece/V-06 piece/W-12 piece/Z-04
  ```
- `piece/P-05` and `piece/P-10` of the app stay: they are not in `main`

### When you want run 16's big part: the Anthropic package

Now that `main` is read, the step in Xcode is free to take, at your own time: it is in [[Gofrado - Claude from the phone the plan 2 December 2026|Gofrado: Claude from the phone, the plan (2 December 2026)]] under "Your steps". It makes a commit of your own on `main`; tell me "package added" and I read it before any piece builds on it.

## The workshop

Written at 13:38 on 2 December, with the run closed.

**What the run did**

- Opened at 21:00 on 1 December, closed at 13:34 on 2 December; its end moved three times by your word (11:30, 12:30, 13:30)
- 25 pieces passed and none failed: 7 of your Mac's, 19 of the app's, the version piece in both. Two were held for a time and passed with a fix: B-110 (a Debug-only name outside its fence) and B-118 (the app never told of a switch of modes)
- Five of the pieces came from your own comments on 0.47.0 during the night (S-21, B-114, B-115, B-116, B-117), and two from a fault the reviews found beside what they were reading (B-118 and its fix)

**What it took**

- 48 sessions on the Studio, 24 builder's and 24 reviewer's: 28.7 hours of sessions (15.4 and 13.3), $177 at API prices by Claude Code's own count ($124 and $53)
- A builder's session took 38 minutes on average, a reviewer's 33. From about 06:00 the reviewer was the narrow place: a built piece waited for it four times (B-113, S-20, B-115, B-118), between 16 and 41 minutes
- Nothing that was needed was refused. What the rooms' settings still refuse: a Release build (question 106) and a recording of the simulator (question 109)

**Where I was at fault**

- W-12's brief changed sentences in `finish.py` without asking you first (your answer 116 allowed it after)
- Z-04's brief asked for a wider check without counting what it would find (question 118)
- S-18's brief asked the system's Paste button for a size it does not have (question 119)
- B-113's brief said Claude's second look keeps your ticks; it does not
- B-118's brief let the builder choose where the app hears of a switch, and the place chosen most likely never heard (mended by its fix, found by the reviewer)
- Z-03's brief took a line from each of nine reviews and grew too large: eight lines were left whole
- This chat stood still from 11:28 to 12:41, and a check waited 70 minutes for me
- On the MacBook my first comparison walked `Bench/`'s untracked files; only digests were made, and I ran it again without them

**What waits for run 16** (the handover has the whole list: [[Gofrado - the leads handover|Gofrado: the lead's handover]])

- Its big part, Claude from the phone, once you have added the package: [[Gofrado - Claude from the phone the plan 2 December 2026|Gofrado: Claude from the phone, the plan (2 December 2026)]]
- First of the rest: the try-out's model run in the checks, and a step that swaps the two modes in a picture run. Four reviews found faults that pass because neither can be run today
- A second sweep of the app, with Z-03's eight lines
- The pieces your answers decided (found by me at 13:54): hidden books (102), a removed spine to Recently Deleted (103), the cut-out and the sticker (104), a Release build (106), Capture's rail (108), a recording (109), "bring back" (118). And your steps for a second builder's room (105), which I owe you first
