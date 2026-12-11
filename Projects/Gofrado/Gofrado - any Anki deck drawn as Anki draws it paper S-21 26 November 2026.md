# Gofrado: any Anki deck, drawn as Anki draws it (paper S-21, 26 November 2026)
#gofrado/papers

*From a subagent (Opus) for the lead chat, 26 November 2026. The paper is `duo-reports/2026-11-26-papers/S-21-any-deck-of-his-anki-drawn-as-anki-draws-it.md`.*

**Checked by the lead, 26 November, 15:05, in part.** What I did and found:

- [x] **The counts**, on a scratch copy of your export of 20 November: 37 note types, 28,700 notes, 29,734 cards; 7,923 in play (in the review or learning queues, suspended left out); the rows for Vocabulary Card, UK-US Card, MWVB Word and Latin Vocabulary. All as the paper says, but for Vocabulary Card's cards in play, where I get 3,741 counting by the card's type and the paper's 3,735 counts by its queue
- [x] **"API v1"**: it is in your own files (`improvement/ANKICONNECT_USAGE.md`, line 83; your saved description of 15 November, 94 methods). The four v1 methods the command uses are each marked `"effect": "read"` there
- [x] **New cards and your server's guard**: read in `anki_tutor.py`. The guard asks Anki for the card with `is:due`, so a new card is refused. This agrees with what I told you at 14:19
- [x] **The command** (`S-21-command.py`), read line by line: it only reads (seven version-6 actions and four v1 methods), prints names of note types and decks, counts and button labels, and never a field or a card. An error prints the action's name, not Anki's words. **You can run it.** It was tried only against a stand-in
- [ ] **Not checked**: the shares in table 2 (fonts, dark look, fold-outs, sound, scripts); what the paper says of AnkiConnect's own code (the subagent read its README, not its source); anything on your Anki today
- [ ] **One point I doubt**: the paper says a learning card that Anki would show early (inside the learn-ahead time) is refused by `is:due`. My memory of Anki's search code is the opposite: `is:due` takes learning cards up to the learn-ahead cutoff. Neither of us ran it. It matters for R-13 (how soon a card answered Again can take a second answer), and R-13 is built to be right either way
- **A slip by the subagent, reported by itself:** at about 14:27 it printed the first twenty keys of `scripts/vocab/anki_state.json`, which are words of yours, in its own tool output. They went into no file, note or message
- The paper's first line gave its end as 15:25; the file was last written at 15:01

**From your run of the command (26 November, 15:41), read by the lead.** It stopped at the seventh deck, so the last three lines are missing; what came before settles these:

- [x] **API v1 answers on your Mac, with no key**: for each of the six decks it reached, v1's counts were the same as the older interface's
- [x] **A new card is never "due" to Anki**: `is:new is:due` found 0. So your server's guard refuses every new card, as read
- [x] **Sound comes out of Anki's drawing as play markers**, not as file names: every card with sound had a marker and none had `[sound:…]`. The app must ask for the file behind each marker (piece 4)
- [x] **The CSS comes inside each side**: every card drawn had its own `<style>`
- [x] **How heavy a drawn card is**: Vocabulary Card about 15 KB; UK-US Card 34 KB; Idiom Card 48 KB; the four 5000 French types about 115 KB each (script and sound from the web on every card)
- [x] **Today's totals**: 29,788 cards. Vocabulary Card: 6,032 cards, 2,266 new, 733 due, 35 in learning, 15 suspended
- [x] **Typed answers**: Arabic only, about 20 cards by the sample
- **Dune Card is not among your note types today.** The paper's row for it came from a file, not from Anki
- **"Custom Study Session" reads as an ordinary deck with nothing due**, where the paper took it for a filtered deck of 45 Latin cards
- [x] **Why it stopped:** Anki would not give counts for the deck after "Custom Study Session", and the script hid Anki's words on purpose. I mended the script (15:43) and you ran it again (15:56), to the end
- [x] **The deck was "Default"**: "Deck counts unavailable", by both interfaces. It is the empty deck Anki hides, so nothing is wrong. All other eighteen decks gave counts, the same by both interfaces. Vocabulary: 30 new, 32 learning, 701 to review
- [x] **The three v1 checks on one due card all answered**: `cards.render` gives the question, the answer and the CSS, with a play marker for sound; `scheduling.predict` gives the four buttons with their intervals (for that card: under 10 minutes, 5 months, 6.8 months, 10.6 months) and a token; `scheduling.getDue` gives `dueNow`, `available` and `learnAhead`
- So every question the paper left for the command is answered, and nothing stands in the way of its piece 1 but your five answers above

*The subagent's note follows as it wrote it.*

## Questions first

Only those the first piece needs.

**1. Which deck first?**
> UK vs US English: 424 cards, 388 in play, one card per note, no pictures, sound or scripts, so it tests the drawing alone. MWVB (1,200 in play) if you want more cards a day.

Your answer:

**2. May the Mac read your cards from Anki directly, as it already does for the deck pages?**
> Yes, reads only. Your vocabulary server's queue gives a card's sides as plain text; the card's look can only come from Anki itself.

Your answer:

**3. In the first piece, answers go through your vocabulary server's `anki_answer_card` as the sitting does now, so your server is not touched yet?**
> Yes. It already works on your Anki. The cost: Anki records about 0 seconds a card, as for your tutor sessions.

Your answer:

**4. Draw as AnkiMobile draws on the iPhone (its classes, the phone's light or dark setting, its fonts), rather than as Anki on the Mac?**
> Yes. That is the look you know on the phone; fonts such as Doulos SIL fall back there just as they would in Gofrado.

Your answer:

**5. Will you run the command below on the Mac and paste its output to the lead?**
> Yes, before the first piece is briefed. It settles from your own Anki what the files cannot.

Your answer:

**For the third piece, not needed now: which door new cards go through.**
> A small change in your own vocabulary server, made by you: a second answer tool that accepts a card due now, or a new card among today's new, and records the real time. The alternative is the Mac answering Anki directly, with the guards rebuilt there: a second door that writes to Anki, and your tutor log would miss those answers.

Your answer:

## The short of it

- **Your Anki, from the export of 20 November** (counted by script; nothing of a card printed): 37 note types in use, 29,734 cards, 7,923 in play. Dune Card came after it
- **Anki draws each side itself**, and AnkiConnect hands that over with the note type's CSS. Gofrado adds what Anki's review screen puts round it: the classes on the card, the dark look, pictures and sound from the media folder, play buttons, a typing box
- **Of the cards in play:** 89% have a dark look, 90% name a font the iPhone lacks (as AnkiMobile does), 66% have fold-out sections, 20% sound, 13% scripts, 4% pictures; 14 cards (Arabic) a typed answer; none use maths
- **Your AnkiConnect 26.10 has an "API v1"** (your own note of 15 November): it draws a card, predicts each button's interval, records the real time taken, and counts as Anki counts. It does not give Anki's queue; the order comes from the day's rules already built (F-04, F-07)
- **New cards:** your server's guard asks Anki's `is:due`, which by Anki's definition finds review and learning cards only. So every new card is refused today. Read in the code, not tried
- **Today's sitting is not in Anki's order**: it takes the weakest cards first. The first piece would use Anki's order

## The pieces

Every piece needs the Mac; a handful already on the phone can be finished away from it, and its answers wait.

- [ ] 1. One deck, reviews only, drawn right. Try: ten UK vs US cards, light and dark, and Anki's count falls by ten
- [ ] 2. Pictures and font files. Try: ten Architecture cards, on Wi-Fi and on mobile data
- [ ] 3. New cards mixed in as Anki mixes them (after your choice above). Try: English Idioms, counts equal Anki's
- [ ] 4. Sound and scripts. Try: Latin plays its sound; a Colours card keeps its shade from front to back
- [ ] 5. Any deck, with subdecks, siblings and other presets. Try: the French tree's counts equal Anki's
- [ ] 6. The extras you choose: intervals over the buttons, real time, flag, suspend, mark, sync before and after, typed answers

## The command

On the Mac, Anki open on the deck list (not reviewing), in Terminal:

```
python3 ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-reports/2026-11-26-papers/S-21-command.py
```

It only reads, and prints names of note types and decks with counts, never a card. Paste what it prints to the lead.

## For a lawyer

Whether talking to Anki through AnkiConnect, and drawing cards as Anki's manual describes, brings Anki's licence (the AGPL) or AnkiConnect's onto a sold Gofrado; whether the app may use the name "Anki"; whether SIL's fonts may ship in it.

## What nobody has checked

Anything on your Anki today; how sound comes out of Anki's drawing; whether API v1 needs a key; the time to fetch a picture over Tailscale; Dune Card's states.