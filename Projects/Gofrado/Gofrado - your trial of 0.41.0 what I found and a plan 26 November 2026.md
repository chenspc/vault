# Gofrado: your trial of 0.41.0, what I found and a plan (26 November 2026)
#gofrado/releases

*From the lead chat (Claude Fable 5.2), 26 November, 13:07, after reading your notes in the 0.41.0 release note. My reply stands under each note there. This note gathers what they come to: questions first, then the faults and their causes, the pieces I propose for a seventh run, and the plan you asked for on reviewing any Anki deck. Nothing here is built or queued yet.*

**Proven by you this morning: the sitting that counts works against your Anki.** Three cards went through, with the rating Send named. No chat could prove that.

## Questions first

*Lead, 26 Nov 14:19: your answers 1 to 5 and 9 are taken as given. Briefed at 14:12: R-12 (answers 1 and 2), R-11 (3 and 4). Route (A) of question 5 is the paper's subject. My replies to 6, 7 and 8 are under them.*

**1. The four buttons in a column at the right: which order, top to bottom?**
> My suggestion: Again, Hard, Good, Easy, the column standing low so that Good and Easy are under the thumb. The foot bar stays as a choice in the cog ("Buttons: at the side / at the foot"), since this is a thing to try.

Your answer: Follow you suggestion

**2. With "Clear and Send" a switch in the cog: which is the default?**
> My suggestion: off. The last sense sends the card, with the waves of colour you describe. The last card can still be taken back by a swipe, as now.

Your answer: Follow you suggestion

**3. A handful's order: Anki's own, or the weakest first?**
> My suggestion: Anki's own by default, as you asked on 25 November ("stay in step with Anki's own settings (limits, order)"), with "the weakest first" kept as a choice in the cog.

Your answer: Follow you suggestion

**4. For a handful, may the Mac read the due cards from Anki directly** (AnkiConnect's `findCards`, `cardsInfo` and `cardsModTime`: each only reads)?
> My suggestion: yes. The Mac already reads Anki this way for the Decks page and the Terrain. It makes a handful light and gives Anki's own order. **Answers would still go only through your vocabulary server's `anki_answer_card`**, which refuses a card that is no longer due, or when Anki's review screen is open.

Your answer: Follow you suggestion

**5. "Any Anki deck in Gofrado": which do you mean first?**
- (A) Any deck that is in your Anki on the Mac, reviewed in Gofrado through the Mac, drawn as Anki draws it. Anki still schedules and holds the history
- (B) A deck file brought into Gofrado and scheduled by Gofrado itself, with no Anki in the loop
> My suggestion: (A) first. It reuses what you proved this morning and is a few pieces. (B) is step 3 of the move away from the Mac: it needs the phone's own store first, and a writer of deck files is a point for a lawyer.

Your answer: Follow you suggestion

**6. For (A), at first: reviews and learning cards only, and nothing but answers sent to Anki** (no new cards, no suspend, bury, flag or mark)?
> My suggestion: yes at first. New cards given in Gofrado, and marks and flags to Anki, are things you have held so far. Say when.

Your answer: I don’t understand why new cards are excluded. Everything the Anki mix the New, Learning and Reviews together. I would prefer to do the same unless there’s technical difficulty. If there is, follow your suggestion for the current implementation, and explain to me what more and why needs to be done to also introduce the new cards.

*Lead, 26 Nov 14:19:* There is one real difficulty, and it is not in Gofrado. Giving new cards takes three things.
1. **Which new cards today, and where they fall among the others**: Anki's limit of new cards a day, how many are already done, their order, and whether they are mixed in or come after. All of that can be read from Anki, and the day's rules already built in Gofrado gave Anki's own numbers for your deck when we checked them (30 new, 25 learning, 667 to review).
2. **Answering one.** A new card's first answer starts its learning steps and counts against the day's limit. Anki does both by itself when the answer arrives.
3. **The door.** Every answer goes through your vocabulary server's `anki_answer_card`, and that tool refuses any card that is not due ("This card isn't due, so rating it would count as an early review"). To Anki a new card is not "due", so it is refused. Either that guard in your server learns to let a new card through (your own code, a line or two, changed by you or by a Claude session on the Mac, not by this team), or the Mac sends a new card's answer to Anki itself, with the same guards built again in Gofrado. The second is a new way of writing to Anki and needs your word.

So in today's run a handful stays reviews and learning cards (piece R-11). The paper you said yes to settles the rest: exactly what Anki does when a new card is answered this way, and which door to take. My leaning is the change in your own server, since one guard then protects every answer.

**7. Shall I start a paper for (A), by a subagent on Opus: what your own decks need in order to be drawn as Anki draws them?** It would read your note types' templates and count what they use (pictures, sound, cloze, typed answers, scripts, formulas), printing note types' names and counts only, never a card.
> My suggestion: yes. The list below is from what I know of Anki in general; the paper would make it a list about your decks.

Your answer: yes

*Lead, 26 Nov 14:19:* Started at 14:15 (paper S-21, a subagent on Opus). It reads your note types' templates from the deck files in the language folder, which are from May, and counts; it prints no card. Where today's truth is needed it will give one command for you to run. Its note will appear in Bear with its questions first; I check it before I ask you to read it.

**8. Where do you read articles on the phone?** Safari, The Economist's app, The New York Times' app, others? It decides how "Read a passage" can take the link in the same trip as the text.

Your answer: Safari, The Economist's app, The New York Times' app, The Washington Post’s app, Apple News app, WSJ’s app, Financial Times’ webpage

*Lead, 26 Nov 14:19:* Thank you. Safari and the Financial Times' page can be one trip for certain: a shortcut that receives the Safari page gets the selection, the link and the page's name together. For the five apps it depends on what each hands the share sheet when text is selected, which a two-action shortcut shows in a minute. I will write both as a short note of steps.

**9. The seventh run:** open it once stage 1 of the rename is done, with which closing hour? And is the order of the pieces below right?

Your answer: I think this has been answered in the chat (18:00). Follow what’s decided in the chat.

## What I found

- [x] **The Articles shelf, empty after a restart.** The Library's front asks the Mac for your articles but never hands them to the shelf; only the source picker and "Add an article" do. The pictures fed the articles in directly, so none showed it, and my review passed it
- [x] **The duplicate article.** Choosing a saved article in "Add an article" sets the link, which starts the asking for the title and the tidied link, as if it were pasted. The article is then kept under a link or title a little different from the one listed. (My reading of the code. The builder confirms it with a test before mending)
- [x] **"Anki is not open" when it is.** The page says that for every failure between the Mac and Anki, a slow answer included. And a handful is heavy: to pick twenty cards your vocabulary server asks Anki about every due card, drawn in full, and about each one's memory; the Mac then asks it twenty-one more times
- [x] **A different order from Anki's.** The tutor in your vocabulary server gives the weakest first. The cards are asked for afresh at every handful; only the order differs
- [x] **After unlocking, the link sometimes lost.** Not reproduced. The likely cause: the phone's link to the Mac is not back in the first second, and the page asks once
- [x] **The capsules.** They take their colour only when the whole card is done, and the unanswered one is amber, close to Hard's
- [x] **"Read a passage"** already takes a Passage, a Title and a Link. Your shortcut passes the passage only

## The pieces I propose, in this order

- [x] **B-44. Making the service's app writes nothing.** The fault of this morning's close: the try-out's file is renamed whenever the app is made, and three tools make the app only to find a path. With a test
- [x] **B-45. The Articles shelf, mended.** It fills at a cold start. An article added twice is one, and the copy you have now folds back. Choosing a saved article asks nothing. Spines at least 30 points wide, with air between. After hiding a shelf, the front shows its neighbour
- [x] **R-10. The sitting holds its link.** A light handful, read from Anki directly (question 4). The real reason said when something fails, after one quiet second try. Back from a locked phone without a message
- [x] **R-11. Anki's own order for a handful** (question 3)
- [x] **R-12. The card's look and the buttons.** Capsules hollow, coloured at each answer. The four buttons in a column at the right, with a switch (question 1). "Clear and Send" as a switch, and the waves of colour when it is off (question 2)
- [x] **B-46. Small things from your trial.** "All" without "Show:", and the two controls on one row. The "⋯" clear of the search field. "Title from the link" turned on again fills again. A link taken out of pasted words (The Economist's share text), with the title and the paper from the words round it
- [x] **B-47. A book as a passage's source: one search.** Your own books first, close spellings too; then Open Library, looked up in the background, to confirm with a tap; then the book as typed
- [x] **Beside the run:** the steps for a one-trip "Read a passage" shortcut (after question 8); the paper on any Anki deck (question 7)

B-44, B-45 and B-46 need no answer from you and can be briefed at once. R-10 and R-11 wait for questions 3 and 4, R-12 for 1 and 2.

## Reviewing any Anki deck in Gofrado: what it takes

You wrote: "list them and we can start planning". This is route (A) of question 5.

**Already there**

- [x] Asking Anki what is due, and answering a card in Anki: one card behind, never twice, refused when Anki's review screen is open (proved by you today, for Vocabulary)
- [x] The reviewing page: the count, the four buttons, undo, the star and the flag, the last page
- [x] A plain reviewer for any deck: "Review on this phone" on Today already takes a deck's due cards and answers them in Anki, but shows each card as bare text, without its pictures or its styling

**To build**

- [x] **Drawing a card as Anki does.** AnkiConnect gives each card's two sides as HTML with the note type's CSS. Gofrado would show them in a web view. On top of that: pictures and sound, fetched from Anki's media folder through AnkiConnect; formulas (MathJax); cloze cards; "type in the answer" fields; templates that run their own scripts; the night-mode look; fonts kept in the collection. Each is known work; the test is your own decks side by side with AnkiMobile
- [x] **Choosing a deck.** Your decks with what is due in each (the Decks page has the numbers), subdecks included; filtered decks left to Anki
- [x] **Which cards, in which order.** Reviews and learning due now, in Anki's order and within Anki's limits. The day's rules are built for Vocabulary's preset; your other presets would be read the same way
- [x] **The next interval over each button** ("10 min", "4 days"), as Anki shows. To check: whether Anki will tell it before the answer, or Gofrado must reckon it
- [x] **Speed.** A handful's pictures fetched ahead over Tailscale, so that a card does not wait
- [x] **Answering by senses stays Vocabulary's own.** Other note types are answered as a whole card

**Yours to decide when the time comes**

- [x] New cards given in Gofrado (question 6)
- [x] Suspend, bury, flag and mark sent to Anki (question 6)
- [x] A sync asked of Anki from the phone, before and after a sitting: still open from 0.40.0
- [x] Editing a card: I would leave it to Anki

**Limits to know**

- [x] Anki cannot take a review back through AnkiConnect, so undo stays one card deep, as now
- [x] As far as I know, a card answered this way records almost no time in Anki, so "time studied" there undercounts. Not verified
> Let’s try and verify in the next few runs
- [x] Without the Mac, nothing: that is route (B)
- [x] "Anki" is a registered name. For your own use it does not matter; before a sold app says "Anki", it is a point for the lawyer

**Route (B), for the record:** a reader of deck files exists on the Mac, and the scheduler is on the phone. Missing: the phone's own store (papers S-12 and S-19), the reader on the phone, a place for the pictures and sound, the drawing above, and the way back to Anki (a writer of deck files; and, from paper S-08, review history reaches Anki only with cards new to it).

## One thing that would help me

The Mac's own log of this morning's sittings would show which failure the page called "Anki is not open", and how often. This command writes the lines to a file I can read, leaving out each card's rating (a count of them only):

```
mkdir -p ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-reports/2026-11-26-trial-of-0.41.0 && ( echo "answered: $(grep -c 'cards sitting: answered' ~/Library/Logs/duo-service.log)"; grep -e 'cards sitting' -e '/v1/cards/sitting' ~/Library/Logs/duo-service.log | grep -v 'answered card' | tail -150 ) > ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-reports/2026-11-26-trial-of-0.41.0/sitting-log.txt
```

Your notes:

## Sources for the shortcut

- Apple, Shortcuts User Guide, "Understanding input types in Shortcuts": https://support.apple.com/guide/shortcuts/apd7644168e1/ios
- Matthew Cassinelli, "Get Details of Safari Web Page": https://matthewcassinelli.com/actions/get-details-of-safari-web-page/
