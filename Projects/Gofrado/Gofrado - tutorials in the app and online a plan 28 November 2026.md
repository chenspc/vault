# Gofrado: tutorials in the app and online, a plan (28 November 2026)
#gofrado/plans

**The chat that reads this note is the lead's: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw**

From the lead's helper, 28 November 2026, 19:07, for Chen's word of 18:47 to 18:52. The evening's index is [[Gofrado - where to start at 23 -00 28 November 2026|Gofrado: where to start at 23:00 (28 November 2026)]].

Your word: "a series of tutorials, both in-app ones for users using features for the first time and online ones that explain things in greater details in the forms of blogpost or tutorial videos/animation." Another helper drafts the User Manual. This plan is for the tutorials only, and it leans on the manual for anything long.

## What this rests on

- [x] **Read today in the app's code** (`Gofrado/`, Views and Model) and in `strings-by-file.txt`: every first-use explanation, every empty page, every permission asked
- [x] **Looked at** the four contact sheets of P-06 (101 screens), at sheet size, and the lead's first note on the interface
- [x] **Read today on Apple's site:** Onboarding, Offering help, Privacy, Writing and Launching in the Human Interface Guidelines; TipKit's pages (`Tips`, `TipGroup`, "Highlighting app features with TipKit"); one Apple forum thread on TipKit in iOS 26. Links at the foot
- [x] **Read today on makers' sites:** prices for Apple Creator Studio, DaVinci Resolve Studio, Remotion, Cloudflare Stream; App Store preview rules; Whisper and Manim licences
- [ ] **Not done:** nothing was built, run or recorded. I have no Mac here, so no command in this plan was tried. Each line that rests on something I could not check says so

**Today the app has no tips at all.** No file imports TipKit. Its teaching is about 8,000 words of grey text on the pages themselves (the lead's count). The first run is one screen, "Connect to your Mac" (`Views/SettingsView.swift:251`). Permissions are already asked at the moment of use: the camera when a cover or page is first photographed (`Views/BookFinder.swift:399`), Photos when that setting is turned on (`Views/PagePhotoView.swift:91`), Health when the Exercise switch is turned on (`Health/ExerciseRing.swift:78`), notifications by a button in the notices' settings (`Views/NoticeSettingsView.swift:72`). That part is already right.

---

# Part A: in the app, for a feature's first use

## A1. The approach

| Piece | What Apple says, and where | What Gofrado does |
|---|---|---|
| **Tips in context (TipKit)** | Onboarding prefers a set of tips, each shown where it applies, to a single onboarding flow. Offering help: tips suit simple features; a feature that needs more than three actions is probably too much for a tip; a tip is one or two sentences; with several tips, set a display frequency, such as once a day. TipKit's page: tips should not appear every time the app is used, and "Don't use tips to guide people through your app". Apple's sample code prefers the inline tip "whenever possible to avoid covering UI elements" | 24 tips (table below). Each shows once a rule says the person is near the feature and has not used it; each retires as soon as the feature is used. One tip at a time on a screen, one new tip a day at most. Inline tips by default, a popover only where nothing under it is needed |
| **Empty pages that teach** | Writing: an empty page gives clear next steps, with a button or link that does them where possible. As empty pages are usually temporary, nothing essential should live only there. | Every empty page gets one line of what to do and one button that does it (A3). The passage page gets "Try a sample passage", which is the whole first lesson |
| **Permissions at the moment of need** | Privacy: ask only when people "actually use an app feature that requires access", and not at launch unless the app cannot work without it. A screen shown before the system's alert has a single button, titled such as Continue or Next, and no way to leave without seeing the alert | Kept as it is. Notifications are offered when the first notice reaches the inbox, by a tip that leads to the notices' settings, where the existing button asks the system. No permission in the first run |
| **A short, optional first run** | Onboarding: if a flow is needed, make it "fast, fun, and optional"; people learn best by doing the task; setup that is not essential waits; a tutorial that was skipped is not shown again at later launches, but stays easy to find | The connection to the Mac is the one thing the app cannot work without, so it stays. Everything else goes: three screens at most, then the sample passage (A4) |
| **What is new after an update** | **Apple's guidelines say nothing about it.** I read Onboarding and Launching today and found no page on it. TipKit's overview says tips point to features that are new, interesting or not yet used | One small sheet, once, after an update that brings something you can see, with at most three items, each with "Show me". It is kept afterwards under Settings, Help. A new feature also gets its own tip, which is the part that teaches. This is my suggestion, not Apple's |

**What tips never do here:** explain a system pattern. Offering help advises against padding help with explanations of how standard controls and patterns work. So "swipe to remove one" (`Views/QueueView.swift:58`, `Views/ChaptersView.swift:236`, `Views/CharactersView.swift:334`) and "pull down to try again" (`Views/DecksPanel.swift:63`, `Views/LibraryView.swift:1119`) simply go, with no tip in their place.

## A2. The tips

Terms: an **event** is something the app reports each time it happens (TipKit's `Tips.Event`, its `sendDonation()`, a rule on `donations.count`). A **parameter** is a piece of state the rule watches (`@Parameter`). A tip **retires** by `invalidate(reason: .actionPerformed)` when the feature is used, by `MaxDisplayCount(n)`, or by its close button. Every tip below also carries `MaxDisplayCount(3)` at most, so none can come back for ever.

Ordered by how much a newcomer needs it. "Replaces" is the explanation on screen today that the tip could take over (the long text then moves to the manual).

| # | Feature | Where (view, control, file) | Shows when (rule) | Retires when | Title (5 words at most) | Message (one sentence) | Action | Replaces today |
|---|---|---|---|---|---|---|---|---|
| 1 | Tapping words | Read, the marked passage, inline above it (`PassageText`, `Views/ReadView.swift:423`) | event `passageMarked` ≥ 1 and event `wordTapped` = 0 | `wordTapped` ≥ 1 | Tap a word | Washed words may be new to you: tap one to see what it means here. | none | `Views/ReadView.swift:546`, `Views/WordPanel.swift:19` |
| 2 | Capture | Words' panel, Capture button (`WordCaptureButtons`, `Views/WordPanel.swift:82`) | parameter `selectedCount` ≥ 1 and event `captured` = 0 | `captured` ≥ 1 | Keep these words | Capture sends the words you tapped to your Mac, where they wait for you to record them. | none | `Views/WordPanel.swift:48` |
| 3 | A passage's source | Words' panel, source row (`SourceRow`, `Views/WordPanel.swift:525`) | `selectedCount` ≥ 1 and parameter `hasSource` = false | a source is chosen once | Say where it is from | Choose the book or article, and every capture from this passage is filed under it. | none | `Views/WordPanel.swift:133` |
| 4 | Answering a card by senses (1 of 3, a `TipGroup` in order) | Card's page, inline under the top bar, never over the card (`Views/CardsReview/TryoutView.swift`, tap at `:722`) | event `sittingStarted` ≥ 1 and event `answerShown` = 0 | `answerShown` ≥ 1 | Tap to see the answer | Tap anywhere on the card to show its senses. | none | `Views/CardsReview/TryoutStart.swift:59` |
| 5 | (2 of 3) | Same place, after 4 | `answerShown` ≥ 1 and event `senseAnswered` = 0 | `senseAnswered` ≥ 3 | Left missed, right known | Tap the left half if you missed the lit sense, the right half if you knew it. | none | `Views/CardsReview/TryoutStart.swift:60`, `Model/CardsTryout.swift:567` |
| 6 | (3 of 3) | Same place, after 5 | `senseAnswered` ≥ 5 and event `undone` = 0 | `undone` ≥ 1, or shown twice | Swipe right to undo | Swipe right to take back the last answer. | none | `Views/CardsReview/TryoutStart.swift:62` |
| 7 | Recording the queue | Captured words, Record button (`Views/QueueView.swift:110`) | event `queueOpened` ≥ 1 and parameter `queueCount` ≥ 1 and event `recorded` = 0 | `recorded` ≥ 1 | Record when ready | Nothing goes into your knowledge base until you record it and approve what will be written. | none | `Views/QueueView.swift:58` |
| 8 | Making cards | Record page after a recording, Make cards (`Views/FinishView.swift:87`) | `recorded` ≥ 1 and event `cardsMade` = 0 | `cardsMade` ≥ 1 | Turn them into cards | Make cards writes an Anki card for each word you recorded. | Make cards | `Views/FinishView.swift:58`, `Views/CardsView.swift:261` |
| 9 | Scanning a paper page | Read, empty passage page, "Photograph a page of a paper book" (`Views/ReadView.swift:390`) | `passageMarked` ≥ 3 and event `pageScanned` = 0 | `pageScanned` ≥ 1 | Reading on paper? | Photograph a page and its words become tappable, like a pasted passage's. | none | `Views/ReadView.swift:392` |
| 10 | Several pages at once | Page scan sheet, shutter (`Views/PageScanView.swift`) | event `scanSheetOpened` ≥ 1 and `pageScanned` = 0 | `pageScanned` ≥ 2 | Take several pages | Photograph as many pages as you like, then check each one before keeping it. | none | `Views/PageScanView.swift:156` |
| 11 | Claude's second look | Record page, Ask Claude (`Views/FinishView.swift:60`) and page scan | parameter `pageInDoubt` = true and event `secondLookAsked` = 0 | `secondLookAsked` ≥ 1 | Let Claude check it | Claude reads the photographs the phone was unsure of; each uses a little API credit. | none | `Views/FinishView.swift:167`, `Views/SettingsView.swift:190` |
| 12 | Choosing where a thought goes | Capture tab, the places (`Views/CaptureView.swift:53`) | event `thoughtSent` ≥ 1 (after the first, so the first visit is clean) and event `placeChosen` = 0 | `placeChosen` ≥ 1 | Choose where it goes | Tap a place to send the thought there, or leave none and Claude chooses. | none | `Views/CaptureView.swift:69` |
| 13 | Logging pages read | Today, reading card, page grid (`Views/HabitsCard.swift:89`) | parameter `bookInProgress` = true and event `pagesLogged` = 0 | `pagesLogged` ≥ 1 | Mark what you read | Tap a first and a last page, or tick a whole chapter. | none | `Views/HabitsCard.swift:273`, `Views/PageRangeView.swift:219` |
| 14 | An e-book's stretch | E-book bar (`Views/EbookBarView.swift`) | event `ebookBarOpened` ≥ 1 and `pagesLogged` = 0 | `pagesLogged` ≥ 1 | Drag to where you stopped | Drag the ends of the bar to where today's reading began and ended. | none | `Views/EbookBarView.swift:61`, `:86`, `Views/HabitsCard.swift:286` |
| 15 | The library's shelves | Read, Library, the drawn bookcase (`Views/Bookcases/LibraryFront.swift`) | parameter `bookcaseCount` ≥ 1 and event `shelfOpened` = 0 | `shelfOpened` ≥ 1 | Open a shelf | Tap a shelf to see its books, or As a list to see them all. | none | `Views/Bookcases/BookcaseView.swift:211` |
| 16 | Photographing a bookcase | Library, Add button (`Views/Bookcases/LibraryFront.swift:626`) | `bookcaseCount` = 0 and event `libraryOpened` ≥ 2 | a bookcase is added, or shown twice | Add your bookcase | Photograph a bookcase whole, then each shelf, and Claude names the books. | none | `Views/Bookcases/BookcaseView.swift:134` |
| 17 | Chapters | A book's page, Chapters row (`Views/ChaptersView.swift`) | `pagesLogged` ≥ 2 and parameter `hasChapters` = false | chapters are set | Set the chapters once | Photograph the contents page and each chapter gets its pages. | none | `Views/ChaptersView.swift:236`, part of `Views/HabitsCard.swift:273` |
| 18 | People in a book | Words' panel, the offer to keep a name (`CharacterOffer`, `Views/WordPanel.swift:164`) | parameter `nameOffered` = true and event `personKept` = 0 | `personKept` ≥ 1, or shown twice | Keep track of people | Keep a name with its sentence and page, to look them up later without spoilers. | none | `Views/CharactersView.swift:92` |
| 19 | A phrase | Words' panel, Make it a phrase (`Views/WordPanel.swift:255`) | `wordTapped` ≥ 10 and event `phraseMade` = 0 | `phraseMade` ≥ 1, or shown twice | Keep a whole phrase | Tap Make it a phrase, then the word at its other end. | none | `Views/WordPanel.swift:233` (the step's prompt stays) |
| 20 | Meaning in this sentence | Words' panel, Explain in this sentence (`Views/WordPanel.swift:486`) | `wordTapped` ≥ 5 and event `explained` = 0 | `explained` ≥ 1, or shown twice | Its sense here | Claude says what the word means in this sentence, not in general. | none | none today: the button has no explanation |
| 21 | Closing out the day | Today, Close out the day (`Views/DayParts.swift:484`) | parameter `isEvening` = true and event `todayOpened` ≥ 3 and event `closedOut` = 0 | `closedOut` ≥ 1 | Close out the day | A few lines on the day count for your Daily review streak. | none | `Views/DayParts.swift:480`, `:519` |
| 22 | How a streak counts | Progress, Streaks, first streak card (`StreakCard`, `Views/StreaksView.swift:182`) | event `progressOpened` ≥ 1 | closed, or shown once | How a day counts | Each streak counts a day by what you did that day, not by opening the app. | Learn more (the post on streaks) | `Views/StreaksView.swift:281`, `:946`, `:976` |
| 23 | Notices | Notices inbox (`Views/NoticesView.swift`) | parameter `inboxCount` ≥ 1 and parameter `notificationsAsked` = false | notifications are allowed or refused | Be told at once | Choose which notices from your Mac sound on this phone, and when. | Choose (opens the notices' settings) | `Views/NoticesView.swift:83`, `:94` |
| 24 | The folding phone | Read, folded, inline above the passage (`ContentView.swift`, Read tab) | parameter `isFolded` = true and `passageMarked` ≥ 2 and event `openedWide` = 0 | `openedWide` ≥ 1 | Open it for both | Opened, the passage and its words stand side by side. | none | none today |

**Notes on the table**

- [ ] **Tip 23 is not a pre-alert screen.** It does not ask for permission itself: it leads to the settings page where the existing button asks. That keeps it clear of Apple's rule that a pre-alert screen has one button and no way out
- [ ] **Tips 4 to 6 are the delicate ones.** On the card's page a tap anywhere answers. The tip must sit in the bar's band, not over the card, and a tap on the tip must not count as an answer. One picture and one sitting before the rest
- [ ] **The words are drafts.** Each follows today's draft word list where I know it ("your Mac", "capture", "record", "notices"). They wait for the agreed word list before they are built (see the order of work)
- [ ] **Twenty-four is the ceiling, not the target.** The first release of tips should be numbers 1 to 8: they carry a newcomer from a passage to a reviewed card

## A3. Empty pages that teach

Each has one line and one button. Today's text is on the left.

| Page (file:line) | Today | Proposed line | Button |
|---|---|---|---|
| Passage, nothing pasted (`Views/ReadView.swift:354`) | "Copy a passage from what you are reading and paste it here. Each word becomes tappable, and the ones that may be new to you are highlighted." | Paste a few lines from what you are reading. | Paste, and **Try a sample passage** (new) |
| Words' panel, nothing tapped (`Views/WordPanel.swift:19`) | "Tap a word in the passage to look it up. ..." | Tap a word in the passage. | none (tip 1 does the rest) |
| Captured words (`Views/QueueView.swift:28`) | "Nothing captured yet. Words you capture from a passage wait here." | Words you capture wait here. | Open a passage |
| Library (`Views/LibraryView.swift:464`, `:590`) | "No books yet. Add one from its cover or its barcode." | Add a book from its cover or its barcode. | Add a book |
| Notices (`Views/NoticesView.swift:81`) | "Nothing yet" and a 40-word line | What your Mac has to tell you comes here. | Choose what is said |
| Visuals (`Views/VisualsView.swift:43`) | "Pages put in the visuals folder on your Mac appear here." | as today | Learn more (manual) |
| Decks (`Views/DecksPanel.swift:60`) | "Open Anki on your Mac, then pull down to read its decks." | Open Anki on your Mac. | Try again |
| Today, no daily note (`Views/TodayView.swift:165`) | "There is no daily note for today." | as today, with what makes one | Try again |
| Badges (`Views/StreaksView.swift:627`) | "None yet. Three days running of any streak earns one." | as today | none |

The sample passage is the best single lesson by Apple's guidance, which holds that people learn best by doing the task themselves. It needs a passage the app may ship: see question 5.

## A4. The first run, screen by screen

Today: one screen, "Connect to your Mac", with the address, the token, Test connection, Test the speed and four grey footers (`Views/SettingsView.swift:36` to `:101`).

- [ ] **Screen 1, Welcome.** The name, one sentence ("Read, tap the words you do not know, and keep them with their sentences."), three lines with symbols: Read, Keep, Review. One button: Continue. A link: How Gofrado works (post 1). Nothing asked
- [ ] **Screen 2, Connect to your Mac.** One line: "Gofrado works with a small helper on your Mac." The address and the token. One button, **Connect**, which saves and tests in one go and says the result in one line, with how to put it right if it fails. A link: Set up the helper (post 2). Test the speed moves to Settings. **Asked here: the address and the token, nothing else**
- [ ] **Screen 3 is the app itself:** the Read tab, with the empty passage page and its Try a sample passage. Tip 1 appears on the sample. No tour
- [ ] **Asked later, each at its moment, as today:** camera (first photograph), Photos (its setting), Health (its setting), notifications (tip 23, then the button)
- [ ] **Not in the first run:** the day's start hour, highlighter colour, fold setting, backups, Claude's second look. Each has a sensible default

If the release will have a pairing code shown by the Mac (question 6), screen 2 becomes "Scan the code on your Mac" and the typing goes under "Enter by hand".

## A5. Testing tips in the workshop

**TipKit's switches** (read today on Apple's `Tips` page): `Tips.showAllTipsForTesting()`, `Tips.showTipsForTesting([...])`, `Tips.hideAllTipsForTesting()`, `Tips.hideTipsForTesting([...])`, `Tips.resetDatastore()`. Configuration: `Tips.configure([...])` with `.displayFrequency(...)` and `.datastoreLocation(...)`.

- [ ] **Picture runs hide every tip by default.** In `ScreenShow.prepare` (`Debug/ScreenShow.swift`), call `Tips.hideAllTipsForTesting()` unless asked otherwise. The 101 pictures then stay as they are, and B-80's "same code, same pictures" check stays green
- [ ] **A new variable, `GOFRADO_SCREENS_TIPS`:** `none` (the default), `all`, or a list of tip names. With names, `Tips.showTipsForTesting` shows only those
- [ ] **The run's tips keep their state apart** from any real use: `datastoreLocation` set to a folder inside the run's own output, and `resetDatastore()` at each launch
- [ ] **One screen in the list for each tip**, named `tip-<name>` (for example `tip-tap-a-word`), so the contact sheet shows every tip in its place
- [ ] **Checks among the app's own checks (no simulator):** every tip's title has at most five words; every message is one sentence; every word is on the word list once it exists; every tip has a retiring rule and `MaxDisplayCount` of 3 or less; no screen holds two tips outside one `TipGroup`
- [ ] **Rules tested by a UI test (P-10's way, if it works on the Duo):** with real rules on, open the Read tab five times and switch tabs ten times; count the tips seen. More than one on a screen, or one seen again after it was used, fails
- [ ] **The cover screen:** P-05 found MobileBuildMCP cannot picture it. Tips there wait on P-10

**What must never happen**

- [ ] **A tip over a control.** Inline tips are the default. A popover only where nothing under it is wanted, never on the card's page, never over the answer buttons, never over the keyboard
- [ ] **Two tips at once.** One `TipGroup` per screen; `displayFrequency(.daily)` for the app, so one new tip a day at most. (`TipGroup` needs iOS 18 or later; Gofrado's code shows no older target.)
- [ ] **A tip on every launch.** Every tip retires on use and has `MaxDisplayCount`. **A known fault to test for:** on an Apple forum (31 October 2025) a developer reported that on iOS 26 a `popoverTip` inside a `TabView` comes back each time its tab is chosen again. Apple's engineer called it a possible regression and offered `MaxDisplayCount(1)` as the way round. I found no word of a fix. Gofrado is a `TabView`, so this is tested before any popover ships
- [ ] **A tip in a picture or a film by accident.** Hidden by default in runs, as above

## A6. The pieces of work, small and in order

- [ ] **A-1. TipKit switched on, nothing shown.** `Tips.configure([.displayFrequency(.daily)])` in `MyApp.init`; picture runs hide all tips; `GOFRADO_SCREENS_TIPS` read. Done when the 101 pictures are unchanged. Small
- [ ] **A-2. The checks on tip wording and rules** (as A5). Small
- [ ] **A-3. Tips 1 to 3 and their events** (passage marked, word tapped, captured), with three `tip-` screens. Small
- [ ] **A-4. Empty pages with their buttons** (A3), except the sample passage. Small
- [ ] **A-5. The sample passage** (after question 5). Small
- [ ] **A-6. Tips 4 to 6 on the card's page,** one picture and one sitting of yours before it merges. Medium
- [ ] **A-7. Tips 7 to 11** (queue, cards, scanning). Small
- [ ] **A-8. The explanations those tips replace leave the pages,** their text handed to the manual. Small, one per tab
- [ ] **A-9. The first run** (A4). Medium
- [ ] **A-10. Tips 12 to 24,** four or five at a time, by tab. Three small pieces
- [ ] **A-11. What is new:** a sheet keyed to the version from B-70's one file, shown once, kept under Settings, Help. Small
- [ ] **A-12. A Help row in Settings:** the manual, the posts, What is new, and "Show tips again" (`resetDatastore`). Small

---

# Part B: online

## B1. A series of posts

Lengths are words of text; pictures are from the picture runs unless they say "real phone". Ordered from the newcomer to the deeper things.

| # | Title | What it teaches | Length | Pictures and film |
|---|---|---|---|---|
| 1 | What Gofrado is for | Reading with a pencil, in an app: tap, keep, review. The three tabs that matter first | 500 | 3 pictures; film A (20 s) |
| 2 | Setting up the helper on your Mac | Install, start, find the address and the token, connect the phone | 1,200 | 6 pictures (Mac and phone), film B (60 s, real phone and Mac) |
| 3 | Your first passage | Paste, tap words, the colours, capture, the source | 700 | 4 pictures; film C (30 s) |
| 4 | Where your words go | The queue, recording, the knowledge base, nothing written without approval | 800 | 3 pictures; animation D (30 s, a diagram) |
| 5 | Reading a paper book | Photographing pages, several at once, checking them, Claude's second look | 900 | 4 pictures; film E (45 s, real phone and a book) |
| 6 | Books, articles and sources | Adding a book from its cover or barcode, articles from a link, choosing a source | 700 | 5 pictures |
| 7 | Your library on drawn shelves | Photographing a bookcase and its shelves, opening a shelf, the list | 900 | 4 pictures; film F (40 s) |
| 8 | Logging what you read | Pages, chapters from the contents page, the e-book bar | 700 | 4 pictures; film G (20 s) |
| 9 | The Today page | The daily note, the timetable, ticking blocks, closing out the day | 700 | 4 pictures |
| 10 | From words to Anki cards | Make cards, what a card holds, where it goes | 800 | 4 pictures |
| 11 | A sitting of cards by senses | Tap, left missed, right known, the four buttons, undo, the three ways to answer | 1,000 | 5 pictures; film H (60 s) |
| 12 | Notices from your Mac | The inbox, said at once or in digests, quiet hours, test | 700 | 4 pictures |
| 13 | Gofrado on the folding phone | What changes folded and opened, and what stays the same | 500 | 4 pictures (both screens); film I (20 s, real phone) |
| 14 | How cards by senses sit beside Anki | Each sense answered by itself; the card's answer to Anki is the worst of its senses, sent once the next card is answered; the try-out kept on your Mac; the phone's own FSRS when the Mac is away | 1,500 | 3 pictures; animation J (45 s) |
| 15 | How a streak is counted | When a day starts, what counts for each streak (blocks, pages, pieces read, the Exercise ring), ticks by hand, badges | 1,200 | 3 pictures; animation K (40 s) |

Facts for posts 14 and 15 come from the code and must be checked by you: `Model/CardsSitting.swift:328` ("each card's answer is the worst of its senses, and goes once the card after it is answered, or when you stop"), `Views/CardsReview/TryoutStart.swift:68`, `Model/Fsrs.swift:3`, `Views/SettingsView.swift:120`, `Views/StreaksView.swift:281`, `:587`, `:946`.

## B2. Films and animation

Only what needs movement to be understood. Everything else is a picture.

| Film | What moves | Length | Made from | Voice | Captions |
|---|---|---|---|---|---|
| A | A passage pasted, words washed, three tapped, captured | 20 s | simulator | none | yes, burnt in, one line per step |
| B | The helper set up on the Mac, then the phone connects | 60 s | Mac screen and real phone | optional (yours) | yes, as a separate file |
| C | Tapping words in a passage, a phrase made, the source chosen | 30 s | simulator | none | yes |
| D | A word's way: passage, queue, record, knowledge base, card | 30 s | animation from code | none | labels in the drawing |
| E | A page photographed, read, checked, kept | 45 s | real phone and a made-up book page | none | yes |
| F | A shelf: the bookcase drawn, a shelf opened, a book named | 40 s | simulator | none | yes |
| G | The e-book bar dragged; a chapter ticked | 20 s | simulator | none | yes |
| H | A sitting of cards: tap, left, right, undo, the next card | 60 s | simulator (cover screen if P-10 allows) | none | yes |
| I | Folding and opening: the Read tab going from one pane to two | 20 s | **real phone only**: the simulator cannot fold | none | yes |
| J | Senses lit one by one, the worst going to Anki | 45 s | animation from code | optional | yes |
| K | A month's grid filling, a day turning at its hour | 40 s | animation from code | none | yes |

**Rules for all films:** silent by default and readable without sound; captions always; no film longer than a minute; the made-up fixtures only (Piranesi, Dune and the like from the picture runs); the Today page's markets and weather cards turned off in any film or picture made for the public. App Store previews, if wanted, are 15 to 30 seconds, up to three per device size and language.

## B3. Tools

Prices as read on 28 November 2026, on the page linked.

| Job | Tool | Cost | How sure |
|---|---|---|---|
| **Recording the simulator** | `xcrun simctl io booted recordVideo --codec=h264 film.mov`, stopped with Control-C. Options read: `--codec` (h264 or hevc), `--display` (internal or external), `--mask`, `--force` | free | **Options read on a 2019 write-up, not on Apple's page; not run.** Whether `--display` reaches the Duo's cover screen is unknown: a probe |
| **Recording a real phone** | Control Centre's Screen Recording (saved to Photos; microphone optional) | free | Verified on Apple's support page |
| | QuickTime Player on the Mac, phone on a cable | free | Apple's guide says the iPhone's screen can be captured; I did not read the steps |
| **Driving the app for a film** | The workshop's picture run (`Checks/screens.sh`, `ScreenShow`) with a timeline of states, recorded by `simctl` | free | My proposal; not built |
| **Cutting** | iMovie | free | Not checked today |
| | DaVinci Resolve 21 | free; Studio £225 before VAT | Verified on Blackmagic's page |
| | Final Cut Pro, within Apple Creator Studio | £12.99 a month or £129 a year; a one-off purchase is still sold, price not shown | Verified on Apple's page; one-off price not verified |
| **Captions** | Whisper (open source, MIT licence) on the Mac, to make the text; then a `.vtt` or `.srt` file | free | Licence verified. That it writes subtitle files was **not** on the page I read |
| | Automatic subtitles in DaVinci Resolve | Studio only, by one university's guide | **Undated page; not verified for version 21** |
| **Animation from code** | **First choice: SwiftUI itself.** The app's own views, driven through states by a script in the debug build, recorded from the simulator. An LLM writes Swift; you check it against the real app | free | My proposal. Best because it is the real interface and changes with it |
| | Remotion (React, renders to MP4) | free for a person or a team of up to 3; otherwise from $25 a seat a month | Verified on Remotion's page |
| | Manim (Python, scenes to video) | free, MIT licence | Licence verified; latest release not shown |
| | Motion Canvas (TypeScript) | free, MIT | A move to GPL was "postponed indefinitely" in April 2024; whether it is still kept up I could not tell |
| **Hosting** | Your own site, MP4 files beside the posts | the site's cost | Simplest; no tracking |
| | Cloudflare Stream | $5 a month per 1,000 minutes stored; $1 per 1,000 minutes watched | Verified on Cloudflare's page |
| | YouTube | free | Not checked today |
| | App Store previews | free with the listing | Verified: 15 to 30 s, 500 MB, three per size and language |

**My suggestion:** SwiftUI timelines recorded with `simctl` for films A, C, F, G, H; SwiftUI or Remotion for D, J, K (SwiftUI first, as it needs nothing new); the real phone for B, E, I; DaVinci Resolve (free) or iMovie to join and caption; your own site for hosting, a YouTube copy only if you want to be found there.

## B4. One tutorial from idea to published (post 3, "Your first passage")

Roles: **Chen** decides and approves; **lead** writes the brief and reviews; **builder** is a builder session in the workshop.

- [ ] **Idea and outline** (lead): what it teaches, the pictures and the film, the manual's page it links to. Chen approves in one line
- [ ] **Brief** (lead): the screens by name from `ScreenShow`, the film's timeline, the fixture passage, the words to use (word list)
- [ ] **Pictures** (builder): the screens added to a list of their own, `Checks/posts/03.list`, taken by the picture run; a contact sheet for the lead
- [ ] **Film's timeline** (builder): a small file `Checks/films/c-first-passage.json` of states and seconds, played by the debug build and recorded by `simctl recordVideo`
- [ ] **Text** (builder drafts, lead edits): 700 words, every term from the word list, every claim checked against the code
- [ ] **Captions** (builder): one line per step, as a `.vtt` beside the film, burnt in for the short ones
- [ ] **Review** (lead): text against the app, pictures against the brief, film watched through
- [ ] **Your look** (Chen): read it and watch the film on the phone; one round of changes
- [ ] **Publish** (Chen, or the builder if given the means): the post, its pictures and film on the site; the in-app Help row and tip 1's link point to it
- [ ] **Record it** (builder): the post's manifest (`Checks/posts/03.json`): which screens and films it uses, at which app version

**When the app changes:** the picture run already makes every screen by script, and B-80 compares two runs pixel by pixel. Build on that:

- [ ] Each post's manifest lists its screens and films
- [ ] After each release, a run of all posts' lists; B-80's comparison names the pictures that changed; a small script names the posts that use them
- [ ] Changed pictures are taken again by the same command; changed films are recorded again from the same timeline file; the lead reads the list and the text for words that no longer hold
- [ ] Real-phone films (B, E, I) are the only ones made by hand, so keep them few and short

## B5. Order of work across A and B

Sizes: S is one builder piece, M is two or three, L is more.

| Step | Work | Size | Can start now? |
|---|---|---|---|
| 1 | A-1, A-2: TipKit on, nothing shown; checks | S | **Yes**: no wording in it |
| 2 | Probe: `simctl recordVideo` on the Duo simulator, both displays; one timeline played by the debug build | S | **Yes** |
| 3 | Posts' outlines and the manual's links agreed with the manual's helper | S | Yes |
| 4 | Word list agreed (the lead's clean-up) | | **Wait**: tips and posts use it |
| 5 | A-3 to A-5: first tips, empty pages, sample passage | S each | After 4 |
| 6 | Model screen cleaned (the lead's step 6), then the card's page | M | Lead's plan |
| 7 | A-6, A-7, A-8: card tips, queue and scanning tips, footers out | M | After 6 for the card's page |
| 8 | A-9: the first run | M | After the release decisions (questions 1, 6) |
| 9 | Posts 1, 3, 4 and films A, C, D | M | After 4 and the cleaned screens they show |
| 10 | A-10 to A-12: the rest of the tips, What is new, Help | M | After 7 |
| 11 | Posts 5 to 13 and their films | L | Each after its screens are cleaned |
| 12 | Posts 14, 15 and animations J, K | M | Any time after 4: they show ideas more than screens |
| 13 | Post 2 (the helper's set-up) and film B | M | **Wait** for how the public will install the helper |

**What should wait for the clean-up:** every tip's words (step 4), every picture and film of a screen that is still to be cleaned, and the first run. **What need not wait:** TipKit's plumbing, the picture and film hooks, the outlines, and the two deep posts.

## B6. Questions for you

1. **Who are the tutorials for, and from when?** You alone now, or newcomers at a public release? **Asked once: answer it in [[Gofrado - the interface a first review and a way of working 28 November 2026|Gofrado: the interface, a first review and a way of working (28 November 2026)]], question 4, and leave this one empty.**
   Your answer:
   My suggestion: write for the newcomer now (as the lead suggested for the words), publish nothing until the release.

2. **Where do they live?** Your own site, YouTube, or both? **Goes with question 1 of [[Gofrado - the User Manual a first draft 28 November 2026|Gofrado: the User Manual, a first draft (28 November 2026)]] (where the manual lives) and the plans in [[Gofrado - a website and a community plans to choose from 28 November 2026|Gofrado: a website and a community, plans to choose from (28 November 2026)]].**
   Your answer:
   My suggestion: your own site, plain MP4 and captions; a YouTube copy later if you want to be found there.

3. **A voice in the films?** Yours, none, or a made voice?
   Your answer:
   My suggestion: none, with captions; your voice only for the set-up film (B), where a person helps.

4. **Tips seen on one device, gone on all?** TipKit can share their state through iCloud (`cloudKitContainer`), which needs an iCloud container for the app.
   Your answer:
   My suggestion: not at first; add it when the iPad is used daily.

5. **The sample passage.** May the app ship a short passage from a public-domain book (for example, a paragraph of Dickens)? Anything not in the public domain is a question for a lawyer.
   Your answer:
   My suggestion: yes, a public-domain paragraph with four or five rich words, written into the app's fixtures.

6. **Pairing by a code shown on the Mac** instead of typing the address and token? **Goes with question 5 of [[Gofrado - the User Manual a first draft 28 November 2026|Gofrado: the User Manual, a first draft (28 November 2026)]] (how the phone reaches the Mac).**
   Your answer:
   My suggestion: yes before a public release; it shortens the first run and post 2 more than anything else. It is a piece for the service as well as the app.

7. **May the long grey explanations leave the pages as each tip arrives?** (The lead's question 3, asked again because the tips depend on it.) **Asked once: answer it in [[Gofrado - the interface a first review and a way of working 28 November 2026|Gofrado: the interface, a first review and a way of working (28 November 2026)]], question 3, and leave this one empty.**
   Your answer:
   My suggestion: yes; the text goes to the manual, nothing is lost.

8. **Tips on the Mac app too?**
   Your answer:
   My suggestion: no for now; the Mac app is mostly the camera's lending window.

9. **A What is new sheet after updates, or tips alone?**
   Your answer:
   My suggestion: the sheet only for releases with something you can see, at most three lines; tips for the rest.

## What I could not verify today

- [ ] Any command run: no Mac here. `simctl recordVideo` options come from a 2019 write-up
- [ ] Whether TipKit changed in iOS 27: Apple's TipKit pages show nothing marked new, and I found no TipKit session at WWDC 2026. Not proof that nothing changed
- [ ] Whether the iOS 26 popover fault is fixed
- [ ] Whisper's subtitle output, DaVinci Resolve 21's automatic subtitles, iMovie, YouTube terms, Final Cut Pro's one-off price
- [ ] Motion Canvas's upkeep; Manim's latest release
- [ ] Small print on the contact sheets, which I cannot read at that size

## Sources

- Apple, Human Interface Guidelines, Onboarding: https://developer.apple.com/design/human-interface-guidelines/onboarding
- Apple, Human Interface Guidelines, Offering help: https://developer.apple.com/design/human-interface-guidelines/offering-help
- Apple, Human Interface Guidelines, Privacy (Requesting permission): https://developer.apple.com/design/human-interface-guidelines/privacy
- Apple, Human Interface Guidelines, Writing: https://developer.apple.com/design/human-interface-guidelines/writing
- Apple, Human Interface Guidelines, Launching: https://developer.apple.com/design/human-interface-guidelines/launching
- Apple, TipKit: https://developer.apple.com/documentation/tipkit
- Apple, TipKit, `Tips` (testing switches): https://developer.apple.com/documentation/tipkit/tips
- Apple, TipKit, `TipGroup`: https://developer.apple.com/documentation/tipkit/tipgroup
- Apple, Highlighting app features with TipKit: https://developer.apple.com/documentation/tipkit/highlightingappfeatureswithtipkit
- Apple Developer Forums, "TipKit popoverTip repeatedly showing when switching tabs on iOS 26": https://developer.apple.com/forums/thread/805796
- Apple, App preview specifications: https://developer.apple.com/help/app-store-connect/reference/app-information/app-preview-specifications
- Apple Support, Record the screen on your iPhone: https://support.apple.com/en-gb/ht207935
- Apple Support, QuickTime Player User Guide: https://support.apple.com/guide/quicktime-player/qtp1530a1918/mac
- Apple, Apple Creator Studio (UK prices): https://www.apple.com/uk/apple-creator-studio
- Sarun W., "Take a screenshot and record a video in iOS Simulator" (2019): https://sarunw.com/posts/take-screenshot-and-record-video-in-ios-simulator/
- Blackmagic Design, DaVinci Resolve Studio (UK): https://www.blackmagicdesign.com/uk/products/davinciresolve/studio
- University of Texas, DaVinci Resolve Studio auto captions: https://cloud.wikis.utexas.edu/wiki/spaces/comm/pages/33425449/DaVinci+Resolve+Studio+Only+-+Auto+Caption+and+Subtitle+Workflow
- OpenAI, Whisper: https://github.com/openai/whisper
- Remotion, pricing: https://www.remotion.dev/docs/license/pricing
- Manim Community: https://github.com/ManimCommunity/manim
- Motion Canvas, licence discussion: https://github.com/orgs/motion-canvas/discussions/1015
- Cloudflare Stream, pricing: https://developers.cloudflare.com/stream/pricing
