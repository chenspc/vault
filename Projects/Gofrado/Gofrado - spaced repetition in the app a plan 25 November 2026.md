# Gofrado: spaced repetition in the app, a plan (25 November 2026)
#gofrado/plans

*From the lead chat (Claude Fable 5.2), 25 November, 02:54. Written from your note "Gofrado: Spaced Repetition for Vocabulary and Knowledge" (02:08 to 02:49). Nothing is built or changed by this note. It is a plan in stages, what each stage would write and where, and the questions only you can answer. Write under "Your answer".*

## What I understand you want

- An Anki-like reviewer inside Gofrado. First as close to your Vocabulary deck as it can be made: the card, the scheduling, the gestures, mark, flag, sync. What you barely use is left out
- Then two things Anki does not give you:
  - **(a) parts of a card answered separately.** A word's senses stay on one card, each sense gets its own Again, Hard, Good or Easy, the card is scheduled by the worst remembered one, and the card looks different as you learn
  - **(b) ties between cards of different decks.** *Entablature* the word and *entablature* the building part stay in their own decks and can be studied together when you choose. The same for a word and the card that compares it with its near-synonyms
- All of it exportable to Anki from the start, review history included, at the cost of the new features. And Anki decks importable with few steps
- And this is what the knowledge base is for: it holds what the reviewer shows

## What it changes, said plainly

- On 18 November you decided: no card review in the app for now, AnkiMobile does it better, and "Anki stays the scheduler and the home of review history". **This plan ends by reversing that.** It gets there in stages, and until you say so at each one Anki remains the scheduler for every card
- Your first attempt (the Anki card on Today, with a sitting of reviews) was a remote control: each answer was passed to Anki on the Mac. This one is different in kind. Gofrado keeps its own record of reviews and schedules from it
- Your rule of 23 November holds throughout: the established knowledge base stays the ground truth until a new design has run beside it and agrees

## What stands today

Read tonight, all read-only.

| | What is there |
|---|---|
| The knowledge base | 6,161 lemmas, 8,546 sentences, 5,847 cards' content. **9,724 senses, one row each**, and 8,544 of the sentences tied to the sense they show |
| Its cards by number of senses | 3,353 with one sense, 1,957 with two, 654 with three, 120 with four, 3 with five. So 2,734 cards, 45%, are where parts would matter |
| Anki now | 80 decks. Vocabulary: 6,031 cards, 3,756 with a memory state. FSRS, wanted recall 90%. Expected recall now 93%, median stability 46 days |
| The other decks | Lookalikes, UK-US, Pronunciation, Comparisons, Word Power, History: each a canonical JSON file, a projector to cards and a stable key. Architecture has its cards in the language folder too |
| The app | The Decks page (reads Anki), Make cards, the old sitting of reviews |
| Outside | The scheduler you use, FSRS, is open and has Swift ports under the MIT licence. An Anki deck file is a zip holding an SQLite database with notes, cards and a log of every review |

The first row matters most. **For vocabulary, the parts you describe already exist in your data**: the senses, each with its own row, and each captured sentence already says which sense it shows.

## The shape I propose

Five things kept apart.

1. **Entries.** What is known about one thing: a word, a building part, an animal, a group of near-synonyms. They live in the knowledge base family, one store for each deck or field, independent of the app (your principles of 17 November)
2. **Parts.** The pieces of an entry that can be remembered or forgotten separately. For a word, each sense. Each part has its own memory
3. **Cards.** A way of showing an entry and asking for some of its parts. One entry can have several cards, as an Anki note can. One card can ask for several parts, which an Anki card cannot
4. **The record of reviews.** One line for every answer: which part, when, which answer, how long it took. **Only ever added to.** Everything about scheduling is worked out from it, and can be worked out again by another algorithm. This is what makes the experiment safe and the export to Anki possible
5. **Ties.** Named links between entries across decks: the same thing in another deck, compared with, looks like, part of. Kept in the knowledge base, not in the reviewer

How scheduling would work:

- Each part has its own FSRS memory state, with your Anki's parameters at the start
- **A card is due when its weakest part is due**
- When a card comes up, the parts that are due are the ones asked. The others are shown as known, dimmed, and are not graded unless you grade them. So the card changes as you learn, and a strong sense is not reviewed early for nothing
- One answer for the whole card stays one tap. Answering one part differently is a second gesture on that part
- For Anki, a card's review goes out as one line, with the worst answer among its parts

How ties would be used:

- On the answer side, a strip of what the entry is tied to. A tap shows that card beside it, ungraded, or starts a short sitting "around this word", graded
- Decks keep their own schedules. Whether an answer in one deck should count for a tied card in another is a research question and stays off until studied

Where it would live:

- Today everything goes through the Mac. A reviewer has to work with the Mac out of reach. So the cards due, their pictures and the record of reviews live on the phone and are passed to the Mac when it is in reach
- **That is the app's first store of its own on the device**, and the first real step towards "portable enough to leave the Mac one day"

## The stages

### Stage 0: groundwork. No code in the app

- [ ] **Paper A** (a subagent): Anki's deck files as Anki 26.08 writes and reads them. What a file must hold for Anki to take cards, memory states and review history; what is lost; what AnkiMobile imports. A round trip tried on a copy of one small deck of yours in a scratch profile
- [ ] **Paper B** (a subagent): what is known about answering parts of a card separately and about ties between decks. Anki's sibling cards and cloze, SuperMemo, RemNote, Mochi, Orbit, Math Academy's implicit repetition, the "knowledge component" of learning science. With sources: what to copy and what failed
- [ ] **Paper C** (a subagent): your Vocabulary card as it is. The v5 template and its CSS, the fields, how senses, sentences, pictures and Chinese are laid out, and what it takes to draw the same card in the app
- [ ] **Your answers** to the questions at the foot of this note
- [ ] A legal sketch inside paper A: Anki's own code is under the AGPL, so nothing of it is copied; what may be said about Anki by name; that AnkiWeb's sync is not open to other apps, so exchange is by file

### Stage 1: the reviewer in the shadow. It only reads

- [ ] Gofrado takes a snapshot of the Vocabulary deck from Anki into a store of its own: cards, memory states, the record of reviews
- [ ] It shows what it would give you today, and each card as it would draw it. You go on reviewing in Anki
- [ ] **The test that decides whether to go on:** your whole record of reviews is played through Gofrado's scheduler, and its memory states and due dates are compared with Anki's own, card by card. A scheduler that disagrees with Anki on your real history is found before one real review depends on it
- [ ] Writes: nothing to Anki, nothing to the knowledge base

### Stage 2: the base reviewer, on a part of the deck

- [ ] You review a chosen part of Vocabulary in Gofrado for some weeks. The rest stays in Anki. No card is reviewed in both
- [ ] The gestures, undo, mark, flag, suspend, bury; the day turning at 18:00; your limits
- [ ] **The export runs from the first day.** Each week, or on a tap, Gofrado writes a deck file. Imported into a scratch Anki profile it must show the same cards, due dates and counts of reviews. The backup plan is made routine
- [ ] Writes: Gofrado's own record. **To Anki: the chosen cards must be held back there, which is a write to Anki and needs your word then.** At the end their history can go back into Anki by import
- [ ] Judged by: the share answered right, minutes for a card, and whether you want to go on

### Stage 3: parts

- [ ] Vocabulary cards take their senses from the knowledge base as parts. A sense answered by itself; known senses dimmed; the card due by its weakest part
- [ ] A new sense met in reading, on a word you already have, becomes a new part of the old card
- [ ] Export: one Anki review for a card, with the worst answer
- [ ] Two groups of cards compared: with parts and without

### Stage 4: ties

- [ ] Built first from what you have: Comparisons to Vocabulary by headword, then Lookalikes, UK-US and Pronunciation, then Architecture and an animal deck
- [ ] The strip on the answer side; the sitting "around this word"
- [ ] Only if paper B supports it: an experiment in which an answer counts for a tied card

### Stage 5: the knowledge base family

- [ ] One shape for every deck: entries, parts, cards, ties, sources. Canonical files under version control. Projectors to Gofrado and to Anki
- [ ] Run beside the established knowledge base until the two agree, then the switch (your rule)
- [ ] It can begin beside stage 2: the reviewer takes its content through one narrow door

### Stage 6: in and out, for others

- [ ] Any Anki deck imported, with helpers that suggest parts (from fields or cloze) and ties (by matching headwords)
- [ ] Export for people who stay with Anki; what someone without a Mac needs

## Three choices I would make, and why

- **Parts in the record from the first day.** In stage 2 every card has one part. Then stage 3 needs no change to what is already recorded
- **Your own card shown as it is, first.** Anki cards are HTML and CSS. In stages 1 and 2 the app would show your v5 card in a web view, so the look is exactly yours. In stage 3 the vocabulary card is drawn natively from the knowledge base, because senses have to be touched one by one. Imported decks keep the web view
- **The same scheduler as your Anki, not a new one.** FSRS with your parameters. A new algorithm for parts and ties is a later experiment, judged against a base that is known to match Anki

## What can go wrong

- **AnkiMobile is very good.** A week ago you judged it the better reviewer. The base has to reach that bar before the new features can be judged fairly. Stages 1 and 2 exist to find that out cheaply
- **Two schedulers on the same cards spoil both.** Hence a chosen part of the deck, held back in Anki
- **Anki's file format moves.** Its October release already changed what the Mac's bridge answers. Hence the round trip every week
- **Your review history is the thing not to lose**: 3,756 cards with a history. Stages 0 and 1 cannot touch it
- **Size.** Stage 0 is days. Stage 1 about a week of the team. Stage 2 two or three weeks of building, then weeks of your use. Stages 3 to 5 are months. These are guesses

## Questions for you

**1. The rule that Anki is the scheduler.** Lifted for a chosen part of Vocabulary in stage 2, at your word when that stage is ready, and not before?

Your answer: I would like to do my vocabulary learning in Gofrado if possible. I imagine that, if we adopt the scheduling rules of Anki in our design, our added block design would simply result in a “stricter” tester, for whom any one misremembered meaning on the card can result in an “Again”, even though the Gofrado card would actually know that on this card there several other meanings marked as Hard/Good/Easy but not really affecting the scheduling. Of course, we will simulate this first before a real switch of scheduler

**2. With the Mac out of reach.** Must reviewing work then, from the first version you use? I have assumed yes; it is what makes this more than the first attempt.

Your answer: Yes.

**3. Which cards for stage 2.** New words from a date on; one book's words; or a random tenth of the deck?

Your answer: A random tenth sounds like a good way to test the system without going all-in straightaway

**4. What counts as a part, at first.** Senses only? Or also the pronunciation, the Chinese, the spelling?

Your answer: Senses only should be the most straightforward design

**5. Answering parts.** One tap answers every asked sense alike and a second gesture changes one of them. Or each asked sense answered one by one, always?

Your answer: I imagine there can be a mechanism for a card that has three meanings would be done with three taps. This won’t be as simple as the Anki gestures where there can be a large area on screen for one gesture. Therefore, I think some kind of visual cue to tap accurately for each definition would be helpful. Unless, we keep a strict top to bottom sequence, which could be a good option too. We can build a few different ones and test to see which one works the best. 

**6. A sense you know well, on a card that is due for another sense.** Shown dimmed, or hidden until touched?

Your answer: Dimmed is better

**7. Ties.** Offered on the answer side only, or also before the answer?

Your answer: Answer side only for now. Otherwise it can be a little too complicated

**8. How you use AnkiMobile.** Which parts of the screen you tap and for what; which swipes; whether you use Hard and Easy; undo; bury; suspend; what each flag colour means to you; marked cards; what "sync" must do (the iPad, the Mac).

Your answer: I use left side tap for Again, right side tap for Good, swipe right for undo. There are the three most often used. For “Hard” I simply go tap on the orange hard button. For marking and flagging a card, I go into the cog sign and find the relevant button. 

**9. Your daily limits and the order of cards.** As in your preset, or is there something you would change given the chance?

Your answer: I think if we manage to stay synced with the Anki deck, we can keep using the Anki settings. We should aim to read and stay consistent with as many Anki settings as possible initially. I don’t see why the daily limits and order of cards can’t use the Anki ones. 

**10. For the papers.** May a subagent read your Anki through the vocabulary server (read-only, as tonight), export a copy of one small deck, and make a scratch profile in Anki for the round trip? The scratch profile is the only change to Anki, and it is beside your own profile, not in it.

Your answer: Sounds like a good idea

**11. Where this stands on the board.** Before or after the dispatcher for notices, the streaks' clean-up and the vocabulary testing decisions (L-02)?

Your answer: Let’s move it up to the next thing in line

**12. Its name in the app.** "Cards"? "Review"? Something else?

Your answer: “Flashcards” for the time being

## What happens next

**Lead, 03:34, after your answers of 03:27 and your word of 03:28 that the run goes on to 10:00.**

What your answers change in the plan:

- **Answer 1** settles how Gofrado and Anki stay in step: Gofrado is the stricter tester. Each sense has its own answer in Gofrado; the card goes to Anki with the worst of them. This is simulated on your history before any switch of scheduler
- **Answer 5** replaces my "one tap for the card": each sense gets its own tap. Two forms to build and compare: a mark beside each sense, and strictly top to bottom with your left and right taps. Paper C describes both, and a third
- **Answer 9** makes Anki's own settings the source: the deck file's presets are read, not retyped
- **Answer 12**: it is called Flashcards

Started at 03:34:

- [ ] Paper A, Anki's deck files (`S-08`); paper B, parts and ties (`S-09`); paper C, your Vocabulary card (`S-10`). Reports will be in `duo-reports/2026-11-25-flashcards/`
- [ ] For the builder, after tonight's last Library piece: `F-01` reading an Anki deck file; `F-02` the FSRS scheduler, proved against the reference implementation and then against your real history; `F-03` the same scheduler in Swift for the phone. They read and compute; they write nothing to Anki or to the knowledge base and show nothing in the app
- [ ] Your real history was exported to two files in the language folder at 03:30, by the vocabulary server, read-only: 43,032 reviews of 6,031 cards, 10 April to 24 November. They stay there; reports give counts only

Held for you:

- [x] **Your FSRS parameters.** Settled at 03:38 by your screenshot of the deck's options: the parameters box is empty, so the deck runs on the defaults built into your Anki, at 90% wanted recall. The same screenshot gives the rest: preset "Default" shared by 67 decks; 30 new cards a day for this deck; reviews 9999 and new cards ignoring that limit; learning steps 1m 10m; relearning 10m; leeches tagged at 8; new cards by deck in the order added and mixed with reviews; reviews by due date, then random. Kept as `duo-reports/2026-11-25-flashcards/chen-anki-options-vocabulary-2026-11-25-0335.png`

- [ ] **The scratch profile and the round trip.** You said yes; it waits for an hour when you are at the Mac, because it means driving Anki and a profile switch can set off a sync
- [ ] The reviewer's screen and its gestures; anything that writes to Anki or to the knowledge base

## What the three papers found

**Lead, 04:03.** All three are in `duo-reports/2026-11-25-flashcards/`. They are subagents' work: I have read their findings and the parts quoted below, not checked every source. What changes the plan:

**Paper A, Anki's deck files (`S-08`)**

- **Review history travels into Anki only with cards that are new to that collection.** A card Anki already has is skipped on import and keeps its own schedule; extra review lines for it are not added. Read in the older importer and in users' reports; **not yet confirmed for Anki 26.08**. If it holds, a file cannot carry the trial's reviews back into your own collection, and "staying in step with Anki" needs another road: the bridge on the Mac writing each review into Anki (a write to Anki, your word), or the trial's cards leaving Anki for the length of the trial
- Anki knows a note by a permanent id of its own (the GUID), a card by its note and template, a review by its time to the millisecond. So Gofrado must give every entry and card permanent Anki ids from the first day
- There is no road through AnkiWeb for another app: sync is kept for the official clients. Anki's code is under the AGPL and "Anki" is a registered name. So the exchange is a file written by our own code, and the app "exports to Anki"
- Parts and ties have no home in Anki: a card goes out with its worst answer, ties as tags
- **The round trip can be done without touching your Anki data at all**: a second Anki started on a folder of its own, never logged in to AnkiWeb. Ten steps are written out. It still wants you at the Mac

**Paper B, parts and ties (`S-09`)**

- RemNote is the nearest thing that exists: on a list card you mark only the items you missed. A system with one schedule for a compound item (WaniKani) is the one whose users complain of re-answering what they know. So your design is the right kind
- The research on word senses supports both halves: a secondary sense of a familiar word is learned about as hard as a new word, so each sense wants its own memory; related senses are remembered better together, so they belong on one card. The studies are short and on intermediate learners
- Nothing published shows that an answer in one deck should count for a tied card in another. Begin with none
- A card that comes up for each sense's own date comes up more often. Asking any sense that is nearly due at the same opening reduces that
- Each extra answer costs about one and a half to two seconds, by its estimate

**Paper C, your Vocabulary card (`S-10`)**

- **A sense has no lasting identity today.** In the card's HTML it has no id, and when a card is authored again its senses are deleted and written afresh and can be renumbered. A sense's review history needs a key that survives that. This is a change to how the knowledge base authors a card, so it is yours to allow when the time comes
- Of the 2,734 cards with several senses, 2,230 have a sentence from your reading for only one of them
- A third way of answering, beside your two: every sense counts as known unless you tap it. Two taps on any card, as in AnkiMobile; the price is that a sense can pass without being recalled. Strictly top to bottom is as fast as AnkiMobile only on a card of one sense
- The card in a web view is faithful but needs a layer over it for your tap zones; drawn natively it loses the pinyin over the Chinese. A mix is likely: senses native, the full entry as it is

**Settled tonight on your real history:** cards with a single review carry exactly FSRS-6's default numbers, and your preset's parameters were empty in May too. So the scheduler to copy is FSRS-6 on its defaults.

**The first result of the test that decides (04:13).** Gofrado's scheduler is built and is the same algorithm as Anki's: on 170,343 answers it differs from FSRS's reference by less than a hundred-billionth. Your whole history (43,032 reviews) was then played through it. **It ends in the same memory as your Anki on 3,254 of your 3,756 cards, 86.6%.** I ran it again myself and got the same number.

That figure rests on something found in your history: **your Anki day turned at 4:00 until about 25 July and at 18:00 since.** Without that it is 55% or 73%. Of the 502 cards that differ, 405 come right if one or two answers are counted a day nearer or further; those answers are near 18:00 and between midnight and 3:00. The other 97 are not explained yet.

My reading: enough to go on building, not enough to switch a scheduler on. The 502 are a piece of their own tonight.

**16. Your day's hour.** Did you move "Next day starts at" from 4:00 to 18:00 around 25 July? Has it been anything else at any time? Did you review in another time zone, or on a device set differently?

Your answer:

### Later the same night (05:21): the 502 looked into, and the day's cards

**The day's cards (F-04).** From a snapshot of your cards and your settings, Gofrado's rules give Anki's own three numbers for Vocabulary this morning: 30 new, 25 learning, 667 to review. I ran it myself on your file. Not verified: the order of reviews within one due day (Anki's is a hash the snapshot cannot reproduce), and a sitting played answer by answer.

**The 502 (F-05).** Now 3,543 of 3,756 cards (94.3%) end in exactly Anki's memory. Two things made the gain, and both are facts about your Anki rather than about Gofrado:

- Your day seems to have turned at **three** hours: 4:00 until about 25 July, **21:00 from then to about 2 September**, 18:00 since. A day turning at 21:00 in London in summer is the same as one turning at 4:00 in a place eight hours ahead. The data cannot tell those apart
- Anki changed one small rule between versions: in 25.09 a second "Hard" on the same day could shrink a card's stability; in 26.08 it cannot. Playing your answers up to about mid-October by the older rule brings 70 more cards into agreement. I checked the rule in both versions' source

213 cards are still not explained, and your May backup played against its own states agrees on only three quarters of its cards. My judgement: more than one version of Anki has written these memories (each answer is worked out by whichever app took it), and that cannot be replayed exactly without knowing which. It matters less than it sounds: a scheduler in Gofrado would start from the memory Anki holds today, which the export gives exactly. The replay is the proof that the algorithm is the same, and on your answers since mid-October it is.

**16, asked better. Four things only you know:**

- [ ] Where were you from about 25 July to about 2 September: in a place eight hours ahead of London, or did you set the day to start at 21:00?

Your answer:

- [ ] When did you set the day to start at 18:00? The data says about 2 September

Your answer:

- [ ] Which Anki do you review in, on which devices (the Mac, AnkiMobile on the iPhone, the iPads), and roughly when did each move to version 26? The data puts a change between 9 and 29 October

Your answer:

- [ ] Did anything happen to the deck in April: FSRS turned on, a collection imported or moved, reviewing late at night on another device? Most answers still a day out are from April, between midnight and 3:00

Your answer:

### The simulation you asked for (05:41, F-06)

Your words: "we will simulate this first before a real switch of scheduler". It is done on your real cards (3,321 have one sense, 1,939 two, 650 three, 118 four, 3 five), played forward from today with your settings. I reproduced the numbers myself.

**Cards opened a day, and openings with an Again, 90 days from now:**

| Way of scheduling | If each sense is forgotten on its own | If half the time they go together | If senses stand and fall together |
|---|---|---|---|
| As Anki now | 222 cards, 23 Agains | 222, 23 | 222, 23 |
| Your "stricter tester" (one memory a card; the worst sense decides) | 274, 35 | 253, 31 | 222, 23 |
| A memory for each sense (others due within 3 days asked too) | 284, 35 | 263, 33 | 222, 23 |

- [ ] So the stricter tester costs **at most** about a quarter more cards a day and half as many Agains again, and **nothing at all** if your senses are remembered together. In return each sense is asked at about 92% recall instead of 90%
- [ ] A memory for each sense asks no more senses than now, but spreads them over more openings
- [ ] **Read the table as a ceiling, not a forecast.** The simulated world is an assumption: no line of your history records a sense. The simulator also runs 7% high against your real last 25 days

**What your own history says.** Cards with two, three or four senses are recalled exactly as often as cards with one (within a point, at equal predicted recall) and lapse as often (0.88, 0.89, 0.88 lapses a card). But they get more Hards (11.5%, 14.3%, 16.9% of answers) and take you longer (10, 11, 13, 14 seconds).

That rules out one thing: that you fail a card whenever any sense is missing *and* your senses are forgotten independently. It leaves three readings the log cannot choose between: you answer by the main sense and a shaky second one becomes a Hard; or your senses stand and fall together; or the further senses on a card are mostly ones you already knew (2,230 of 2,734 such cards have a sentence from your reading for only one sense). Under the last two the stricter tester costs you close to nothing.

**17. The trial that would settle it.** Each sense answered by its own tap, your usual answer for the card kept beside it, and the time. Two ways:

- (a) a random tenth of your openings, as you chose in answer 3: five to six weeks until the answer is clear
- (b) every opening for a week: clear in under a week, but that week's reviewing is slower

Which? (My view: (b), in Gofrado's shadow reviewer once its screen exists, because six weeks is a long time to wait on the one number every other decision hangs on. Your Anki would stay the scheduler either way.)

Your answer:

**Two side findings.** Your deck has never been optimised, and FSRS's defaults are a little pessimistic for you: it predicted 86.4 to 87.0% recall where you recalled 87.7 to 89.3%. And Anki's due dates are not FSRS's alone: a quarter of your intervals after a Good are longer than FSRS's own, by rules of Anki's (minimum steps, the load balancer). Both matter only when Gofrado schedules by itself.

**Also measured:** the text of all 6,031 cards is 2.9 MB compressed and their scheduling 0.1 MB, so the phone can carry the whole deck and review with the Mac out of reach. 311 cards have a picture.

### The last two pieces of the night (06:13)

**The day's cards on the phone (F-07).** The Mac and the phone now build the same day from the same cards, proven on 14 made-up decks and 239 answers. Anki orders a day's reviews by due day, then by a hash of the card's number and its time of change. Your cards export does not carry that time, so for now the order within a day is one both machines agree on, not the very order Anki shows.

**18. One more column in the export.** May the vocabulary server's export of cards also give each card's time of change (`mod`)? With it Gofrado can show a day's reviews in Anki's own order, and we can check that against the first ten cards Anki shows you.

Your answer:

**A name for a sense (F-08).** A history kept for each sense must hang on something that survives re-authoring. I measured, on eleven copies of the knowledge base from 8 August to now, what each possible name would have kept hold of, for the 9,448 senses that existed on 8 August:

| Name for a sense | Still finds exactly one |
|---|---|
| its number on the word | 100.0%, but it goes wrong silently if senses are reordered (6 words were) |
| its row id | 94.8% (lost at every re-authoring, even when nothing changed) |
| `dict_sense_id` alone | 89.1% (about a thousand senses have none) |
| `dict_sense_id`, else the gloss key: what the knowledge base does today | 99.3% |
| the gloss key alone | 99.7% (lost only when a gloss is reworded: 24 senses) |

- [ ] Re-authoring mostly rewrote rows without changing them: of 292 words that changed, 250 changed only their row ids
- [ ] Sentences are moved between senses by corrections more often than senses are re-authored (114 sentences moved)
- [ ] So nothing worked out from a sense's content is safe for good. For a trial of a week or two any of the best three will do. Before history is kept for good, a name written on purpose is the sure way

**19. Two senses from one dictionary sense.** 46 senses share their `dict_sense_id` with another sense of the same word. Is that intended? If it is, the knowledge base's own key cannot tell those two apart.

Your answer:

**20. A lasting name (`sense_uid`).** Written once when a sense is first authored, and carried to the new sense when a word is re-authored. It is a change to your authoring scripts and to the knowledge base, so it is only described. Now, or after the trial?

Your answer:

### Where it stands at 06:13, and what is yours

- [x] Built and in release 0.38.0 (nothing on a screen, nothing written anywhere): a reader of Anki's deck files; the scheduler on the Mac and on the phone; the day's cards on both; the simulation; the measurement of names
- [ ] **Waiting for you:** questions 13 to 20 above; the reviewer's screen and its gestures (your answers 5 to 8 are the brief); the trial; the scratch Anki and the round trip of a deck file, with you at the Mac; a writer of deck files (the paper names one point for a lawyer first)
- [ ] **Nothing has changed in Anki or in the knowledge base, and Anki is still the scheduler**

**New questions these raise.** Not urgent; none blocks tonight's pieces.

**13. Staying in step with Anki during the trial.** If a file cannot add reviews to cards Anki already has: (a) the Mac writes each of your Gofrado reviews into Anki as it happens; (b) the trial's tenth leaves Anki until the trial ends; (c) the trial's reviews stay in Gofrado alone until a full switch. The round trip will show whether the question arises at all.

Your answer:

**14. The third way of answering** (known unless tapped): build it beside your two for the comparison?

Your answer:

**15. The round trip with a second Anki on a folder of its own:** shall I walk you through its ten steps when you are next at the Mac, or would you rather I drive it while you watch?

Your answer:

## Sources

- [FSRS, the algorithm, by Open Spaced Repetition](https://github.com/open-spaced-repetition/fsrs4anki)
- [swift-fsrs, a Swift package for FSRS (MIT)](https://github.com/open-spaced-repetition/swift-fsrs)
- [Anki manual: exporting](https://docs.ankiweb.net/exporting.html) and [packaged decks](https://docs.ankiweb.net/manual/importing/packaged-decks)
- [Anki database schema v11, AnkiDroid's wiki (February 2026)](https://github-wiki-see.page/m/ankidroid/Anki-Android/wiki/Database%E2%80%90Structure%E2%80%902026)
- Your own: `kb/vocabulary.kb.sqlite` (read-only, 02:52); Anki through the vocabulary server (`anki_status`, `anki_memory_state` on `deck:Vocabulary`, 02:52); the Project note `claude/duo-daily-note-and-kb-redesign.md`