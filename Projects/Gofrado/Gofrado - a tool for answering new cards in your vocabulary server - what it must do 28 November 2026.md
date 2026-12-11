# Gofrado: a tool for answering new cards, in your vocabulary server: what it must do (28 November 2026)
#gofrado/cards

From the lead, 28 November 2026, 00:56. You chose door (a) for new cards: "A second answer tool in your own vocabulary server, using AnkiConnect's API v1." The server is yours and no chat changes it. This page says what the tool must take, do and answer, so that you can add it, or start a session on the MacBook to add it under your eye. The Mac's side and the phone's side are ours, and come after.

## Why a second tool

- Your `anki_answer_card` first asks Anki whether the card is due, with Anki's own search. A new card is never due in that sense, so it is refused. That guard is right for reviews and should stay as it is.
- AnkiConnect's API v1 on your Mac (as your own `improvement/ANKICONNECT_USAGE.md` describes it, and as paper S-21 set out) can say what each button would do to a card and hand back a token (`scheduling.predict`), and can answer with the real time taken, refusing if the card has changed since the token was given (`scheduling.answer`).
- Two things come free with that door. **A card cannot be answered twice:** the second try carries a stale token and Anki itself refuses it. **The time taken is real:** tonight's look at the review log showed that every answer sent by the app is recorded by Anki as taking under 0.3 seconds, so Anki's "time studied" undercounts.

## What the tool takes

| Name | What |
|---|---|
| the card's id | a number, as Anki has it |
| the answer | 1 to 4: Again, Hard, Good, Easy |
| the token | what `scheduling.predict` gave for this card when it was handed out |
| the time taken | milliseconds on the phone, from the card shown to its last sense answered; the tool caps it at a figure you choose |
| a session name and a note | as `anki_answer_card` takes them today ("senses: again good good") |

## What it does, in this order

- [ ] **Refuses if Anki's review screen is open**, in the same words as `anki_answer_card`.
- [ ] **Checks the card with reads:** it exists; it is in a deck you allow (Vocabulary, to begin with); it is not suspended or buried; **it is new**. Anything else is refused with a plain reason. (Whether it should also take due cards is the first question below.)
- [ ] **Answers through `scheduling.answer`** with the card, the answer, the time taken and the token. If Anki says the card has changed since the token, the tool refuses and says "changed": nothing is written.
- [ ] **Reads the card once more** and answers.

## What it answers

- [ ] The outcome: answered, or refused with one of: review screen open, not found, not in an allowed deck, suspended or buried, not new, changed, Anki shut.
- [ ] The answer as Anki took it, and "back in ..." in the words `anki_answer_card` uses now.
- [ ] **The card's next moment in seconds, and whether it is still learning.** This is what the short-steps design needs, and it saves the Mac a read.
- [ ] The card's count of reviews after the answer.

## What it never does

- [ ] It changes no note, no tag, no flag and no other card. It does not sync, and it does not undo.
- [ ] It answers one card a call.

## What we build after it exists

- [ ] The Mac reads the day's new cards in Anki's order and mixes them into a handful as your preset says, by reads only, and asks for each card's token when it hands the card out.
- [ ] The phone can then show under each button what Anki would do ("10 min", "1 day", "4 days"), as Anki's own reviewer does, since the same read gives it.
- [ ] Tests on our side use a stand-in for your tool. Its first real answer is yours, on your phone, with Anki beside you.

## Yours to decide

1. **Should the tool take due cards as well as new ones?** Then every answer from the app could go through it, each with its real time and Anki's own guard against a second answer, and `anki_answer_card` would stay for your tutor.
   > My suggestion: yes, built to take both, switched to new cards only at first.

   Your answer: yes
   > The lead, 29 November, 00:19: so it is written below: built to take new cards and due cards, with due cards switched off at first.

2. **Which decks may it answer in?**
   > My suggestion: Vocabulary only, as a list in your server that you can lengthen.

   Your answer: as suggested
   > The lead, 00:19: one list at the top of the file, holding Vocabulary alone, that you lengthen by hand.

3. **Who adds it?** You, or a Claude Code session on the MacBook that you start for it and watch.

   Your answer: How to add it? What is needed for this to happen?
   > The lead, 00:19. Three things are needed, and only the middle one is yours.
   > - [x] **From me, done tonight:** the exact shape of the two calls, read from the file you allowed, and a brief for a session, in the section below ("The brief for the session that adds it")
   > - [ ] **From you, once, about 45 minutes at the MacBook, by day:** open Terminal, `cd ~/Library/CloudStorage/Dropbox/_claude/cowork/language && claude`, and give that session the brief by pasting the section below. Watch it work: it changes three files of your server and adds tests, and it must not call the new tool against your real Anki. When it is done, quit and reopen the Claude desktop app so that the vocabulary server loads the new tool
   > - [ ] **The first real answer, by your own hand:** the last list of the brief. One new card of your choosing, answered once, and a look at its history in Anki
   > - [ ] **Then ours, two pieces in the workshop:** the Mac reads the day's new cards in Anki's order and asks Anki what each button would do when it hands a card out; the phone shows new cards in the sitting and the time under each button. Both are tested against a stand-in of your tool, as always
   > Why a session of your own and not the workshop: the vocabulary server lives in the language folder beside your knowledge base and your Anki, where no workshop session may go. The Studio holds none of it, by your rule.

4. **Before it is written, may I read `improvement/ANKICONNECT_USAGE.md` again for the exact arguments of the two calls**, so that this page can name them? Reading only.

   Your answer: Yes you may
   > The lead, 00:19: read, reading only, and nothing of a card printed. I read three things, and say so because you named one: the usage file's section of 15 November; the schema file it points to (`improvement/ankiconnect_v1_describe_20261115.json`), for the two calls alone; and how `anki_answer_card` is written today in `scripts/vocab/server.py` and `anki_tutor.py`, so that the new tool can refuse in the same words. The calls are set out in the brief below.
## The brief for the session that adds it (the lead, 29 November, 00:19)

Paste this whole section to a Claude Code session started in the language folder. It is written for that session. Related: [[Gofrado - Anki compatibility where things stand 28 November 2026|Gofrado: Anki compatibility, where things stand (28 November 2026)]], rows 4, 10 and 19 of its table.

**You are adding one tool to Chen's vocabulary server. He is watching. Change only what this brief names.**

**What is there** (read it first):

- `scripts/vocab/server.py`: the tools. `anki_answer_card` is the one tool that changes Anki's scheduling today
- `scripts/vocab/anki_tutor.py`: `answer_card`, with its guards and its log line (`improvement/tutor/review_log.jsonl`)
- `scripts/vocab/ankiconnect.py`: the wrapper for AnkiConnect's older actions
- `improvement/ankiconnect_v1_describe_20261115.json`: AnkiConnect 26.10's API v1, as `api.describe` gave it. It is JSON-RPC 2.0 at `http://127.0.0.1:8765/api/v1`

**The two calls of API v1** (from that file):

| Call | Takes | Gives |
|---|---|---|
| `scheduling.predict` | `cardId` | `stateToken`, and for each answer its `rating`, a `label` such as "10d", and an `interval` with `value` and `unit` |
| `scheduling.answer` | `cardId`, `stateToken`, `rating` ("again", "hard", "good", "easy"), `elapsedMs` | `reviewId`, and `scheduling` with `type`, `queue`, `due`, `intervalDays`, `learningIntervalSeconds`, `remainingSteps`, `repetitions`, `lapses` |

**What to add:**

- [ ] In `ankiconnect.py`: one method that makes a JSON-RPC 2.0 call to `/api/v1` and raises `AnkiConnectError` on any failure, as the older calls do
- [ ] In `anki_tutor.py`, at the top, three named values: the decks the new tool may answer in (a list holding "Vocabulary" alone), whether it takes due cards as well as new ones (off), and the most time it records for one answer in milliseconds (60000)
- [ ] In `anki_tutor.py`: a function that answers one card through `scheduling.answer`. In this order, each refusal answered as `answer_card` answers a refusal (`answered` false, with a plain `reason`), and nothing written:
  - Anki's review screen is open: refused, in the very words `answer_card` uses
  - the rating is not one of the four
  - the card does not exist; it is not in an allowed deck; it is suspended or buried
  - it is not new, and due cards are switched off; or it is neither new nor due
  - then `scheduling.answer` with the card, the token, the rating and the time taken, cut to the most allowed
  - Anki refuses because the card changed since the token was given: refused, the reason beginning "changed"
- [ ] After an answer Anki took, read the card once more and return: `answered` true; `rating` and `next` in the words `answer_card` returns; `learning` (true when the card is in learning within the day); `due_at` (the moment it is due, in seconds, when `learning` is true); `reps` (its count of reviews now); `review_id`
- [ ] The same line in `improvement/tutor/review_log.jsonl` that `answer_card` writes, with the time taken added
- [ ] In `server.py`: one tool, `anki_answer_new_card(card_id, rating, token, elapsed_ms, session, note)`, with a description in the manner of `anki_answer_card`'s, saying plainly that only the rating Chen gave himself is recorded. Add it to the list at the top of the file
- [ ] Tests beside the server's own, with a stand-in for AnkiConnect and never the real Anki: each refusal; a token Anki calls stale; the cut of the time; the log line; a new card answered

**Not to do:**

- [ ] Do not call the new tool, or `scheduling.answer`, against the real Anki. Reads are allowed
- [ ] Do not change `anki_answer_card`, any other tool, any note or card, the knowledge base, or any file outside `scripts/vocab/` and its tests
- [ ] No sync, no undo, no tags, no flags

**When it is done, Chen's own first answer:**

- [ ] Quit and reopen the Claude desktop app, so the server loads the tool
- [ ] In Anki, pick one new Vocabulary card you do not mind answering, and note its id (Browse, the card's Info)
- [ ] Ask Claude on the Mac for that card's `scheduling.predict` (a read), then to answer it Good through `anki_answer_new_card` with the token and a time of some seconds
- [ ] In Anki, open the card's Info: one review, with that time, and the card in learning
- [ ] Tell the lead it worked, and what the tool returned

**For the lead afterwards:** the Mac's side asks `scheduling.predict` itself, through its door for reads, when it hands a card out (one more read on that door's list, by a piece of its own), and sends the token back with the answer. So the session adds one tool and no second one.
