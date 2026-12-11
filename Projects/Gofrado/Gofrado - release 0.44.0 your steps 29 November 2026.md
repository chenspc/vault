# Gofrado: release 0.44.0, your steps (29 November 2026)
#gofrado/releases

**The chat that reads this note is the lead's: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw**

Written by the lead, 29 November 2026, 23:10. **It is about thirteen hours late.** I look at the workshop by wake-ups that each set the next; my turn at 09:16 ended after its first step and set none (out of tokens, as you told the other chat), so I did nothing more until you wrote "Resume" at 23:01. The run itself ended in good order at 09:48, with nothing started after it; what was missing all day was my reading of the last three pieces and this note. The outside reading you asked Claude Opus for at 11:05, [[Gofrado - run 11 where it stopped - an outside reading by Claude Opus 29 November 2026|Gofrado: run 11, where it stopped — an outside reading by Claude Opus (29 November 2026)]], agrees with my own files in everything I checked; this note takes its place for the steps.

Two runs on the Mac Studio are in this release. Run 10 you opened on 28 November at 16:10, until 23:00; run 11 at 23:54 ("run 11, until 08:00"), and at 02:53 you moved its end to 10:00. Between them the runner started 73 sessions, none by hand: about 21 and a half hours of work, and about $189 at API prices by Claude Code's own count. 71 ended without error; the two that did not are a probe's fix that ended after thirty seconds on 28 November and B-80, stopped at its ninety minutes (below). 33 pieces passed. Every piece below was read by me, with checks of my own on each; all but the last three (W-03, W-04, W-05) before the next was released. Nothing is merged, deployed or on the phone: that is below.

## Read first

- **The Mac first, then the app.** The review by meanings needs the Mac's new service for almost everything new in it, and so do the Deleted shelf and Change on every article. With the app new and the Mac old, the phone says the service is older, and nothing breaks
- **The app has a new shape** (your two changes of 02:29): Capture holds the thought and the passage; the Library is a tab of its own; Today is Home. It was built at 03:27 on my suggestions, before your answers of 11:35 to 11:42 in [[Gofrado - one Capture tab a Library tab and Home - the plan 29 November 2026|Gofrado: one Capture tab, a Library tab, and Home: the plan (29 November 2026)]]. **So in this release the fifth tab is still "References" and the order is Capture, Home, Library, Progress, References.** Your answers (the tab is "Notes"; the order Capture, Home, Library, Notes, Progress; two buttons on the Duo's upper rail to switch between the thought and the passage) are the first small pieces of the next run. My reply is under each of them in that note
- **With the phone open, "References" is behind the tab bar's arrow** (four names and an arrow). You have settled it already: with "Notes" the five names are together as long as the old five, which all showed
- **Two merges in the app, one in the service.** The version piece stands beside the last piece, not on it (section 2)
- **Never type a Version or a Build in Xcode's General tab again** (B-70). They come from one file, `Config/Version.xcconfig`, which the release's version piece writes. If Xcode changes `project.xcproj` when you open the project, tell me before you commit it
- **Of the word changes you answered at 02:10, four pieces are in:** photo; notifications, summaries and "sent"; your word bank, "Add to word bank" and meanings; and the small renames (End the day, Archive and Restore, a project note, "Map"). The rest are written and wait for the next run: "saved" and "your Mac", the rest of the list, and the developer's texts leaving the screens (section 6)
- **Nobody has seen any of this on a phone.** The pictures are the simulator's. The Must try below is where it is decided

## What is in it

| Piece | What it does | Without the Mac |
|---|---|---|
| S-01 | **The new shape.** Five tabs: Capture, Home, Library, Progress, References. Capture shows two equal boxes, the thought and the passage; the first letter typed into one sends the other away, and emptying it brings both back. While a passage is open, a "Thought" button in the bar opens the thought over it. The Library is a tab of its own | the phone's own |
| B-79 | Every sentence that names the Mac now stands in one file in each repository (168 in the app, 48 in the service), ready for the text round. Nothing you read has changed by it. The Thought button is a speech bubble. A sync that has not answered yet is "waiting", not a failure | as before |
| R-18 | The answer buttons begin 184 points down on the cover screen (160 before), and the cog has "Buttons' top" with Higher and Lower, 4 points a tap, kept on the phone | the phone's own |
| R-19 | The lit sentence is Naples yellow, no longer gamboge, so that it is not taken for Hard. The answer side's six colours are one named set; a sheet shows four sets for you to choose from (section 5) | the phone's own |
| R-20 | One place on the Mac says when Anki's day turns; everything asks it. Nothing changes for you today | the Mac's only |
| R-21 | An answer that waited on the phone is not given to a card answered in Anki meanwhile: the last page says it was already done in Anki | the Mac's only |
| R-22 | The start page says Anki's three numbers in Anki's order ("Anki says: 20 new · 3 learning · 34 to review."), and the last page what is left | the Mac's only |
| R-23 | A card that Anki no longer holds due (suspended, buried, or done elsewhere) leaves the handful, and the last page says why | the Mac's only |
| R-26 | The deck's settings are read from Anki at each handful, where they were written into the code | the Mac's only |
| R-24, R-25 | **A card answered Again comes back within the handful**, at Anki's own moment, with "Back again" by the word, as in Anki's reviewer | the Mac's only |
| R-27 | Anki on the Mac is asked to sync with AnkiWeb when a review's start page opens and at the end of a handful (your "as suggested"), with its own switch, `GOFRADO_SITTING_SYNC` | the Mac's only |
| R-28 | Home's Anki card opens the review by meanings in one tap. The older plain review is reached from nowhere; its code is kept. The phone has one way that writes to Anki | the Mac's only |
| B-71 | A source's sheet opens on Book with your latest books and nothing chosen; "Remove the source" at its foot; the system's paste button beside Link | better with the Mac |
| B-72 | On the Article side, typing finds a saved article by its title or its paper; the second sheet "Saved articles" is gone | better with the Mac |
| B-73 | A small ⓧ clears the passage or the box; "New" is gone from the bar. It asks first only when tapped words are not yet captured | the phone's own |
| B-74 | In Change, "Title from the link" turned on by hand fills the title, the paper and the day over what is there and says what changed. A fault from before is mended: any change to an article erased its day | the Mac's only |
| B-75 | A removed article goes to a "Deleted" shelf under the Library's front, with Restore | the Mac's only |
| B-76 | Every article can be changed and removed, with words captured from it or not. Nothing is rewritten: the Mac keeps your correction in a file of its own, `article-corrections.json` | the Mac's only |
| B-77 | A button by a shelf's name turns its covers out, and back, on every kind of shelf; each shelf keeps its choice. No logo, nothing fetched | the phone's own |
| B-59 | The Library's page asks the Mac for the reading library once, where it asked twice; its lists and its shelves come from the one answer. The Deleted shelf says "a word captured since" where that is so | the Mac's only |
| B-70 | The app's version and build come from one file, written by one word (`sh Checks/version.sh 0.44.0`); the build is worked out, never chosen | nothing of the Mac's |
| B-78, B-82 | The terms tool: a term set in capitals comes out as it should stand on a card; the warning about claude.ai connectors no longer reaches the terminal; what an error may show of Claude's error stream is hidden rule by rule (keys, addresses) | the Mac's only |
| R-29 | In a review's cog the rows for the buttons come first: "Buttons at the side", "Buttons at the foot", "Buttons' top: 184", Higher and Lower. On the cover screen they were below the menu's fold. Proved by a picture of the real menu: after a tap on Lower it says 188 and the menu is still open | the phone's own |
| W-02 | **A photo is a photo.** "Photograph" (145 texts) and "picture" (57) are "photo"; the verb is "take a photo of". A picture on an Anki card stays a picture | the phone's own |
| W-03 | **Notifications.** The page is "Notifications", its row "When notifications are sent", the set times "Scheduled summary"; a topic is "sent at once" or "in the summaries". Nothing is "said" any more | the phone's own |
| W-04 | **Your word bank; Add to word bank; meanings.** The knowledge base is "your word bank"; "Record" is "Add to word bank"; a card's senses are its meanings ("Review by meanings") | the phone's own |
| W-05 | **The small renames:** End the day; Archive and Restore for a streak; a project note; "Map" on the Progress tab. **One message for an out-of-date Mac** where there were fourteen, its version in small type. Your agreed words for five unclear texts. The bell's settings page is "Notification settings" | the phone's own |
| W-01 | The workshop's own: your word list as a check. 74 retired words are counted in every text of the app; a count may only go down. 792 texts held one before the four pieces above, 426 after | nothing built for you |
| B-81 | The workshop's own: the picture run can take a picture after a tap, typed text or a held row, by a UI test in a project of the workshop's own (your yes). It is what found the cog's fold | nothing built for you |
| V-02 | The service and the app say 0.44.0 (build 4400), written by the script | the Mac's only |

**Cut short in the night, and my fault:** B-80, the piece that was to make two picture runs of the same code give the same pictures. Its builder was stopped at the ninety-minute limit before it had pushed anything: my brief asked for about six whole-list picture runs of a quarter of an hour each. Its seven commits were found in the room and are safe on GitHub as `piece/B-83`; the proof and the report are not there. It is not in this release and is finished in the next run (section 6).

**Written and not built, kept for the next run:**

- W-08 ("saved" and "your Mac"), W-09 (the rest of the word list), W-06 (the developer's texts leave the screens): held at 08:54, when there was no time left to read them before 10:00
- U-02 (previews for the two model screens), U-03 (the answer buttons placed by iOS, a trial behind a switch), U-01 (Apple's accessibility audit over every screen): held with them
- B-84: B-80 finished, from the commits that were saved
- A small mend for W-05: the message for an out-of-date Mac says "pull down" on the End the day sheet, which cannot be pulled (it shows only with a Mac older than 0.18.0)

## Checked, on the last branches as they stand

- [x] The app as you will have it after the two merges, put together in a copy of my own (never pushed) and run by me: all 3,520 checks pass, the names' checks 71, the picture script's 73; the type-check of its 98 Swift files is clean; the version file says 0.44.0 (4400)
- [x] 1,958 service tests pass and 1 is skipped, run by me on the tree of `piece/V-02`
- [x] A clean build for the iPhone and for the Mac, 0 errors and 0 warnings each, by the builder and again by the reviewer of every piece that changed the app, on the Studio. The last is W-05
- [x] Every piece read by me: the brief, the report, the reviewer's check, the diff, the sheets of pictures. For W-03, W-04 and W-05 that reading was tonight, not this morning
- [x] For most pieces, faults of my own planted in a copy to see that the new checks can fail. Where one was not caught, a check for it was written into the next piece
- [x] For the four word pieces, a comparison of my own that only texts changed: every changed line of code the same outside its texts, but for W-05's new message, which I read whole

## Not verified by anyone

- **Anything on the phone**, for any piece
- **A review against your real Anki.** No session may run one. Everything about the review by meanings was tried against stand-ins that answer as Anki's documentation and your own notes say it does
- **Whether the numbers Anki gives for a deck's settings are mapped rightly** (R-26). I could not fetch Anki's own definition of them. A guard is built: if the settings read differ from the built-in ones, the service's log says so (section 5)
- **Whether Anki's sync answers at once or when the sync is done** (R-27)
- **What the real Claude Code process writes to its error stream** (B-78, B-82): no session may make a real asking of Claude
- **The new shape under a thumb** (S-01): the two boxes, the keyboard staying up, the opened phone's bar
- **Opened on the Duo itself**, the Library's two halves asking the Mac at the same instant (B-59): seen only on the simulator's stand-in

## 1. The Mac: merge, test, deploy

- [x] Merge:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git fetch origin && git merge --ff-only origin/piece/V-02 && git push origin main
  ```
- [x] Test:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && pip install -e ".[dev]" && pytest
  ```
  Expect 1,958 passed, 1 skipped (one more passed and none skipped if `zstandard` is installed).
- [x] Deploy:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ./deploy/install.sh
  ```
  Expect "Version 0.44.0" and its checks passing.
- [x] Nothing to add to the env file. Two optional names are new, each with a default that is right for you: `GOFRADO_SITTING_SYNC` (on) and `GOFRADO_ANKI_LEARN_AHEAD_MIN` (20)

Your notes:

## 2. The app: merge, build, onto the phone

- [x] On the MacBook, in the watcher's Terminal window: Ctrl-C
- [x] The night's pieces:
  ```
  cd ~/Code/Duo && git fetch origin && git merge --ff-only origin/piece/W-05
  ```
- [x] The version, which stands beside them:
  ```
  cd ~/Code/Duo && git merge --no-ff origin/piece/V-02 -m $'Merge piece/V-02: the app is 0.44.0\n\nCo-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw' && git push origin main
  ```
- [x] `cd ~/Code/Duo && sh Checks/version.sh` (it says 0.44.0 (4400))
- [x] `cd ~/Code/Duo && sh Checks/build.sh mac clean` (it ends with 0 errors, 0 warnings)
- [x] `cd ~/Code/Duo && sh Checks/build.sh watch` (the watcher again)
- [x] In Xcode, run Gofrado on the phone, after the deploy. The General tab shows Version 0.44.0 and Build 4400 without your typing them. **If Xcode has changed `project.xcproj` by opening it, tell me before you commit it**
- [x] Tell me "merged". I then run the app's checks from the MacBook's folder and read the build's status (read at 23:39 from your ticks and from `main`: below)
- [x] After that, the night's branches on GitHub can go. I give you the two lines when I have read the merge (below)

Your notes:
**Merged, and read by me at 23:39** (29 November; your merge was at 23:19).

- [x] The app: `main` is e9b25a2 on the MacBook and on GitHub alike, the merge of `piece/V-02` onto `piece/W-05`. Run by me from the MacBook's folder: "names: all 71 checks pass.", "screens: all 73 checks pass.", "All 3520 checks pass."; the type-check, 98 files, clean; the version file says 0.44.0 (4400). Your build for the Mac at 23:20: 0 errors, 0 warnings
- [x] The service: `main` is c08393b on the MacBook and on GitHub alike, which is `piece/V-02`; its two version lines say 0.44.0
- [x] Every branch of the release is held in `main`: 27 in the app, 13 in the service. Three in the app are not in it and stay: `piece/B-83` (B-80's work, for the next run), `piece/P-05` and `piece/P-10` (probes)
- What I cannot see: that the service now running says 0.44.0, what your test run counted, and the app on the phone. You ticked all three

The release's branches on GitHub can go now:

- [x] `cd ~/Code/Duo && git push origin --delete piece/B-59 piece/B-70 piece/B-71 piece/B-72 piece/B-73 piece/B-74 piece/B-75 piece/B-76 piece/B-77 piece/B-79 piece/B-81 piece/R-18 piece/R-19 piece/R-21 piece/R-22 piece/R-23 piece/R-25 piece/R-27 piece/R-28 piece/R-29 piece/S-01 piece/V-02 piece/W-01 piece/W-02 piece/W-03 piece/W-04 piece/W-05`
- [x] `cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git push origin --delete piece/B-75 piece/B-76 piece/B-78 piece/B-79 piece/B-82 piece/R-20 piece/R-21 piece/R-22 piece/R-23 piece/R-24 piece/R-26 piece/R-27 piece/V-02`


## 3. Must try

About fifty minutes on the phone, with Anki open on the Mac for the second part. Write under any line; I answer under each comment.

### The new shape (S-01, B-79)

- [x] Capture shows two equal boxes. Type one letter in the thought: the passage's box goes, the keyboard stays up and the letter is there. Delete it: both are back
- [x] Paste a passage: the thought's box goes; "Mark words"
- [x] The button in the bar, a speech bubble, opens the thought over the passage; the Capture tab under it keeps its pencil. Type a little and tap Done: the button has a dot
- [x] Clear the passage: with a thought waiting the page is the thought's; with none, both boxes are back
- [x] The Library and Home tabs
- [x] Open the phone on each tab. "References" is behind the bar's arrow until it becomes "Notes" in the next run

Your notes:

### A review by meanings, with Anki's deck list beside it on the Mac (R-18, R-19, R-22, R-25, R-27, R-28, R-29, W-04)

- [x] Before you start: review a few cards in Anki on another device and sync it
- [x] On Home, "Review on this phone" opens the review by meanings in one tap. "Asking Anki to sync" shows, and the cards you just did elsewhere are not in the handful
- [x] The start page's three numbers are Anki's own for Vocabulary. The words are "meanings" throughout: the start page, the capsules, the cog's "Hide meanings until their turn"; and the way of answering you had is still the one chosen (W-04)
- [x] The buttons at the side on the cover screen: is Again clear of the ring now? Open the cog: its first rows are "Buttons at the side", "Buttons at the foot", "Buttons' top: 184", Higher and Lower (R-29). Tap Lower twice: the number follows (188, 192), the column beside the menu moves, and the cog stays open. Tell me the number you settle on
> 184 looks fine and clear of the ring.

**The lead, 30 November, 02:19:** Kept at 184.
- [x] In light and in dark: the lit sentence is Naples yellow. Is it ever taken for Hard?
> No, it has not taken for Hard so far.

**The lead, 30 November, 02:19:** Good. The "muted four" of piece S-02 changes these colours as a trial, so its Must try asks this again. 
- [x] Answer a card Again. After your deck's first relearning step it comes back before the next card, with "Back again" by the word and the count at the top one higher. Answer it Good
- [x] Finish the handful: the last page says "1 card came back and was answered again." and "Anki on your Mac is syncing with AnkiWeb.". The card's history in Anki shows the two reviews; sync the other device and its counts match
- [x] The way back returns to Home's card, with its counts asked again

Your notes:

### A passage and its source (B-71, B-72, B-73)

- [x] Type a few words into the passage's box: an ⓧ comes beside "Mark words" and empties it. Mark a passage: the ⓧ is at the right of the first line, and "New" is gone. Tap two words, then the ⓧ: it asks before it throws them away. Is the ⓧ where your thumb looks for it, and large enough?
> I noticed that the paste button is gone which is a shame. Let’s adjust the sequence a little bit. The interface should update itself when the user press the filed and a keyboard pops up, not wait until the first character is typed. Bringing the keyboard away (by pressing the “keboard (down)” icon or tapping the top of the screen (the line where “Capture” is) should bring back the inital two-field screen. I prefer the buttons shows up as soon as the field is active with a verticle typing line. Let’s put “Mark words” to the left most. And the ⓧ to the right most. Also, I would like to add a little variety to the “Mark xxx” function. I would like four buttons “Mark words” (blue), “Mark phrases” (green), “Mark names” (purple), “Mark sentences” (yellow). Because space is limited, I want them to be four different colours, the default is “Mark words”, the other three will be a round dot of its colour. Pressing each dot would collapse the activated “Mark xxx” and expand the new one. Obviously the interface should give different suggestions when different options are activated. We will worry about the downstream a little later. We have solutions for words, phrases, and names already. Sentences should be recorded in reading notes which is something we will design later, but for now just collect and record. Consecutive selection of sentences can be considered as one long selection.

**The lead, 30 November, 02:19:** The sequence, the paste button and the buttons' order are piece S-03, queued for the next run. The four kinds are piece S-04 in [[Gofrado - plan D capture - more kinds less friction 30 November 2026|Gofrado: plan D, capture: more kinds, less friction (30 November 2026)]]; five things about them are question 2 in [[Gofrado - questions for you 30 November 2026|Gofrado: questions for you (30 November 2026)]].
- [x] Tap "Source not set": the sheet opens on Book with your latest books, and Done without choosing leaves it not set
> I think would should move the source selection function to below the passage capture input field, so that the source can be selected here. It shouldn’t take too much space given how small it is in the “Words” interface.

**The lead, 30 November, 02:19:** In S-03: the same row and the same sheet, under the passage's box. 
> We can now remove the “Make it a phrase” option from teh “Words” interface. I noticed that when the screen is open, there are two ⓧ’s. They seem to do the same thing. I think we can remove the one that’s on the upper rail.

**The lead, 30 November, 02:19:** One ⓧ: in S-03. "Make it a phrase" goes with the four kinds, in S-04. 

- [x] On Article, copy a link in a paper's app and tap the paste button beside Link: the title, the paper and the day come, with no question from iOS
> On Article, I think we should merge the two parts (“A saved article: title or paper” and “Link”) and simply leave a search field with “Search title/link/paper”. If the input matches a saved article information, we show the saved list, if it’s a new link, then we  show the current link-to-information UI.

**The lead, 30 November, 02:19:** Piece B-88, queued. 
- [x] On Article, type a few letters of a paper or a title you saved: the matches come as you type, above the keyboard, and a tap fills the article
- [x] On a passage that has a source, scroll to the sheet's foot: "Remove the source" takes it off
> I don’t see the remove the source option at the moment. In fact, I pressed the source, it vaguely blinks but nothing happens.

**The lead, 30 November, 02:19:** A fault, and one my reading should have caught. As I read the code, the row raises a flag that only the old passage page listens to; the builder confirms it. Piece B-85, first in the next run's line. "Remove the source" is at the foot of the sheet that does not open, so it comes back with it. 

Your notes:

### The Library (B-74, B-75, B-76, B-77, B-59)

- [x] Folded, then with the phone open: the shelves, the Articles shelf and "All books" fill as before
- [x] Tap the small book beside a shelf's name: its covers turn out, each with its title and author; tap again for spines. Try Reading, a shelf of your own, the Articles shelf and a bookcase. On a bookcase's shelf turned to covers, a spine that was not read shows its "?" at its old width
> I noticed that when the book covers turn, the Chinese titles are all single line, resulting in many title shortened with “…” at the end of the first line. This doesn’t happen to English titles. Likely a bug.

**The lead, 30 November, 02:19:** Piece B-86, queued. 
- [x] On a paper's page, find the article that has only its day for a title. Change is there now: give it its title and its link, then Done. The page shows it corrected, with its words counted as before. Then capture a word from a passage with that article as the source: it is still one article
- [x] Open Change on an article you added, with its paper wrong on purpose. Turn "Title from the link" on: the paper is put right, and the line under the switch says what it was. Then change only the title of an article that has a day, and tap Done: the day is still there
- [x] Remove an article you added: the question says it goes to the Deleted shelf. The Library shows a "Deleted" row under "All books". Open it and Restore the article, by a swipe or by holding the row: it is back on its paper's page, and the Deleted row is gone
> Maybe we should change Deleted to Recently Deleted, as how Apple Photos does with photos, and also adopt the 30-day rule before automatically removing from the app, with an optiont to delete now. See how Apple designs it for Photos.

**The lead, 30 November, 02:19:** Not queued, since you wrote "Maybe": how I would build it is question 3 in the list. One "as suggested" there and it is a piece. 

Your notes:

### The new words (W-02 to W-05)

- [x] Capture a word and go to the queue: the page is "Add to word bank" and its button "Add 1 word to word bank"
- [x] Home's toolbar: "End the day", and its sheet
- [x] On Progress the switch says "Streaks · Decks · Map · Words"
- [x] On a streak's page: "Archive this streak"; then "Restore" at the foot of the tab
> Also give option “delele this streak” to archived streaks, with a stern red warning explaining that this can’t be reversed.

**The lead, 30 November, 02:19:** Piece B-89, queued: a red question that names the streak and how many days go with it. 
- [x] In Capture, with a thought typed: "A project note" with your projects under it
> This works, but the place in the project note where the thought is added to is not easy to find. I think we should add thoughts to the end.

**The lead, 30 November, 02:19:** Piece B-87, queued: always at the note's end. 
- [x] Go once through the places that take photos: a bookcase ("Take a photo of the whole bookcase", "Take a photo of this shelf"), a book's pages ("Take photos of pages"), the Chapters bar ("Take a photo"). **Is any button cut short or wrapped?** No picture shows these screens

Your notes:

## 4. Try later

- [ ] **A card answered elsewhere (R-21):** answer a card on the phone with the Mac out of reach; answer the same card in Anki on the Mac; bring the Mac back. The last page says "1 was already done in Anki: nothing was recorded for it.", and the card's history shows one review, not two
- [ ] **A card suspended meanwhile (R-23):** with a handful on the phone, suspend one of its waiting cards in Anki, then answer two more on the phone. The suspended card never comes, the count at the top falls by one, and the last page says "1 card was suspended by Anki and left out."
- [ ] **Again on the last card (R-25):** within twenty minutes of its moment the card is shown again before the last page. If the last page says "Anki did not take a card before its time…", tell me
- [ ] **The counts after a handful (R-22):** the last page's two numbers match Anki's deck list once Anki has refreshed it
- [ ] **A card left to Anki (R-28)** is counted on the start page ("… left for Anki: … cannot be answered by meanings here.")
- [ ] **A slow sync (B-79):** if a review ever ends while Anki is slow, the last page says "Anki was asked to sync and has not answered yet. Look at Anki on your Mac." in the usual colour
- [ ] **The sync's switch (R-27):** with `GOFRADO_SITTING_SYNC=off` in the env file the last page says Anki was not asked, and Make cards still syncs
- [ ] **The source's sheet (B-72, B-74):** a misspelling by one letter still finds an article; with the Mac out of reach the sheet says so and a link can still be pasted; a link pasted into Change with the switch already on fills only empty fields
- [ ] **The Deleted shelf (B-75, B-76, B-59):** remove the same article twice (add it again between): both stand there, and after one is restored the other is refused in plain words. Take an article with words off the shelf and Restore it. Capture a word from an article after taking it off: its row says "a word captured since"
- [ ] **Covers (B-77):** at the phone's largest and smallest text size the covers' words follow, and a long title is cut with an ellipsis
- [ ] **The Library opened (B-59):** pull down with the phone open and folded: the shelves and the lists agree
- [ ] **The opened phone (B-73):** the round button in the bar is the same ⓧ
- [ ] **Shortcuts (B-79):** the descriptions of "Read a passage" and "Read a page or screenshot" say "in Capture"
- [ ] **Sharing (S-01):** share a passage into the app from Safari while a thought is half written: the passage opens and the thought is still behind the button
- [ ] **Notifications (W-03, W-05):** the bell on Home opens "Notifications"; its row "When notifications are sent" opens "Notification settings", with "Scheduled summary" for the set times and topics "sent at once" or "in the summaries". Does the toggle "Send notifications to this iPhone" fit on one line on the cover screen?
- [ ] **The word bank (W-04):** a book's page in the Library says "Sentences in your word bank"; does "Add N words to word bank" fit the Mac app's bar?
- [ ] **Photos (W-02):** Settings, "Photos of pages", and the footer about the link's speed
- [ ] **A book's page (W-05)** ends with "Remove this book from the library"
- [ ] **The terms tool (B-78):** run it on the menu you tried before: terms set in capitals come out in lower case with proper names kept; the line about claude.ai connectors is gone from the terminal; the cost is a little lower

Your notes:

## 5. Yours to decide

**1. Which colours for the answer side? (R-19)** The sheet shows four sets, light and dark: today's (with Naples yellow), "violet row", "muted four" and "ink row". It is `pictures/R-19-builder-sheet.jpg` in `team`; I have put a copy in Dropbox, `_claude/exploration/duo-team/R-19-colour-sets.jpg`, and into the chat. Adopting another set is one line.

Your answer: Try the “muted four”

**The lead, 29 November, 23:42:** Taken, as a trial. The answer side uses "muted four" from piece S-02, in the next run; the brief is written. The other three sets stay on the sheet, so going back is one line. Its Must try will ask: is Hard still told from the lit sentence, and Easy from the row?

**2. The new shape: answered by you at 11:35 to 11:42** in [[Gofrado - one Capture tab a Library tab and Home - the plan 29 November 2026|Gofrado: one Capture tab, a Library tab, and Home: the plan (29 November 2026)]]. My reply is under each answer there. Nothing more to decide here; one thing I ask back there is which way the two rail buttons should read.

**3. The Shortcuts action "Check Gofrado notices" (W-03).** Everything else says "notifications" now; the action keeps its name, with its two phrases and the three texts that quote it, because it is a name you see in Shortcuts and have automations on. Its name is in the app's code, so renaming it is a small piece of ours. My suggestion: rename it "Check Gofrado notifications". As far as I know an automation finds the action by an identifier and not by its title, so yours should go on working; nobody has tried it.

Your answer: I’ve changed “Check Gofrado notices” to “Check Gofrado notifications” in the Shortcuts. You can go ahead and rename other places accordingly

**The lead, 29 November, 23:42:** Taken, in S-02: the action itself becomes "Check Gofrado notification", with its phrase and the three texts in the app that quote its name. I have written it as you did, in the singular. If you meant the plural, "Check Gofrado notifications", as the page is titled, write "plural" here and I change the brief. The shortcut you renamed is your own, and the app does not touch it; the action inside it keeps its identifier, so your automation should go on running. S-02 has a check that the identifier is unchanged.

**4. Two lines from the service's log, after one review (R-26, R-27).** They hold names of settings and numbers only, nothing of a card.

- [ ] The line that begins "deck settings: Anki's getDeckConfig gave"
- [ ] Any line that says "the built-in value kept for", "the order may differ from Anki's", or that the settings read differ from the built-in ones though you changed no option

Your answer: What do I need to do?

**The lead, 29 November, 23:42:** Two small things, after one review on the phone with the new service. Any handful will do.

- [x] On the MacBook, run this and paste what it prints here or into the chat. It prints only the lines about the deck's settings: names of settings and numbers, nothing of a card
  ```
  cd ~/Library/Logs && grep "deck settings:" duo-service.log | tail -n 6
  ```
> I got the following. Not sure if we looked at the wrong file
```
(base) % cd ~/Library/Logs && grep "deck settings:" duo-service.log | tail -n 6
grep: duo-service.log: No such file or directory
```
- [x] In Anki on the Mac, open the Vocabulary deck's Options and find the section "Display Order". Write here what each of its rows is set to, in Anki's own words, for example "New/review order: Show after reviews"
> Copied below
| Display Order                  |                                |
|--------------------------------|--------------------------------|
| New card gather order          | Deck                           |
| New card sort order            | Card type, then order gathered |
| New/review order               | Mix with reviews               |
| Interday learning/review order | Mix with reviews               |
| Review sort order              | Due date, then random          |

**The lead, 30 November, 02:19:** Thank you. All four rows the Mac reads are the built-in ones, so nothing is wrong with a handful's order as far as the table can show. The log is the proof, and the file was not where I sent you: two lines to find it are question 4 in [[Gofrado - questions for you 30 November 2026|Gofrado: questions for you (30 November 2026)]], which is this question's home now.

Why: Anki gives the Mac those choices as bare numbers, and I could not fetch Anki's own table of what each number means, so the Mac's reading of them rests on my memory of it. With your two answers I can check the reading against what Anki shows you. If the log says "differ from the built-in settings" though you changed no option, that is the sign of a wrong reading, and until it is mended a handful's order on the phone may differ a little from Anki's. Nothing else is at risk: no answer goes astray by it.

**5. Decided by me in the night. Say if you would have it otherwise.**

- The rows for the buttons stand first in a review's cog, before the ways of answering (R-29)
- "Add 3 words to word bank" on the bar, not the shorter "Add 3 words" (W-04)
- "The day's note has no news digest." keeps its word: it names the heading the Mac writes in your daily note (W-03)
- "Remove the source" stands at the sheet's foot, away from the rows tapped every day (B-71)
- Clearing the box before marking also puts a chosen source away, as "New" did (B-73)
- Deleted is a row under the Library's front, not a tile among your shelves: a bin apart (B-75)
- "Remove" is the word for an article with words too (B-76)
- Where only some shelves of a bookcase's level are turned out, the button shows spines and a tap turns them all out (B-77)
- The last page of a review says nothing of what is left in Anki when Anki could not be reached; the end of a handful never waits for a card's moment; the line about cards that came back counts cards, not showings (R-22, R-25, R-28)
- A card waiting to come back that Anki has suspended or buried meanwhile does not come back (R-25)
- With the Library's one asking lost at a cold start, the page shows its problem line and no front, as it always did with the Mac out of reach (B-59)

Your notes:

## 6. The workshop

### What the two runs took

- Run 10: 23 sessions, about 6 hours, about $64. Run 11: 50 sessions, about 15 hours, about $126. At API prices by Claude Code's own count; on your plan it is usage, not a bill. B-80's own session gave no figure
- A builder took from 3 minutes (B-83) to 45 (B-79); a reviewer from 7 minutes to 78. The reviewer was the slower side whenever pictures had to be compared
- The word pieces went fast once W-01's check existed: eleven to twenty-one minutes each to build, about eight to review

### B-80 cut short, and the rule that follows

- B-80 was to make two picture runs of the same code give the same pictures, so that "looks as it did" can be a check that passes or fails. Its builder worked for the full ninety minutes and was stopped by the runner at 07:18 with nothing pushed and no report
- **The fault is the brief's, and the brief is mine.** It asked for about six whole-list picture runs, each about a quarter of an hour, before and after the mending. That cannot fit ninety minutes
- What I did at once: I held the line while its end was not known, re-pointed the next piece to the piece before B-80, and the line went on four minutes after B-80 was stopped. `team/rules/common.md` now tells every session to push after each commit and to write its report by seventy-five minutes with what is done and what is not. Every builder since has pushed as it went
- **The work was not lost after all.** The next builder found B-80's seven commits in the room, never pushed, and said so. A piece of 155 seconds, B-83, put them on GitHub as they stand: `piece/B-83`, on which all 3,495 checks pass. In them: the comparison's own allowance for shading, `compare=` ending as a check, the clock pinned, a spinner held still, the home bar kept out of pictures. Not in them: the table of what moves, the proof (its first run found two blank pages and a blue spinner, which the last two commits mend), the builds and the report
- It is finished in the next run by one piece with a reviewer, on the release's head, with two whole-list runs and no more
- What moves by itself in pictures, as the night's reviewers saw it: a spinner's turn, the shading of glass, the home bar, the notices dot on Home's bell, a black disc at the top of the rail, and a page still loading after ten seconds. Until B-80 is finished, every "must look as it did" has rows to explain away

### What the night showed about the workshop

- **The lead is the weak link when the lead stops.** The runner went on in good order for half an hour after my last step and then had nothing to do; nothing told you so. A wake-up that sets the next one fails silently when a turn is cut. For the next run I want one line from the runner into `team` when the queue is empty, and a note in Bear begun early in the run that I add to as pieces pass, so that the steps exist even if I stop
- **Two at once works.** A builder and a reviewer ran side by side all night, each in its own room, and no session reported a clash with the other's picture run
- **One test of the service failed once on the Studio**, on a base and not on a piece, while the simulator was taking pictures; the second run passed. The reviewer kept only the last line, so its name is not known. A test that fails under load is worth finding
- **A reviewer found what the builder and I had not,** more than once: the zone's name not read on a real Mac (R-20), a bookcase's unread spine drawn too narrow (B-77), a README that said what its picture did not show (B-59), the wrong ending on the End the day sheet (W-05). My own checks run on a machine that is not a Mac, and say so
- **My own slips in briefs,** each owned in its review: a test file named wrongly twice; a contrast figure wrong (1.05:1 written for 1.14:1); the Thought button given the Capture tab's symbol (mended in B-79); a line in R-28's brief that contradicted its own left-overs; the Shortcuts action called yours to rename when its name is in the code; and B-80's size
- **Two slips of builders, neither with a consequence:** R-27's builder ran a read-only `find` over the whole disk, outside its folder, and said so itself; R-25's builder ran a `git show` that prints an author line (the histories on GitHub carry only your noreply address)

### Left on the Studio, yours to clear when it suits

- [x] From the probe P-10, as promised in its review: a build cache of 695 MB and 72 small folders Xcode wrote. As the workshop's user on the Studio:
  ```
  cd ~ && rm -rf ~/Library/Caches/duo-build-uitest-b71-builder-1 ~/Library/Developer/Xcode/DerivedData/GofradoUITests-*
  ```
- [ ] In the reviewer's room, a folder `scratch/mut/svc/.claude` from an earlier session, which the sandbox lets no session remove. It holds nothing of yours

### What waits for the next run

- [ ] **From your answers in the plan note, first:** the tab "References" becomes "Notes", and the order Capture, Home, Library, Notes, Progress; on the Duo's cover screen, two buttons on the upper rail to switch between the thought and the passage (the bar's button stays for a phone without a rail)
- [ ] **A plan first, shown to you:** thoughts that carry tags and become notes in Notes (your answer to question 2), read together with [[Gofrado thoughts|Gofrado, thoughts]]
- [ ] The six pieces held at 08:54 (W-08, W-09, W-06, U-02, U-03, U-01), their bases set again from `main` once you have merged
- [ ] B-84: B-80 finished on the release's head, two whole-list picture runs and no more; with it two findings of B-81's reviewer about the new test tool
- [ ] A small mend for W-05 (the "pull down" on a sheet that cannot be pulled; whether a pull on Home asks Claude for the day's word again)
- [ ] The cut sentence's "this photograph", which the Mac sends and the app compares: both sides in one piece, with the Mac's own messages
- [ ] Pictures for the screens that have none (the page scan, the scan station, a book's scanned pages, a book's page scrolled down), so that a word piece can be seen where its words are
- [ ] Yours first: W-07 (the Claude symbol where a cost is said: a list of each place, shown to you); the two model screens as mock-ups by me; the text round, lines shown to you first
- [ ] Your own session, by day: `anki_answer_new_card` in your vocabulary server. New cards from the phone wait for it

## Things to know

- **The older plain review is retired, not removed** (R-28): `AnkiReviewView` is reached from no page, and its file says since when and why
- **A sentence that names the Mac can no longer carry Markdown** (B-79): the one file holds plain text. The text round must not put emphasis or a link into a sentence there
- **The Library's page now shows whatever the Mac said last** (B-59): a re-read made elsewhere, after "Add an article" say, brings the page's lists up to date at once
- **An article known only to your word bank is not listed in the Library**, as before (B-76): the library gathers articles from the capture queue and the saved list
- **One file is new on the Mac and appears when first needed:** `article-corrections.json` (B-76), beside the saved list and in the nightly backup. The sittings' file gains entries of new kinds (a card already answered in Anki, a card left out); what it held before is read as before
- **The cog of a review is longer than the cover screen.** Until R-29 its Higher and Lower were below the fold, and the stand-in drawn for pictures had shown them as if in reach. They are first now. After a tap on Lower the menu scrolls itself up by about 110 points, with the rows you need still in view: the system's doing, and nobody looked into why
- **Still asking the Mac twice, as before:** marking a book, setting the day it was finished, and a book's page after a title is confirmed. A small piece for another night

## 7. Your notes of today

- **The plan note's four answers** (11:35 to 11:42): taken, and replied to under each, in [[Gofrado - one Capture tab a Library tab and Home - the plan 29 November 2026|Gofrado: one Capture tab, a Library tab, and Home: the plan (29 November 2026)]]
- **[[Gofrado thoughts|Gofrado, thoughts]]** (from 11:48): read. Nothing is built from it, and I have written nothing into it: it is your own list. One point touches this release: "change Terrain to Card". This release says "Map", your answer of 02:20; say if "Card" should replace it now or wait for the rethink of those pages

**A question on that list.** Shall I sort it into two notes for you: small pieces that could go into the next run as they are (no glow between meanings until the end; meanings sorted least familiar first; the sentences staying with their meaning; the handful's size tunable; add-pinyin in place), and designs to plan first (a Zettelkasten in Notes, with tags; Obsidian, Apple Notes and Markdown; the calendar; read later; a third side to a card; an MCP server)? My suggestion: yes, and nothing built from the second note before you have read its plan.

Your answer: (from the chat, 29 November, 23:35) "Change 'Terrain' (now 'Map' in the newest release) to 'Cards' for now. Yes, sort 'Gofrado, thoughts' into small pieces as they were from my brainstorming session today. We need to think more systematically and convert them to plans."

**The lead, 29 November, 23:42:**

- **"Cards":** taken. It is in piece S-02 with "Notes", the tabs' order, the action's name and the colours. Release 0.44.0, which is on your phone now, says "Map" until that piece is merged. S-02 is one short piece; it needs a run, which only you open
- **The sorting:** [[Gofrado - your thoughts of 29 November sorted and the plans they need 29 November 2026|Gofrado: your thoughts of 29 November, sorted, and the plans they need (29 November 2026)]]. Your 22 thoughts in seven groups, each group a plan to write, with a proposal for how a thought becomes a piece. It holds three questions where I could not read a thought with confidence, and asks for your order of the plans
