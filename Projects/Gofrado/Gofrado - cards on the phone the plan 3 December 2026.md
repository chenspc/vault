# Gofrado: cards on the phone, the plan (3 December 2026)
#gofrado/plans

**The chat that reads this note is the lead's: https://claude.ai/code/session_01AyWSDbMdy611Yg3YsR3utc**

Written by the lead on 3 December 2026, 19:28, at your answer of 19:20 to question 124 ("As suggested … cards on the phone then iCloud"). A plan: nothing is built yet, and nothing is built until you open a run. Its three questions are 126 to 128 in [[Gofrado - questions for you 30 November 2026|Gofrado: questions for you (30 November 2026)]].

It stands on: [[Gofrado - Claude from the phone the plan 2 December 2026|Gofrado: Claude from the phone, the plan (2 December 2026)]], [[Gofrado - a place of its own on the phone in pieces paper S-19 26 November 2026|Gofrado: a place of its own on the phone, in pieces (paper S-19, 26 November 2026)]], [[Gofrado - the phones own store paper S-12 25 November 2026|Gofrado: the phone's own store (paper S-12, 25 November 2026)]], [[Gofrado - spaced repetition in the app a plan 25 November 2026|Gofrado: spaced repetition in the app, a plan (25 November 2026)]] (this is its stage 2, for the space's own cards) and [[Gofrado - without a Mac of its own a first map 25 November 2026|Gofrado: without a Mac of its own, a first map (25 November 2026)]]. Every note: [[Gofrado - all the notes|Gofrado: all the notes]].

Two helpers on Opus read the app and your Mac's service for it this evening, reading only. Their reports are in the workshop: `team/plans/2026-12-03/cards-on-the-phone/app.md` and `service.md`. What I say of the code below is from those reports; I have not read every line myself.

## The short of it

*A word used throughout: "the space" means what "On this iPhone" keeps on the phone itself, apart from your Mac's data. Its code name is `OwnSpace`.*

- In "On this iPhone", a word you captured and had explained becomes a card at a tap. The phone schedules it by the same rule as your Anki (FSRS, 90%), and you review it on the page you already use, one sense at a time
- Nothing goes to Anki, to your word bank or to your Mac. Your real deck stays where it is, and Anki stays its scheduler
- The first cards are made from the explanation the phone already keeps, so nothing new is sent to Claude. Fuller cards, with several senses, come after the dictionary trial
- Under it, the space's store moves from plain files to a database (GRDB). The same database is what iCloud will carry, straight after
- Seven pieces, about one night's run. Your Mac's mode is touched by one of them, and that one must prove that it changed nothing you can see or that your Mac is asked

## What is there now

- **The space's store** is ten plain files behind one small seam (`SpaceStore`: all, put, remove). Each save rewrites its whole file. That is safe, and too slow for a record of reviews that grows every day
- **A captured word** has an id that never changes, its sentence and its source. **Its explanation** is kept beside it (the meaning in this sentence, the Chinese, a note), found today by matching the word and the sentence, not by the id
- **The scheduler is on the phone already and nothing uses it.** `Fsrs.swift` (your Anki's own defaults) and `CardsDay.swift` (the day's cards by Anki's rules: 30 new, steps of 1 and 10 minutes) are proven against your Mac's on the same vectors. What is missing is the join between them: nothing yet gives a card its next day after an answer
- **The reviewing page** has the two seams built for this (`CardSupply`, `AnswerTaker`). But the page itself still reaches for the Mac's model in three places and keeps its settings and its waiting answers where the Mac's mode keeps them. Shown in the space as it is, it would crash, and its answers would join the queue meant for your Anki
- **Your Mac's "Make cards" cannot be reused.** It sets a word aside when the Oxford data has no entry for it, and its instructions are your own `AUTHORING_SPEC.md` in your language folder, which no chat copies. Pronunciation, etymology and the full entry on your cards come from the Oxford data too, not from Claude
- **An explanation is nearly a card of one sense**: the word, its sentence, the meaning here, the Chinese. It has no part of speech and no short gloss in a dictionary's manner. The page draws a sense without a part of speech as it stands

## The design

- **A card is the word, its sentence and one sense**, taken from the explanation and tied to the captured word by its id. A card has an id of its own. Its content can be made again later without losing its reviews
- **The record of reviews is only ever added to**: one line for each answer, with the time and how long it took. A card's memory and its next day are worked out from the lines, so they can be worked out again if a rule changes
- **Scheduling as your Anki does it**: FSRS with Anki's default parameters at 90%, the day's new cards and learning steps by `CardsDay`. One difference, said plainly: Anki also spreads the due days a little (its fuzz and load balancing), and the phone will not at first, so its intervals are FSRS's own
- **The page you know**, with the phone's store behind its two seams. One sense, so a card goes at a tap: left for Again, right for Good, the orange button for Hard, undo by a swipe
- **The database**: GRDB (SQLite), under the same seam, so the pages do not change. Each record stays a row with its id, which is what iCloud wants. The ten files are read into it once and then set aside, not erased
- **Export from the first card**: `cards.csv` and `reviews.csv` join the export, and `space.json` holds both. Until iCloud, a card lives on this phone only, and the export is its one copy elsewhere
- **Kept for later, on the same ground:** fuller cards made by Claude; senses answered one by one; deck files to and from Anki (still held, a lawyer first); iCloud

## The pieces

Each ends with something you can try in "On this iPhone" with your Mac switched off.

- [ ] **Your step first: add GRDB in Xcode** (below), then "package added"
- [ ] **P-14, a probe.** The Studio builds the app with GRDB in it, as it did with Anthropic's package
- [ ] **N-13, the database under the store.** The files are read in once; everything in the space is as before; "Start afresh" and the export work on it. *Try:* open the space: your thoughts, words and books are all there; export, and the files are the same as before
- [ ] **N-14, a card.** "Make a card" on an explained word; the card kept with its word; "Cards" in the space says how many; `cards.csv`. An explanation is tied to its word by the id from here on. *Try:* explain a word, make its card, export, open `cards.csv`
- [ ] **N-15, the schedule.** FSRS joined to the day's rules: a card's next day after each answer, new cards and learning steps, the day's turn. Pure, checked on vectors, no page yet. *Try:* nothing to see; its check is the workshop's
- [ ] **N-16, the page freed from the Mac's model.** The reviewing page is handed what it needs by whoever opens it. In "On my Mac" that is exactly what it reaches for today. **The proof asked of the piece: the pictures of your Mac's reviewing, and every request it makes, the same before and after. I read its whole diff myself.** *Try:* "On my Mac": review three cards as on any day
- [ ] **N-17, reviewing on the phone.** The Review tab of the space shows what is due today; a sitting on the page; undo; `reviews.csv`; a Review streak beside the other three. *Try:* make five cards, review them, see when each comes back
- [ ] **N-12, a fuller card** (the second job of the Claude plan). Instructions of our own for a word and its sentence with no dictionary behind them: one to four senses, each with its part of speech, a short gloss and the Chinese, and which sense your sentence uses. A card made from an explanation is made again in place and keeps its reviews. **After the dictionary trial**, whose result says how such instructions should be written. *Try:* make a card again and see its senses

In the same run, from your answer 125: in "On my Mac", with your Mac out of reach, "Explain" from the phone, the meaning handed to your Mac when it is back.

## What it does not do

- Anything in Anki, your word bank, Bear or your Mac. No card of your real deck is read, copied or moved
- Deck files to or from Anki. Held, with the point for a lawyer first
- Pronunciation, etymology, a picture or a full dictionary entry on a card: on your Mac those come from the Oxford data
- Senses answered separately. A card has one sense until N-12, and one memory until a later plan
- iCloud. It is the plan after this one

## The rules that hold

- No real word, sentence or card of yours in a fixture, a picture, a test or a report. The workshop makes no real call to Claude and holds no real key
- Anki's own code is not copied. The join is written from FSRS's published rule and the port the app already has
- Your day on your Mac is never made worse by a step. N-16 is the one piece that touches its code, and is held to the proof above
- Nothing of Health goes into the database's cards or, later, to iCloud

## Not sure

- **N-16 is the risk.** The page your real answers pass through is changed inside, though not in what it does. If the builder cannot do it without changing what your Mac is asked or shown, the brief tells it to stop and report, and the space gets a smaller page of its own from the same parts
- **The database's own code cannot be run by the workshop's quick checks**, which compile no package. It is kept thin and tried by the builds and by step lists in the simulator (save, quit, open, read; Start afresh; export). Its faults would show later than other faults do
- Whether the page behaves well in every corner with a card of one sense and no part of speech. One line of it was read
- How good a card from an explanation is to learn from. You are the judge after a few days of them; N-12 is the answer if it is thin
- What a fuller card costs. By my estimate one to two cents each on your Mac's price table; the app's own cost page will show the real figure
- For iCloud: Apple's own sync engine written by us on GRDB, or Point-Free's SQLiteData, a library on GRDB that carries the syncing. Weighed in the iCloud plan. GRDB is under both, so adding it now is not wasted; I keep the tables plain so that either can take them
- **GRDB against Apple's SwiftData** (your question of 22:49 on 3 December). What GRDB costs us: iCloud is not built in, so the syncing is ours to write on Apple's sync engine or comes with a second library, and it is the part the workshop cannot try; GRDB is an outside package with one main author, fetched at every clean build; the tables, their changes over time and the watching for changes are written by hand; Apple's yearly additions to SwiftData do not reach us. What it buys, as paper S-12 said: our records stay plain values that the quick checks compile, the file is a database of our own shape that opens elsewhere, it behaves the same on every iOS, and a growing record of reviews can be counted in SQL. The choice stands; the iCloud plan weighs SwiftData's ease there once more before any table is fixed. Nothing is built on GRDB yet, so a change of mind costs least now. **Your word of 22:54: "GRDB it is."**

## Decided unless you say otherwise

- New cards a day, the learning steps and the 90% are your Anki's own as I read them on 25 November (30; 1 and 10 minutes; relearning 10 minutes), shown in the space's Settings
- A card is made by your tap, never by itself (question 127 asks whether you want one tap for all)

**Your answers of 3 December, 23:31 (read at 23:33):** 126: the first cards from the explanation. 127: "Make a card" on a row, and one tap for all the explained words. 128: **the day for cards turns at 18:00, as your Anki's, with a setting to change the hour.** So N-15 takes the hour from that setting, and the Review streak counts by the cards' day; reading, words and exercise keep 06:00.

**A caution for N-16 and N-17, from your answer under 123:** the workshop's pictures of the phone opened are an iPad mini's, since the Duo simulator cannot be opened by a script. What those two pieces show of the reviewing page opened is the stand-in's; folded is the Duo's own. You are the first to see the page opened on the phone (question 130).
- The files of the old store are set aside in the space's own folder, as "Start afresh" sets things aside, and not erased

## Your steps

**Add GRDB.** It makes a commit of your own on `main`, as Anthropic's package did. Read by me today on its own pages: GRDB is under the MIT licence, its newest versions are 7.10 and later, and it asks Swift 6.1 and Xcode 16.3 or newer, which your Xcode 27 is.

- [x] In Xcode, open the project in `~/Code/Duo`
- [x] File, "Add Package Dependencies…", and paste `https://github.com/groue/GRDB.swift.git`
- [x] Dependency rule: "Up to Next Minor Version", **and type 7.12.0 in the version box beside it**

> **The lead, 3 December, 22:30, at the error you pasted below:** my step was wrong. I wrote "from the version Xcode offers"; once the rule is changed, Xcode puts 1.0.0 in the box. GRDB 1.0 is from 2017 and its package file is too old for today's Swift, which is what both lines of the error say. Your project file now lists GRDB at 1.0.0 (seen at 22:29; the lock file is unchanged, and nothing is pushed). To mend it: the project (blue icon), "Package Dependencies", select GRDB.swift, "−"; then add it again with 7.12.0 typed in the box, and the product `GRDB` on the target Gofrado. Do not commit until it builds.
>
> **The lead, 22:40:** the package is now in rightly, seen on your MacBook at 22:39: the rule "up to next minor" from 7.12.0, the product `GRDB` on the target, and the lock file at 7.12.1. The error you met next ("Can't do remote connection to dtfetchsymbolsd", 22:38) is not from the package or the project: it is Xcode losing its link to the phone while copying the phone's system symbols, at the install step, which comes only after the build has succeeded. The commit does not need the phone: a clean build for the Mac is proof enough.
>
> **The lead, 22:55:** you told me at 22:54 that the cable solved it and the build was fine. So Xcode 27.2 runs the app on your phone's iOS 27.3 beta, and Xcode's own beta is not needed.

```
ClaudeForFoundationModels:
	Updating from https://github.com/anthropics/ClaudeForFoundationModels.git
GRDB.swift:
	Updating from https://github.com/groue/GRDB.swift.git
package 'package.swift' is using Swift tools version 3.1.0 which is no longer supported; consider using '// swift-tools-version: 6.4' to specify the current tools version
unexpectedly did not find the new dependency in the package graph: sourceControl(identity: grdb.swift, location: SwiftPM.SPMPackageDependency.SourceControlLocation.remote(SwiftPM.SPMSourceControlURL(sourceControlURL: https://github.com/groue/GRDB.swift.git)), requirement: 1.0.0 – Next Minor, traits: Set(["default"]))
```
- [x] Add the product `GRDB` to the target Gofrado. Not `GRDB-dynamic`
- [x] Build once: 0 errors
- [x] Optional, in the same sitting: Anthropic's package is set to "Up to Next Major Version"; "Up to Next Minor Version" is the safer rule for a package this young
- [x] Commit and push, in Terminal:

```
cd ~/Code/Duo && git add -A && git commit -m "Add the package GRDB for the space's database (question 124)

Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01AyWSDbMdy611Yg3YsR3utc" && git push origin main
```

- [x] Tell me "package added". I then read `main` on GitHub and check that only the project's file and the package's lock file changed

> **The lead, 3 December, 22:44, at your "package added" of 22:43:** read, and right. `main` of the app is `4244233`: one commit of yours on top of 0.49.0, no merge, no address but a noreply one (counted). Two files changed and no other: the project's file (GRDB from 7.12.0 up to the next minor, the product `GRDB` on the target Gofrado) and the lock file (GRDB 7.12.1; Anthropic's package still 0.2.3). Your Mac's clean build at 22:42 has 0 errors and 0 warnings, and still says 0.49.0 (4900). The probe's brief (P-14: the Studio builds with GRDB) is written and is the first line of the next run.

These are the menu names as I know them; if Xcode 27 words one differently, the nearest one is meant.

**Then:** your answers to 126 to 128; the four questions in [[Gofrado - the dictionary coverage trial specified paper S-18 26 November 2026|Gofrado: the dictionary coverage trial, specified (paper S-18, 26 November 2026)]] if the trial is to run alongside; and your word to open a run.