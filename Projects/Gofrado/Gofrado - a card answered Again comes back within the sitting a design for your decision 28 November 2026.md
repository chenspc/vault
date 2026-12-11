# Gofrado: a card answered Again comes back within the sitting, a design for your decision (28 November 2026)
#gofrado/cards

From the lead, 28 November 2026, 00:54. From your note on 0.42.0's sitting: "We need to think if there is a way to better mimic the Anki short-term scheduling. Often, Anki brings back a "learning" or "again" cards in 1m/10min or similar short time frames that is well within the time needed for 20 cards. This causes the scheduling of our app different from the Anki official app. … maybe we could sync time and use a local timer and cache to resolve this."

A design, not a piece. Nothing is built until you have answered the questions at the end. Nothing here was tried against your Anki.

## What happens now

- The phone asks the Mac for a handful of twenty. The Mac reads the due cards from Anki and puts them in Anki's own order **as it stands at that moment**: learning cards whose time has come; then the day's reviews; then learning cards due within the learn-ahead limit.
- Each answer goes to Anki at once (unless "Clear and Send" is on). Anki then sets the card's next time. For Again that is a step of the preset: the Mac has "1m 10m" for learning and "10m" for relearning, as read from your preset in May.
- The phone is told only words about that ("back in 4 days", "still learning"). It does nothing with them. **The handful is fixed once read.**
- So a card answered Again is seen again only when the next twenty are read. Anki's own reviewer looks again after every answer: a learning card whose time has come goes first, and when nothing else is left it shows the ones due within the learn-ahead limit early.

## Three ways to follow Anki

| Way | How | For | Against |
|---|---|---|---|
| **A. One card at a time** | After each answer the phone asks the Mac what is next | Exactly Anki's order, always | A round trip before every card. A slow moment on the link is felt at each card |
| **B. The phone keeps time** (your suggestion) | The Mac tells the phone the moment Anki gave the card; the phone puts the card back into the handful when that moment comes | No extra waiting. Works while the handful lasts | The phone holds a small piece of Anki's schedule for some minutes. Rules below keep that honest |
| **C. Shorter handfuls** | Eight in place of twenty | Trivial | Only narrows the gap |

**My suggestion: B.**

## B in full

**What the Mac adds**

- [ ] After Anki takes an answer, the Mac reads that one card back from Anki (a read, through the door R-11 already uses) and tells the phone: still learning or not, **the moment it is due** in seconds, and **the Mac's own clock** at that instant.
- [ ] Nothing is worked out from the steps. The moment is Anki's, read after the fact.

**What the phone does**

- [ ] It keeps the difference between the Mac's clock and its own, from each reply, so that neither clock needs to be right.
- [ ] Before showing the next card of the handful, it looks at the cards that have come back: one whose moment has passed is shown first, the earliest first. This is Anki's rule.
- [ ] When the rest of the handful is done, the cards that came back and are due within the learn-ahead limit are shown, earliest first, even a little early. This too is Anki's rule. Those further off are left: the next twenty will have them.
- [ ] The count at the top grows by one when a card comes back, and the card says it has come back, so that a second sight of it is no surprise.

**The rules that keep it honest**

- [ ] **A card comes back only on the Mac's word.** An answer the phone is still holding (the Mac out of reach, Anki shut) brings nothing back. This is what stops the same card being answered twice before the first answer is known to have landed.
- [ ] **A card that comes back is a new showing with a new answer.** The check that a card cannot be rated twice (R-13) reads the card's count of reviews before asking Anki, so a second, real answer is told from a repeat of the first.
- [ ] With "Clear and Send" on, answers leave only at Send, so nothing comes back before it.
- [ ] Nothing of this is kept when the app is closed. The next twenty are read from Anki afresh, and Anki has every card in its right place.
- [ ] "Another twenty" is unchanged: it reads Anki again.

## The preset's settings

Following Anki this closely leans on two numbers that are yours to change in Anki: the learn-ahead limit, and how learning cards and reviews mix. The Mac has them as read in May. Your answer to the old question 5 pointed here, and I have taken it as yes: the Mac should read them at each sitting.

- [ ] The preset's own part (the steps, the day's limits, the orders): AnkiConnect has a call that gives a deck's preset, and I expect all of these to be in it. I have not looked at what it returns for your deck.
- [ ] **Not checked:** whether the door the Mac uses can read the learn-ahead limit, which belongs to the collection and not to the preset. If it cannot, that one number stays a setting on the Mac that you change by hand if you ever change it in Anki. I will find out before the piece is written.

## What it would take

- [ ] One piece on the Mac: the read after an answer, the two new fields in the reply, the preset read at each sitting. Tests with stand-ins only.
- [ ] One piece on the phone: the cards that come back, their order, the count, the words. The order is worked out where the checks can reach it, with cases for each rule above.
- [ ] Your trial: a sitting beside Anki on the Mac, as you did for the order. **No chat will run it against your Anki.**

## What could go wrong

- **Your server may refuse a card shown a little early.** Anki's reviewer shows a learning card before its moment when nothing else is left. Your `anki_answer_card` asks Anki whether the card is due before answering (its guard uses Anki's own search, `is:due`, as I read in your `anki_tutor.py` on 26 November). As far as I know Anki's search counts a learning card within the learn-ahead limit as due, and the Mac's handful already gets such cards from the same search. So I expect it to be taken. If your trial shows a refusal, the phone waits for the moment and says so.
- **Two clocks.** Handled by the difference, as above. A phone that sleeps mid-handful wakes with the moments still right.
- **A longer handful.** With several Agains a handful of twenty becomes twenty-five showings. That is Anki's own behaviour, and what you asked for.

## Yours to decide

**Synchronised by the lead, 29 November, 00:16.** You answered these in [[Gofrado - where to start at 23 -00 28 November 2026|Gofrado: where to start at 23:00 (28 November 2026)]]. The answers are copied here so that this note is closed, and the pieces are being built tonight: R-24 (the Mac reads each answered card back) and R-25 (the phone brings the card back).

1. **B, as set out?**

   Your answer: **yes** (answer 1 in [[Gofrado - where to start at 23 -00 28 November 2026|Gofrado: where to start at 23:00 (28 November 2026)]]).

2. **At the end of a handful, with cards due back within the learn-ahead limit:** show them early, as Anki does, or stop and say "2 cards come back in 6 minutes"?
   > My suggestion: as Anki does. It is the behaviour you are asking to match.

   Your answer: **as Anki does** (answer 2 there).

3. **If the tool for new cards is built first** (question 1 of the 0.42.0 note, your answer (a); its page is a note of its own tonight), its reply can carry the card's next moment, and the extra read here is not needed. **Which first: this, or new cards?**

   Your answer: settled by the night: this first. New cards follow once the tool exists in your server: see [[Gofrado - a tool for answering new cards in your vocabulary server - what it must do 28 November 2026|Gofrado: a tool for answering new cards, in your vocabulary server: what it must do (28 November 2026)]].

4. **The preset read at each sitting: confirm yes**, and if the learn-ahead limit cannot be read through the door, is a number you set by hand on the Mac acceptable?

   Your answer: the reading of the preset is covered by your answer 9 of 25 November ("read as many of them as possible"), and R-26 is queued on it. The learn-ahead limit is not part of a preset, so R-26 keeps it as a number on the Mac (20 minutes, Anki's own default) that you can change by a setting. Say if that does not suit, in [[Gofrado - Anki compatibility where things stand 28 November 2026|Gofrado: Anki compatibility, where things stand (28 November 2026)]], question 2.