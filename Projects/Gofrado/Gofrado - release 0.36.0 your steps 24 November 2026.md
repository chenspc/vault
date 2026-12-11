# Gofrado: release 0.36.0, your steps (24 November 2026)
#gofrado/releases

*From the lead chat (Claude Fable 5.2), 24 November, 16:18. The queue ran from 13:31 to 16:15 while you were away: the builder built eight pieces one at a time and I reviewed each before the next began. Nothing is deployed or committed: both are yours, below. The queue is closed, so you are free to commit and deploy. Tick as you go, and write under "Your notes" where something differs.*

## What is in it

| Piece | What it does | Repos | Passed |
|---|---|---|---|
| B-08, fix 1 | The year's map on Streaks and Decks can no longer make a page wider than its screen (what you saw at 13:19 and 13:35) | app | 13:51 |
| B-09 | Two fixtures for the pictures put right. Nothing you use | both | 14:00 |
| B-10 | Push, small things: a tapped notification closes Settings and shows Notices; shorter waits when Apple cannot be reached; truer words; the Terminal test chooses among devices of one name | both | 14:17 |
| B-11 | The picture scripts' own settings say `GOFRADO_…`. Nothing you use | app | 14:31 |
| B-02a | Read → Library takes the whole width on the Duo opened; the captured words are behind a tray at the top left | app | 14:51 |
| B-02b | The Library's three lists stand on the Reading and Finished shelves; a spine never photographed is guessed and has a dotted edge | both | 15:22 |
| B-02c | Bookshelves opens on a line of "Imagined shelves" (Reading, Finished, as two small cases), then one line for each room; a long bookcase name wraps under its case | app | 15:43 |
| B-02d | Colours for a bookcase: Oak, Walnut, Cherry, White, Black, Sage, or a colour of your own; the imagined shelves too | both | 16:15, after one fix |

B-02a to B-02d are your four points of 23 November on the bookshelves and the Read tab.

## What I checked, on the tree as it now stands

| Check | Result |
|---|---|
| Service tests, at 0.36.0 (16:17) | 1,126 passed (541 + 585, two batches) |
| pyflakes | clean |
| App checks | all 1,328 pass |
| Type-check | 64 files |
| Clean builds | iOS 16:12 and Mac 16:13: 0 errors, 0 warnings each |
| Pictures | looked at for every piece that changes a screen, at the cover's size and opened, some in the dark and with long names |
| Each piece | reviewed against a copy of both trees taken after the piece before it, so that each review saw only its own changes |

**Not verified, and it cannot be until you do the steps:** nothing has run on the phone. Every tap, fold and scroll below is untried.

## 1. Test and deploy

- [x] Test:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && pip install -e ".[dev]" && pytest
  ```
  Expect 1,126 passed. No new package.
- [x] Deploy:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ./deploy/install.sh
  ```
  Expect "Version 0.36.0" and its checks passing.

## 2. The app onto the phone

- [x] In Xcode, run Gofrado on the phone, after the deploy. The shelves of B-02b and the colours of B-02d need the new service: against 0.35.0 the app says the Mac is too old for colours

## 3. Must try

**The too-wide page (B-08, fix 1), with the Duo opened:**

- [x] Progress → Decks, then Streaks: nothing cut at the left, nothing under the rail
> Mostly ok now. The only think I can notice is a sliver of column on the leftmost week of “All decks” (see screenshot). But this doesn’t appear every time. It seem to only appear when the inner screen is rotated from portrait to landscape.
> **Lead, 18:55:** passed, with one small fault left. Your screenshot shows it: a sliver before the first whole week, and a wider blank after today than there should be. My reading, **not confirmed**: the blank margin after today is worked out from the map's width, the width changes on rotation, and the map is then left where it was scrolled instead of being brought back to today's end. I tried to reproduce it in the pictures (two runs, 18:53 and 18:54) and could not, so the builder will have to mend it from the code and you will have to try it by rotating. It is the first item of brief B-12. Your screenshot is kept as `duo-reports/2026-11-24-layout-faults/real-duo-open-decks-after-rotation-1816.png`
- [x] With Decks showing, fold the phone shut: the cover screen shows four tabs and four boxes, the page no wider than the screen. Open it again: still right

**Push (B-10):**

- [x] Settings → Notifications → Send a test, stay in Settings, tap the banner when it comes: Settings closes by itself and Notices shows

**The Library (B-02a), with the Duo opened:**

- [x] Read → Library is the whole width. The tray at the top left opens the captured words
> I like the switch. But I find the shifting of the (Passage/Library) capsule when changing between the two mode is distracting. Maybe we could keep them in the same place on the side, not moving to the middle.
> **Lead, 18:55:** agreed, and plain to do: the capsule keeps its place when you change between Passage and Library with the Duo opened. In brief B-12. If the two sides are later swapped (your idea further down), it will sit over the passage's side in both.
- [x] Read → Passage still has its words beside it. Tap two words, go to Library and back: they are still tapped
> Source of this passage, when “choose one of your books”, we should probably rank the book by most recently chosen or read, and then at the top there can be a search window for user to type and have a real-time updated list to pick from. The article option could have the same functionality even though it may be difficult to get all the correct article titles autotmaically, but at least the saved one should be searchable. Maybe we could offer the publication name and data as an option. So people at least know where and when they read it. In the future, if it’s legally ok, we can automatically grab all the titles for a specific date from a journal. But that’s a long shot.
> **Lead, 18:55:** two parts. **Ranking and search** (books by most recently chosen or read, a field at the top that narrows the list as you type, the same for saved articles) change only the picker and can be built. **Publication and date as a source** changes what a capture records as its source, and that goes into the knowledge base through Record, so by our rule it is discussed first: one question on it is in the new note "Gofrado: the Library's front and the Read tab opened (for your answers)". Fetching a paper's titles for a date is noted as a later idea, with the legal question beside it. 

**Your books on the shelves (B-02b):**

- [x] Read → Library: your books stand on the Reading and Finished shelves. None is missing that was in the three lists, unless you marked it "neither"
- [x] A spine never photographed has a dotted edge
- [x] "All books, as lists" is as before
> I would like the “All books, as lists” to adopt the similar style in its UI as when a shelf is displayed as a list where books has a colour rectangle symbol on the left as a visual cue. A few rarnking options (recently read/added/finished, a-z, stars – yes let’s add 1-5 star rating system, ascending/descending) would also be nice.
> **Lead, 18:55:** understood: the rows of "All books, as lists" drawn like a shelf's list, with the coloured rectangle at the left; an order to choose (recently read, added or finished; A to Z; stars), each up or down; and a rating of one to five stars. The stars are new data: I propose they are kept on the Mac beside the Reading and Finished marks, not in the knowledge base. Two small questions in the new note. 

**The lines of shelves (B-02c), cover screen and opened:**

- [x] Read → Bookshelves: "Imagined shelves" first, then your rooms
> I think we can merge all bookshelves to on line, witht the reading shelf and finshed shelf in front of other shelves. At the moment, “Bookshelves” are behind another tap in the Library. Let’s bring them to the front, we can have the zoomed-in Reading shelf open as default. The bookshelves can be book below, clicking on the bookshelf will updated the displayed shelf at the top. Use visual cue (maybe the bookself is slight enlarged or moved slightly up, etc) to show which bookshelf/shelf is selected.
> **Lead, 18:55:** understood as: the Library opens on the shelves themselves. One shelf is shown large at the top, Reading to begin with; below it one line of small cases, Reading and Finished first and then every bookcase; a tap on a case changes the shelf shown above, and the chosen case is lifted or enlarged. This undoes the separate lines of B-02c, which is fine: you have now seen them. It is a real redesign, so I have drawn it in the chat and put five questions in the new note before anything is briefed.
- [x] Tap Reading, then Finished: each opens its wide shelf and "As a list"
- [x] A long bookcase name wraps under its case

**Colours (B-02d):**

- [x] On a bookcase's page, under Rename: give two bookcases different schemes, and one a colour of your own
> Move this block to be above the “phootgraph shelves again/Change…/Photograph…” block
> **Lead, 18:55:** yes. Rename and the colours go above the block of photograph actions. In brief B-12.
- [x] Look at them in the line, opened, and in the dark
> From the UI prospective, I think when the phone is opened in landscape, the shelves are long and tend to be half empty. Maybe we can keep the shelves on the right staying continuous as the coverscreen when open the Duo, but on the left list the books of the selected shelf?
> A similar design choice could be introduced for the Passage tab. If we swap the passage and (Words/Queue), there can be a nice continuous effect, while the left side shows the additional UI
> **Lead, 18:55:** I read this as one rule for the Read tab with the Duo opened: **the right half goes on showing what the cover screen showed, and the left half adds to it.** Library: the shelves on the right, the chosen shelf's books as a list on the left. Passage: the passage on the right, Words and Queue on the left. It also settles the capsule, which then sits over the right half in both. Part of the same redesign; questions in the new note.
- [x] Open Reading or Finished from the imagined line and choose its colours under Colours

Your notes:

> **Lead, 18:55: the must-try list is done and nothing in it blocks the release. Please do the two commits in section 4 now**, before anything new is built, so that the next pieces start from a clean base.

## 4. Commit, once the must-try list is done

- [x] The service:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git add -A && git commit -m "Unmarked books onto the Reading and Finished shelves; a bookcase's colours kept; push: shorter waits and truer words (0.36.0)" -m $'Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw'
  ```
- [x] The app:
  ```
  cd ~/Code/Duo && git add -A && git commit -m "The year's map no wider than its screen; the Library whole width, its lists on the shelves; imagined shelves and a line for each room; colours for a bookcase; a tapped notice closes Settings; fixtures and settings for the pictures" -m $'Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw'
  ```

## 5. Try later

- [ ] B-08: the cover screen from a cold start on Decks; a map scrolled back to the start of the year
- [ ] B-10: a notice that leads to Settings while Notices is open
- [ ] B-10: the Terminal test when two devices share a name: with exactly one that has a token, it takes that one
- [ ] B-02a: fold and unfold on the Library, and inside a bookcase
- [ ] B-02b: the Finished shelf with dozens of books on the cover screen: it scrolls sideways
- [ ] B-02d: a bookcase in Walnut or Black while Claude is reading a shelf: the spinner should be light and clear
- [ ] B-02d: the colour well for a colour of your own. A colour is sent to the Mac only once the well has rested on it for 0.7 s

Your notes:

## Yours to decide

Each is built one way and can be turned round. Write under each.

**1. The two shelves now mean more (B-02b).** Your words were "the first two go to Reading and the last goes to Finished", and that is what is built. So Reading also holds books you added in the app and never marked, and Finished holds every book your knowledge base or records name, read to the end or not. Each says "not marked", and one mark moves it. Keep it so?

Your answer:

**2. The heading "Imagined shelves" (B-02c).** Your word was "imaginary". It is kept in one place and takes a minute to change.

Your answer:

**3. A small case with few books looks nearly empty (B-02c).** A row of a small case is a whole 76 cm shelf, the scale a real bookcase is drawn at, so three or four books take about a tenth of the top shelf. Draw the small cases fuller, at the cost of the two lines no longer agreeing in scale?

Your answer:

**4. More imagined shelves (B-02c, nothing built).** The builder's proposal: years made by the Mac ("Finished in 2026", from the last reading record, else the mark, with a way to correct the year); kinds made by you (a shelf you name, books put on it from a book's page or many at once). Details in `duo-team/reports/B-02c.md`. Build either next?

Your answer:

**5. A bookcase's colours taken from its photograph (B-02d, nothing built).** Two ways are written up in `duo-team/reports/B-02d.md`. The builder suggests measuring them on the Mac, which costs nothing and changes no prompt, and offering "From the photograph" as one more swatch, never chosen for you. Build it?

Your answer:

**6. Where the Queue is reached on the Duo opened (B-02a).** It is a link at the leading end of the Library's top bar. At the trailing end, beside Settings, the system folded both buttons into "⋯", so the builder moved it. Say if you would rather have it elsewhere.

Your answer:

## Things you should know

- **The builder ran `git diff --stat` in the app repo from its VM at 15:00**, against the rule, and said so at the top of its report. I looked at 15:19 and again at 16:17: no lock file in either repo, and both indexes still dated 12:57, your commits. No harm found
- **Two of my pictures of the cover screen were drawn by the Mac instead of the simulator** (15:39 and 16:04), because the iPhone Duo simulator would not answer. The script said so each time, and the run after each was all by the simulator. Worth watching
- One fault was caught in review and mended before it reached you: on Walnut and Cherry, in the light appearance, the spinner of a shelf being read could not be seen
- The opened picture of the notification settings still stops at "Asking your Mac for its rules". It is old, it is the picture and not the app, and it stays on the list of small things

## What was left

- Nothing was stopped. All four pieces you chose at 13:43 ran, and B-02 as four
- Not started, because each needs you: the Passage pane on the cover screen (your answer to the question of 11:03), the dispatcher (whether a notice's own words may pass through Apple), the four layout decisions, and renaming stage 1

## Where the detail is

`_claude/exploration/duo-team/`: the briefs in `briefs/`, the builder's reports in `reports/`, my reviews in `reviews/` (one for each piece, with what was and was not verified), and the queue's own record in `queue.md`. Pictures: `_claude/exploration/duo-reports/2026-11-24-layout-faults/`, `-b09/`, `-b10/`, `-b11/` and `-bookshelves/`.
