# Gofrado: plan C, Cards on Progress (30 November 2026)
#gofrado/plans

**The chat that reads this note is the lead's: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw**

**30 November, 14:29: replaced** by [[Gofrado - plan C2 the map of what you know 30 November 2026|Gofrado: plan C2, the map of what you know (30 November 2026)]], after your answers 8, 9 and 10. This note stays as the record of the first plan.

From the lead, 30 November 2026, 02:14. One of seven plans made from your list of 29 November; all are listed in [[Gofrado - ideas and plans the index from 30 November 2026|Gofrado: ideas and plans, the index (from 30 November 2026)]]. Its questions live in [[Gofrado - questions for you 30 November 2026|Gofrado: questions for you (30 November 2026)]], numbers 8 to 10, with the context you asked for on two of them.

## What it is for, in your words

- 1: "It makes sense to change Terrain to Card which then shows the information of the decks in a map." And at 23:35 on 29 November: "Cards" for now
- 2: "How to see the cards in the menu needs rework."
- 14: "Make a highlighting tool for marking out word in the learning terrain."

## What is there today (read in the code of 0.44.0)

- **Progress has four panels:** Streaks, Decks, Map, Words. Nothing else is in its toolbar but Settings
- **The Map panel** (Terrain before; Cards from piece S-02) is a grid, one small cell for each word family, commonest first, marked "1k" to "25k" at each thousand. A cell's colour is the level of its strongest or weakest card; grey is not studied
- **Its controls:** Stability, Recall, Difficulty, Interval; "Strongest card" or "Weakest card"; a button for each source with its count; "Find a word"; a slider through past days. Under the grid, four lists: Weakest, Lapses, Hardest, Next new
- **A tap** outlines the nearest family that has a card and opens a box: its name, before, after, close, and one line of text for each card. The card itself cannot be opened. Only one cell is ever outlined, and no mark is kept
- **The Decks panel** has a card for all decks and one for each deck: what is due, a ring by kind, "Cards answered", a year of days. Under the Vocabulary deck stand the two rows that lead to the try-out and the review
- **A card's face** is seen only inside a review. No page lists cards. Gofrado's own decks have routes on the Mac and no screen

## Rules of yours it must not break

- Everything here reads. Marks and flags to Anki wait for your word
- Your real cards appear on your own phone and nowhere else: pictures and checks are made from stand-ins

## The pieces

- [ ] **S-02, the panel's name is "Cards"**. App, small. **Queued for the next run**
- [ ] **C1, the decks' numbers at the head of Cards**. App, middling. Waits for question 10
- [ ] **C2, a way in to the review from that head**. App, small, after C1. Question 8 (c)
- [ ] **C3, the review's cog in groups, or as a sheet**. App, middling. Question 8 (d)
- [ ] **C4, lit sets on the grid**: a book's words, the due ones, your own picks; kept on the phone. App, middling. Waits for question 9
- [ ] **C5, a card's face from the box on the grid**. Mac and app, large: the Mac needs a way to give one card. Question 8 (a)
- [ ] **C6, a list of a deck's cards, with search**. Mac and app, large. Question 8 (b)

## What nobody knows yet

- What a "source" on the grid is, a deck or a book: not checked
- Whether one card can be read from Anki fast enough for a box that opens at a tap
