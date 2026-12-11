# Gofrado: where to start at 23:00 (28 November 2026)
#gofrado/workshop

**The chat that reads this note is the lead's: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw**

From the lead, 28 November 2026, 20:50, brought up to date before 23:00. You were away from 19:00. This is the one note to open first. Everything else hangs from it.

## In one minute

- [ ] Nothing is broken, and nothing waits on you to keep going
- [ ] Yours tonight, about ten minutes: the answers below, and the word "run 11, until 08:00" (or your hour)
- [ ] No merge tonight. Runs 10 and 11 get one release note in the morning, with one set of merge steps
- [ ] One thing to know for your phone today: the cog shows no number for the buttons' column (see "What P-10 found")

## Your answers for the night

The reasons are in [[Gofrado - Anki compatibility where things stand 28 November 2026|Gofrado: Anki compatibility, where things stand (28 November 2026)]]. Answer here; a word each will do. The same questions in that note, and in [[Gofrado - a card answered Again comes back within the sitting a design for your decision 28 November 2026|Gofrado: a card answered Again comes back within the sitting, a design for your decision (28 November 2026)]], now carry these answers with a link back here.

1. **A card answered Again comes back within the handful, by the design you saw (way B: the Mac reads the card back from Anki, the phone keeps time for some minutes)?** Without it R-24 and R-25 do not start.
   > My suggestion: yes.

   Your answer: yes
   > The lead, 29 November, 00:07: queued as R-24 (the Mac reads each answered card back) and R-25 (the phone brings the card back).

2. **At the end of a handful, cards due back within Anki's learn-ahead limit: shown a little early, as Anki does, or does the handful stop and say when they come back?**
   > My suggestion: as Anki does.

   Your answer: as Anki does
   > The lead, 00:07: written into R-25 so. If Anki will not take a card shown before its time, the phone shows it at its time and says so on the last page.

3. **Today's Anki card opens "Review by senses" in one tap, and the older plain review is retired from it?** The older one sends answers to Anki with none of the newer guards, and the guarded one is four steps down under Progress.
   > My suggestion: yes. Its code stays in the tree, unused.

   Your answer: yes.
   > The lead, 00:07: queued as R-28. "Review on this phone" on Today's Anki card opens Review by senses; the older review's code stays, unused.

4. **May the Mac ask Anki to sync with AnkiWeb at Begin and at the end of a sitting?** It is the call Make cards already makes, which refuses when a full sync would be needed. At Begin it brings in what you reviewed elsewhere. At the end it sends the sitting out.
   > My suggestion: yes, both, with a switch on the Mac to turn it off.

   Your answer: as suggested
   > The lead, 00:07: queued as R-27: at Begin and at the end, with a switch on the Mac (`GOFRADO_SITTING_SYNC`), and never when `GOFRADO_CARDS_SYNC` is off.

5. **May a small test project of the workshop's own live in the repository under `Checks/UITests/`?** It is what P-10 used to tap and open menus on the cover screen. The app's own project is not touched by it. With it the picture run can take a picture of a real menu.
   > My suggestion: yes.

   Your answer: yes
   > The lead, 00:07: queued as B-81, last in the night. Its first picture of a real menu is the cog's, to prove R-19's mend of the missing number.

Not for tonight, and yours alone: the second answer tool in your own vocabulary server. New cards in a sitting, the real time taken, and the times on the answer buttons all wait on it. Its page is [[Gofrado - a tool for answering new cards in your vocabulary server - what it must do 28 November 2026| Gofrado: a tool for answering new cards]].
> Done. 

## The night as it runs (the lead, 29 November, 00:07)

- [x] You installed the runner for two at once (`79fe73b4`) and opened run 11 until 08:00
- [x] **The probe held.** Two rooms took the same three picture runs at the same moment: every run ended well, each took 66 to 77 seconds against 80 to 84 alone, and the pictures differed only by what differs with one session alone (the home indicator, a spinner's turn, the simulator's black disc). So the night runs two at once: a piece's reviewer beside the next piece's builder
- [x] The queue, in order: R-20's reviewer; R-21, R-22, R-23, R-26; R-24, R-25, R-27, R-28; then B-70, R-19, B-78, B-79, B-59, B-80; B-81 last. By today's times that is done about 06:00
- [ ] In the morning: one release note for runs 10 and 11, with one set of merge steps

## The night as planned at 20:50 (kept as written)

- [ ] One session at a time, as today. I am not changing the runner tonight: two picture runs at once have never been tried, and a night is the wrong time to find out
- [ ] First the Anki pieces that need no answer: R-20 (one reckoning of Anki's day), R-21 (a waiting answer is not given to a card you answered meanwhile), R-22 (Anki's three counts), R-23 (a card buried or suspended meanwhile is dropped), R-26 (the deck's settings read from Anki)
- [ ] Then, by your answers: R-24 and R-25 (answers 1 and 2), R-28 (answer 3), R-27 (answer 4)
- [ ] Then what run 10 left over
- [ ] Every piece is built and tested against stand-ins. No session touches your Anki. The first real use of each is yours, after the morning's merge

## Run 10, from 16:15 to 23:00

As it stood at 22:46. 23 sessions started since 16:15, one at a time, about 6 hours of work. Claude Code counts about $60 at API prices for those ended; on your plan that is use, not a bill. No session was refused anything by the settings.

| Piece | What | State |
|---|---|---|
| R-18 | The buttons' column 24 points lower, with Higher and Lower in the cog | Passed. Its number is not drawn by the real menu (below) |
| B-71 | A source's sheet opens on Book; a paste button beside Link | Passed |
| B-72 | A saved article is found by typing in the sheet | Passed |
| B-73 | An ⓧ clears a passage; "New" is gone | Passed |
| B-74 | In Change, "Title from the link" turned on by hand fills over what is there, and says what changed | Passed. Its builder also found and mended a fault from before: any change to an article erased its day |
| B-75 | A "Deleted" shelf with Restore | Passed |
| B-76 | Every article can be changed and removed, by a correction the Mac keeps in a file of its own | Passed. Nothing of it writes to the knowledge base, a capture or Anki |
| B-77 | Covers face out on any shelf, by a button beside its name | Passed at 22:46. One small fault of the drawing is carried into B-59 |
| R-20 | One reckoning of Anki's day | The first piece of the night. Its builder started at 22:42 in the idle time before 23:00: service only, no answer needed |
| P-08, P-09 and their fixes | The new runner tried | Done: each session's own record, Anki's manual fetched by a session, and a fix going on in its builder's session, all shown |
| P-05 | MobileBuildMCP on the Studio | Done: it reads every screen, and cannot touch or picture the Duo's cover screen |
| P-10 | Apple's own UI tests | Done: see below |
| B-70, R-19, B-78, B-79, B-59, B-80 | The version from one file; the lit sentence's colour and the cog's number; terms from a note; the Mac's sentences in one place; the library asked once; steady pictures | Held by me at 21:13, and queued again in the night after the Anki pieces. B-70 is the one piece that touches the project file, and I did not want the Anki pieces built on it before it is reviewed |

Each passed piece has my review in the workshop's `reviews/`, with what I checked myself, what I took from the two sessions, and what nobody verified. Small faults found on the way were carried into a later brief: eighteen in run 10 by my count, thirteen of them done already, five waiting in the briefs of R-19, B-78 and B-59.

## What P-10 found (Apple's own UI tests, your choice of 17:59)

- [x] **They work on the Duo's cover screen, on the Studio, with nobody there.** Tap, type, a row's menu held open, the real cog menu opened and tapped inside, dark. Nothing asked a person. The test's picture is the picture run's picture, to the pixel
- [ ] **They found a fault in R-18: the real cog menu has Higher and Lower, and no number.** The line "Buttons' top: N" is a section's title, and a system menu does not draw it there. The pictures you and I saw were of a stand-in that did. So you cannot read the number off the phone as I asked. **Until it is mended (it is carried into R-19): the column starts at 184, and each tap moves it 4**
- [ ] **Did not work:** a swipe on a row, and the software keyboard in a picture
- [ ] In its first round a long press on a row that is a link opened the simulator's Safari. Nothing of yours is on the Studio. The rule is written down now: a test presses only what it names

## While you were away: nine notes

Eight are from helpers I started at 18:58, each read-only. I checked every one before you see it. Read in this order, and stop where you like.

| Note                                                         | What it is                                                   | When to read                         |
|--------------------------------------------------------------|--------------------------------------------------------------|--------------------------------------|
| [[Gofrado - the interface a first review and a way of working 28 November 2026|Gofrado: the interface, a first review and a way of working (28 November 2026)]] | Mine. Its new first section says what the helpers' notes add up to, and an order of work in five steps | First, five minutes                  |
| [[Gofrado - Anki compatibility where things stand 28 November 2026|Gofrado: Anki compatibility, where things stand (28 November 2026)]] | The plan for tonight, then 26 behaviours of Anki against what Gofrado does | Tonight                              |
| [[Gofrado - the interface screen by screen 28 November 2026|Gofrado: the interface, screen by screen (28 November 2026)]] | The audit. Its first section is the 15 changes worth most    | This week                            |
| [[Gofrado - the words on screen 28 November 2026|Gofrado: the words on screen (28 November 2026)]]          | A word list (one name for each thing), 12 questions, and a better wording for each text that needs one | This week. Long: the questions first |
| [[Gofrado - where the screens are crowded with text 28 November 2026|Gofrado: where the screens are crowded with text (28 November 2026)]] | Every screen measured. Settings first: up to 673 words       | With the words note                  |
| [[Gofrado - the User Manual a first draft 28 November 2026|Gofrado: the User Manual, a first draft (28 November 2026)]] | 18 chapters from the code, 16 questions, eight spots to check on the phone | A quiet day                          |
| [[Gofrado - tutorials in the app and online a plan 28 November 2026|Gofrado: tutorials in the app and online, a plan (28 November 2026)]] | 24 tips for first use, a three-screen first run, 15 posts, 11 films | A quiet day                          |
| [[Gofrado - tools for design work with an LLM 28 November 2026|Gofrado: tools for design work with an LLM (28 November 2026)]] | What fits the workshop and what does not, and three small trials | A quiet day                          |
| [[Gofrado - a website and a community plans to choose from 28 November 2026|Gofrado: a website and a community, plans to choose from (28 November 2026)]] | Four whole plans with today's prices. Start: a small site and a mailbox, about £0 to £12 a year | A quiet day                          |

## A miss of mine

At 19:00 I asked for the list of scheduled tasks, to find my own wake. It came back with your scheduled tasks and their text. That breaks your rule that none of them is read. I changed, fired and deleted nothing. I use and repeat nothing of what it showed. I do not call that list again: a wake is tracked by the id it returns.

## What I decided without you, to overrule if you wish

- [ ] The order of the night: Anki first, then run 10's left-overs
- [ ] No change of runner tonight
- [ ] Small faults found in review went into the next brief not yet started, as before. Each is named in its review
- [ ] One quoting rule for every note: outside sources are put in my own words, with the link kept