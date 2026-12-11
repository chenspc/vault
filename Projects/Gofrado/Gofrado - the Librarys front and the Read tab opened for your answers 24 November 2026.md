# Gofrado: the Library's front and the Read tab opened (for your answers, 24 November 2026)
#gofrado/interface

*From the lead chat (Claude Fable 5.2), 24 November, 18:56. Your notes in the release note of 0.36.0 ask for a real change to the Library and to the Read tab with the Duo opened. This is how I have read them, how I would cut the work, and the questions that decide the design. Write under each. A drawing of the same is in the chat.*

## How I have read you

**On the cover screen, Read → Library opens on the shelves themselves:**

- [x] At the top, one shelf drawn large with its spines, Reading to begin with, and "As a list" under it
- [x] Below it, one line of small cases that scrolls sideways: Reading, Finished, then every bookcase
> We should allow long press to move the bookcases around, in case, for example, people prefer the finished case to be at the end.
- [x] A tap on a case changes the shelf shown at the top. The chosen case is lifted or a little larger
> Many bookcases would have more than one level/shelf, so allow up/down/left/right swipe movement between section would be nice
- [x] Bookshelves is no longer a second page behind a link, and the separate lines of B-02c (imagined shelves, then one for each room) become this one line
- [x] "All books, as lists" stays at the foot, with rows like a shelf's list, an order to choose, and stars

**With the Duo opened, one rule for the Read tab: the right half goes on showing what the cover screen showed, and the left half adds to it:**

- [x] Library: the shelves on the right, exactly as on the cover screen; on the left, the chosen shelf's books as a list
- [x] Passage: the passage on the right; Words and Queue on the left (today they are the other way round)
- [x] The Passage/Library capsule sits over the right half in both, so it never moves

If any of this is not what you meant, say so here first:

Your answer:

## How I would cut it

| Piece | What | Waits for |
|---|---|---|
| B-12 | Three small things: the sliver after a rotation; Rename and the colours above the photograph actions; the capsule keeping its place | Nothing. Brief written; the builder can take it once 0.36.0 is committed |
| B-13 | The Read tab opened: Passage on the right, Words and Queue on the left | Question 4 |
| B-14 | The Library's front: a shelf at the top, one line of cases; opened, the list on the left | Questions 1 to 4 |
| B-15 | "All books, as lists": the new rows, the order, stars | Question 5 |
| B-16 | Choosing the source of a passage: books by most recently chosen or read, and a field that narrows the list as you type; the same for saved articles | Nothing more from you |
| Later | An article known only by its paper and its date | Question 6 |

## Questions

**1. A real bookcase has several shelves, and the top shows one shelf. How do you move among its shelves?**

- (a) My proposal: a tap on a case shows its top shelf. Inside the lifted case the shelf being shown is marked. A swipe up or down on the large shelf, or another tap on the case, goes to the next shelf.
- (b) Or: for a real bookcase the top shows the whole bookcase drawn large, as its page does today, and a tap on one of its shelves opens that shelf.

Your answer: Your (a) is similar to what I suggested above. Go with (a). 

**2. Rooms in the one line.**

- (a) My proposal: the room's name as a small caption above the first case of each room, so the line still says where things are.
- (b) Or: no rooms in the line; a case's room is seen only on its own page.

Your answer: (a)

**3. A bookcase's own page** (Claude's note, the list of its shelves, photograph again, rename, colours). My proposal: it stays as it is, reached from a small button beside the chosen case's name at the top. Scanning a new bookcase stays under "+". Agreed?

Your answer: Agreed

**4. The rule of the two halves.** Is it for the Read tab only for now (my proposal), or do you want Progress and Today looked at in the same light later? And should it hold in both orientations of the opened Duo?

Your answer: Let’s only do it for the Read tab as you suggested

**5. Stars.**

- Whole stars, one to five; no stars means not rated
- Set on a book's page, and shown small in the lists
- Kept on the Mac beside the Reading and Finished marks. **Not written to the knowledge base**
- Orders offered: recently read, recently added, recently finished, A to Z, stars; each up or down

Is that right? And should a book's stars show anywhere else (on its spine, in the day's note)?

Your answer: all correct. 

**6. An article known only by its paper and its date.** A capture's source goes into the knowledge base through Record, so I ask before anything changes there. My proposal: the picker lets you give a paper and a date without a title; the source is then recorded with the title "The Economist, 24 November 2026" and the paper as now. Nothing new is added to the knowledge base's own shape. The other way is a date kept for every source there, which belongs with the knowledge-base redesign. Which?

Your answer: Let’s go with your proposal. 

## Still open from the release note

Under "Yours to decide" there: points 1 (what the two shelves hold), 3 (fuller small cases), 4 (more imagined shelves: years, kinds) and 5 (colours from the photograph) are still yours. Points 2 (the heading "Imagined shelves") and 6 (where the Queue is reached) are overtaken by the above, if I have read you rightly.
