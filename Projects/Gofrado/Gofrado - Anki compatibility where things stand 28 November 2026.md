# Gofrado: Anki compatibility, where things stand (28 November 2026)
#gofrado/cards

**The chat that reads this note is the lead's: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw**
From the lead's helper, 28 November 2026, 19:09, for Chen's word of 18:47 to 18:52. The evening's index is [[Gofrado - where to start at 23 -00 28 November 2026|Gofrado: where to start at 23:00 (28 November 2026)]].

## The plan for tonight (the lead, 28 November, 19:19)

**In short.** Seven pieces are written and wait in the workshop: R-20 to R-26. Five need nothing new from you. Two need your yes to questions 1 and 3 below. Run one at a time they take until about 04:00, and the rest of the night goes to what run 10 leaves over. None of them touches your Anki: each is built and tested against stand-ins, and its first real use is yours, after you merge.

**Yours at 23:00, about ten minutes:**

- [x] Answer questions 1 and 3 below: done on 29 November, in [[Gofrado - where to start at 23 -00 28 November 2026|Gofrado: where to start at 23:00 (28 November 2026)]]
- [x] Say "run 11, until 08:00", or the hour you prefer: said at 23:54
- [x] Questions 7 and 8 when it suits: both yes, queued as R-28 and R-27
- [ ] Questions 5 and 6 are the gate for new cards, the real time taken and the times on the buttons. All three wait on the second tool in your own server, which nobody but you adds. If you want them this week, the step is a session on the MacBook that you start and watch, by day, from the note [[Gofrado - a tool for answering new cards in your vocabulary server - what it must do 28 November 2026|Gofrado: a tool for answering new cards, in your vocabulary server: what it must do (28 November 2026)]]. Not tonight unless you choose it

**What the night builds, in this order:**

| Piece | What you get | Where | Needs from you |
|---|---|---|---|
| R-20 | One reckoning of Anki's day for the sitting, the order and the decks page: the hour read from Anki, the Mac's own time zone | Mac | nothing |
| R-21 | An answer that waited on the phone is not given to a card you answered in Anki meanwhile | Mac and phone | nothing |
| R-22 | The sitting shows Anki's three counts (new, learning, to review) from one reading | Mac and phone | nothing |
| R-23 | A card that Anki has buried or suspended meanwhile is dropped from the handful, and the last page says so | Mac and phone | nothing |
| R-26 | The deck's settings read from Anki at each sitting | Mac | nothing new: your answer 9 of 25 November ("read as many of them as possible"). The learn-ahead limit is not part of a preset, so it stays a number on the Mac that you can set |
| R-24 | The Mac reads each answered card back and tells the phone Anki's moment for it | Mac | yes to question 1 |
| R-25 | A card answered Again comes back within the handful when its step has run out | phone | questions 1 and 3 |

**Then, if you say yes:** question 7 retires the older review on Today (one piece). Question 8 adds a sync at the end of a sitting, by the way Make cards already syncs (one piece).

**What you would try in the morning:**

- [ ] R-22: the start page's three counts against Anki's deck list on the Mac
- [ ] R-25: answer a card Again. It comes back after its step, marked "Back again"
- [ ] The others change nothing you see in daily use. Each has a "try later"

**What stays out tonight, and why:**

- [ ] New cards, the real time taken, times on the buttons: the tool in your server
- [ ] Marks, flags, suspending and undo sent to Anki: writes you have not allowed
- [ ] Anything tried against your Anki: never by a session

**What I checked of the survey below.** I read the code for the answers' path, the order and the day (`cardssitting_api.py`, `cardsorder.py`, `cardstryout.py`, `ankidecks.py`, `ankidoor.py`). The five findings stand. One addition: the helper could not read the Project's documents, and I did. Your answer 9 of 25 November already covers reading the preset, and the plan there names the sync at the end of a sitting as waiting for your word (question 8).

---

Chen's word: "I would also like to focus on the Anki compatibilities when I come back." The same content is in `/home/claude/work/ui/out/anki.md`, in the order 1 to 6; here the questions (part 6) and the candidates (part 3) come first and the long table (part 1) last.

**How to read this.** Paths: `svc/` is `/home/claude/work/ui/service/src/duo_service/`, `app/` is `/home/claude/work/ui/Gofrado/`, `team/` is `/home/claude/team/`. "Manual, read today" means I read that page of Anki's manual on 28 November and the claim is what it says. "Not verified" means I could not find it there. Nothing here was tried against Chen's Anki, and no tool of his vocabulary server was called. Counts and examples are from code and fixtures only.

**What I could not read.** This session has no Projects tool, so the three Project documents (`claude/gofrado-spaced-repetition-plan.md`, `claude/gofrado-without-a-mac.md`, `claude/duo-direct-cards.md`) and a search of the Project for "Anki" were not read. They may hold items that are missing below. Anki's source code was not read. AnkiConnect's own documentation was not read (it is not on Anki's manual site).

**The five findings that matter most tonight**

- [ ] **A card answered Again does not come back within the handful.** The handful of cards is fixed once read; Anki's reviewer looks again after every answer. The lead's design B (Bear note "a card answered Again comes back") waits on four answers from Chen.
- [ ] **Three different ideas of when Anki's day turns.** The sitting uses an hour and a zone written into the code (`svc/cardstryout.py:49-51`); the decks page works the hour out from Anki (`svc/ankidecks.py:238`); the FSRS helper defaults to 4. The manual says the day's start follows the time zone you are in at the moment. Fixable tonight with stand-ins, no answer needed.
- [ ] **An answer held on the phone can land on a card already answered elsewhere.** If the Mac is out of reach and Chen answers the same card in Anki on another device, the held answer is passed later. If the card is still due (for example it went back to learning), it would be recorded as a second answer. The in-flight check of R-13 does not cover this case. Fixable tonight with stand-ins, no answer needed.
- [ ] **The deck's settings are not read from Anki.** The order and limits use settings written into the code as "his" (`svc/cardsday.py:53`, `svc/cardsorder.py:95`). A change Chen makes in Anki's deck options is not followed.
- [ ] **What reaches Anki is the card id, the rating, a session name and a note.** Not the time taken and not the moment answered (`svc/cardssitting_api.py:271-272`). Times on the answer buttons, new cards and real time taken all wait on a second tool in Chen's own server.

## 6. Questions for Chen at 23:00

**Synchronised by the lead, 29 November, 00:16.** Each of these was also asked elsewhere, and you answered there. The answer is copied here with a link to its home, so nothing is answered twice. One part is still open: the second half of question 2.

1. **Short steps: design B, as set out in the lead's note?** It unblocks C5 and C6.
   Your answer: **yes** (given as answer 1 in [[Gofrado - where to start at 23 -00 28 November 2026|Gofrado: where to start at 23:00 (28 November 2026)]]). Queued as R-24 and R-25.
   Suggestion: yes.
2. **The deck's settings read from Anki at each sitting, and a learn-ahead number you set by hand on the Mac if Anki will not give it?** Also: do you use another review order, a filtered deck, or a parent deck's limits for these cards? It unblocks C7.
   Your answer: the first half is settled by your answer 9 of 25 November ("read as many of them as possible"), and R-26 is queued on it. **Still open, and only asked here:** do you use another review order than "Due date, then random", a filtered deck, or a parent deck's limits for these cards?
   Your answer to the open half:
   Suggestion: yes and yes; and if you use none of those, they stay out.
3. **At the end of a handful, cards due back within the learn-ahead limit: shown early, as Anki does?**
   Your answer: **as Anki does** (answer 2 in [[Gofrado - where to start at 23 -00 28 November 2026|Gofrado: where to start at 23:00 (28 November 2026)]]). Written into R-25.
   Suggestion: as Anki does.
4. **Which first: short steps or new cards?**
   Your answer: settled by the night: short steps are being built now, and new cards follow once the tool exists in your server.
   Suggestion: short steps tonight, since they need nothing from your server; new cards once the tool exists.
5. **The new tool: should it take due cards as well as new, and in which decks?**
   Your answer: **yes** to both kinds, and the decks **as suggested** (answers 1 and 2 in [[Gofrado - a tool for answering new cards in your vocabulary server - what it must do 28 November 2026|Gofrado: a tool for answering new cards, in your vocabulary server: what it must do (28 November 2026)]]).
   Suggestion: built for both, switched to new cards only at first; your main deck only, as a list in your server you can lengthen.
6. **Who adds the tool, and may the lead read your AnkiConnect usage file again for the exact arguments (reading only)?**
   Your answer: the reading: **"Yes you may"**. Who adds it: you asked "How to add it? What is needed for this to happen?" (answers 4 and 3 in [[Gofrado - a tool for answering new cards in your vocabulary server - what it must do 28 November 2026|Gofrado: a tool for answering new cards, in your vocabulary server: what it must do (28 November 2026)]]). My reply is under your question there.
   Suggestion: a Claude Code session on the MacBook that you start and watch, by day; yes to the reading, so that C8's stand-in has the right shape.
7. **The older plain review on Today also writes to Anki. Retire it, so the phone has one way to answer?**
   Your answer: **yes** (answer 3 in [[Gofrado - where to start at 23 -00 28 November 2026|Gofrado: where to start at 23:00 (28 November 2026)]]). Queued as R-28.
   Suggestion (the helper's): retire it from Today; cards that cannot be answered by senses stay for Anki.
   The lead adds (19:38): and let Today's Anki card open "Review by senses" in its place, with "Review on this phone" as its button. That also mends the first finding of the interface audit: the daily sitting is four steps down under Progress, and would be one tap from Today.
8. **May the Mac ask Anki to sync with AnkiWeb at the end of a sitting, as Make cards already does, never when a full sync is needed?**
   Your answer: **as suggested**, at Begin and at the end (answer 4 in [[Gofrado - where to start at 23 -00 28 November 2026|Gofrado: where to start at 23:00 (28 November 2026)]]). Queued as R-27.
   Suggestion (the helper's): yes, at the end only.
   The lead adds (19:38): I would ask at Begin as well. A sync at the end sends your answers out. A sync at Begin brings in what you reviewed on another device, and that is the half that keeps a stale card off the phone. Both are the one call Make cards already makes, which refuses when a full sync would be needed. So my suggestion is: yes, at Begin and at the end, with the same switch that turns Make cards' sync off.

## 3. Candidate pieces for tonight, in order

**Can start with no answer from Chen: C1, C2, C3, C4.** Each is one builder session plus a reviewer, as the workshop runs.

- [ ] **C1. One day for everything** (service). **Needs: nothing.**
  - Changes: the sitting's "same day or not" (`svc/cardssitting.py:193`, `svc/cardstryout.py:49-51`) takes the hour that `svc/ankidecks.py` infers, or `GOFRADO_ANKI_DAY_START` when there is none, in the Mac's own zone at that moment. The try-out's anchor day stays for the try-out alone.
  - Tested: a stand-in clock either side of the turn; the clock changes of March and October; the Mac's zone changed; no inferred hour.
  - Could go wrong: a wrong inferred hour would drop answers or let one through on the wrong day. Keep the code's present hour as the fallback and log which source was used.
- [ ] **C2. An answer held too long is not given twice** (service and app). **Needs: nothing** (it can only refuse more).
  - Changes: each card handed out carries its count of reviews (and its queue); the phone sends it back with the opening; before asking Anki, the Mac reads the card through the door (`cardsInfo`, already a read) and, if the count grew or the card left the queue, keeps the outcome `answered_elsewhere` and does not ask. The phone says it in the closing lines beside "already done".
  - Tested: `tests/fake_vocab.py` and a stand-in door; the cases: answered elsewhere and still due; answered elsewhere and not due; in flight (R-13's case must still work); count unreadable (held).
  - Could go wrong: confusing it with R-13's in-flight check, which uses the same count. The brief must say which wins: a first asking compares with the count at hand-out; a retry compares with the count at its asking.
- [ ] **C3. Counts as Anki shows them** (service and app). **Needs: nothing.**
  - Changes: the start page and the last page take new, learning and to review from one reading (`getDeckStats`), shown as Anki splits them, and refresh at each handful. "Reviewed today" from one named source, said.
  - Tested: stand-in door; pictures of the start and last pages.
  - Could go wrong: his server's "reviewed today" and the decks page's count differ (README "Anki's decks": counted by the deck a card was in when first read). Pick one and say which on the page.
- [ ] **C4. A card that is no longer due is not shown** (service and app). **Needs: nothing.**
  - Changes: at each hand-over the Mac's answer reply lists cards of the handful that Anki now holds as buried, suspended or not due (one `findCards` narrowed to the handful, already done for the handful itself at `svc/cardsorder.py:129-135`). The phone drops them and says why ("buried by Anki", "suspended as a leech").
  - Tested: stand-in door with a sibling buried and a card turned leech between two answers.
  - Could go wrong: an extra read on every hand-over; keep it inside the answers' time budget.
- [ ] **C5. The Mac reads each answered card back** (service). **Needs: Chen's yes to design B, question 1** (the lead's note says nothing is built until then). It is harmless on its own, so it could go first if he agrees.
  - Changes: after Anki takes an answer, one `cardsInfo` of that card; the reply gains its due moment, whether still learning, its queue and tags, and the Mac's clock.
  - Tested: stand-in door and `fake_vocab.py`.
  - Could go wrong: a slow Anki makes each hand-over longer; the read must not delay holding.
- [ ] **C6. Cards come back within the handful** (app). **Needs: design B questions 1 and 2.** After C5.
  - Changes: the clock difference; a card whose moment has passed shown first; learn-ahead cards at the end; the count grows; the card says it came back.
  - Tested: pure rules in `Model/` with stand-in clocks, checks for each rule of the note.
  - Could go wrong: his server refusing a card shown early (row 5). Then the phone waits for the moment.
- [ ] **C7. The preset read from Anki** (service). **Needs: design B question 4 confirmed.**
  - Changes: `getDeckConfig` added to the door's reads (`svc/ankidoor.py:22`), mapped as `DaySettings.from_package` maps a package; defaults kept as fallback and said.
  - Tested: stand-in door. The lead must give the builder the shape of AnkiConnect's reply in the brief: builders can fetch Anki's manual and nothing else, and the manual does not document AnkiConnect.
  - Could go wrong: an older add-on made a deck of a name it did not know (README "Anki's decks"); ask only with a deck name Anki has just listed.
- [ ] **C8. The Mac's side of new cards against a stand-in of the new tool** (service). **Needs: answers to the new-tool questions 1 and 2, and the tool's exact arguments.** The tool itself is Chen's.
  - Changes: new cards read in Anki's order and mixed as the preset says; each handed out with a token; answers for new cards sent to the new tool; switched off until the tool answers.
  - Tested: stand-in of the tool only.
  - Could go wrong: building against a guessed shape. Only once the lead has the arguments.
- [ ] **C9. One way to answer** (app). **Needs: Chen's word on the older review on Today.** Retire it, or send it through the sitting's guards.

## 2. Every open question and held item

| Item | Where written | Whose move |
|---|---|---|
| **Design B for short steps**, question 1: "B, as set out?" | Bear, "a card answered Again comes back within the sitting" (`C6EDAFE4…`). Suggestion there: B | Chen |
| Question 2: at the end of a handful, show cards due back within the learn-ahead "early, as Anki does, or stop and say '2 cards come back in 6 minutes'?" | Same note. Suggestion: "as Anki does" | Chen |
| Question 3: "If the tool for new cards is built first … Which first: this, or new cards?" | Same note. No suggestion given there | Chen |
| Question 4: "The preset read at each sitting: confirm yes", and a hand-set learn-ahead number if it cannot be read | Same note. The lead took an older answer ("question 5") as yes | Chen |
| Whether the door can read the learn-ahead limit | Same note ("I will find out before the piece is written") | The lead |
| Whether his server accepts a learning card shown early within the learn-ahead. The manual defines `is:due` as review cards and learning cards that are waiting, and says nothing of the learn-ahead, so the lead's expectation is not confirmed by the manual | Same note, "What could go wrong" | Chen's trial |
| **The new-cards tool**, question 1: "Should the tool take due cards as well as new ones?" | Bear, "a tool for answering new cards" (`7E55F431…`). Suggestion: "yes, built to take both, switched to new cards only at first" | Chen |
| Question 2: "Which decks may it answer in?" | Same note. Suggestion: his main deck only, "as a list in your server that you can lengthen" | Chen |
| Question 3: "Who adds it? You, or a Claude Code session on the MacBook that you start for it and watch." | Same note. No suggestion | Chen |
| Question 4: may the lead read his own AnkiConnect usage file again for the two calls' exact arguments (reading only) | Same note. That file is in the language folder: helpers and builders must not open it | Chen, then the lead |
| Questions of the "0.42.0 note" (question 1 answered "(a)") and its "question 5" | Named in both notes; not read by me | The lead to confirm |
| The share `together` for answering by senses: about 50 openings with several senses asked and one missed are needed before the simulation can decide | `service/README.md`, "The try-out", `GET /v1/cards/tryout/summary` | Chen's sittings |
| A real switch of scheduler (by senses, or on the phone) | `svc/fsrs.py:3` ("we will simulate this first before a real switch") | Chen, after the simulation |
| An Anki package (`.apkg`) of Gofrado's own decks | `team/briefs/B-66…md:51` ("held for Chen") | Chen |
| The own decks' text file tried in Anki's File, Import, with "note type and deck" as match scope | `team/reviews/B-66.md:38`, `team/reviews/B-69.md:25` (Try later) | Chen |
| A deck name with `::` makes a subdeck on import | `team/reviews/B-66.md:45` | Chen (to know) |
| Several tags in the text file's tags column: the manual does not say how they are told apart | `team/reviews/B-66.md:39` | Open |
| A phone screen for own decks | `team/briefs/B-69…md:7` ("no screen for the decks yet") | The lead, later |
| R-19: the lit sentence in Naples yellow, and a sheet of colour schemes to choose from | `team/briefs/R-19…md:58` (Must try) | Chen |
| Marks and flags set on the phone never reach Anki | `app/Model/CardsSitting.swift:330`. I found no question about changing it | Chen, if he wants it |
| A sync at the end of a sitting | Not written anywhere I read | Chen |
| The older plain review on Today still writes to Anki | Not written as a question anywhere I read | Chen |
| The three Project documents | Not read: no Projects tool here | The lead |

## 4. What cannot be done tonight, and why

- [ ] **The new-cards tool, real time taken, a guard by token, and exact times on the buttons**: each needs the second tool in Chen's own server, which no Claude session changes. Unless Chen adds it himself or starts a watched session on the MacBook.
- [ ] **Any trial against his real Anki**: no session touches his Anki. Each piece's first real use is his, on his phone, with Anki beside him.
- [ ] **Undo of an answer Anki has, setting flags, marks or suspension from the phone**: writes to his collection that he has not allowed; each would need his server.
- [ ] **Scheduling on the phone alone, and scheduling by senses**: held by Chen until the simulation can decide, and that needs about 50 suitable openings from his sittings.
- [ ] **An `.apkg` of own decks**: held for Chen (B-66).
- [ ] **Checks against Anki's source** (other sort orders, burying rules, the hash): builders can fetch only Anki's manual, and the code is AGPL: read, not copied. Only the lead can read it, and only as a reference.
- [ ] **The three Project documents**: not read here.

## 5. Risks to his real collection, and the walls

**The walls today** (from `team/rules/permissions.md`, `team/rules/common.md` and the code):

- [ ] Nothing of Chen's is on the Studio; a shell command there "cannot reach any host"; the sandbox's own proxy refuses (`permissions.md`, "What runs unasked", and the Remote Control test of 28 November)
- [ ] A piece may not write to Anki or to the knowledge base, and `finish.py` is not changed (`common.md`, "Not to do")
- [ ] The service's tests point AnkiConnect at port 9, so no test reaches an Anki open where it runs (README "The sitting that counts")
- [ ] The door lets four reads through and refuses anything else before it is sent (`svc/ankidoor.py:22`)
- [ ] Answers reach Anki only through his server's `anki_answer_card`, which refuses a card not due and holds when Anki's review screen is open (`svc/cardssitting_api.py:271-299`)
- [ ] R-13: an answer in flight is not asked twice (`svc/cardssitting_api.py:227-270`); an answer whose day has turned is dropped (`:214`)
- [ ] Code reaches `main` only by Chen's merge; `push` refuses `main` of app and service; the deploy is his

**The risks**

- [ ] **A second answer to one card** after a review on another device (row 21). Open today; C2 closes it
- [ ] **An answer filed on the wrong day**, or dropped, if he travels or changes Anki's hour (row 1). Open today; C1 closes it
- [ ] **A learning card shown early** may be refused or taken (design B). Only his trial shows which
- [ ] **Time studied is wrong** in his statistics for every answer from the app (row 19). Already in his history; FSRS does not use the time taken, as far as I know (not verified)
- [ ] **Two paths that write** (row 26)
- [ ] **A read that writes**: an older AnkiConnect made a deck when asked about an unknown name (README "Anki's decks")

**Candidates that lean on a wall**

- [ ] C5 and C7 widen the door (one action each). They lean on the door's list and on the reviewer reading it. Each must be a pure read, and C7 must name only a deck Anki has just listed
- [ ] C2 and C4 lean on R-13's count of reviews; C2 must not weaken it
- [ ] C1 changes the `day_turned` guard itself: the reviewer must check the fallback
- [ ] C8 leans on the guards of a tool that does not exist yet

## 1. What "compatible with Anki" means here: behaviour by behaviour

Columns: **Anki's rule** (and whether I read it today); **Gofrado today** (file:line); **Match** (same, different, missing, or by design); **What it would take**; **Who** (stand-ins: a builder session can build and test it with stand-ins only; server: needs a change in Chen's own vocabulary server; decision: needs Chen's answer first).

| # | Behaviour | Anki's rule | Gofrado today | Match | What it would take | Who |
|---|---|---|---|---|---|---|
| 1 | When a day starts; time zones | The hour at which the next day's cards begin to show; 4 AM by default; "the start of the next day is relative to your current time zone". Manual, read today: [Preferences](https://docs.ankiweb.net/manual/preferences) | The sitting's day is a fixed hour in a fixed zone, with a fixed anchor day: `svc/cardstryout.py:49-51`, used by `svc/cardssitting.py:193` and the `day_turned` refusal at `svc/cardssitting_api.py:214`. The decks page infers the hour from Anki's `rated:` searches: `svc/ankidecks.py:238`. `svc/fsrs.py:171` defaults to 4. The phone's port takes the hour as an argument: `app/Model/Fsrs.swift:52` | Different: right only while the hour and zone in code are his and he is at home | One source for the hour (the decks page's inferred hour, else a setting), the Mac's own zone at the moment, and no anchor needed for "same day or not". Tests across the turn, across the clock change in March and October, and with the zone changed | Stand-ins |
| 2 | Which cards are due | Due cards are "review cards and learning cards waiting to be studied" (search `is:due`). Suspended and buried cards are hidden. Manual, read today: [Searching](https://docs.ankiweb.net/manual/searching), [Studying](https://docs.ankiweb.net/studying.html) | Search `(deck:"…") is:due -is:suspended -is:buried`: `svc/cardsorder.py:40`. Reviews and learning only | Same for reviews and learning; new cards missing (row 4) | Nothing for reviews | None |
| 3 | The order of the day (display order settings) | Gather order, sort order, new/review order, interday learning/review order, review sort order (due date then random by default; others by interval, ease, retrievability, overdueness). Manual, read today: [Deck Options, Display Order](https://docs.ankiweb.net/deck-options.html) | Anki's order rebuilt on the Mac: learning due now, then reviews and interday learning by due day and `fnvhash(id, mod)`, mixed as the preset says, then learning within the learn-ahead (`svc/cardsorder.py:1-25`, rules in `svc/cardsday.py`). Only "Due date, then random" and "Due date, then deck" are modelled (`svc/cardsday.py:53-66`). The hash rule was read in Anki's source by an earlier piece; I did not verify it | Same for his current preset, as far as R-11 claims; different the day he picks another sort order | Read the preset (row 16); model other sort orders only if he uses them | Decision (does he use others?) |
| 4 | New cards | New cards per day; gather and sort orders; mixed with reviews as set. Manual, read today: [Deck Options](https://docs.ankiweb.net/deck-options.html) | Left out on purpose: "New cards are not in it: they stay in Anki." (`app/Model/CardsSitting.swift:329`). His server's answer tool refuses a card that is not due, and a new card is never due (`svc/cardsorder.py:22-24`) | Missing | The second answer tool in his server (Bear note "a tool for answering new cards"), then the Mac reads new cards in order and mixes them; the phone needs nothing new but the counts | Server, then stand-ins |
| 5 | Learning and relearning steps; short steps | Steps are delays written with spaces between them; Again goes back to the first step; Hard on the first step is an average of the first two. Relearning steps work alike for lapsed cards. Learning cards get "up to 5 minutes of extra delay" that the buttons do not show. Learn-ahead limit, default 20 minutes: learning cards can be shown early when under it. Manual, read today: [Deck Options](https://docs.ankiweb.net/deck-options.html), [Studying, Fuzz Factor](https://docs.ankiweb.net/studying.html), [Preferences](https://docs.ankiweb.net/manual/preferences) | Anki applies the steps when it takes the answer. But the handful of twenty is fixed once read (`app/Model/CardsSitting.swift:495`), so a card answered Again is seen again only in the next handful. The Mac's model of steps (`svc/cardsday.py:241-310`, `Sitting`) is not used in the live sitting | Different | Design B: the Mac reads the card back after each answer (due moment, still learning, its clock); the phone puts it back in the handful when due, and shows learn-ahead cards at the end | Decision (design B, questions 1 to 4 of that note), then stand-ins |
| 6 | Steps that cross the day's start | "A step crossing a day boundary is converted to days." Manual, read today: [Deck Options](https://docs.ankiweb.net/deck-options.html) | Anki does it on the answer. The Mac's model takes such a card out of today (`svc/cardsday.py:304`) | Same (Anki decides) | Nothing, once design B reads Anki's own due moment | None |
| 7 | Graduating and easy intervals | Graduating interval: days after Good on the last step; easy interval at least as long. Manual, read today: [Deck Options](https://docs.ankiweb.net/deck-options.html). Whether FSRS ignores them: not verified | Anki decides. The phone shows only the words it is told: "Anki took Hard: back in 4 days" (fixture text, `app/Model/CardsSitting.swift:352-363`) | Same (Anki decides) | Nothing | None |
| 8 | FSRS: desired retention, memory state, parameters | Desired retention default 90%, stay below 97%; keep all learning and relearning steps under one day; do not set parameters by hand, Optimize instead; rescheduling cards on a change is off by default. Manual, read today: [Deck Options, FSRS](https://docs.ankiweb.net/deck-options.html). FSRS-6: 21 parameters; recall (1 + factor t/S)^(−w20); a same-day review moves S by e^(w17 (G − 3 + w18)) S^(−w19). Read today: [FSRS wiki, The Algorithm](https://github.com/open-spaced-repetition/awesome-fsrs/wiki/The-Algorithm) | FSRS-6 written afresh, on the Mac (`svc/fsrs.py:1-45`) and the phone (`app/Model/Fsrs.swift:1-30`), with the short-term rule, said to agree with the reference package; neither is used live: Anki schedules every answer. The phone's FSRS and day model (`app/Model/CardsDay.swift`) are used only by the checks | Same (Anki decides); the ports are groundwork | Nothing tonight. Scheduling on the phone alone would need a way to put answers into Anki's history: not possible through the answer tool as it is | Decision (held: "we will simulate this first before a real switch") |
| 9 | The four answers | Again, Hard, Good, Easy, with their meanings. Manual, read today: [Studying, Answer Buttons](https://docs.ankiweb.net/studying.html) | Answered sense by sense; the card's answer is the worst of its senses (`app/Model/CardsTryout.swift:876-882`), sent to Anki as one rating | By design: a card's rating is Anki's; how it is reached is Gofrado's | Nothing | None |
| 10 | Times shown on the answer buttons | Each answer button shows when the card would next be due if that button were chosen. Manual, read today: [Studying](https://docs.ankiweb.net/studying.html) | None shown before answering; after, the words his server sends ("back in 4 days", "still learning") | Missing | Best: the new tool's `scheduling.predict` (as the lead's note describes it; not verified by me). Second best: the Mac's FSRS from the card's memory state and preset, which would differ from Anki's by fuzz and the load balancer, so not exact | Server (exact), or decision (approximate) |
| 11 | Burying siblings | Three settings: bury new siblings, bury review siblings, bury interday learning siblings. The Studying page says automatic burying covers new and review siblings and leaves learning cards alone: the two pages differ on interday learning. Manual, read today: [Deck Options, Burying](https://docs.ankiweb.net/deck-options.html), [Studying](https://docs.ankiweb.net/studying.html) | Buried cards are left out of the search (`svc/cardsorder.py:40`). Burying within a sitting is not modelled (`svc/cardsday.py:36`: off in his preset, one card a note) | Same while every note has one card; different for a note of several cards: a sibling already in the handful can still be shown | C4, or the read-back of design B | Stand-ins |
| 12 | Leeches | A card forgotten until a lapse counter reaches the threshold (8 in the manual's example) is tagged `leech` and, if set so, suspended; warnings again every half threshold. Manual, read today: [Leeches](https://docs.ankiweb.net/manual/leeches). The default value is not stated as such there | Anki does it when it takes the answer. The phone is not told; a later answer to that card would be refused; the next handful leaves it out (`svc/cardsorder.py:40`) | Same in effect; the phone says nothing | C4, or the read-back (C5) and one line on the phone: "Anki suspended this card as a leech" | Stand-ins |
| 13 | Suspended cards | A suspended card, or all of a note's cards, stays out of review until unsuspended by hand. Manual, read today: [Studying](https://docs.ankiweb.net/studying.html) | Left out of the search. The phone cannot suspend | Same for reading; missing for doing | A write: needs a tool in his server | Server and decision |
| 14 | Flags and marks | Flags 0 to 7 (red, orange, green, blue, pink, turquoise, purple). Mark adds the tag "marked". Manual, read today: [Searching](https://docs.ankiweb.net/manual/searching), [Studying](https://docs.ankiweb.net/studying.html) | Read and shown: flag from `flags & 7` (`svc/cardstryout.py:349-357`), "marked" by a search (`svc/cardsorder.py:133`). Changed on the phone, they go only to the Mac's trial file: "Marks and flags stay on your Mac. Nothing of them is sent to Anki." (`app/Model/CardsSitting.swift:330`, `app/Service/CardsTryoutModels.swift:97-99`) | Same for reading; different for setting | Writes through his server. The session's list of tools suggests his server has tools named for flags and tags; I saw only names and did not call or read them | Server and decision |
| 15 | Daily limits; limits of parent decks | New cards/day, maximum reviews/day; per deck limits for this deck or for today only; new cards may ignore the review limit; limits may start from the top deck (off by default: parent limits do not apply when a subdeck is studied). Manual, read today: [Deck Options, Daily Limits](https://docs.ankiweb.net/deck-options.html) | No more reviews are taken than Anki's own count, from `getDeckStats` (`svc/cardsorder.py:101`). Parent limits left out (`svc/cardsday.py:37`) | Same for one deck studied by itself, which is Anki's default | Only if he studies a parent deck or turns limits from the top deck on | Decision (does he?) |
| 16 | Deck options and presets | Options live in presets, and a change to a preset applies to every deck that uses it. Learn-ahead is a preference, not a preset option. Manual, read today: [Deck Options, Presets](https://docs.ankiweb.net/deck-options.html), [Preferences](https://docs.ankiweb.net/manual/preferences) | Written into the code as defaults (`svc/cardsday.py:53-66`), used when none is given (`svc/cardsorder.py:95`). A reader of a package's presets exists (`svc/cardsday.py:68`, `svc/ankipkg.py`). The door lets four reads through, not the preset's (`svc/ankidoor.py:22`) | Different the day he changes a setting | C7. Whether the learn-ahead limit can be read: not verified | Decision (question 4 of design B; the lead took the old answer as yes), then stand-ins |
| 17 | Filtered decks | Cards keep a home deck and return to it; answers reschedule by default; suspended and buried cards are not pulled in; home deck's learning steps. Manual, read today: [Filtered Decks](https://docs.ankiweb.net/filtered-decks.html) | Not handled (`svc/cardsday.py:37`). Whether a card in a filtered deck is still found by the `deck:` search of its home deck: not verified | Missing | Only if he uses filtered decks for these cards | Decision (does he?) |
| 18 | Undo | Edit, Undo takes back the last thing done; how far back it goes is not said. Manual, read today: [Browsing](https://docs.ankiweb.net/browsing.html) | Undo on the phone goes back only into cards not yet passed to Anki: one card behind (`app/Model/CardsSitting.swift:115-128`); "a review cannot be taken back: undo goes back no further." (`:331`) | Different, deliberately | An undo in Anki would need a tool in his server; risky | Server and decision; I suggest not |
| 19 | What a review writes (the review log) | The manual says Card Info shows a card's history of reviews but does not list its fields. Manual, read today: [Browsing](https://docs.ankiweb.net/browsing.html). The fields as the repository's own package reader has them: time in ms (the id), card, answer 1 to 4, interval (days if positive, seconds if negative), last interval, factor, time taken in ms, kind (`svc/ankipkg.py:261-270`). Not verified against the manual | Sent: card id, rating, session "duo-app", a note of the senses' answers (`svc/cardssitting_api.py:271-272`). Not sent: time taken (`totalMs`, kept on the phone, `app/Service/CardsTryoutModels.swift:95`), moment answered (`at`). Anki dates the review when the Mac passes it, one card behind or later if held; an answer whose day has turned is dropped (`svc/cardssitting_api.py:214`). The lead's note says Anki records each answer from the app as taking almost no time | Different: time taken wrong; moment late by minutes | The new tool with the real time taken (`scheduling.answer`, as the lead's note describes it) | Server |
| 20 | Counts shown: due now, done today | The study overview counts cards in three kinds: new, learning, and to review. Manual, read today: [Studying](https://docs.ankiweb.net/studying.html). How Anki counts "studied today": not verified | Start page: "Anki says: N to review · N learning. Reviewed today: N." from his server's due summary (`app/Views/CardsReview/CardsSittingStart.swift:64`, `app/Model/CardsSitting.swift:336`, `svc/finish_api.py:425-428`); the handful's `due` from `getDeckStats` (`app/Model/CardsSitting.swift:76`). New not shown. Two sources for one page | Partly same | C3 | Stand-ins |
| 21 | Syncing with AnkiWeb; both moved | Reviews and note edits merge; a card reviewed on two devices keeps both reviews in its history and "the state it was when it was most recently answered"; a one-way sync keeps one side only; changes to note format cannot be merged; media always merged. Manual, read today: [Syncing](https://docs.ankiweb.net/syncing.html) | The sitting does not sync; the phone says "To go on in Anki on another device, sync Anki on the Mac first." (`app/Model/CardsSitting.swift:332`). Make cards does sync (README "Make cards"). An answer held on the phone is passed later with no check that the card was answered elsewhere meanwhile; R-13's count check covers only a retry of the same answer (`svc/cardssitting_api.py:227-270`) | Different: a second answer can be recorded | (a) C2. (b) A sync at the end of a sitting | (a) Stand-ins; (b) decision |
| 22 | Note types, templates, cloze | A note type defines fields and card types; each card type has a question and an answer template; Cloze is built in. Manual, read today: [Getting Started](https://docs.ankiweb.net/getting-started.html) | Only his own note type is answered by senses, built from its fields, not its templates; anything else is "left for Anki" and counted (`svc/cardssitting.py:128-136`, `app/Model/CardsSitting.swift:388-392`). The older review on Today shows plain text (`app/Views/AnkiView.swift:99`; README "Anki from the phone") | By design for senses; missing for other types | Show Anki's own rendered card for other types, read only | Decision |
| 23 | A card's and a note's time of change | Two columns: card modified (a review changes it) and note modified (a field edit). Manual, read today: [Browsing](https://docs.ankiweb.net/browsing.html) | The card's `mod` is read (`cardsModTime`) and used for the order and to know which cards to read again (`svc/cardsorder.py:1-20`). The note's is not used: a note edited during a sitting shows its old text | Same for cards; missing for notes | Optional: read `mod` again before showing | Stand-ins |
| 24 | Tags | "marked" (Studying); `leech` (Leeches). Manual, read today | Reads "marked" only. Own decks' export tags `gofrado` and the deck (README "Gofrado's own decks") | Partly | Read `leech` with row 12 | Stand-ins |
| 25 | Media | Media changes always merged in sync. Manual, read today: [Syncing](https://docs.ankiweb.net/syncing.html) | Not carried: "Pictures, audio and a card's own styling are not carried over." (README "Anki from the phone"); the try-out counts what is lost (README "The try-out") | Missing | A read of the picture through the door; widens it | Decision |
| 26 | Two ways to answer from the phone | (Gofrado's own matter) | The sitting by senses, and the older plain review on Today (`app/Views/AnkiView.swift:9`, `:99`, route `svc/finish_api.py:462`), each writing to Anki | Different paths, different guards | C9 | Decision |

## Sources

- Anki manual, read 28 November 2026: [Deck Options](https://docs.ankiweb.net/deck-options.html), [Studying](https://docs.ankiweb.net/studying.html), [Preferences](https://docs.ankiweb.net/manual/preferences), [Leeches](https://docs.ankiweb.net/manual/leeches), [Searching](https://docs.ankiweb.net/manual/searching), [Filtered Decks](https://docs.ankiweb.net/filtered-decks.html), [Syncing](https://docs.ankiweb.net/syncing.html), [Browsing](https://docs.ankiweb.net/browsing.html), [Getting Started](https://docs.ankiweb.net/getting-started.html)
- FSRS, read 28 November 2026: [The Algorithm (awesome-fsrs wiki)](https://github.com/open-spaced-repetition/awesome-fsrs/wiki/The-Algorithm)
- Bear, read only: "a card answered Again comes back within the sitting, a design for your decision" (`C6EDAFE4-023B-4029-AA31-0D96078B3316`); "a tool for answering new cards, in your vocabulary server: what it must do" (`7E55F431-8BDC-47B6-93F4-FD52F2A1995F`)
- Code: `/home/claude/work/ui/Gofrado/`, `/home/claude/work/ui/service/`; team files: `/home/claude/team/`