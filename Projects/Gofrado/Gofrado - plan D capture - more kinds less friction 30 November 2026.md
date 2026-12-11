# Gofrado: plan D, capture: more kinds, less friction (30 November 2026)
#gofrado/plans

**The chat that reads this note is the lead's: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw**

From the lead, 30 November 2026, 02:14. One of seven plans made from your list of 29 November; all are listed in [[Gofrado - ideas and plans the index from 30 November 2026|Gofrado: ideas and plans, the index (from 30 November 2026)]]. Its questions live in [[Gofrado - questions for you 30 November 2026|Gofrado: questions for you (30 November 2026)]], numbers 1, 2, 11 and 12.

## What it is for, in your words

- 5: "A read-later function to add to today's list"
- 7: "Give 'Passage' option when capturing, e.g. word, phrase, name, sentence. Each of them can have a default behaviour"
- 11: "A handy option to keep the photo if the recognition isn't good enough." And: "If a user runs into the same situation several times, give a hint, shortcut to the corresponding settings page and back."
- From your Must try of 0.44.0, 30 November: the box that wakes at a tap, the paste button, the source under the passage's box, and "four buttons 'Mark words' (blue), 'Mark phrases' (green), 'Mark names' (purple), 'Mark sentences' (yellow)", with: "We will worry about the downstream a little later … Sentences should be recorded in reading notes which is something we will design later, but for now just collect and record."

## What is there today (read in the code of 0.44.0)

- **A thought** goes to today's note, tomorrow, the inbox, Compare words, Deck ideas, a project note, or wherever Claude decides
- **A passage** is typed or pasted, then marked. A tap takes a word. **A phrase can be taken already**: two taps in one sentence, or a phrase the Mac offers. A name exists only as a book's character. A sentence as such cannot be taken, and a capture has no kind
- **A marked word's road:** Capture, with the source asked first; the Mac's queue, your word bank untouched; "Add to word bank", previewed and confirmed; then Make cards
- **A page's photo** is read on the phone and only its text goes to the Mac. Photos are kept only of pages you keep. A page that reads badly asks for another photo; its photo is never kept, and nothing counts how often it happens
- **Home's day's reading** shows books and the pieces the Mac picks from feeds. An article is saved by the Library's "Add an article"; a piece merely opened is not kept
- **From outside the app:** Shortcuts actions for a thought, a passage (with a link) and a page or screenshot. No Share extension, and no read-later list

## Rules of yours it must not break

- Your word bank is written only by "Add to word bank" and Make cards, and its writer is not changed. So a sentence, or a name with no book, is kept in a file of its own on the Mac until you say where it belongs
- Choosing the current book is an option, never the default
- Photos of pages stay on the phone and the Mac. Only text goes over the network; the image only as a second attempt
- A new target or capability in Xcode is yours to add

## The pieces

Queued for the next run, no answer needed:

- [ ] **B-85**, a passage's source opens when it is tapped (the fault you met)
- [ ] **S-03**, a box wakes when it is tapped; "Mark words" at the left, the paste button, the ⓧ at the right; the source's row under the passage's box; one ⓧ with the phone open. Built on my suggestion for question 1
- [ ] **B-88**, on Article, one field "Search title/link/paper"
- [ ] **S-05**, on the Duo's cover screen, two rail buttons for the thought and the passage
- [ ] **B-87**, a thought sent to a project note is added at its end

Waiting for an answer:

- [ ] **S-04, the four kinds of marking** (7). Large, two pieces: the Mac first (a kind on every capture; sentences and loose names in files of their own), then the app (the four buttons, the colours, "Make it a phrase" gone). Waits for question 2
- [ ] **D5, a default road for each kind**. Later, as you said. After S-04
- [ ] **D1, "Read today" on a saved article**, shown on Home's day's reading (5). Mac and app, middling. Waits for question 11
- [ ] **D2, a Shortcuts action "Read later"** that takes a link. App, small. After D1
- [ ] **D3, a Share extension**. App, large. After D1; the target is yours to add
- [ ] **D6, "Keep this photo" on a page that read badly** (11). App, middling. Waits for question 12
- [ ] **D7, a hint after three, with a way to the setting and back**. App, middling. After D6

## What nobody knows yet

- Whether the Shortcuts action for a passage saves its article or only opens it: not checked
- "No Share extension" rests on a search of the project's file; the targets in Xcode were not read
- Where sentences end up for good: with reading notes, which wait for [[Gofrado - plan E Notes as a Zettelkasten 30 November 2026|Gofrado: plan E, Notes as a Zettelkasten (30 November 2026)]]
