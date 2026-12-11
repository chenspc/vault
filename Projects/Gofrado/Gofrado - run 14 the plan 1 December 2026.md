# Gofrado: run 14, the plan (1 December 2026)
#gofrado/workshop

**The chat that wrote this plan is the lead's: https://claude.ai/code/session_01AyWSDbMdy611Yg3YsR3utc**

Written on 1 December 2026 at 11:45, at your word of 11:41 ("Let's plan and build for the phone's own space now") and 11:43 ("I'm thinking we plan and start building that now. Then I go through the must try of 0.46.0 at my own pace this afternoon. You can then add more pieces to the queue later."). The state and the rules: [[Gofrado - the leads handover|Gofrado: the lead's handover]]. The design: [[Gofrado - a place of its own on the phone in pieces paper S-19 26 November 2026|Gofrado: a place of its own on the phone, in pieces (paper S-19, 26 November 2026)]]. The map it belongs to: [[Gofrado - without a Mac of its own a first map 25 November 2026|Gofrado: without a Mac of its own, a first map (25 November 2026)]]. Before it: [[Gofrado - run 13 the plan 1 December 2026|Gofrado: run 13, the plan (1 December 2026)]].

**State: run 14 is open until 23:00 today** (your answer in the chat at 11:44). `STOP` was taken out and the end set at 11:44. Its running record will be [[Gofrado - release 0.47.0 your steps 1 December 2026|Gofrado: release 0.47.0, your steps (1 December 2026)]].

## What you decided

- [x] The next target is the phone's own space: step 1 of the way to no Mac of its own
- [x] It is built before you have finished the Must try of 0.46.0; what your Must try finds becomes pieces in this same run, as you report them
- [x] Paper S-19's five questions, all "As suggested" (11:44, in the chat):
  - The two quiet errands of the Mac's mode go on while the phone keeps its own things: thoughts already waiting for the Mac are still sent, and the notices check-in still runs
  - The choice is offered on the iPhone and the iPad, not in the Mac app
  - It is called "On this iPhone"; the Settings line reads "On my Mac | On this iPhone (try-out)"; `OwnSpace` in the code
  - Books are typed by hand in this step, with no search on Open Library; the cover's text read by the phone's camera stays
  - The Exercise ring's minutes go into the export in a file of their own, `exercise.csv`

## Why it can be built before your Must try is done

- The space is new code beside the app. `ContentView`, the app as you use it, is not changed at all: the choice is made one level above it, and the proof asked of each piece is that your usual mode makes the same pictures and the same requests before and after
- What your Must try finds is in pages the space does not rebuild. A fix is a piece on the same line, in its turn
- ~~One thing does touch the app as it is: each of the five seams (a thought, a passage, the queue, books, streaks) puts one line of forwarding where a page calls your Mac today.~~ **Changed at 12:14, on the helpers' facts:** the five seams are not cut. The space gets small pages and a small model of its own, and the files your day runs on are not touched. The one thing that changes for your Mac's mode in the whole step is what Siri's "Capture a thought" does while the space is chosen. Why, what it costs, and your say: question 91 in [[Gofrado - questions for you 30 November 2026|Gofrado: questions for you (30 November 2026)]], section 16. I go on this way until you say otherwise

## The line, in order

Going by run 13, a piece of the app takes the builder 15 to 40 minutes and the reviewer 25 to 40. Eleven hours should hold all six pieces of the space, but I have not seen one built yet.

**First, what run 13 left built and unreviewed**

- [x] **B-104**, app, level 2: passed at 12:10. A late thought's time sent apart; the Mac's problems on Settings; "Meanings" hidden in the try-out
- [ ] **B-104-fix-1**, app, level 2, in the line after N-01: asking your Mac what is wrong must hold nothing up at the start; a Mac that is only tested must not become the Mac that is known; a check for VoiceOver on the warning row
- [x] **B-106**, the Mac, level 3: passed at 12:32. The tool that counts the full entries' class names
- [ ] **B-107**, the Mac, level 1, in the line before N-02: PyYAML among the service's test packages (your word of 11:11)

**Then the phone's own space, each piece ending with something you can try with the Mac switched off**

- [ ] **N-01, the switch and the gate** (the builder began at 12:02). Switch to the iPhone; the five tabs say plainly what they will hold or that they need the Mac; switch back two ways; your Mac's data is all there. Three ways back: the switch in Settings; a guard that opens on your Mac if the space fails to open twice; a toggle in iOS's own Settings app
- [ ] **N-02, the store, thoughts, Export everything** (in the line since 12:13). Capture two thoughts (one by Siri); quit and open again; export; open `thoughts.csv` in Numbers
- [ ] **N-03, words with their sentences** (in the line since 12:21). Paste a passage, press Mark words, tap three words, capture them with a typed title and author; Captured words; `words.csv`. The splitting is your Mac's rules, done on the iPhone. Words only for now: phrases, names and sentences later
- [ ] **N-04, books** (in the line since 12:29). Add two by hand; pages, stars, Reading, Finished; a book as the source of a capture, never chosen for you; `books.csv`
- [ ] **N-05, pages logged and two streaks** (in the line since 12:31). Log pages on a book's page: Reading and Word collection counted on the iPhone by your Mac's rules; the year's maps on Review; `reading.csv`
- [ ] **N-06, the Exercise ring and a word of the day** (in the line since 12:42; cut out of N-05). The ring read from Health when a page needs it and written nowhere but `exercise.csv` in an export you ask for; a word of the day from your own captures, without its meaning
- [ ] **N-07, the finish** (in the line since 12:43). "What this iPhone holds" in one sentence; Start afresh (the old space is set aside, not erased); a passage from Siri or Safari lands on the iPhone while the space is chosen; the whole set of pictures of both modes

**As they come**

- [ ] Fixes from your Must try of 0.46.0, when you tell me to read your replies
- [ ] The version, V-05 (0.47.0), put into the line once three or four pieces have passed, not at its end
- [ ] The sweep, Z-03, if the line runs dry

## What the space never does (from the paper; a rule of every piece)

- It never reads or writes your Mac's data, Bear, Anki or the word bank
- It never sends anything anywhere in this step: no Claude, no web search, no iCloud
- It never shows what your Mac's mode keeps: Visuals, page photographs
- It never sits beside your real data without saying which is which: an orange line on every tab, and nothing moving between the two

## Yours to do, when the pieces reach you

These are yours by the rules (the project file and `Info.plist` are not a builder's):

- [ ] After N-01: if the toggle "Open with my Mac next time" does not show in iOS's Settings app under Gofrado, add the `Settings.bundle` to the app's target in Xcode. Nobody knows yet whether Xcode takes it by itself
- [ ] After N-02: two keys in `Info.plist`, so that the export's folder shows in Files (On My iPhone › Gofrado). I give you the exact lines in the release note

## Not in this run

- Claude from the phone with your key; iCloud between your devices; a copy from the Mac into the space: the steps after this one
- Cards on their own schedule, the dictionary to ship, a reading day without Bear: later steps of the map
- The papers' other open questions (S-12's seven, S-13's eight, S-14's five, and the rest): none holds this step

## For the lead

- The paper was written against 0.40.0. Two helpers are reading the code of 0.46.0 against it; their facts go into `team/plans/2026-12-01/facts/` as `gate.md` and `seams.md`. Brief from the code as it is, not from the paper's line numbers
- Since the paper: the tabs are Capture, Home, Library, Notes, Review; Capture was rebuilt (S-09 to S-11, S-14); marks are of four kinds; a thought carries a stamp; `AppModel` takes a keychain, and a model made without one has no client (U-04), which is most of what the space's model needs
- N-01 is built on `piece/B-104` if B-104 passes, else on `main`. Each later piece is built on the one before
- Each seam's piece: level 3; the reviewer shows the Mac's mode unchanged by the same pictures and the same list of requests
