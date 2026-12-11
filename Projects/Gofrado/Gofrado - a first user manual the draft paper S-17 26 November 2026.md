# Gofrado: a first user manual, the draft (paper S-17, 26 November 2026)
#gofrado/papers

*From a subagent (Opus) for the lead chat, 26 November 2026. The paper is `duo-reports/2026-11-26-papers/S-17-a-first-user-manual.md`, with `S-17-gaps-and-questions.md` beside it. **Checked in part by the lead (26 Nov 04:12).** What I checked, and how: (1) the gaps: twenty of the twenty-two looked for in the app's code by their own words, at the places the paper names: all there, as it says. (2) The manual's sections 10 to 13 (the Library, a book's page, Articles, the try-out) read against what I know of 0.40.0 from reviewing it: right. **Not checked:** sections 1 to 9 and 14 to 20, line by line. **Already overtaken by 0.41.0, to change when the manual is next taken up:** the Library's front (one button at a shelf's heading, the "+" at the line's end, All books' two controls), Articles (their own shelf, and "Add an article"), the try-out (one way of answering, Clear and Send, and a sitting that counts), and the rooms, which are gone. Three of the gaps are closed or closing with it: the small controls (15), articles added only by a captured word (21), the old Bookshelves page (22). One thing the paper noticed that I pass on: the pictures' fixture `Checks/fixtures/day.json` "looks like a real timetable". If it is a day of yours, say so and it will be replaced by an invented one.*

## Questions first

**1. Where should the manual live?**
> One Markdown file kept with the app's code, shown inside the app (Settings → Help), and the same text later on gofrado.app; a PDF only as an export. One source cannot drift, and a tester reads help where the question arises.

Your answer:

**2. Who is its first reader?**
> A tester using your Mac's service with a phone of their own, before there is a Mac-less mode; the manual says plainly which parts are yours alone. That is the only tester the app can serve today.

Your answer:

**3. The parts that rest on your own set-up (Today from Bear, Make cards, From a note, the decks): keep or leave out?**
> Keep them, each marked "the owner's set-up" in one line, and short. A tester will see these pages, and an unexplained page is worse than a marked one.

Your answer:

**4. Pictures: from the picture runs as they are, or a set of its own?**
> A picture run of its own for the manual, on one demonstration library of invented books, on the cover screen, after the rename. The runs' pictures show states under review, and some test files look like a real person's day.

Your answer:

**5. Its voice.**
> As the draft: "you", plain sentences, the app's own words in bold, no history of how a page came to be. The app already speaks this way.

Your answer:

## The short of it

- A first manual of Gofrado at 0.40.0, for someone handed the app: what each thing is for, then how to work it, as checkbox lists. About 8,500 words. Every example is invented or from the app's test files
- Read from the code at 00:54 to 01:05 on 26 November, while tonight's queue was changing it. The sitting that counts and the Articles shelf are left out (one line under "Coming"). Points the code could not settle are marked [to check]
- Nothing was run or seen on a phone; pictures are named, not embedded
- The main finding: **every page needs your Mac, and much of the app is built round your own set-up**. The manual says so first, and each section ends with what it does with the Mac out of reach

## The manual's contents

1. What Gofrado is
2. What it needs today
3. Getting connected
4. The five tabs at a glance
5. Capture: a thought
6. Read: a passage and its words
7. Reading on paper
8. The Queue and Record
9. Make cards
10. The Library (the front; Reading and Finished; shelves by a rule and books you choose; bookcases; All books; adding a book)
11. A book's page (chapters, characters)
12. Articles
13. Cards: the try-out of answering by senses
14. Progress (streaks, decks, the terrain, words)
15. Today (the closeout, the day's reading)
16. Notices, notifications and the Shortcuts actions
17. Visuals
18. Settings
19. When something goes wrong
20. A glossary of the app's own words
21. Coming

## The ten gaps that matter most

Things the manual could not say because the app does not say them. Twenty-two in all are in the second file, each with where it is in the code.

1. **Nothing says what the Mac is, or that it is needed.** The first page asks for an address and a token and points to steps only the Mac's owner can take
2. **Today is empty without your morning note** in Bear: "Can't load today", with nothing on what the note is
3. **"Cards" means three things**: the Queue's Cards button (Make cards), the try-out (answering by senses), and Today's "Review on this phone" (real reviews, written to Anki)
4. **The try-out appears only under a deck named exactly "Vocabulary"**, from an export made on the Mac, on a fixed London day
5. **Two capture places are your own notes**: Compare words and Deck ideas are fixed on every device
6. **"Knowledge base" is never explained**, and is assumed to exist
7. **"Shelf" has three senses**; "Take this book off the shelf" means the app's list of books added by hand, beside "Off its shelf while I read it" and "Take it out of the bookcase"
8. **No help page, and no version shown** for the app or the service
9. **"The Mac refused the request (code …)"**: only a number, also for a service older than the app
10. **"Your API credit"**: the credit is the Mac owner's, and a tester is not told
