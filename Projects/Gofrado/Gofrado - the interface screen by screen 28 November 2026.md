# Gofrado: the interface, screen by screen (28 November 2026)
#gofrado/interface

**The chat that reads this note is the lead's: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw**

From the lead's helper, 28 November 2026, 19:07, for Chen's word of 18:47 to 18:52. The evening's index is [[Gofrado - where to start at 23 -00 28 November 2026|Gofrado: where to start at 23:00 (28 November 2026)]].

This is the audit the lead's first note ("Gofrado: the interface, a first review and a way of working") calls for in step 5: every family of screens read against Apple's guidance and the ten draft rules. Nothing in the app was changed. The same text is in `/home/claude/work/ui/out/screens.md`.

## What this rests on

- [x] **Read today, Apple's own pages, in full:** "Designing for iPhone Duo" (new on 9 September 2026), "Color", "Typography" (its size table), "Designing for iOS". They fetched as text, so what I say Apple says comes from the page itself; the one quotation kept from each page is exact
- [x] **Read in the code:** ContentView and every view that presents a sheet, a full screen, a pushed page or a toolbar; the sitting (TryoutView) in detail
- [x] **Measured by script:** `/home/claude/work/ui/out/measure.sh` and its output `measure.txt`, plus two short Python counts kept in the same file. Debug/ is left out of every count
- [x] **Quotations checked:** `/home/claude/work/ui/out/quotecheck.py` finds at most one direct quotation from each Apple page, each under 15 words, and no run of 12 or more words copied from a page
- [x] **Looked at:** the four contact sheets of 101 screens, R-18 (the sitting folded, light and dark) and B-71 (sheets folded, larger)
- [ ] **Not done, because I cannot:** run the app, hold the phone, try VoiceOver, or set a larger text size. Every finding about larger text or the fold is read from the code, not seen
- [ ] **Not verified today:** anything about SwiftUI's `Button(role: .close)` and `.confirm` (marked where used); Apple's "Writing", "Onboarding" and "Sheets" pages (I rely on the lead's summary for those)

## The 15 changes worth most, in order

Each is one piece of work for a builder. "Done when" says what would show it.

- [ ] **1. The day's sitting one tap from where the day starts.** Today it is Progress, then the Decks switch, then a scroll to the Vocabulary deck, then a row, then Begin (`CardsSittingStart.swift:3`, reached only from `DecksPanel`). Put the same row at the top of Today, beside Anki's card, and at the top of Decks. *Done when:* from opening the app to the first card is two taps; a picture of Today with the row
- [ ] **2. Sheets' Cancel, Done and Save as system items with a symbol.** 49 toolbar items are words only: Cancel 17, Done 14, Save 13, five others (measured). Folded, Apple says buttons labelled with words stay in a horizontal bar instead of moving to the side (B-71 shows "Cancel  Source  Done" across every folded sheet). Use `Label("Done", systemImage: "checkmark")` and `Label("Cancel", systemImage: "xmark")` in the same placements, or the system's close and confirm roles (not verified today). *Done when:* the count of text-only toolbar buttons falls from 49 to the few that have no symbol, and a folded sheet's picture shows its bar at the side
- [ ] **3. ActionLayout's own foot bar replaced by system toolbar items.** Seven screens draw their own bar at the foot when narrow and a 210-point column when wide (`ActionLayout.swift:58`; used by Queue, Finish, Make cards, Chapters, Page scan, Batch note, Scan as you go). On the cover screen the system would put toolbar items in the side rail and give the height back to the page. *Done when:* `ActionLayout(` is used 0 times; pictures of `queue` and `cards` folded with their actions in the rail
- [ ] **4. Taking an answer back without a swipe.** In the sitting, undo is a swipe to the right on the scrolling page (`TryoutView.swift:757`), with no button by default and no accessibility action; "Take back" exists only as an optional top button (`CardsTryout.swift:613`). Make "Take back" a default top button and add `.accessibilityAction(named: "Take back")`. *Done when:* VoiceOver can take an answer back; picture of the top bar
- [ ] **5. One colour for problems, one meaning for each colour.** A problem is red in 65 places and orange in 24; orange also means Hard, a warning, Anki's learning cards, a word "saved on this phone" and flag 2; red also means Again, missed, delete and flag 1 (measured, see the tables). Apple: "Avoid using the same color to mean different things." First piece: one `ProblemText` style (one colour, one symbol) used for every problem line. *Done when:* `foregroundStyle(.orange)` and `foregroundStyle(.red)` next to a problem fall from 89 to 0 outside that style
- [ ] **6. No text below Apple's 11-point minimum.** Seven labels in charts and drawings are set at 8 or 9 points and do not grow with the text size (`TerrainPanel.swift:186`, `VocabularyPanel.swift:165,169,170,235`, `StreaksView.swift:468`, `BookcaseDrawing.swift:353`). Apple's table: iOS default 17 pt, minimum 11 pt. Use `.caption2` and let the chart's height grow. *Done when:* `.system(size:` below 11 is used 0 times
- [ ] **7. The sitting's top bar as a system toolbar.** The cross, the count, the star, the flag and the cog are an HStack of their own (`TryoutView.swift:280`), so the system cannot place them at the side when folded. As toolbar items (close at the top, then the rest, each with a title and a symbol) they follow the Duo's order, in which Apple keeps the top of the side bar for Back or Close. *Done when:* the custom `top` is gone; pictures of the sitting folded and open
- [ ] **8. The ellipsis kept for overflow.** Six menus use it for other things: Read's Options, which holds Settings and Characters (`ReadView.swift:88`), the shelf's menu (`LibraryFront.swift:1033`), a Visual's More (`VisualPage.swift:62`), a paper sheet's More (`SheetView.swift:126`), the day's reading card (`DayReadingCard.swift:40`), and each timetable row (`DayParts.swift:234`, which also has no label). Apple asks that the ellipsis be kept for the overflow menu, and that other menus have a symbol of their own. *Done when:* `"ellipsis` appears 0 times for a menu that is not the system's overflow
- [ ] **9. The answer buttons placed by the system: a trial.** The four answers stand in the rail at a measured top (184, movable with Higher and Lower), drawn into the trailing safe area with `ignoresSafeArea` (`TryoutView.swift:137 to 160`, `:600`). Apple: "In general, don't override the default bar placement." This is the lead's question 2. *Done when:* one picture folded and one sitting by Chen; if kept, nothing changes
- [ ] **10. The opened Read tab in a system container.** The two halves are our own HStack, divided by our own sums from the screen's width (`ContentView.swift:201`, `PaneSplit`), with the rail's 84-point inset taken away on every page by hand (`wholeInHalf()`, B-28). The other way, `ArrangementView`, is off by default and holds a NavigationStack in each half; Apple says navigation containers belong around an arrangement view, not inside it. Try `NavigationSplitView`, which Apple says adjusts its columns' width and margins to the fold by itself. *Done when:* the "Follow the fold" and "Show the halves' measures" settings can go; pictures open flat and half folded
- [ ] **11. The Library's search as the system's.** The front has its own search field that slides with the page (`LibraryView.swift:1313 to 1343`, "drawn as the system's"); every other page uses `.searchable`. *Done when:* `LibrarySearchField` is used 0 times; picture of the front with the keyboard up
- [ ] **12. Fixed widths round text made flexible.** The timetable's time column is 82 points of `.caption` (`DayParts.swift:212`), the page field 64 (`ChaptersView.swift:218`), the scan status 120 (`ScanAsYouGoView.swift:335`), the shelf strip 84 (`BookcaseScanView.swift:537`). At the largest text sizes these will cut or wrap. Apple advises against fixed widths. *Done when:* pictures of Today, Chapters and Scan as you go at the largest accessibility text size show nothing cut
- [ ] **13. Labels on the last four symbol-only buttons.** 44 buttons show only a symbol; 40 have a label. Missing: the timetable row's menu (`DayParts.swift:234`), the e-book's minus and plus (`EbookBarView.swift:277, 285`), Finish's choice circle (`FinishView.swift:176`). *Done when:* the count is 0 (the script prints it)
- [ ] **14. Every empty page and error says what to do next.** 15 `ContentUnavailableView`s; several only state the problem, for example "Can't load today" with the error's text (`TodayView.swift:29, 172`). Give each an action: Try again, or Open Settings. *Done when:* each of the 15 has an actions block or a line saying what to do
- [ ] **15. Settings and Notices from every tab.** Settings is a gear on Capture, Library and Progress, inside Read's Options menu, and absent from Today and Visuals. Notices are reached only from Today's bell or a notification. The same two items, with titles, on every tab's first page. *Done when:* 5 of 5 tab pages have both; a picture of each

## A map of the app

### The top-level places

Five tabs, the same folded and open (`ContentView.swift:44 to 93`), placed by the system: in the side rail folded (seen on every cover-screen picture), across the foot open in portrait.

| Tab | First page | Its own bar | What it leads to (P = pushed, S = sheet, F = full screen) |
|---|---|---|---|
| Capture | `CaptureView`: a field and chips for where it goes | Settings (gear) | Settings (S) |
| Today | `TodayView`: the day's cards | Notices (bell), Close out the day | Notices (S) then When notices are said (P) then a topic (P); Close out (S); Habits: Mark pages (S or P), Chapters (P), E-book (P), choose a book (S); Day's reading: a piece's line (S), the plan (S) |
| Read | a switch, Passage or Library | Passage: New, Captured words, From paper, Options (Suggest words from, Characters, Settings). Library: Settings | Passage: Captured words (P) then Make cards (S) or Finish (P) then Make cards (P); From paper (P) then Scan station (P), Batch note (P) then Scan as you go (F), a paper sheet's page (P) then camera (F), Page scan (S) then camera (F); Characters (P) then Chapters (P) then camera (F); Source (S) then Book finder (S) then camera or barcode (F). Library: a bookcase (P) then a shelf (P) then a book (P) then E-book, Paper or Characters (P) then Chapters (P); All books (P); Articles and notes (P) then a journal (P); shelf menu sheets (S); scan a bookcase (S) then camera (F) |
| Progress | a switch: Streaks, Decks, Terrain, Words | Settings (gear) | Streaks: edit a streak (S), a day (S). Decks: Try answering by senses (P) then the try-out (F); the counting sitting's row (P) then the sitting (F). Words: the test (S) |
| Visuals | a list of pages | none | a page (P, tab bar hidden) then a linked page (P); a link in Safari (F) |

Across the app: Settings (S) from four places; Notices or Make cards (S) when a notification is tapped; the first run shows Settings as the whole app ("Connect to your Mac").

### How deep each feature is (taps from its tab, not counting scrolls)

| Feature | Path | Depth |
|---|---|---|
| The day's sitting | Progress, Decks switch, row, Begin | 3, plus a scroll, then a full screen |
| Chapters of a book | Read, Library switch, bookcase, shelf, book, Characters, Chapters | 6 |
| Chapters (another way) | Today, Habits card, Chapters | 1 |
| Make cards | Read, Captured words, Make cards | 2 (sheet) or 3 via Finish (pushed) |
| Photograph a page | Read, From paper, scan | 2, or 1 from the empty passage |
| Notification settings | Settings, Notifications; or Today, bell, When notices are said | 2 either way |
| A camera from a source | Read, the source, Find a book, Add from its cover | 3 modals on top of each other |

### Where the map itself is the problem

- [ ] **The thing done daily is the deepest of the daily things.** The sitting lives under Progress, in the second of four switches, below the deck's chart. Slows a user every day
- [ ] **Scanning has eight ways in and no home.** Page scan, Paper, Scan station, Batch note with Scan as you go, a paper sheet's camera, Chapters' camera, Book finder's cover and barcode, Bookcase scan: nine full-screen cameras in all (measured). Each was right for its piece; together a newcomer cannot say where "scan" lives. Slows
- [ ] **One screen presented two ways.** Make cards is a sheet from the queue and a pushed page from Finish; a notification opens it as a sheet. Untidy
- [ ] **Modals three deep.** Source (sheet), then Book finder (sheet), then the camera (full screen). Slows, and each layer has its own Cancel
- [ ] **Two ways to one place.** Notification settings from Settings and from the inbox. Acceptable (both are sheets' second pages), but the two titles differ: "Notifications" and "When notices are said"
- [ ] **Settings is placed unevenly:** a gear on three tabs, inside a menu on a fourth, absent from Today and Visuals. Slows
- [ ] **No place with no way back was found.** Every full screen has a close; the Visuals page hides the tab bar but keeps Back

## Each family of screens

Severity: **stops** (a user cannot go on), **slows** (a user goes on with effort or a wrong guess), **untidy** (looks unfinished). "R" is the lead's draft rule number.

### Today

**Purpose:** see what is on now and next, tick the day's blocks, and leave for the app each thing belongs to.

| What breaks a rule | Where | R | How much | Smallest mend |
|---|---|---|---|---|
| Ten cards in one column when folded: Now, tiles, timetable, lists, day's reading, reading, habits, word of the day, Anki, close out, then any other section | `TodayView.swift:117 to 129`; picture `today` | 1 | slows | Fold the lower cards behind "More of today", or move Habits and Word of the day to Progress |
| Problems in small orange footnotes at the top | `TodayView.swift:85 to 93` | 5, 9 | slows | The one problem style (change 5), with what to do |
| "Can't load today" shows the error and nothing to do | `TodayView.swift:29, 172` | 9 | stops when the Mac is away | A Try again button (change 14) |
| Timetable time in a fixed 82-point column of caption text | `DayParts.swift:212` | 6 | untidy at larger text | Let it size to its text (change 12) |
| Each row's menu is a bare ellipsis, with no label | `DayParts.swift:234` | 3 | slows (VoiceOver reads "ellipsis") | A distinct symbol and a label |
| No Settings here, unlike three other tabs | `TodayView.swift:47 to 64` | 3 | slows | Change 15 |

### Reading and capture (Capture, Read's passage, the words pane, Captured words, Finish)

**Purpose:** read a passage and tap the words to keep; or write a thought and send it where it belongs.

| What breaks a rule | Where | R | How much | Smallest mend |
|---|---|---|---|---|
| Options menu under an ellipsis, holding Settings, Characters and a picker | `ReadView.swift:68 to 89` | 3 | slows | Characters as its own item; Settings out (change 15); a distinct symbol |
| Four explanatory lines under the passage, one in orange | `ReadView.swift:547 to 551`; picture `passage` | 2, 5 | untidy | One line; the rest to a tip at first use |
| Queue and Finish draw their own action bar | `QueueView.swift:15`, `FinishView.swift:38` | 3 | slows folded | Change 3 |
| Finish's choice circle has no label | `FinishView.swift:176` | (Apple: accessibility) | stops a VoiceOver user | Change 13 |
| Make cards both a sheet and a pushed page | `QueueView.swift:68`, `FinishView.swift:68` | 1 | untidy | Push it from both |
| Capture's places are chips of our own that wrap | `CaptureView.swift:97 to 120` | 3 | untidy | Keep: the system has no wrapping single choice of this kind. Give each chip `.isSelected` as a trait (check) |
| Good: the words pane's drag is on its handle only, with a tap and an accessibility action | `ReadView.swift:253 to 288` | 7 | | Keep |

### Scanning (From paper, Page scan, Scan station, Batch note, Scan as you go, cameras)

**Purpose:** photograph paper pages and turn them into text and captured words.

| What breaks a rule | Where | R | How much | Smallest mend |
|---|---|---|---|---|
| Eight ways in, nine cameras, no single place called Scan | see the map | 1 | slows | Question 4 for Chen, then one way in |
| Four of these screens use the custom action bar | `PageScanView.swift:106`, `BatchNoteView.swift:63`, `ScanAsYouGoView.swift:347`, `ChaptersView.swift:80` | 3 | slows folded | Change 3 |
| Status text in a fixed 120-point column, "Try again" at caption2 | `ScanAsYouGoView.swift:328 to 335` | 6 | untidy at larger text | Change 12 |
| A fixed 320-point preview height | `ScanStationView.swift:61` | (Apple: fixed sizes) | may crowd the shorter cover screen (not seen) | A share of the height |
| Three words for one thing: photograph, picture, photo | (the lead's count) | 10 | untidy | The word list |
| Good: cameras are full screens with their own close; Scan as you go has Close and Done | `ScanAsYouGoView.swift:121, 129` | | | Keep |

### The library and its shelves (Library front, bookcases, shelves, a book's page, articles)

**Purpose:** find a book or an article, see where it stands, and open its page.

| What breaks a rule | Where | R | How much | Smallest mend |
|---|---|---|---|---|
| Its own search field on the front, unlike every other page | `LibraryView.swift:1313 to 1343` | 3, 4 | untidy, and a second thing to keep up | Change 11 |
| The shelf's menu: an ellipsis at a fixed 24 points, its target moved by hand 3 points down to clear the search field | `LibraryFront.swift:1025 to 1040` | 3, 6 | untidy | A distinct symbol as a toolbar item |
| Drawn spines and labels at 9 to 12 points, fixed | `BookcaseDrawing.swift:353, 398, 405` | 6 | untidy (a drawing, so less serious) | Leave the drawing; give its rows an accessible list beside it (the "As a list" row already does) |
| Chapters six levels down | the map | 1 | slows | A book's page could show Chapters itself rather than under Characters |
| A book's page: long grey paragraphs under each group | pictures `book-*` | 2 | slows | One line each; the rest to Help |
| Good: swipe actions on rows also have a context menu | `ReadingShelvesView.swift:49, 52`; `ArticlesViews.swift:83, 97` | 7 | | Keep |
| Good: open, the front shows its list beside it, one more level, as Mail does | `ContentView.swift:125 to 140` | 8 | | Keep |

### Cards and a sitting (Decks, the start page, the sitting, Done, Make cards)

**Purpose:** answer the day's cards sense by sense and send the answers to Anki.

| What breaks a rule | Where | R | How much | Smallest mend |
|---|---|---|---|---|
| Buried under Progress, Decks | `CardsSittingStart.swift:3` | 1 | slows daily | Change 1 |
| The start page has about six paragraphs before Begin | pictures `cards-start`, `tryout-start`, `tryout-ways` | 2 | slows | One line and Begin; the rest to the manual |
| Top bar is our own HStack | `TryoutView.swift:280 to 300` | 3 | slows folded | Change 7 |
| Answers in the rail at a measured top, movable by Higher and Lower in the cog | `TryoutView.swift:124 to 160, 600`; picture R-18 `folded-tryout-cog` | 3 | untidy, and fragile (the phone and the simulator differed by 16 points, the lead's note) | Change 9 |
| A tap on either half of the scrolling page answers; a swipe right undoes | `TryoutView.swift:754 to 763` | 7 | slows: a tap to stop a fling may count as an answer (not tried on the phone) | Keep the halves (Chen chose them, `CardsTryout.swift:9`) but question 6; change 4 for undo |
| Red is Again, missed, flag 1 and every error; orange is Hard, flag 2 and warnings; green is Good and done; blue is Easy, flag 4 and every link | `TryoutView.swift:369 to 375, 1022 to 1025, 1516 to 1519` | 5 | slows: a flag 1 reads as "missed" | Flags as numbered shapes or Anki's colours only in the flag menu; answer colours only in the sitting |
| Badges carry a shape as well as a colour (cross, mark, tick, star) | `TryoutView.swift:1421 to 1427` | | | Keep: Apple asks not to rely on colour alone |
| Four tinted answer buttons at once | picture R-18 | 5 | untidy | Apple advises against colouring the background of several controls at once. Here the four colours are Anki's and Chen's habit; a question, not a change |

### Streaks and Progress (Streaks, Decks, Terrain, Words)

**Purpose:** see how the habits and the reading and the decks are going.

| What breaks a rule | Where | R | How much | Smallest mend |
|---|---|---|---|---|
| Chart labels at 8 and 9 points | `StreaksView.swift:468`, `TerrainPanel.swift:186`, `VocabularyPanel.swift:165 to 235` | 6 | slows (hard to read) | Change 6 |
| A problem in red here, orange on Today | `StreaksView.swift:43` against `TodayView.swift:87` | 5 | untidy | Change 5 |
| Eleven system colours for streaks, Anki's own five for deck states | `StreaksView.swift` (StreakTint), `DecksPanel.swift:106 to 110` | 5 | untidy | Acceptable if each streak keeps one colour everywhere; decks' "learning" orange clashes with Hard and warnings |
| Title small ("Progress", inline) where Capture, Today and Visuals are large | `StreaksView.swift:110`; pictures | (consistency) | untidy | One title style for tab pages |
| Four switches in one tab, each with its own refresh | `StreaksView.swift:25 to 31, 124 to 135` | 1 | untidy | Fine for now; revisit if the sitting moves out |

### Notices

**Purpose:** read what the Mac has told you and choose what it may tell you.

| What breaks a rule | Where | R | How much | Smallest mend |
|---|---|---|---|---|
| Reached only from Today's bell or a notification | `TodayView.swift:49` | 3 | slows | Change 15 |
| "Done" and "Mark all read" as words in the bar | `NoticesView.swift:59, 64` | 3 | untidy folded | Change 2; Mark all read as a symbol with a title |
| Notices, notifications, digest; "When notices are said" | `NoticesView.swift:47`; the lead's counts | 10 | slows | The word list |
| Good: rows swipe to Read or Unread, a system pattern | `NoticesView.swift:143` | | | Keep |

### Settings

**Purpose:** connect to the Mac, and choose how the app behaves.

| What breaks a rule | Where | R | How much | Smallest mend |
|---|---|---|---|---|
| About two and a half minutes of reading (the lead) | `SettingsView.swift` | 2 | slows | One line per setting, saying what it does when on |
| Two engineering switches for users: "Follow the fold", "Show the halves' measures" | `SettingsView.swift:218, 219` | 1 | untidy, and confusing to a newcomer | Into a Debug section, or gone after change 10 |
| Reached from four places but not from Today or Visuals | the map | 3 | slows | Change 15 |
| Good: first run is Settings with the title "Connect to your Mac" | `SettingsView.swift:251` | 9 | | Keep |

### Visuals, Claude's use, lending a camera

**Purpose:** open visual reading companions; see what Claude has cost; let one device use another's camera.

| What breaks a rule | Where | R | How much | Smallest mend |
|---|---|---|---|---|
| A Visual's More menu uses the ellipsis | `VisualPage.swift:62` | 3 | untidy | Change 8 |
| The tab bar hidden on a Visual's page | `VisualPage.swift:36` | 8 | untidy | Acceptable for a reading page; check folded |
| Claude's use: a table of figures in small type | picture `claude-use` | 6 | untidy | Fine as it is for one reader |
| Good: links open in Safari's own view, full screen, with Safari's Done | `VisualsView.swift:66` | | | Keep |

## Both displays of the iPhone Duo

What the code does, and where it overrides the system.

| Element | Cover screen (folded) | Inner screen (open) | Overrides the system? | Apple's "Designing for iPhone Duo", in my words |
|---|---|---|---|---|
| Tab bar | system `TabView`, in the side rail (seen) | system | no | use the system's side placement for toolbars, tab bars and navigation controls |
| Tab pages' toolbars | system items with symbols go to the rail (seen: Capture's gear) | system | no | as above |
| Sheets' Cancel, Done, Save | words, so they stay across the top (seen, B-71) | across the top | no, but defeats the side bar | few buttons in words: a label with text stays in a horizontal bar, so a symbol is preferred wherever one will do |
| ActionLayout (7 screens) | its own bar at the foot | its own 210-point column beside | yes | toolbar items, placed by the system; no fixed widths |
| The sitting's top bar | its own HStack across the top | the same | yes | the top of the side bar is for Back or Close, then the main action such as Done |
| The sitting's answers | a column drawn into the rail's safe area, top at 184 or as moved | at the foot | yes | leave bar placement to the system (the one quotation is in change 9). The outer camera is a reserved region, which the system allows for by itself when controls are at the side |
| Read tab, open | one pane | our own HStack split by our own sums, the rail's 84-point inset erased on every page; or `ArrangementView` (off by default) with a NavigationStack in each half | yes | prefer split views, which adapt to reserved regions by themselves; navigation containers go around an arrangement view, not inside it |
| Today, open | one column | two columns in an HStack | partly (no reserved region kept) | where the system does not move things itself, use the ReservedRegion API to keep them clear of the fold; `ReservedRegion` is used 0 times |
| Library, open | the front | the front and its list beside | no | show one more level of the hierarchy on the inner display, as Mail does. Matches |
| Own overflow menus | 6 ellipsis menus | same | yes | move the app's own overflow actions into the system's overflow menu, and keep the ellipsis for it |
| Toolbar priority | none set | none set | (not used) | give toolbar items a priority for staying visible; `visibilityPriority` is used 0 times |

**Same functions folded and opened (R8):** from the code, every function folded is there open. Open, Read shows the words beside the passage in place of the "Captured words" button (`ReadView.swift:58`), and the Library offers the queue; that is one more level, as Apple asks. I found no function that exists only on one display.

**What I could not check:** how the system actually compresses the Read tab's four items and its segmented switch in the rail; whether the 84-point inset that B-28 erases is a fault of the phone or the system's intended reserved region; the half-folded pose; the inner camera's region; anything in Split View multitasking.

## What is already good, so the clean-up keeps it

- [x] **System components nearly everywhere:** `TabView` with `Tab`, `NavigationStack`, `Form`, `List`, `.searchable` (all but one page), `confirmationDialog` (23) rather than custom pop-ups, `ContentUnavailableView` (15)
- [x] **Every tab page's own toolbar items carry a title and a symbol** (`Label(..., systemImage:)` 401 times), which is exactly what Apple asks for the rail
- [x] **Text styles, not sizes:** 673 uses of text styles against 20 fixed sizes, and those 20 are in charts, drawings and the sitting's badges
- [x] **Accessibility labels on 40 of 44 symbol-only buttons**, and accessibility elements made for the custom drawings and the pane handle
- [x] **Gestures kept off scrolling pages almost everywhere:** 3 drags in the app; the pane's is on its handle only, the e-book bar's on its own strip. Swipe actions on rows come with a context menu
- [x] **Badges in the sitting use a shape as well as a colour**
- [x] **One more level when open** in the Library and in Read, as Apple's Mail example
- [x] **Full-screen covers only for cameras, the sitting and Safari**, each with a clear close
- [x] **Plain words** and no trade jargon (the lead)
- [x] **Pictures of every screen**, against which each change here can be checked

## Questions for Chen

1. **Where should the day's sitting live?** On Today as a row at the top, or as its own tab (Visuals would then move inside Progress or Today to keep five tabs). **Answered in part, 29 November: yes to Today, by your answer 3 in [[Gofrado - where to start at 23 -00 28 November 2026|Gofrado: where to start at 23:00 (28 November 2026)]]. Today's Anki card opens Review by senses in one tap (piece R-28, being built). A tab of its own stays open here, for after you have used that.**
   Your answer:
   My suggestion: a row at the top of Today, and keep the tabs as they are. It is the smallest change and it puts the daily thing on the daily page.

2. **May "Follow the fold" and "Show the halves' measures" leave Settings?** They are tools for building, not choices for a reader. **Asked once: answer it in [[Gofrado - the words on screen 28 November 2026|Gofrado: the words on screen (28 November 2026)]], question 7, and leave this one empty.**
   Your answer:
   My suggestion: yes, into a Debug section now, and gone once the opened Read tab uses a system container (change 10).

3. **May the sitting's top bar and answers become system toolbar items, for one trial?** It may cost the four colours and the exact place you chose with Higher and Lower. **Asked once: answer it in [[Gofrado - the interface a first review and a way of working 28 November 2026|Gofrado: the interface, a first review and a way of working (28 November 2026)]], question 2, and leave this one empty.**
   Your answer:
   My suggestion: yes, the top bar first (change 7), which costs nothing you chose; the answers as the lead's question 2.

4. **Scanning: one place called Scan?** Today there are eight ways in. One "Scan pages" in Read's bar would lead to one chooser (a page, a batch, a book's cover, a bookcase).
   Your answer:
   My suggestion: yes, but after the word list settles "photograph" or "scan", so the place has one name.

5. **Colours: which keep their meaning?** Anki's answer colours (red, orange, green, blue) are worth keeping in the sitting. Elsewhere, problems would take one colour, and flags would show as numbered flags rather than Anki's colours.
   Your answer:
   My suggestion: answer colours stay, in the sitting only; problems in red with a symbol; warnings in grey with a symbol; flags numbered.

6. **The tap on half the card's page to answer:** it sits on a scrolling page, against draft rule 7. Have you ever had a tap that stopped a fling counted as an answer?
   Your answer:
   My suggestion: keep it, since you chose it, and have a builder test the case on the phone. If it misfires, a tap answers only when the page is at rest.

7. **Today's length:** may Habits and Word of the day move to Progress, so Today folded is the day and nothing else?
   Your answer:
   My suggestion: yes; Habits already have their home in Streaks.

## Measured facts

Counted with `/home/claude/work/ui/out/measure.sh` (output in `measure.txt`) over the app's Swift outside Debug/. Counts are of lines that match, comments included unless said; treat them as sizes, not exact totals.

### Type

| What | Count | Note |
|---|---|---|
| Text styles (`.font(.body)`, `.caption` and the rest) | 673 | the app follows text size almost everywhere |
| `.caption2` | 65 | Apple's smallest style; the lead's draft rule 6 says nothing below footnote |
| `.caption` | 202 | also below footnote |
| `.footnote` | 192 | |
| `.system(size:` fixed | 20 | 7 of them at 8 or 9 points, below Apple's 11-point minimum (listed in change 6); 2 large serif headwords (34 and 40) that do not grow; 5 in the sitting's badges at 14 |
| `@ScaledMetric` | 0 | nothing fixed grows with the text size |
| `dynamicTypeSize` limits | 0 | no screen caps the text size, so the largest sizes are untested |
| `minimumScaleFactor` | 14 | text shrunk to fit; at larger sizes this hides the growth |

### Colour, and what each means

| Colour | Lines | Meanings found |
|---|---|---|
| red | 89 | an error (65 lines near a problem), Again, missed, flag 1; the system also draws 33 `role: .destructive` buttons in red |
| orange | 75 | a problem (24), a warning, Hard, flag 2, a word saved on the phone (`CaptureView.swift:204`), "near but not a match" (`BookFinder.swift:140`), Anki's learning cards (`DecksPanel.swift:107`), the Mac asleep (`DecksPanel.swift:27`) |
| green | 33 | Good, known, a block done, a streak done today, flag 3, a highlight colour |
| blue | 15 | Easy, flag 4, a highlight colour; the accent (blue by default) means "can be tapped" |
| yellow | 4 | the sentence's box in the sitting, a highlight colour, the measures line |
| pink, purple, teal, mint, indigo, cyan, brown | 1 to 7 each | flags 5 to 7, streaks' tints, highlight colours, characters' names (purple) |
| Hand-made colours `Color(red:` | 21 | the bookcase's wood, Anki's deck states, the terrain map, highlighter colours |
| `.secondary` and `.tertiary` | 451 | grey text, mostly explanations |

### Gestures

| Gesture | Where | On a scrolling page? |
|---|---|---|
| `DragGesture` | `ReadView.swift:267` (pane handle) | no, on its handle |
| `DragGesture` | `EbookBarView.swift:235` (the range bar) | on its own strip, not the page |
| `DragGesture` with `simultaneousGesture` | `TryoutView.swift:757` (undo) | **yes**, on the card's ScrollView |
| `onTapGesture` by half | `TryoutView.swift:754` (answer) | **yes**, on the card's ScrollView |
| `onTapGesture` by half | `TryoutView.swift:722` (the strip) | no, a strip of its own |
| `SpatialTapGesture` | `StreaksView.swift:436`, `TerrainPanel.swift:200` | taps on a chart, in a scroll; taps do not compete with scrolling |
| `MagnifyGesture`, double tap | `PagePhotoView.swift:43, 51` | a photo viewer; expected |
| `onLongPressGesture` | none | |
| `swipeActions` | 5, with `contextMenu` beside 3 of them | system pattern |

### Custom controls where the system has one

| Ours | Where | The system's |
|---|---|---|
| ActionLayout foot bar and side column | 7 screens | toolbar items, placed by the system |
| The sitting's top bar | `TryoutView.swift:280` | toolbar |
| The answer column in the rail | `TryoutView.swift:600` | toolbar items (a trial) |
| The Library front's search field | `LibraryView.swift:1343` | `.searchable` |
| Read's two halves when open | `ContentView.swift:201` | `NavigationSplitView` |
| E-book minus and plus beside a percentage | `EbookBarView.swift:272 to 287` | `Stepper` |
| Capture's chips | `CaptureView.swift:97` | none quite like it; keep |
| Drawn bookcases, streak grids, terrain map | various | none; keep, with lists beside |

### Accessibility

| What | Count |
|---|---|
| Buttons whose label is a symbol only | 44 |
| of which have no label nearby | 4 (listed in change 13) |
| `accessibilityLabel` | 77 |
| `accessibilityHint` | 3 |
| `accessibilityAddTraits` | 5 |
| `accessibilityAction` | 1 (the pane handle); none for undo in the sitting |
| `accessibilityElement(` | 12 |

### Containers and presentations

| What | Count |
|---|---|
| `Tab(` | 5 |
| `NavigationStack` | 67 lines |
| `NavigationSplitView` | 0 |
| `ArrangementView` | 2 lines (one use, off by default) |
| `ReservedRegion` | 0 |
| `.toolbar` | 50; `ToolbarItem` 75; `ToolbarItemGroup` 1 |
| Toolbar items that are words only | 49 (Cancel 17, Done 14, Save 13, others 5) |
| placement `.cancellationAction` / `.confirmationAction` | 27 / 29 |
| `visibilityPriority` | 0 |
| `.sheet(` | 62 |
| `.fullScreenCover(` | 12 (9 cameras, 2 sittings, Safari) |
| `.alert(` | 5 |
| `.confirmationDialog(` | 23 |
| `.popover(` | 0 |
| `NavigationLink` | 36; `navigationDestination` 12 |
| `ContentUnavailableView` | 15 in views |
| TipKit | 0 |

### Fixed sizes and offsets that may break at larger text or on the other display

| Where | What | Risk |
|---|---|---|
| `DayParts.swift:212` | time column 82 wide, caption | cuts at larger text |
| `ChaptersView.swift:218` | page field 64 wide | cuts at larger text |
| `ScanAsYouGoView.swift:335` | status column 120 wide | wraps or cuts |
| `ActionLayout.swift:58` | action column 210 wide | fixed width on the inner screen |
| `BookcaseScanView.swift:537` | shelf strip 84 by 26 | drawing; low |
| `ScanStationView.swift:61` | preview 320 high | crowds a short screen |
| `TryoutView.swift:600, 124` | answer column top at 184 or as moved | depends on the screen; the phone and the simulator differed |
| `LibraryFront.swift:1025 to 1040` | menu target moved 3 down, heading 12 down | tuned by hand to one layout |
| `LibraryView.swift:1329` | search band offset by the scroll | tuned by hand |
| `ContentView.swift:201 to 235` | halves divided by our own sums from the screen's width and the window's left edge | the system's fold may differ |
| `.frame(width:` with a number | 45 lines | most are small marks and drawings |
| `.padding(` with a number | 178 lines | normal; noted for the size and spacing file of the lead's step 4 |

## Sources

- Apple, Human Interface Guidelines, "Designing for iPhone Duo", read today: https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo
- Apple, Human Interface Guidelines, "Color", read today: https://developer.apple.com/design/human-interface-guidelines/color
- Apple, Human Interface Guidelines, "Typography", read today (the default and minimum size table): https://developer.apple.com/design/human-interface-guidelines/typography
- Apple, Human Interface Guidelines, "Designing for iOS", read today: https://developer.apple.com/design/human-interface-guidelines/designing-for-ios
- The lead's note, "Gofrado: the interface, a first review and a way of working (28 November 2026)", in Bear
- The script and its output: `/home/claude/work/ui/out/measure.sh`, `/home/claude/work/ui/out/measure.txt`