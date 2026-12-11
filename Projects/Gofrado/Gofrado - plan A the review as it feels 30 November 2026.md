# Gofrado: plan A, the review as it feels (30 November 2026)
#gofrado/plans

**The chat that reads this note is the lead's: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw**

From the lead, 30 November 2026, 02:14. One of seven plans made from your list of 29 November; all are listed in [[Gofrado - ideas and plans the index from 30 November 2026|Gofrado: ideas and plans, the index (from 30 November 2026)]]. Its questions live in [[Gofrado - questions for you 30 November 2026|Gofrado: questions for you (30 November 2026)]], numbers 5 to 7.

## What it is for, in your words

- 16: "batch size should be tunable"
- 17: "Don't do the glowing animation until the end, not between senses". Made clear by you at 01:57: "for a cards with three meanings, I see the edges light up three times. This is unnecessary as there ticks/signs after each answer. I only need to see the glowing edge at the end"
- 19: "Sentence sequence stays with the sense."
- 20: "Sort the senses in reverse familiarity"

## What is there today (read in the code of 0.44.0)

- **The lights.** Every answer lights the page's edge for about a third of a second. Only the answer that ends a card of two or more meanings, with "Send at once" chosen, runs the waves and one glow. The same moment also dims the pressed button
- **The signs you named** are a badge on the meaning's row (cross, exclamation mark, tick, star) and the sentence's capsule filling with the answer's colour
- **The sentences.** A lit meaning's sentences stand under its row; all others are at the foot. Once it is answered they go back to the foot (piece R-17)
- **The handful** is 20 in three places: the Mac's own number, the Mac's refusal of anything larger, and the app. The Mac reads a handful within 50 seconds
- **The meanings' order** is the card's own, and they are asked from the top
- **Your answers meaning by meaning are kept** on the Mac in the sittings' file, since 26 November. Nothing sends them back to the phone. A meaning has no sure name: its number shifts when a card is rewritten. **I wrote in the sorted note that nothing records this; that was wrong**

## Rules of yours it must not break

- Anki gets one answer for a card, the worst meaning's, through your vocabulary server only
- What is kept meaning by meaning stays on the Mac, never in Anki or your word bank
- A lasting name for a meaning is held for you; nothing here writes one

## The pieces

- [ ] **R-30, the edge lights once, when the card is done** (17). App, small. **Queued for the next run**; no answer needed. The pressed button still dims
- [ ] **A2, the sentences stay with their meaning** (19). App, small to middling. Waits for question 5
- [ ] **A3, the handful's size in the cog** (16). App only up to 20, middling. Waits for question 6. More than 20 is a second piece in both repositories
- [ ] **A4, meanings by familiarity** (20). Mac and app, large: the Mac counts your answers for each meaning and sends a number with it; the app orders by it. After A2. Waits for question 7

## What nobody knows yet

- Whether more than 20 cards can be read from Anki inside the Mac's 50 seconds
- How well the Mac's key for a meaning holds for the cards answered since 26 November: measured at about 99 in 100 on the whole deck, not on these
- What the sittings' file holds besides the meaning's number. No session can read it: it is your data on your Mac. A4's first step is a small tool of the service that counts on your Mac and says numbers only
