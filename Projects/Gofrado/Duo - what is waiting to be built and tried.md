# Duo: what is waiting to be built and tried
#gofrado/duo

*Written 17 November 2026 at about 22:45, after Chen chose to stop adding features, build for the Duo and finish the overdue tests. It gathers every untried item from `claude/personal-app-plan.md` into one order. Tell Claude what happened and Claude ticks the list. Service 0.11.0; nothing since 0.6.0 is deployed and no screen written since 13:40 on 17 November has been built.*

The order puts what is cheap and safe first, and what writes to real data last.

## For later (kept by Claude from 23 November)

This note was last brought up to date on 19 November, at 0.20.0. What was built from 0.21.0 to 0.33.0, and what waits from it, is in the Project note `claude/duo-handover.md`, under "What is open".

- [ ] Make cards: go through the two words it set aside on 22 November. *brackish* ("Fisher was brackish, ambitious, dogged, and feisty": no sense fits a person, and it may be a misreading of *brash*) and *fustian* ("dim fustian light": neither the cloth nor the pompous speech)
- [ ] Notifications: not decided. Waiting for the Apple Developer Programme, which you expect to start soon and will tell Claude about
- [ ] Bookshelves: worked well in your tests of 22 November; things to polish, later

## The long run of 19 November: where it stands (Claude keeps this up to date)

Service 0.20.0 and the app, built and compiled but not deployed, committed or run. The run closed at 13:00; what to try is under "Start here", just below the six items.

- [x] 1. Finishers (11:30): the capture chips Compare words and Deck ideas; the Anki review streak now takes its days from the decks reading; a nightly backup of the app's data (14 nights, 8 weeks, 12 months) with a line in Settings
- [x] 2. Vocabulary estimate (12:00): a new Words page on the tab now called Progress, with the number and its range, the bands, the growth with your two BRAVE results, and the test. Run on your real knowledge base and book texts, with the cards from your Terrain snapshot of 15 November standing in for Anki, it gives about 15,100 families (13,400 to 16,700) of the 25,002 on the list. The same reckoning gives about 14,000 in early August and 15,000 on 12 November
- [x] 3. Learned Terrain, native (12:20): a Terrain page on the Progress tab. Every family of the list is a cell, coloured by stability, recall, difficulty or interval, by the strongest or the weakest card of the family; a switch per deck; tap a cell for the word and its cards; find a word; a slider back through time with Play; and the lists Weakest, Lapses, Hardest and Next new. Checked against a made-up Anki only: not yet seen on a screen, and not yet run on your real cards
- [x] 4. Streak evidence (12:32): a day counts by what there is to show for it. "I read today" is gone (pages logged, a passage marked or a word captured count); Anki review is never ticked (Anki's own record decides); Exercise is not ticked once the ring reports; a streak of your own is tied to a timetable activity and counts when a block of it is ticked (Piano is met by Piano practice), and with no activity chosen it cannot be ticked and says so. A day already past is credited only with something to show: the pages read, or a line saying what was done. Ticks already in the record stay as they were lived
- [x] 5. The day's reading (12:55): a card on Today with your books and their pages a day, and four longer pieces, one each from the NYT, the Washington Post, the Economist and the New Yorker. Your Mac reads the papers' public RSS feeds (all fifteen answered today, the WSJ's and the FT's too); Claude chooses, guided by a few lines you write, or the latest from each when it cannot be asked. A piece counts when it was opened from Duo, four minutes passed away with it, and you wrote a line on coming back; two count the day for News, which is no longer ticked. For the morning note's missing titles: the service can leave the papers' headlines as a file for the morning task to read (off until you name the folder); the task itself is untouched, and the proposed change to it is written up
- [x] 6. Close (13:00): 727 service tests and 794 app checks pass; iOS and Mac compile. The record is the project note `claude/duo-run-2026-11-19.md`. Not done: the plan, the test checklist and the design note in the project still stop at 0.17.0 and 0.19.0

### Start here: deploy, then one walk-through for 0.19.0 and 0.20.0

This takes the place of the lists further down for the decks page; older rounds below are as they were. Nothing here has been seen on a screen yet.

Deploy:

- [ ] Add `DUO_ANKI_DAY_START=18` to `~/.config/duo-service/env`
- [ ] Stop the service
- [ ] `cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && pip install -e ".[dev]" && pytest`
- [ ] `cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ./deploy/install.sh`
- [ ] Build and run the app from Xcode onto the Duo
- [ ] Open Anki on the Mac (the first readings of decks and cards run in the background and take a little while)

Try, in this order:

- [ ] Settings: the Backups line shows today's archive; press Back up now once
- [ ] Progress, Streaks: no "I read today"; Anki review has no tick; each streak says what counts for it
- [ ] Progress, Streaks: a streak of your own asks for its timetable activity; choose one from the chips
- [ ] Today: tick a block of that activity; the streak counts, with "1 block ticked"
- [ ] Progress, Streaks: tap a past day on a map: Reading asks for book and pages, one of your own for a line, Anki offers nothing
- [ ] Progress, Decks: the counts agree with Anki's own, and the day turns at 18:00
- [ ] Progress, Terrain: the map draws; change the colouring; tap a cell; find a word; drag the slider back and press Play; open each list
- [ ] Progress, Words: a number near 15,100 with its range; bands and growth draw; the two BRAVE results are marked
- [ ] Progress, Words: take the test once (40 words); the range should narrow
- [ ] Today, The day's reading: four pieces appear; in the menu write a few lines on what you want to read and set a book with its pages a day; then Choose other pieces
- [ ] Today, The day's reading: open a piece (note where it opens, and whether you are signed in); come back after four minutes and write its line; try coming back early once, to see it refuse
- [ ] Today, The day's reading: read a second piece; News counts for the day
- [ ] Capture: send one thing to Compare words and one to Deck ideas, and look at both notes in Bear

Then commit both repos; the commands are in the project note.

## Anki's decks as a page of progress (Claude, 19 November, 01:40)

Needs service 0.19.0 deployed, the app run again, and Anki open on the Mac. Nothing here changes a card: Anki is only read.

- [ ] The Streaks tab has a switch at its top: Streaks | Anki decks. It opens where you left it
- [ ] First opening: the first reading asks Anki for every card's reviews. Note how long it takes (my guess is 5 to 20 seconds, and Anki may stutter meanwhile). Later readings should take a second or two
- [ ] All decks: a ring divided by kind with the number of cards in the middle, and rows for New, Learning, Young, Mature (and Suspended when there are any). Compare with Anki's Stats, Card Counts, for the whole collection
- [ ] Vocabulary should read about 5,966 cards: 2,226 new, 3 learning, 1,279 young, 2,442 mature, 16 suspended (Anki's own answer at 01:25; it moves as you study)
- [ ] The due line agrees with Anki's deck list (Vocabulary was 30 new, 3 learning, 241 to review at 01:20)
- [ ] Cards answered: Today, 7 days, 30 days, Year. Compare one deck with Anki's Stats
- [ ] Before deploying, add the line `DUO_ANKI_DAY_START=18` to `~/.config/duo-service/env`: your Anki's day starts at 18:00 (you said so at 01:40)
- [ ] The line at the top of the page then reads "a day turns at 18:00 the evening before, as Anki's does"
- [ ] After 18:00 the page is on tomorrow's date, as Anki is: Today starts again from 0 and the map's marked square is tomorrow's
- [ ] Each deck's year as a map; tap a day and the line under it gives the count. Compare a few days with Anki's
- [ ] A deck's Study button opens that deck in AnkiMobile on iPhone and iPad; Open Anki on the first card opens AnkiMobile
- [ ] Pull down for a fresh reading (otherwise the Mac asks Anki at most once in five minutes)
- [ ] Quit Anki on the Mac and pull down: an orange note says when Anki was last read, and the numbers stay
- [ ] On a wide screen (iPad, the Duo unfolded, the Mac) the deck cards sit two or more abreast
- [ ] Only the decks at the top of Anki's tree are shown, each with its sub-decks counted in; an empty Default is left out. Say if the page is too long and decks should fold or hide

Two findings from reading your Anki tonight (read-only):

- Your Anki's day does not turn at 4:00. At 01:25 it said no card had been answered "today", though you answered 387 Vocabulary cards between 16:00 and 17:45 on the 18th; and it counted a card last answered at 23:05 on the 17th among the last two days'. So its day turns somewhere between 18:00 and 23:00, and you have since said it is 18:00. The page works the hour out from Anki itself, and the line above tells it which to prefer where several fit
- [ ] The Anki review streak (0.16.0) may be a day behind because of this: it takes its days from an older AnkiConnect action that, with an evening turn, files an afternoon's reviews under the day before. After reviewing in the afternoon, look at the Streaks tab: is today lit, or yesterday? If yesterday, I will move that streak onto this page's reading

## The day's front page: stage 1 of the daily note redesign (Claude, 19 November, 00:35)

You said "Build" at 00:15. Service 0.18.0 (592 tests pass here) and the app (compiled for the Duo at 00:33 and for the Mac at 00:32, no errors; 601 checks pass). Neither has been run on your Mac or phone. No scheduled task was changed: the morning task still writes the day's note in Bear, and the app now reads that note into a front page.

**What I took as decided**

- A block with no tick is not done. Nothing is assumed, unlike the evening task's "all done" after 45 minutes
- The closeout is one paragraph and a list for tomorrow. It is kept on the Mac and also written into the note's Reflections and Tomorrow carryover, since the morning and weekly tasks read them there
- The evening task is left running. Whatever it writes, the app's closeout replaces. Switch it off when you no longer want its 21:00 prompt
- Ticks and notes on blocks are kept on the Mac only, not in the Bear table. One line on how the timetable went goes into Reflections at closeout

**What I found in yesterday's note**

- The digest's four longform picks were all empty, and so were the paywalled headlines: its own first line says Reuters, AP, BBC, NYT, WSJ, FT, the Economist and the New Yorker "were blocked again in the scheduler sandbox". So the Reading card will say "No longer pieces were picked today" until the morning task can reach them. That is a fault in the task's reach, not in the page
- The evening task had filled Reflections with three "skipped" and the carry-over with "(none)"

**First, make it live**

- [ ] Deploy the service (0.18.0 includes 0.17.0):
  ```sh
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service
  source ~/.venvs/duo-service/bin/activate
  pip install -e ".[dev]" && pytest && ./deploy/install.sh
  ```
- [ ] Settings, "Test connection": the service reports 0.18.0
- [ ] Run the app on the Duo from Xcode

**The front page**

- [ ] Today opens on the date, the weather line, and "Work day N of Week …". No long strip of note
- [ ] "Now" shows the block that is on, how much of it is left, and what is next. Between blocks it says so
- [ ] Phone closed: the timetable shows four blocks around now, with "Show all 16 blocks". Phone open: two columns, the whole timetable on the left
- [ ] Tap a block's circle: it turns green, and "N of 16 ticked" moves. Tap again: cleared
- [ ] The three dots on a block: Skipped strikes it through; "Add a note" puts a line under it; "Open … in Bear" opens its hub
- [ ] Leave the app and come back: the ticks are still there
- [ ] The tiles: Weather opens Weather, Calendar opens Calendar, Markets opens Stocks, Anki opens AnkiMobile. Say which do not open: three of the four links are conventions Apple does not document
- [ ] "Work day N of Week …" opens the week's note in Bear, and a row of "Today's projects" opens its hub
- [ ] Reading: the digest's sections are folded, each with its count; a tap unfolds one
- [ ] The streaks card now has a sixth streak, "Daily review", with no button to tick

**The closeout**

- [ ] The seal button at the top, or "Close out the day" at the foot: a sheet with a box for the day, the tally, and the list carried to tomorrow
- [ ] Write a line, add one thing for tomorrow, Save. The card shows what you wrote and "Closed out at …, and written into the day's note in Bear"
- [ ] In Bear, the day's note: Reflections has your paragraph and a line in italics on the blocks; Tomorrow carryover has the bullet. The rest of the note is as it was
- [ ] The Daily review streak is counted, on Today and on the Streaks tab
- [ ] "Change it", alter the words, Save: the note has the new words once
- [ ] Next morning: the new day's note has what you carried over under "Yesterday carryover"
- [ ] On Sunday: the weekly review's retrospective still reads the week's reflections

**Worth knowing**

- Before 06:00 the page is still the day before, as with capture, and its timetable is shown as over
- On a day with no note (a rest day) the page has no timetable, but the day can still be closed out; it is then kept on the Mac only
- With the app as it is on the phone now and 0.18.0 deployed, nothing changes except the sixth streak
- With the new app and the service not yet deployed, Today says the service is older and shows the note as before
- The ticks are in `~/.local/share/duo-service/state/days/`, one small file a day

## Word of the day: a meaning for every word, and words not yet learned (Claude, 18 November, 23:00)

You asked at 22:42, after today's word said "No entry was found for this word". Service 0.17.0 (575 tests pass here) and the app (compiled for the Duo at 22:59 and for the Mac at 23:00, no errors; 561 checks pass). Neither has been run on your Mac or phone.

**What I found**

- I cannot see which word you had: the record of days is outside the folders I can read. Worked out against your knowledge base, read-only: if the queue had nothing to offer and no knowledge-base sentence had been used before, the old rule gives "huddle on" for 18 November (*Oliver Twist*, Bk1 Ch.5). The dictionary has no entry under that, and it has no card. If your word was another, tell me which
- Two causes. The meaning was looked up only under the word as it stands in the sentence, and never under the word it is filed as. And the choice took no account of whether there was anything to show: among captures, a word on no frequency list counted as the rarest and came first
- Of the knowledge base's 400 most recent sentences, 21 would have shown nothing. Looked up under the filed word, 10 of them have an entry; the other 11 are dialect spellings, compounds and phrases of Dickens's that no dictionary lists, which is what Claude is for

**What I took as decided**

- "New words not yet learned in the KB" I took to be the words whose cards are not built yet (status `new`): 662 of them, about 500 with a meaning to show
- They are offered when the queue has none: the most recently recorded first and, of one day, the rarer first. A word with nothing to show waits until all the others have had their day
- With the queue empty, the next days would be: roistering, crone, quiescent (*Dune*, recorded on the 17th), then *Bleak House*: circumjacent, holding forth, impanelled, dumb-show
- Today's word stays as it is: a day keeps its word
- When nothing at all says what a word means, "Show the meaning" asks Claude what it means in its sentence, once, and the Mac keeps the answer. It costs about what an explanation on the Read tab does

**First, make it live**

- [ ] Deploy the service:
  ```sh
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service
  source ~/.venvs/duo-service/bin/activate
  pip install -e ".[dev]" && pytest && ./deploy/install.sh
  ```
- [ ] Settings, "Test connection": the service reports 0.17.0
- [ ] Run the app on the Duo from Xcode

**Today**

- [ ] Today, the word of the day, "Show the meaning": if nothing says what today's word means, a line says "Asking Claude what it means here…", and then the meaning, a Chinese gloss, and under them "Claude's reading of it in this sentence"
- [ ] Leave Today and come back, "Show the meaning": the same explanation, at once. Claude is not asked a second time
- [ ] Which word was it, and is Claude's reading right?

**From tomorrow**

- [ ] The word has its meaning under "Show the meaning" without Claude: dictionary senses, or what its card says
- [ ] With no unused capture in the queue, the line under the sentence ends "in your knowledge base, not yet learned"
- [ ] A word spelt oddly in the sentence ("wexed", "dumb-show") still has its entry

**Worth knowing**

- A captured word still comes before anything from the knowledge base. Among a day's captures, one with a meaning to show now comes before one without
- A capture that was the day's word and has since been recorded in the knowledge base is not offered again from there
- With the app as it is on the phone now and 0.17.0 deployed, the meaning is found in more ways, but Claude is not asked: that needs the new build
- With no key on the Mac, or Claude out of reach, the card says so and offers "Ask Claude again"

## Capture as its own tab, and pictures from Photos (Claude, 18 November, 22:26)

The app only: the service is not touched, so there is nothing to deploy for this. Compiled for the Duo at 22:25 and for the Mac at 22:24 with no errors, and 539 checks of its logic pass. Nothing here has been run on a device.

**What I took as decided**

- The same five tabs whether the phone is open or closed: Capture, Today, Read, Library, Streaks. Open, Today's note has the whole screen. Only Read still has two panes
- The options under the text box are the places a thought can go: Today's note, Tomorrow, Inbox, and each plan hub. One can be on at a time, because the Mac takes one place per capture. With none on, Claude chooses
- A chip stays on after a capture, as the menu's choice did
- A picture from Photos is turned the right way up and made no larger than 4,000 pixels on its long side. It is not straightened as a scan is
- The scan station is left as it is

**The tabs**

- [ ] Phone open: five tabs, and "Day" is gone. Today's note fills the screen
- [ ] Phone open, Read: the passage and its words are still side by side
- [ ] Open and close the phone on each tab in turn: it stays on that tab
- [ ] On the Mac: the same five tabs

**Capture**

- [ ] The text box is at the top and larger than before. "Capture" is under it, beside a line saying where the thought will go
- [ ] With no chip on, the line says "Claude will choose where it goes, and ask if unsure." Capture a thought: it is routed as before
- [ ] Tap "Inbox": it fills, and the line says "Goes to the inbox." Capture: the thought lands in the inbox
- [ ] Tap "Inbox" again: it empties, and the choice is back with Claude
- [ ] Tap "Today's note", then "Tomorrow": only one is on
- [ ] The plan hubs are under "A plan hub" and wrap to more rows where they do not fit. Tap one and capture: the thought lands in that hub
- [ ] Phone open: the chips use the width

**Pictures from Photos** (take them first with the phone's own camera)

- [ ] No prompt asks for leave to read the photo library: the picker is the system's own
- [ ] Read, "Photograph a page of a paper book", "Choose pictures from Photos": choose two or three pages. Each is shown in turn and read as a scan is
- [ ] A page photographed with the phone held upright is read the right way up
- [ ] Library, "Add a book", "Choose a picture of the cover from Photos": the title and author are found. With a picture of the back and its barcode: the edition is found
- [ ] "From a note": "Read it from a picture in Photos" reads the handwriting
- [ ] "Chapters": "Choose the contents page from Photos"
- [ ] A printed list, its menu: "Read the ticks from a picture in Photos"
- [ ] A picture that is only in iCloud, with the phone offline: a message says it could not be fetched

## Streaks tab: built while you were out (Claude, 18 November, 19:15)

The service is now 0.16.0 (565 tests pass here). The app compiled for the Duo and for the Mac at 22:11 with no errors, and 526 checks of its logic pass. (0.14.0 was the tab alone, which you seem to have deployed at about 20:38; 0.15.0 adds the Exercise ring and 0.16.0 the Anki review streak read from Anki, both at the foot of this section. Neither was deployed when this was written; the tests were then run on your Mac at 22:18, just after you committed 0.16.0, so it may well be live now. "Test connection" will say.)

**What I took as decided, since you were out**

- Exercise, News and Anki review are ticked by hand, as you chose. Since 21:50 Exercise can also count itself from the Exercise ring, and since 22:11 Anki review from Anki's own record, as you asked: see the foot of this section
- News has sources that you list in the app. Each has its own tick and the day counts when all are ticked. With no sources listed it is one tick
- A day you forgot can be ticked afterwards by tapping it on the map. A day still to come cannot
- A streak you no longer want is retired, not deleted: its days and badges are kept and it can be brought back
- Nineteen badges, worked out from the record each time and not stored

**First, make it live**

- [ ] Deploy the service:
  ```sh
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service
  source ~/.venvs/duo-service/bin/activate
  pip install -e ".[dev]" && pytest && ./deploy/install.sh
  ```
- [ ] Settings, "Test connection": the service reports 0.16.0
- [ ] Run the app on the Duo from Xcode

If the app is run before the service is deployed, the Streaks tab says the service is older than the tab, and the rest of the app works as before.

**Today**

- [ ] The streaks card now lists Exercise, News and Anki review under Reading and Word collection
- [ ] "Done today" on Exercise: the flame lights and the run says "1 day". Tap "Done": the tick is taken back
- [ ] "The year and badges" opens the Streaks tab

**The Streaks tab**

- [ ] "Streaks" is the fifth tab, with the phone closed or open (since 22:26 the open phone has the same five tabs). Open and close the phone while on it: it stays on Streaks
- [ ] Each streak is a card: its run, its year as a map with the newest week at the right, and a line of counts (this week, month, year, last 30 days). Scroll the map back through the year
- [ ] Reading: the days recorded since 16 November are shaded, deeper for more pages. Tap a shaded day: the date and the pages read
- [ ] Exercise: tap an empty day already past, "Tick this day". The square fills, and the run and counts follow. Tap it again: "Take the tick away"
- [ ] News: tap the pencil, add two or three sources, Save. Each source is now a button on the card, and the day counts when all are ticked. On Today the News row is a menu that says "1 of 3"
- [ ] "Add a streak of your own": give it a name, Save. It is on the tab and on Today. Tick it
- [ ] The pencil on your own streak, "Retire this streak": it leaves the tab and Today. "1 retired streak" at the foot of the tab, "Bring back"
- [ ] "Totals": pages and words by week, month, year and in all. Tell me whether the pages look right against what you know you read
- [ ] Badges: which ones the days recorded so far have already earned, and under "Next" a bar towards each of the others

**On the Mac**

- [ ] Run the Mac build: the Streaks tab, the map, and a click on a day

**Exercise from the Exercise ring (added at 21:50, after you asked)**

The phone reads the ring from Health: each day's minutes and the goal. It tells the Mac those two numbers and nothing else, and a day counts when the ring closes.

- [ ] In Xcode, once: the Duo target, Signing & Capabilities, + Capability, HealthKit. I have not added it myself because it is tied to your signing. If Xcode says your free team cannot have it, tell me what it says
- [ ] Run the app on the Duo. Streaks tab, the Exercise card: "Count it from the Exercise ring". iOS asks for leave to read Activity: allow it
- [ ] The card now says "Exercise ring: 22 of 30 min", with a small ring drawn beside it. The year's map fills with the days the ring closed, deeper for the days well past the goal
- [ ] Today: the Exercise row shows the same ring and minutes
- [ ] With the app open, let the Watch add a minute or two of exercise: the minutes move without a tap
- [ ] Tap a day on Exercise's map that the ring closed: "Exercise ring" and its minutes
- [ ] Settings, "Exercise": the switch turns the reading off. The days already counted stay
- [ ] Run the Mac build once: it must still build and sign, since a Mac cannot have HealthKit. Its Exercise card says "as last told to your Mac"

If the card shows a red line instead, it says what is missing: the capability, the service being older than 0.15.0, or Health giving nothing.

**Anki review from Anki's own record (added at 22:11, after you asked)**

Your Mac asks Anki how many cards were reviewed on each day, whenever the app asks for the streaks. It is one read-only question about the whole collection. A day counts when any card was reviewed. Nothing is needed in the app: it works once the service is deployed.

- [ ] With Anki open on the Mac, open the Streaks tab. The Anki review card says "Anki today: 57 cards" or "Anki today: nothing yet", and its map shows the last year of your reviewing, the heavier days deeper. When I looked at 22:12, Anki on your Mac said 0 cards reviewed today
- [ ] Does the map agree with Anki's own statistics for the same days?
- [ ] Review a few cards in Anki on the Mac, then pull down on the Streaks tab after a minute: the count has moved, and the day is counted without a tick
- [ ] "Totals" now has a row for Cards, and one for Minutes once the ring is on
- [ ] Quit Anki and pull down again after two minutes: an orange line says Anki is not open and when it was last read. The days already read stay
- [ ] If you review on another device, look again after Anki on the Mac has synchronised

**Worth knowing**

- Anki's day turns at the hour set in Anki's own preferences, not at 06:00. A day is whatever Anki calls that day
- To make a day count only from so many cards, add `DUO_ANKI_GOAL=50` (say) to `~/.config/duo-service/env` and deploy again. `DUO_ANKI_STREAK=off` goes back to ticking by hand alone
- The count is of every deck together
- The ring's day runs from midnight and a streak's day from 06:00. The ring of the 18th counts for the 18th
- iOS never tells an app that it was refused leave to read: a refusal looks the same as no ring
- A tick by hand still counts a day the ring knew nothing of, such as a swim without the Watch
- A card rated on the app's own Anki screen is in Anki's record like any other, so it counts
- For a day already past, News is ticked or unticked whole, not source by source
- Untick a day and a badge that depended on it goes too
- "Weekend warrior" is exercise on a Saturday and the Sunday after it. The other badges are in the service's README under "Badges"
- Nothing announces a new badge: it is simply on the tab the next time you look
- I could not see your real record from here, so the first look at the tab with your own days is the real test of the pages and the shading

## Round 3: changed after your second pass (Claude, 18 November, 15:05)

Every Round 2 remark has a reply under it, further down. The service is now 0.13.0 (521 tests pass here). The app compiled for the Duo and for the Mac at 15:03 with no errors, and 453 checks of its logic pass. None of this has been run on the phone.

**First, make it live**

- [x] Deploy the service:
  ```sh
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service
  source ~/.venvs/duo-service/bin/activate
  pip install -e ".[dev]" && pytest && ./deploy/install.sh
  ```
- [x] Settings, "Test connection": the service reports 0.13.0
- [x] Run the app on the Duo from Xcode

**Read**

- [ ] Inner screen, with Queue showing: tap a word in the passage. The pane turns to Words
- [ ] Capture: the pane turns to Queue, and the new rows are lit, then fade over about five seconds
- [ ] A passage from a book with people in it: likely names carry a dashed mauve line. Tap one word of a name ("Calven"): a card at the top offers "Keep Dr Calven as a character", the whole name, with no phrase to make
- [ ] With "John Smith" kept, tap "Smith" somewhere else: "The same person as John Smith". One tap: Smith turns mauve, and the passage is kept with him
- [ ] Add a character by hand whose name shares a word with one already kept: the editor shows "Someone you already have?"
- [ ] Tap "stand" in "stands for", "Explain in this sentence", "Take the phrase": it is called "stand for", and is captured under that name

**Books**

- [ ] The new Library tab: books in three groups (reading now, added in the app, from the knowledge base and records), articles below, search at the top
- [ ] Open *Thinking Machine* there: "Correct the author or the length", and type its last numbered page
- [ ] From a book: Chapters, Characters and Scanned pages each open on that book
- [ ] Scan a barcode: the candidate now says "288 pages in this edition". A cover or a typed title says "about 280 pages"
- [ ] Any Book menu: "Add a book" is its first item, and also a row of its own under the menu
- [ ] "Add where you read": choose a different book from the one last recorded. "Started at" empties
- [ ] Same screen: "The book's chapters: scan the contents page"
- [ ] "Mark the pages on a grid" for a book with chapters: the chapters are listed above the grid. Tap one: all its pages are marked. Tap it again: they are unmarked. A purple bar marks each chapter's first page, and the grid runs as far as the last chapter even where the book's length says less

**Camera and paper**

- [ ] A page-number field: the keyboard opens on digits
- [ ] "Send the photograph for a second attempt", "For the page numbers only": the numbers are filled in, and the text stays as the phone read it
- [ ] "For the whole page" on a page of a published book: if the API withholds it again, a section "Not read by Claude" says so plainly and offers the page numbers
- [ ] "From paper", "Move pages to another book": tick the two pages kept under the wrong book, choose the right one, Move. The words captured from them follow
- [ ] Keep a page: a picture button appears beside it under "Scanned pages". Tap it: the photograph, pinch to enlarge
- [ ] Settings, "Photographs of pages": turn on "Add them to Photos as well", keep a page, and look in Photos. iOS asks once for permission to add

**Not done, on purpose**

- A book's title cannot be changed or two books merged yet: pages, chapters, characters, records and the Bear note are all kept under the title, so it needs its own care
- Different highlighter colours for different kinds of word: noted for later, as you said
- Moving pages does not change reading records: look at today's pages of both books afterwards
- Pages kept before today have no photograph: none was kept then

## Round 2: changed after your first pass (Claude, 18 November, 03:15)

Every remark below has a reply under it. The service is now 0.12.0 (509 tests pass here) and the app compiled for the Duo at 03:12 with no errors. None of this has been run on the phone: it is checked by tests, by 391 checks of the app's logic, and by the compiler.

**One fault found behind three of your remarks.** A page opened from a scan lost its book and page as soon as its words were marked. That is why you were reminded to add a source, why a character's first page was empty, and why a word from the right-hand page had no page. Fixed.

**First, make it live**

- [x] Deploy the service:
  ```sh
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service
  source ~/.venvs/duo-service/bin/activate
  pip install -e ".[dev]" && pytest && ./deploy/install.sh
  ```
- [x] Settings, "Test connection": the service reports 0.12.0
- [x] Run the app on the Duo from Xcode

**Capture and Today**

- [x] Inner screen: tap a field in the left pane, then one in the right. The hide button sits above the keyboard, in the pane being typed in, every time
- [x] "Add where you read", an e-book, "Mark an e-book on a bar". The stretch starts where the book was left (39%, if your test records still stand). Drag its end, "Add another stretch", Save

**Read**

- [x] Tap a word, "Make it a phrase", then tap an *earlier* word of the sentence
> This works. 
- [x] Tap one word of an idiom or phrasal verb ("set great store by", "gave up"). A card "Part of a phrase here" should offer it in its dictionary form: "Take the phrase". This is the first time the real dictionary is asked: tell me what it offers, and whether the lookup is slow
> I picked “stand” and it suggested “stand for” which was correct. 
- [x] "Explain in this sentence" on a word in a pattern ("gave Amy this box"): "Claude reads it as part of a phrase", with the general form
> Claude recognised that “stand” is part of the phrase “stand for”. The capture is now “stand for something” as opposed to the dictionary phrase “stand for”. Both are fine, but this is a snag where two versions for same phrase might split in the knowledge base. Something to iron out later.
↳ **Claude, 18 Nov, 15:05:** Ironed out now, in two places. The Mac looks Claude's form up among the dictionary's phrases and gives back the dictionary's name, "stand for"; a phrase the dictionary lacks loses the "something" it ends on. And when Claude and the dictionary point at the same words, the app offers the phrase once, under the dictionary's name. The capture already in your queue keeps the name it has: correct its lemma to "stand for" in the preview when you record it. 
- [x] Suggested words are blue, tapped words stronger and underlined. Settings, "Highlighter", changes the colour
> Changing colour for the highlighter works. In the future, we may add options to use highliters of different colour to pick out different things
↳ **Claude, 18 Nov, 15:05:** Noted for later, not built. One small step that way came with the names below: a likely name carries a dashed mauve line.
- [x] Keep a name as a character. After Save it is no longer selected, and it turns mauve in the passage. Tap the mauve name: the character opens
> I tried to pick a character named “Dr Calven”. Because there are two words, the picking process is a little clumsy. Maybe there can be an automated character name pick up mechanism just as the one for the words? Also, there should be some mechanism to suggest matching character names, e.g. “John”, “Smith” and “John Smith” would likely be the same person within a book.
↳ **Claude, 18 Nov, 15:05:** Both built. (1) The Mac now marks likely names of people, as it marks likely new words, and the app shows them with a dashed mauve line. Tapping any word of a name offers the whole name, "Dr Calven", worked out from the capitals around it, so no phrase has to be made. (2) When the name shares its words with someone already kept (Smith, John, John Smith; Dr Calven and Susan Calven), the panel offers "The same person as …": one tap makes it another of their names and keeps the passage with them. Mr Smith and Mrs Smith, or John Smith and Jane Smith, are not offered as one. What to expect: tried on a made-up paragraph against your word list, it found Jensen Huang, Dr Calven, Mrs Bennet, John Smith, Mary Jones, J. Robert Oppenheimer and Ludwig van Beethoven, and also marked Santa Clara, Nvidia and Hong Kong, which are not people. Names made of everyday words alone (Rose) are not marked, but can still be tapped and kept. In an article nothing is marked.
- [x] In a character: "Ask Claude to write the note" is now a button above the note box
- [x] Chapters: photograph a contents page, then "Send the photograph for a second attempt"
> The second attempt correctly identified the page ranges. However, it didn’t update the book Pages (accessed from the Daily note tab) when adding today’s reading. It would be nice if the book chapters are reflected there too. Also, adding the chapter names there for tapping and marking all pages in this chapter as read would be nice too.
↳ **Claude, 18 Nov, 15:05:** Built. The page grid now lists the book's chapters above the pages: tap a chapter and all its pages are marked as read today, tap again and they are unmarked. A purple bar on the grid marks each chapter's first page. The grid also runs as far as the last chapter, even if the book's recorded length is shorter. With no chapters set, the grid offers the way to set them.

**Camera and paper**

- [x] Scan the cover of *The Thinking Machine* again: "Thinking Machine, Stephen Witt, 2024" should be offered. "None of these" keeps what was read
> After adding a new book, the previous number of progress – in my case 53% from an e-book – was still in the “started at” blank while it should have been cleared as this wasn’t an e-book. Also, I think in this page, there should be an option linking to the scan the content page for getting the page ranges of chapters.
↳ **Claude, 18 Nov, 15:05:** Both fixed. The start is carried over from the last record only while the book is the same one: choose or add another book and "Started at" empties (go back to the first book and it returns). And the screen has a new row under Pages, "The book's chapters: scan the contents page". 
- [x] "Scan the barcode" on the back cover (a live reader, no photograph). Then the ISBN typed in, "Look up"
> This works. However, the total number of pages is a little off. I’m not sure if this is due to different prints or hardcove vs softcover.
↳ **Claude, 18 Nov, 15:05:** Different editions, and the app was showing the length of neither. I asked Open Library: it has this book at 272 pages (ISBN 9780593832691) and at 288 pages (9781847928283), and a search by number returned the middle of its editions, 280. A barcode names one edition, so the Mac now asks for that edition's own count and the app says "288 pages in this edition". A publisher's count can still include unnumbered pages at the end, so the last numbered page may be a little less: the length can now be corrected in the Library (open the book, "Correct the author or the length"). I could not tell which copy is yours: Open Library has no record of 9781847928276, if that is on your cover.
- [x] "Add a book" from the Book menu on "From paper", "Scan a page" and "Characters"
> I can’t find “Add a book”. I realised that some of the problems are magnified by the fact that we don’t have a library UI, where books, articles, others are clearly listed and managable.
↳ **Claude, 18 Nov, 15:05:** "Add a book" was the last item of the menu, under every book you have, which is why it could not be found. It is now the first item, and also a row of its own under the menu. And there is a Library: a fourth tab (third when the phone is open) listing every book in three groups, and the articles your captures name, with a search. A book opens to all that belongs to it: length, today's pages, chapters, characters, scanned pages, words waiting. The author and length can be corrected there, and a book added by mistake taken off the shelf. Not yet: changing a title, or merging two books. 
- [x] An open book in one photograph: both pages are shown together, each with its number. A number that was not read is worked out from the facing page and says so. "Keep both pages"
> * If I manually input number, I would hope the keyboard is not in the letter’s keyboard, but in the number’s keyboard already.
> * By mistake, I forgot to change the book title, so now two new pages are in the wrong book. We should implement a way to correct these type of mistakes
> * Can there be an option to save the images to photos after the text capture, which automatically keep all the images of pages that were kept? This can enable of function to “see the original image”.
↳ **Claude, 18 Nov, 15:05:** All three done. (1) Page-number fields open the keyboard on digits, with letters a key away for xiv. (2) "From paper" has "Move pages to another book": tick the pages, choose the book, Move. Words captured from those pages since they were scanned go with them (this can be turned off); a page whose number the other book already has is left where it is and said so. Reading records are not changed. (3) The photograph of a kept page is now kept inside Duo on the phone, and a picture button beside the page under "Scanned pages" shows it, with pinch to enlarge. It is on by default; Settings, "Photographs of pages", turns it off, deletes what is kept, and has the choice you asked for, "Add them to Photos as well", which is off until you turn it on. The photographs are not sent to the Mac. The two pages you have already kept have no photograph, since none was kept then. 
- [x] "Keep them and read now": the passage has a line "Page 6", "Page 7"; the book and page are already its source; a word from the right-hand page is in the queue with page 7
- [x] "Send the photograph for a second attempt" on an open book: two pages come back, and the question points at its button
> * The capture didn’t identify the page numbers correctly, and when sending to Claude for a second attempt I got the error “Claude call failed: Claude Code returned an error result: API Error: Output blocked by content filtering policy (exit code: 1)”
↳ **Claude, 18 Nov, 15:05:** That error is the Claude API refusing to return the reply, almost certainly because the reply would have been a whole page of a published book copied out. It is a rule of the API, not a fault in Duo, and I have not tried to get round it. What changed: (1) the second attempt now asks which you want, "For the page numbers only" or "For the whole page". The numbers are what the phone got wrong, and asked for those alone Claude returns no text of the book, so there is nothing to withhold. (2) If a whole page is withheld again, the app says so in plain words and offers the page numbers. Why the phone misread the numbers on that spread I cannot say without the photograph: if it happens again, tell me where the numbers sit on the page (head or foot, inner or outer corner, beside a running head).
- [x] A page kept with no number: "From paper", the button beside the page, type the number
- [x] A pasted passage with no source, Capture: "Is this from …?", "Yes, capture" captures at once. "From something else": after choosing, it captures without another tap
- [x] A note of pages and words, capture: the other pane turns to Queue and the new words pulse
> I think the expected behaviour is that, if I’m in Queue tab, tapping on a new word on the left will also trigger the Words tab to be active so that I see the newly selected word and its definition straightaway and can go on to decide if this should be captured. After capture, the tab should switch to the Queue showing the newly captured word/words with fading glow to visually indicate that these are the jsut added word/words/phrase/phrases.
↳ **Claude, 18 Nov, 15:05:** Built as you describe. A tap on a word in the passage brings Words forward, whatever was showing. A capture brings Queue forward, with the new rows lit and fading over about five seconds, where before they pulsed. 
- [x] Handwriting: photograph a note. Words whose page number was not read come under "No page noted", each with the page it was found on
> This was working for the most part. There were something I crossed off with multiple striking lines but was recognised as a word from a different language. I guess this is unavoidable given the limited ability of Apple’s text recognistion. The good news is that since it’s a word that didn’t exist in the page text, it was not captured by the following step.
↳ **Claude, 18 Nov, 15:05:** Agreed, and nothing changed here: a struck-out word that reads as something not on the page is dropped by the search, which is the safeguard working. 

## 1. The service, on the Mac (about 10 minutes)

- [x] Run the tests on the Mac itself, for the first time since 0.6.0. 457 should pass:
  ```sh
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service
  source ~/.venvs/duo-service/bin/activate
  pip install -e ".[dev]" && pytest
  ```
- [x] Run the read-only preflight: `python -m duo_service.check`. Every line should start with `OK`, the new "Vocabulary server" line among them
- [x] Make it live: `./deploy/install.sh`
- [x] In the app's Settings, "Test connection" should answer, and the service should report 0.11.0

## 2. The build (Claude does the fixing)

- [x] In Terminal, start the compiler watching, and leave the window open:
  ```sh
  sh ~/Code/Duo/Checks/build.sh watch
  ```
- [x] Claude reads the errors from `~/Code/Duo/build-logs`, fixes them and asks for the next compile, until it compiles. Nothing is signed or installed by this
- [x] Then run the app on the Duo from Xcode as usual

## 3. On the Duo, without a camera (about 20 minutes)

**Capture and Today**

- [x] The keyboard has a hide button above it, and the whole thought shows once it is hidden
> This works for the outerscreen. But I did’t see it in the innerscreen initially. It appeared later without me changing anything.
> ↳ **Claude, 18 Nov:** The button was an item in the keyboard's own toolbar. With two panes there are two navigation stacks, and the system does not reliably say which one the toolbar belongs to. The screen now watches for the keyboard itself and shows the button in the pane being typed in. Changed without the phone in hand: please try both panes. 
- [x] "I read today" ticks the reading streak and unticks it
- [x] "Add where you read", a book, then "Mark the pages on a grid": tap a first and a last page, twice, for two spans. The card shows both
- [x] In the grid, "Add a section with its own numbering": front matter in i, ii, iii. Two grids are drawn
- [x] An e-book: a record with only "Ended at" 34%, then another ending at 39%. The second should start at 34% and say 5% of the book
> It works, but I think a better design would be two sliders (or multiple pairs) on a bar. Also I don’t understand why the test ask to first record a “Ended at” then a second record, instead of just “Started at” then “Ended at” in the same record.. This also means that the flexibility of multiple ranges don’t work for ebooks. Maybe not as series an issue, but it would be good to stay consistent
> ↳ **Claude, 18 Nov:** Built as you describe: a bar of the whole book, a stretch with two ends to drag, and any number of stretches. The test asked for an end only to try one thing, that the start is carried over from where the book was left; both ends in one record always worked. The bar now starts at that place by itself.
- [x] The word of the day shows, and "Show the meaning" opens it. A word from the knowledge base says so
> * R2: I have a word of day that doesn’t have meaning (“No entry was found for this word”). I think this is the special case where there is no more word to be used for word of the day. But providing meaning in advance should be achievable. 

**Read**

- [x] Tap a word, "Make it a phrase", tap a later word of the same sentence. The phrase is highlighted and looked up whole. "Back to the one word" undoes it
> The make it a phase function works but not intuitive enough. I understand the design of assuming the word is the first in the phrase and then the UI ask for the last. This may not always be the case. Also, it would have been much better if the app automatically find the phrase (and offer the general form of it if appropriate, e.g. ‘give somebody something’ as opposed to ‘give Amy this box’)
> ↳ **Claude, 18 Nov:** Three changes. (1) The second tap can be before or after the first. (2) The Mac now looks in the dictionary's own phrases around the word you tap and offers what fits, in its dictionary form ("set store by" for "set great store by"), with no model and no cost. (3) "Explain in this sentence" also names the phrase and its general form ("give someone something"), which covers patterns the dictionary does not list. (2) is tested against a stand-in dictionary only: the real one is first asked on your Mac.
- [x] Capture a phrase. The queue shows it whole
- [x] Tap a name, "Keep … as a character", save. Options, "Characters" lists them
> * Saving the Character asks me for on which page this character is first met. I feel like that this can be deduced from the captured sentence where the Character’s name appears. 
> * After saving the Character, I still have the option to Capture, which leads to the character’s name go into the vocabulary queue – not the intension. 
> * I think it is better to colour code the identified character name with a different colour (mauve). 
> * I actually use blue highlighter for new words as a habit (currently the default seems to be yellow for word capture)
> ↳ **Claude, 18 Nov:** Page: it was being lost (the fault described at the top); it is now filled in from the page of the passage, and from the right page of two. Capture: once kept, the name is unselected. Colour: kept names are mauve in the passage, and tapping one opens the character. Blue: suggested words are now blue, with a choice of five colours in Settings.
- [x] In a character, "Write a note from what I have read of them" (a small Claude call)
> I wrote a note, but there’s nothing to press to make a Claude call. Not sure what happened.
> ↳ **Claude, 18 Nov:** The button was a plain line under the note box, which the keyboard covers once you start typing. I cannot tell from here whether that is what happened. It is now a bordered button above the box, "Ask Claude to write the note". Tell me if it is still not there. 
- [x] Characters, "Set the book's chapters": type three chapters with their pages and save. "Find" says which chapter a page is in. The people are listed under their chapters
> I took a photo of the contents page, the results was not correct but there’s no option for a second read by Claude or Siri
> ↳ **Claude, 18 Nov:** Added: "Send the photograph for a second attempt" appears once a contents page has been photographed. Claude's chapters take the place of the ones the phone found.
- [x] Tie one character to another ("son of")
- [x] Settings: change "A new day starts at", and change it back
- [x] Settings: turn on "Follow the fold". Try the phone open sideways, open upright, and half open. Turn it off again if a pane misbehaves

## 4. With the camera and a paper book (about 30 minutes)

- [x] "Add a book from its cover", "Scan the cover". The title and author are proposed. With the barcode in view, the book's sections are filled in too
> * I scan the cover of “The Thinking Machine: Jensen huang, NVIDIA, and the World’s Most Coveted Microchip, by Stephen Witt” but none of the candidates was the correct book and there’s no way to let the app know this, even though it ask the question “is it one of these”. We need to improved the search. And it would be help to add a second option for scanning the barcode which corresponds to the ISBN, or a third to manually input. 
> * I noticed that under the scan the cover option, it is mentioned that we can scan the back cover for the barcode. I tried and it still didn’t work.
> ↳ **Claude, 18 Nov:** I asked Open Library myself. It files the book as "Thinking Machine", so the title and author as printed find nothing, and the title alone finds other books of that name: those were your candidates. The search now also tries free text, which finds it, and compares titles without "The" and subtitles. A book that is only near is listed as such and no longer overwrites what was read; "None of these" is a row. Added "Scan the barcode" (live), an ISBN field, and "Look this title up". Why the back cover failed I cannot tell: the reply now says which number was read, or that none was seen. 

- [x] Read, "From paper", a book, "Photograph pages": one page. Check the page number, the text, and the running head left out. "Keep the page"
- [x] An open book in one photograph: it should come as a left page, then a right page
> * There is no way to add a book in the Read tab, it seesm I’m only allowed to choose a book from the dropdown menu for books that are already in the collection. 
> * I scanned an open book’s page 2 and 3 together. Two issues, 1. it didn’t recognise the page number 2 so I need to fill in “Left-hand page”. 2. It only transcribe the left page. An ideal behaviour would for the scanner to know there are two pages and automatically identify the correct page numbers and transcribe both. 
> * It reminds me to add a source. I think it would be more efficient to assume I was reading the most recent book, and simply confirm with me if it’s from this book, then, if yes, directly capture instead of needing me to press capture again. 
> * After another attemp, I seem to understand that the two page scan is a two-step process where I need to confirm the first (left) page before the UI shows me the right. This is not clear. I believe, an icon showing left and right along with both the identified page number (or blank to fill out) would be more intuitive. Also, since I forgot to put in the page number for the left page (6 in this case), after both pages were ‘kept” there is no way to add page number 6 to the “no page number” page as far as I can tell.
> ↳ **Claude, 18 Nov:** Add a book: the Book menu now ends with "Add a book" wherever a book is chosen. Two pages: shown together, left and right, each with its number; a number not read is worked out from the other page (2 from 3) and marked; one tap keeps both. Source: fixed (see the top); for a passage with no source the question is now "Is this from …?", and "Yes" captures at once. A kept page's number can be changed from the list of scanned pages. 

- [x] "Send the photograph for a second attempt" on any page. This sends the photograph to Claude and costs a little
> * I used the send to claude function and the return was better – left page number was identified and both pages were transcribed. I don’t think it understand that the new word is on the second (right) page. 
> * Sending the photograph for a second attemp would bring up a warning message bubble, but the bubble outlet was pointing to the wrong place, instead of the “Sending the photograph for a second attemp” where you would expect
> ↳ **Claude, 18 Nov:** Claude's reading of an open book now comes back as two pages, and each paragraph of the passage keeps its page, so a word from the right-hand page is captured with that page. The question is now attached to its button; the same was done for five other questions in the app.
- [x] "Keep it and read it now": the page opens on the Read tab with its words tappable
- [x] "Capture from a note of pages and words": type a page number and a word from that page, then "Find the words on their pages", then capture
> * This worked. However, the word went straight into the queue silently, while my right half of the screen was in Words, so I didn’t see the captured word initially. I went to “Queue” and only then saw the word at the top. This experience can be improved by automatically changing to “Queue” and have the newest captured word/words blink/glow a little as a visual cue.
> ↳ **Claude, 18 Nov:** Done: the other pane turns to Queue and the new captures pulse for six seconds. The same after ticks from a list. 
- [x] The same from "Read it from a photograph of your handwriting". This is the test of your own hand
> recognised the words but not the page numbers, which lead to failure of find the word. After manually adding the page numbers, the capture worked.
> ↳ **Claude, 18 Nov:** I cannot make the phone read handwritten numbers better. Instead, a word with no page, or not on the page noted, is now looked for on every scanned page of the book and offered with the page it was found on. It is ticked for you only when just one page has it.        
- [ ] "Take it from the book's note in Bear"
- [x] "Make a list from the scanned pages". Then once more with "Ask Claude to trim the list" on (a Claude call)
- [ ] "Print the list" or "Share as a file". Tick a few boxes on paper, in pen and in pencil
- [ ] "Read the ticks from a photograph". The ticked words should arrive in the queue
- [ ] Chapters, "Photograph the contents page" of a real book

## 5. Ways in (about 15 minutes)

*23 November: the steps are now in "Gofrado: the Shortcuts, set up and tested (23 November 2026)", with a test for each shortcut. Use that note in place of the items below.*

- [ ] Make the three shortcuts described under "Ways in" in the plan
- [ ] Say "Capture a thought in Duo" and "Read a passage in Duo" to Siri
- [ ] Share text from Safari to "Read a passage", and a screenshot to "Read a page or screenshot"

## 6. What writes to real data (last, and one at a time)

- [ ] In the queue, select one capture that has a book as its source. "Record the selected in the knowledge base". Read the preview: the word it is filed under, the page. Then "Record"
- [ ] On the Mac, a backup named `vocabulary.kb.sqlite.bak-pre-duo-` with the date should be beside the knowledge base, and the capture should say "in the knowledge base"
- [ ] In Claude: "finish the reading-capture session for" the book. The card should be built and reach Anki
- [ ] Record one phrase the same way. A phrase taken from the dictionary's offer, or named by Claude, comes with its dictionary form filled in; for any other, type it in the preview
- [ ] With Anki open on the Mac: Today shows what is due. "Review on this phone", three cards. The ratings should show in Anki's own review history

## 7. Still waiting from earlier rounds

- [ ] After midnight, capture to today: it should land in the previous day's note
- [ ] Capture a thought about the morning: it should land under `## Tomorrow carryover`, and be in the new day's note next morning
- [ ] Paste an excerpt copied from Apple Books: the note at its end is removed and the book offered as the source
- [x] An article's title read from a real share link
> The title was correctly read from a Apple News share link. The end of the title was `– The Economist` which was the publisher but this was not picked up by the parser. I needed to manually remove it and type in the publisher blank. I imagine this will happen quite frequently and each link title may be slightly different. However, there should be enough cues form the title or link url that can be used to deduce the publisher of the shared article
- [x] The *Dune* note in Bear: the right shape and tag
> I can see the note for Dune and the other two books that I added during the tests. Currently there are no sync between the app data (characters, new words, chapter information, etc.) and the Bear reading notes. That is fine. However, in the long term, what I would like to achieve is that the data saved in the app can be exported to a well formated note for each book, article, other sources if requested. It doesn’t necessary to be a two way sync, although that would be neat. For now, the nice thing about having the note inside Bear is that we make use of the formating and syncing free of charge. But if we can do everything in app, along with the export option, it would be a much more self-contained reading companion sub-app. 
- [ ] The Today view's schedule grid and time-block highlight, on a real day
- [ ] Restart the Mac once: the service and `tailscale serve` should both come back
- [x] The $100 credit shows under Promotional credits in Console billing
- [x] Commit both repositories

## 8. Afterwards: the bigger screens

- [ ] Tailscale on one iPad Pro, then run the same build on it from Xcode. Enter the Mac's address and the token in Settings (copy on the Mac and paste on the iPad)
- [ ] Go through sections 3 and 4 on the iPad, looking for anything worse than on the Duo
- [ ] For the Mac: Claude asks the watcher for a Mac compile and works through its errors
- [ ] On the Mac: "Scan with a camera on a stand" with the iPhone 14 Pro locked on its stand, then with the CZUR. Note the times shown under each scan
