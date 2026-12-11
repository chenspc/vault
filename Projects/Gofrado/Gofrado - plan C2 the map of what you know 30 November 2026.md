# Gofrado: plan C2, the map of what you know (30 November 2026)
#gofrado/plans

**The chat that reads this note is the planning chat (run 11's lead): https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw**

From the planning chat, 30 November 2026, 14:27, after your answers 8, 9 and 10 of 14:18. It takes the place of [[Gofrado - plan C Cards on Progress 30 November 2026|Gofrado: plan C, Cards on Progress (30 November 2026)]]. Its questions are 52 to 55 in [[Gofrado - questions for you 30 November 2026|Gofrado: questions for you (30 November 2026)]]. The facts were read in the code today by a helper: `plans/2026-11-30b/map.md` in `team`.

## What it is for, in your words

- "some visualisation of how the knowledge is distributed within defined boundaries"
- "They can probably be unified into one interface. I'm thinking the 'Progress -> Words' tab."
- "when I press the Play button … the scrolling is effectively unusable"
- "The dots are too small for phone screens": "bin every n words", with "a dot (square) line of length n" below, and "pressing the dot can show the card below"
- "for a book of which the full text is availabe, we can even generate a pre-emptive word list where words that are likely new to the user … are collected into a list or made into a sub vocabulary deck"
- Answer 9: lit sets, "But think again after reading my answer to question 8". Answer 10: two panels for now

## Your layers, and what holds each today

| Layer                                                       | Where it is today                                            |
|-------------------------------------------------------------|--------------------------------------------------------------|
| All English words (your figure: 520,779 entries in the OED) | Nowhere; a number only                                       |
| The list of about 25,000 word families                      | The Mac's index of families. The code names it BNC/COCA, Paul Nation's list; you call it BNC. Its true length on your Mac I could not read |
| Your cards on that list                                     | Sent to the phone whole, about a megabyte, with every card's history |
| How well each card is held                                  | In the same answer: stability, recall, difficulty, interval  |
| What you probably know, family by family                    | **Worked out on the Mac and then thrown away**: only each band's sum is sent |
| Which families a book holds                                 | Kept by the Mac for each book whose text it has              |
| The books' terrain pages in Notes                           | Made by your Language project, not by the app or the service. The app only shows the finished pages |

## What the code says

- **Play is slow because of work done at every step, not because of how it is drawn or where the data is.** The grid is already one native drawing, and Play fetches nothing: every history is on the phone. But every 80 milliseconds the app walks each card's whole history again, sorts all cards for the lists below, and paints all 25,000 squares afresh, on the same thread that scrolls. Read from the code; nobody has measured a step
- **A square is about 2.6 points** on the cover screen, 100 to a row
- **A card outside the list has no square.** It is only counted as "not on the list". You wrote that such cards are appended at the end; in the app's grid they are not
- **The pale wash of words that may be new does not use your estimate.** It uses a fixed cut, band 8 or rarer, from another frequency file, and whether the word is in your word bank

## The design

- [ ] **One place: Progress, Words.** At the top the number; under it the map; under the map a strip; under the strip a card
- [ ] **The map in groups.** On the cover screen 25 families to a square: 40 squares to a row, one band to a row, 25 rows, each square about 7 points. The whole list fits one screen. Opened: 10 families to a square, 100 to a row
- [ ] **The strip.** A tap or a slide on the map chooses a group. Its families stand below as one line of squares, about 12 points each on the cover screen, with the word under your finger shown
- [ ] **The card.** A square of the strip that has a card shows it below: its word, its meanings, how it is held, and from run 12's pieces its full entry and its picture
- [ ] **Layers, one at a time:** "My cards" (today's measures, with Play); "What I know" (your estimate); "A book" (its families lit). The other lit sets of answer 9 stand with them: due today, answered Again this week, your own picks
- [ ] **Words you may meet.** For a book whose text the Mac has: the families in it that you probably do not know and have no card for. A list on the book's page; later a deck of its own, in [[Gofrado - plan B2 the vocabulary deck made ahead 30 November 2026|Gofrado: plan B2, the vocabulary deck made ahead (30 November 2026)]]
- [ ] **The Cards panel** keeps what answer 10 gives it: each deck's numbers and the way in to the review. The grid leaves it for Words once the grouped map is there

## Rules of yours it must not break

- Everything here reads; nothing goes to Anki
- The estimate's model is kept for discussion with you. These pieces change what is sent, not how it is worked out (question 54)
- A book's text stays on the Mac. A list of words is all that reaches the phone
- Your real cards appear on your phone only; checks and pictures are made from stand-ins

## The pieces

Ready, no answer needed:

- [ ] **C2-1, Play made smooth.** Each day's colours worked out once, off the thread that scrolls; the lists no longer rebuilt at every step; the grid held as a picture between steps. App, middling, level 2. Its Must try is your thumb
- [ ] **C2-2, the Cards panel's head**: each deck's numbers and a way in to the review (answer 10). App, small to middling, level 2

Waiting for an answer:

- [ ] **C2-3, the grouped map with its strip** (question 52). App, middling
- [ ] **C2-4, a card under the strip.** Mac and app, middling. After C2-3
- [ ] **C2-5, "What I know"**: the Mac sends each family's chance (question 54). Mac small, app middling
- [ ] **C2-6, "A book" and the other lit sets** (answer 9). Mac and app, middling. After C2-3
- [ ] **C2-7, Words you may meet** (question 55). Mac middling, app small. After C2-5
- [ ] **C2-8, the map moves into Words** (question 53). App, large. After C2-3 to C2-6
- [ ] **C2-9, cards outside the list appended after the last band.** Small; only if you want them shown
- [ ] **C2-10, the pale wash in a passage by your estimate**, not by a fixed band. After C2-5

## What nobody knows yet

- Whether C2-1 is enough for Play on your phone
- The true length of the list on your Mac: the index is not in the workshop
- What the terrain pages in Notes hold: their maker is in your Language project
