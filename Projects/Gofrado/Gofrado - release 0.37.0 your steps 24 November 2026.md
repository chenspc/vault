# Gofrado: release 0.37.0, your steps (24 November 2026)
#gofrado/releases

*From the lead chat (Claude Fable 5.2), 24 November, 22:36. The queue's second run went from 19:17 to 22:33: the builder built seven pieces one at a time and I reviewed each before the next began. Nothing is deployed or committed: both are yours, below. The queue is closed, so you are free to commit and deploy. Tick as you go, and write under "Your notes" where something differs.*

## What is in it

| Piece | What it does | Repos | Passed |
|---|---|---|---|
| B-12 | The year's map goes back to today's end after a rotation; on a bookcase's page, Rename and the colours stand above the photograph actions | app | 19:34, after one fix |
| B-13 | With the Duo opened, Read → Passage has the passage on the right and Words and Queue on the left | app | 19:45 |
| B-14a | Read → Library opens on the shelves: one shelf large, "As a list", one line of cases; "All books, as lists" and "Articles and notes" at the foot | app | 20:30, after three fixes |
| B-14b | With the Duo opened, the Library is two halves: the shelves on the right as on the cover screen, the chosen shelf's books as a list on the left. The Passage/Library switch no longer moves | app | 21:24, after three fixes |
| B-15 | "All books, as lists": one list in an order you choose, rows with a coloured rectangle, stars from one to five | both | 21:54 |
| B-16 | Choosing a passage's source: your books with the most recent first and a search field; saved articles the same; an article by its paper and day alone | both | 22:12 |
| B-14c | A long press moves a case in the line; where Reading and Finished stand is kept on the Mac | both | 22:33 |

All of it comes from your notes of 18:51 in the 0.36.0 release note and your answers of 19:10.

## What I checked, on the tree as it now stands

| Check | Result |
|---|---|
| Service tests, at 0.37.0 (22:35) | 1,141 passed (553 + 588, two batches) |
| pyflakes | clean |
| App checks | all 1,401 pass |
| Type-check | 67 files |
| Clean builds | iOS 22:29 and Mac 22:30: 0 errors, 0 warnings each |
| Pictures | looked at for every piece, on the cover screen and opened; the opened Duo on its side by the Mac's drawing |
| Each piece | reviewed against a copy of both trees taken after the piece before it |

**Not verified, and it cannot be until you do the steps:** nothing has run on the phone. This release is mostly touch: taps, swipes, a long press and a drag. No picture can show any of them.

## 1. Test and deploy

- [x] Test:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && pip install -e ".[dev]" && pytest
  ```
  Expect 1,141 passed. No new package.
- [x] Deploy:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ./deploy/install.sh
  ```
  Expect "Version 0.37.0" and its checks passing.

## 2. The app onto the phone

- [x] In Xcode, run Gofrado on the phone, after the deploy. Stars, the order "recently added", the source picker's order and moving the cases all need the new service

## 3. Must try

**The sliver (B-12), the Duo opened on Progress → Decks:**

- [x] Rotate it from upright to its side and back, several times: no sliver before the first week of any map. *This mend could not be shown in a picture; your rotation is its only test*
> The problem is still there. I have a good guess on the cause now. After I rotate the screen, I can see that the right side of the days (the most recent column) is not aligned to the right boundary. If I close or reopen the screen, it does the right align, which results in no sliver on the left.
> **Lead, 00:40:** your diagnosis fits the code. The map is at today's end only because code scrolls it there after each change of width, and a rotation leaves it short. Mending that scroll once more would again be something neither chat can test. So B-17 changes the design: the map's resting place becomes the scroll view's own zero (nothing scrolls it there, so nothing can leave it short), and its window is cut to a whole number of weeks in the same pass as its width. Today's column is then flush right and the oldest week whole, by construction. Your rotation is still the only real test. 

**The Passage opened (B-13):**

- [x] The passage is on the right, its words on the left. Tap two words, Capture, Clear
> The “Paste” button that was previous there is missing now. I kind of like it, and would like to bring it back. The right hand side is wider than how it looks on the coverscreen, it’s the side that sits on the hinge. I think we should let the left side be the wide side, so that the right hand side stays the same width as it is seen on the coverscreen. This applies to both passage and Library as they share the same space.
> **Lead, 00:40:** the widths, from your screenshots: on the cover screen a page is 382 points wide beside the rail. Opened, the halves are 433 each and the right one starts 42 points left of the fold. B-18 puts the line between the halves **on the fold**: left 475, right 392 (10 more than the cover screen). Say if you want exactly 382.
> **Paste:** I do not know which button you miss, so B-18 only looks for it. The one Paste in the app is on the empty page (no passage open), beside "Mark words", and nothing took it out. One thing changes by itself: until now that button straddled the fold. (01:30: in every picture B-18 took, cover and opened, Paste is there beside "Mark words".) **Where was it missing: on the empty page with the Duo opened, or somewhere else (the top bar)?**
Your answer:  
> With the current ratio, the left handside looks ugly when I switch to the Queue tab, of which the bottom [Cards/Record] buttons extend to the midline, but the cards is squeezed. My guess is that this is due to the current left side was previously on the right, hence narrower, and was brought to the left without adjusting the ratio. It may still be a good ratio once the screen is closed and this part becomes the lower half of the screen. One addition design tweak I would suggest, when the phone is closed, is that the selected words (Words) is brought down initially to only show to the poinnt of the word capsules, a handle bar indicate this part can be brough up. Once it’s up, it should be almost to the top. This way, the word selection and work definition checking and capture/queue can almost all use the full real estate of the cover screen.
> **Lead, 00:40:** the Queue: B-18 first shows the squeeze in a picture, then mends it. My guess is that each half still thinks it is a whole wide screen and the list takes a wide screen's margins.
> **Lead, 01:30, after B-18:** that guess was wrong. In the simulator's picture the rows keep their ordinary margins, and nothing of the Queue was changed. What the picture does show: the bar at the foot runs a little past the rows' card to the edge of the half, and "Cards" is a small mark beside a wide "Record". B-20 will line the bar up with the rows and give the two buttons equal room. **Was it one of those two, or are the rows themselves narrower on your phone? If the rows, a screenshot of the Queue opened on its side would show what neither chat can draw.**
Your answer: 
> The handle: yes, B-20. Down, the pane is a handle and one row of capsules, about 70 points. Up, it reaches to about 56 points under the bar. A tap on the handle changes rest and so does a drag on the handle's own strip; a tap on a capsule brings it up on that word. **One thing I added:** a small Capture button at the right end of the low row, so that capturing never needs the pane up. Say if you want the row to hold the capsules alone. 
> By the way, the grey rectangle curently under the buttons of the lower righthand coner in the capture UI is just ugly. We should improve the design of this area.
> **Lead, 00:40:** I read this as the grey block under the tab buttons at the lower right of the cover screen: the pane's background has no edges, so it runs on under the rail. B-20 makes the pane a rounded card inside the page, and stops the Queue's and Record's bars at the page's edge too. **If you meant something else (the Clear button?), say.**
Your answer:  
- [x] Fold on the passage: the cover screen shows the passage as before
> This works, but still th ecapture window is taking up so much area during the selection process.
> **Lead, 00:40:** the same piece: while you choose words the pane stays down. 

**The Library's front (B-14a), on the cover screen:**

- [x] Read → Library opens on Reading, with the line of cases under it, all in view without scrolling
> This looks fine. However, I had a book case where one of the shelf contains a four-volume series whose series title was put underneath the shelf board. This brings the how lower half down by a little. The last bookshelf also moves the line a little, possibly due the books sizes where modeled to be larger. It’s still acceptable, but looks sloppy in terms of design. I would hope the shelf area of the screen stays mostly stationary in the verticle directly, so that the bookshelves don’t move up and down as the shelf content changes. There’s currently a big gap between the two Imagined bookshelves. My initial idea is too remove the division of rooms so that bookshelves are just one row, preferable equally spaced apart. At the moment moving the finished shelf from the second to the last creats another imagined room. Not ideal. Let’s just merge the line.
> **Lead, 00:40:** measured on your three screenshots, the lower half moves by up to 40 points: 16 because the heading is one line for Finished and two for a bookcase, 25 for the series' name under the board. B-19: a heading of two lines always, the strip under the board always there, one "As a list" row always, every case in the line the same height. The picture run will print where the board, the row, the line and the foot rows stand, and the four numbers must be equal for every shelf.
> The gap: a case was as wide as the caption over it, and "Imagined shelves" is wide. B-19 takes the captions away and gives every case the same width and the same gap; four stand whole on the cover screen. B-21 then removes the rooms: one order on the Mac, anything anywhere. 
- [x] Tap Finished, then a bookcase: the top changes and the chosen case lifts
- [x] Tap the same bookcase again: its next shelf. Swipe up and down on the large shelf: the shelf below and above
> I think we should remove this swipe gesture as it is too inconsistent and, more often than not, causes unintended movement of the whole UI. I noticed that tapping the bookshelf rotates between the levels. That’s neat and intuitive with the blue box visual cue. I think the user can figure it out. Or maybe we add a pair of up and down buttons on the right hand side (removing the settings button on this Read tab), I think that would be more consistent.
> **Lead, 00:40:** the swipe goes (B-19). The tap that goes round the levels stays. The pair of buttons comes, **but in the page, at the right end of the large shelf, up above down**, not in the rail. The reason: when Settings and the search stood together at the bar's end, the opened Duo folded the two into one "more" button, and I cannot see what the rail does with two. In the page they are beside the shelf they move, and Settings keeps its place. If you want them in the rail in Settings' place, it is a small change to try on the phone.
> **Lead, 01:33, more exactly:** the simulator's cover-screen picture shows the bar's buttons stacked in the rail (the passage has three there), so on the cover screen your pair would stand in the rail as you pictured it. What I cannot see is the Duo opened, where two were once folded into "more". The pair in the page works in both, which is why it is built first. 
- [x] Tap a spine
- [x] "All books, as lists" and "Articles and notes" at the foot; "+" for Add a book, Scan a bookcase, Rooms
> This is a little ambiguous. The concept of “All books” here were introduced when we manually added the 27 books, which was before we introduced the bookshelf scanning and the later scanned example bookshelves. The “All book” concept now need a update. We porbably need to include all the books that have been input manually and/or recognised during the scan. We can add option once we are in the “All book list”, but we shouldn’t leave it as it was.
> **Lead, 00:40:** B-23. "All books" becomes every book: the 27 (added in the app, or known from the knowledge base and your reading) and every book whose title was read from a shelf, one row for each title, with where it stands. At its top, beside the order, a choice of what to show: all, the books used in the app, the books on the bookcases. One more order: by place. The 34 spines not yet read have no title and are counted in a line at the foot.

**The Library opened (B-14b), the Duo on its side:**

- [x] The shelves on the right as on the cover screen; the chosen shelf's books listed on the left
> Again, the right half is wider than it is on the cover screen. And I think keeping it consistent looks better.
> **Lead, 00:40:** the same line on the fold (B-18): the Library's right half is then 392 wide, the cover screen's 382 plus 10. 
> I also think the left hand side list should just include all books on all levels of this bookshelf, scrolling down would go to a lower shelf – maybe with some visual separation when crossing the boundary and update the right hand side once we are on a different shelf list on the left.
> **Lead, 00:40:** B-22. The left list holds the whole bookcase, top shelf first, each shelf under a heading with a rule in the bookcase's colour. As a shelf's heading reaches the top of the list, the right shows that shelf; choosing a shelf on the right (the case, the buttons) brings the list to it. The two are kept from chasing each other. Scrolling by hand is yours to try: I cannot. 
- [x] Tap another case: the list follows. Tap a row, and a spine: the book opens on the left
- [x] Change between Passage and Library and watch the switch: it should not move

**Moving the cases (B-14c):**

- [x] Press and hold Finished in the line, drag it past your last bookcase, let go: it stays there, also after closing and opening the app
> It works. But like I said earlier I don’t like that it slips rooms into more rooms. Therefore, I think we should just remove the room concept, and simply keep a continuous line of bookshelves. The “+” button should allow the user to add a vitual bookshelf which follow certain rules, such as “read in 2025” or “favourite (>4 stars)”. In a way, the “Reading” and “Finished” shelves are just special cases of this mechanism – although we probably force the two to be present and can’t be deleted, or at least when the user tries to delete, ask them “Are you sure..” and remind them that they can bring it back with the rule based mechanism.
> **Lead, 00:40:** B-21 removes the rooms from everything you see: no captions, no "Rooms" under "+", no room asked for at a scan, a book's place said as "Bookcase 2, shelf 3". Your line as it stands tonight is kept. The rooms stay in the Mac's file, unread, until you say they can go.
> B-24 is the shelf by a rule, under "+". The first rules: finished in a year, read in a year, stars at least N, by an author. Reading and Finished become two of the same kind. I took your second option: either can be removed after an "Are you sure", which says how to bring it back from "+". The books keep their marks either way. It is the last and largest piece and may not be reached tonight. 
- [x] Press and hold a bookcase and move it among the cases of its own room. A short tap still chooses

**All books (B-15):**

- [x] "All books, as lists": each row has its coloured rectangle. Choose each order and turn it round with the arrow
> See my comments on the “All books” list above
- [x] Open a book, give it stars, go back: they show in its row. Tap the same star again: they go

**The source of a passage (B-16):**

- [x] On a passage, Source → Book → "Choose one of your books": the one you last chose or read is first; type a few letters and the list narrows; one tap chooses
- [x] Source → Article → "Only the paper and the day": give a paper, keep today, Done
- [x] **Before you record a word from such a source, read the source line in Record's preview** (point 5 under "Yours to decide")
> The Paper and Data display is repetitive. For example, when I input paper as The Economist, and give today’s date. In the Queue, it shows “The Economist . 25 November 2025 /n The Economist”. Why not just “25 November 2025 /n The Economist”
> **Lead, 00:40:** agreed, in B-17: wherever such a source is shown, the day is the title and the paper stands under it, once. Shown, not stored. Record's preview goes on showing exactly what would be written, and how Record words such a source is still point 5 below, which waits for you: nothing of Record is changed tonight.

Your notes:

## 4. Commit, once the must-try list is done

- [x] The service:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git add -A && git commit -m "Stars for a book; where the imagined shelves stand in the line; recency for choosing a source (0.37.0)" -m $'Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw'
  ```
- [ ] The app:
  ```
  cd ~/Code/Duo && git add -A && git commit -m "The Library opens on the shelves: one shelf large, one line of cases, two halves when opened; the passage on the right; all books in a chosen order, with stars; a picker for a passage's source; the year's map after a rotation" -m $'Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw'
  ```

## 5. Try later

- [ ] B-12: scroll a map back by hand and let go: it rests on a whole week. On a bookcase's page, Rename and the colours come before the photograph actions
- [ ] B-13 and B-14b: the same with the Duo upright; with "follow the fold" on
- [ ] B-14a: search for a book that stands on a shelf and tap it: the front goes to its bookcase and shelf. The palette beside "Reading"; the ⓘ beside a bookcase's name
- [ ] B-14b: fold with a book open on the left. Text two sizes larger: the page then scrolls, and the swipe on the shelf gives way to it
- [ ] B-14c: drag to the edge of the line so that it scrolls; let go outside the line
- [ ] B-15: close and open the app: the order is kept
- [ ] B-16: the same picker from Today's reading record; the search field with the keyboard up on the cover screen

Your notes:

## Yours to decide

Each is built one way and can be turned round. Write under each.

**1. What stood below the Library is now one tap away.** That was my decision during the review, not yours. With a bookcase chosen, the front filled the cover screen and the lists were left in a strip 45 points high under it. So "All books, as lists" and "Articles and notes" became two rows at the foot, and "Add a book" went under "+". The other way is a page that scrolls as one, where a swipe on the shelf has to be told apart from scrolling. Keep it so?

Your answer:

**2. The sizes on the front.** The large shelf is 150 points high and each case in the line 76, so that everything fits the cover screen with the tallest names. Right, or would you trade some of one for the other?

Your answer:

**3. "New" is a round icon when the Duo is opened.** That is what keeps the Passage/Library switch from moving: the bar lays the switch out after its first item, and the word "New" was wider than the Library's tray. On the cover screen it is still the word. Acceptable?

Your answer:

**4. "All books, as lists" is one list, not three.** Being read or finished is said at the right of each row. And two things about its dates:

- "Recently added", for a book known only from the knowledge base, uses the day its first sentence was captured, and says "First word 4 May 2026" rather than "Added". The other way: such books go last
- "Recently read" counts a captured word as reading, and then says "Last word kept …". The other way: only reading records count

Your answer:

**5. How a paper-and-day source reads in the knowledge base.** I proposed, and you agreed, that it be recorded as an ordinary article with the title "The Economist, 24 November 2026", with nothing changed in Record. The builder ran Record's own wording on it, and the source line comes out as:

`The Economist, "The Economist, 24 November 2026", 2026-11-24`

The paper is named twice, and the date at the end is the day the word was captured, which is not the paper's day when you read an older issue. A cleaner line needs a small change to how Record words such a source. That is a change to what is written to the knowledge base, so it is yours to allow. Leave it, or change it?

Your answer:

**6. A book chosen in the picker but never captured from** stays first on that device only. Keeping the choice on the Mac would be a new write there. Leave it?

Your answer:

**7. A shelf standing alone in the line** (Finished moved to the end, say) keeps the caption "Imagined shelves" over it. Or no caption for a shelf alone?

Your answer:

**8. A real shelf on the cover screen is drawn at the screen's width**, as its own page draws it, so narrow spines carry no title there; they do with the Duo opened. Say after you have seen your own shelves whether that will do.

Your answer:

Still open from the 0.36.0 note: what the two shelves hold, colours from the photograph. (More imagined shelves is now B-24, the shelf by a rule.)

**Lead, 25 November 00:40, after your comments above.** Point 7 falls away: without rooms there are no captions. Point 1 loses its reason once the swipe is gone, and the two rows at the foot stay unless you say otherwise. Points 2, 3, 4, 6 and 8 stand as built until you write under them. **Point 5 is the one I cannot go round: nothing of Record changes without your word.**

## Things you should know

- **Seven fixes were sent back during the run**, each from a picture, and each was mended before its piece passed. Two were owed to my own briefs: the lists left in a strip under the front, and a "large" shelf that had shrunk below the cases
- **In B-12 the switch was first held in place by drawing it 200 points from where the bar puts it.** The pictures were right to the pixel. I had it taken out, because a control drawn away from where it is hosted may not take touches there, and no picture could have told us. B-14b then did it by structure
- **The builder ran `git status` in the app repo from its VM**, its second git command of the day against the rule, and said so itself. I looked: no lock file, both repos as you committed them at 18:58
- **The iPhone Duo simulator stopped answering five times today.** Each time the picture was drawn by the Mac instead and said so, and I took the cover-screen ones again
- The opened Duo on its side can only be pictured by the Mac's drawing, which shows no bars. So the switch's place in that shape is not seen; it is measured upright

## What was left

- Nothing was stopped. All seven pieces ran
- Small things found on the way are in `duo-team/briefs/_small-things-for-the-next-brief.md`: a wide chosen case can be cut at the right edge of the line; the sheet's heading "Source of this passa…" is cut on the cover screen; pages the app no longer reaches

## Where the detail is

`_claude/exploration/duo-team/`: briefs in `briefs/` (B-12 to B-16 and their fix briefs), the builder's reports in `reports/`, my reviews in `reviews/`, the run's record in `queue.md`. Pictures: `_claude/exploration/duo-reports/2026-11-24-b12/`, `-b13/`, `-b14/`, `-b15/`, `-b16/`, and the builder's own in `-b14a/`, `-b14b/`, `-b14c/`.
