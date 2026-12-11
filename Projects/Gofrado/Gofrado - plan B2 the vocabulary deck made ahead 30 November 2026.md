# Gofrado: plan B2, the vocabulary deck made ahead (30 November 2026)
#gofrado/plans

**The chat that reads this note is the planning chat (run 11's lead): https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw**

From the planning chat, 30 November 2026, 14:27, after your answers 13, 14 and 15 of 14:18. It takes the place of [[Gofrado - plan B a cards shape 30 November 2026|Gofrado: plan B, a card's shape (30 November 2026)]], whose small pieces for your Anki cards were built in run 12 (the pinyin, the third side with the full entry and the picture, the least familiar meaning first). Its questions are 56 to 60 in [[Gofrado - questions for you 30 November 2026|Gofrado: questions for you (30 November 2026)]]. The facts were read in the code today by a helper: `plans/2026-11-30b/deck.md` in `team`.

## What it is for, in your words

- "pre-emptively make cards for all the word families in the BNC list, so that the card building process becomes matching the capturing the sentences to their corresponding meanings"
- "Word families that have never been encountered, or recorded, in reading can just stay hidden. Once a sentence is captured, the meaning is effectively activated"
- "rate (on some scale, so that we can also provide a tuneable option) the meaning by how common and useful for a user to learn"
- "a button or option to show the full list of meanings, which in this new design will look nature since they are just more 'meanings' in the card"
- "we should use the dictionary files we have for now as a solid foundation … In the future, we can explore using open sources such as WordNet or Wiktionary."
- Answer 14: a block is a meaning with its sentences, and later "something more generally applicable for other card/deck types". Answer 15: the copy

## What is there today

- **The Mac reads your dictionary files itself, reading only.** One source, the Oxford Dictionary of English. A lookup gives up to three entries and four meanings each, as plain text in the dictionary's order
- **Nothing marks how common a meaning is.** Frequency exists for word forms only (the bands)
- **The dictionary's meanings have identifiers of their own, and labels** for region, register and subject. The reader your UK and US deck uses already passes them for one kind of meaning. I read this in the reader's own code on your Mac: its function names and a few lines, no entry. Your word bank's meanings carry an identifier of the same kind, so an old card's meaning can probably be matched to a dictionary meaning exactly. Nobody has tried
- **When you capture a word, Claude already says which meaning applies to the sentence.** That is the matching you describe, in an early form
- **Make cards** has Claude write one to four meanings for a card, each with a short gloss and Chinese, through your vocabulary server. This plan does not touch it
- **Gofrado's own decks cannot hold this:** one meaning of two lines to a card, and 20,000 cards at most. It needs a store of its own
- **A family** is a headword with its inflected and derived forms, and a derived form often has an entry of its own in the dictionary
- The vocabulary test already shows a family's headword with its first dictionary meaning

## The design

- [ ] **A store of its own on the Mac**, beside your word bank and never in its place. One card for each family, made from the dictionary with no asking of Claude
- [ ] **A meaning is a block:** its identifier, its part of speech, the dictionary's text, its labels, a rank, a state (hidden or active) and its sentences
- [ ] **Hidden until met.** A captured sentence is matched to a meaning; that meaning becomes active and takes the sentence. With it come the card's other meanings whose rank is above your setting
- [ ] **The rank**, first from what the dictionary gives for nothing: its own order and its labels, so that a meaning marked archaic, rare or of one subject ranks lower. If that is too coarse, Claude rates a family's meanings once, at a cost known from the trial first; or an open source later
- [ ] **All meanings** behind one button: they are the card's hidden meanings and nothing more
- [ ] **Your present deck is brought across, not made again.** Each card of yours makes its family's card active, with its meanings matched by identifier and its sentences attached. Anki and the word bank are only read
- [ ] **It is the other face of the map:** every square of [[Gofrado - plan C2 the map of what you know 30 November 2026|Gofrado: plan C2, the map of what you know (30 November 2026)]] is a card here, hidden or active

## The stages

- [ ] **1. The store, and a trial of 200 families.** Mac. It reports numbers only: meanings to a family, labels found, size on disk, time taken. Middling
- [ ] **2. A page that shows a made-ahead card**, with all its meanings. Mac and app, middling
- [ ] **3. Your deck brought across.** Mac. How many of your cards' meanings match a dictionary meaning exactly, as numbers only. Middling to large
- [ ] **4. All families.** Mac. Its size and its time are known from stage 1
- [ ] **5. A capture makes a meaning active**, beside "Add to word bank", which stays as it is. Mac and app, large
- [ ] **6. Reviewing the new deck by blocks**, one to a screen or together, switched between any two cards. It needs a schedule of Gofrado's own: your word first (question 59)
- [ ] **7. Later:** blocks for other kinds of deck; an open dictionary; a way out to Anki

## Rules of yours it must not break

- Your word bank stays the ground truth until a new design has run beside it and agrees (your rule of 23 November). This runs beside it
- Nothing is written to Anki or to the word bank
- Dictionary entries stay on your Mac and your phone: never in the workshop, a repository, a report or a chat. The workshop builds against a made-up dictionary
- A deck made from the Oxford files is for you alone. Anything given to others needs an open dictionary; what your files' licence allows is a question for a lawyer
- "Anki stays the scheduler": stage 6 touches that, and nothing before it does

## A second line of builders

This is the work it would pay for: stages 1, 3 and 4 and much of 5 are on the Mac's side, in the service's repository, and can run beside the app's line. Worth setting up once the answers are in.

## What nobody knows yet

- How many meanings 25,000 families have, and how large the store is: stage 1 measures it
- How good the dictionary's own order is as a rank
- How many of your cards' meanings match exactly
- Whether the reader passes an identifier for every meaning or only for labelled ones: read in stage 1
