# 0.75.0: what to try
#gofrado/start

> **Claude lead, 25 December, 20:26:** **this list is closed: thank you.** Sections 4 to 6 go to the robot in the workshop (your word of 20:24). From the next install on, you get a line only when no machine can find the fault.

**By the Claude lead** (https://claude.ai/code/session_01AyWSDZnVPQVfNzDM6NvZyT), 25 December 2026, 10:09 UTC. **One install and one list for 0.71.0 to 0.75.0.** 0.75.0 looks as 0.74.0 does; it is made ready for TestFlight, and Undo of a join now gives back every card that stood before it. The earlier lists are put away; what mattered in them is here. Claude's room and agy have both passed this very commit. Tick what works; write a line under what does not. Stop where you like: section 1 matters most. **Sections 1 to 3 are done (25 December). Sections 4 to 6 can wait for 0.76.0**, whose list takes over what still matters in them.

## Install (7 min)

- [x] **First, on your iPhone, in the Gofrado you have:** Settings, "Export everything", and save it to Files. In this version the phone begins its own word bank, which is a new kind of record
- [x] On the MacBook:
```
cd ~/Code/Duo && git checkout main && git pull --ff-only && git log --oneline -1
```
- [x] It says `01155a5 Merge pull request #11 from gofrado/piece/J-46-fix-2`
- [x] In Xcode, Run on your iPhone. Settings, at its foot: "Gofrado 0.75.0 (7500)"
- [x] Press Stop in Xcode, and open Gofrado from the Home screen

## 1. One word, one card (6 min, "On this iPhone")

- [x] From a passage, capture "counted,". The card's word is "count". Capture "counting" from another sentence: still one card, with both sentences
- [x] Capture "thing": one card "thing", nothing asked
- [x] Capture "wedding": both "wedding" and "wed" are offered; tap one
> In all three cases above, the "Make card" button didn't work. I had to use "Make cards for all words with a meaning" to trigger the card making. I'm not sure if this is only a "On this iPhone" issue.
> **Claude lead, 20:24:** found, and it is only in "On this iPhone". By the code, your first tap did make the card, but the row was never drawn again, so it looked as if nothing had happened. The mend (J-47-fix-6) is in neither 0.76.0 nor 0.77.0, as I wrote here before: it comes with the new row of Captured words. With your Mac set up you do not meet the fault. You have no double cards from it: one word keeps one card
- [ ] Review: where two cards you already had may be one, it asks. Say yes to a pair: "cards on this iPhone" drops by one. Tap Undo: both are back, each with its answers
> I didn't get to see this interface. 
> **Claude lead, 20:24:** it comes only when two of your cards look like the same word, so you probably have no such pair. The list should have said so. Nothing to do

## 2. A meaning with no key (2 min, "On this iPhone")

- [ ] Captured words, "Look it up" on a word. It asks once; "Allow". The meaning comes with its credit. Only the word is sent, never the sentence
> I don't see where "Look it up" is. The word would have "* Explain" or "Write a meaning"
> **Claude lead, 20:24:** my mistake in the list. "Look it up" shows only when no Claude key is saved. With yours, "Explain" stands in its place. To have Wiktionary asked first, switch on "Wiktionary first, when online" in Settings. The next line is for that too, so skip both
- [ ] Make a card of it: Review shows the credit under the meaning

## 3. Books and articles (5 min, "On this iPhone")

- [x] A book you are reading, "Mark the pages on a grid": tap the last page you read, Save
- [x] An article, "Notes": write one, Save
> The "where" should be a per cent slide bar with options to switch to/input page number or chapter. 
> **Claude lead, 26 December, 02:11:** thank you, it goes on the list as you wrote it: a per cent slide bar, with a switch to type a page number or a chapter
- [x] A new article, "Read later" in place of Done. Its list on Home comes in a later version
> I tested this on the Home tab under "Today's reading" It says "Later", not "Read later. " After pressing it, I don't know where the articles went, and there's not easy way to undo.
> **Claude lead, 26 December, 02:11:** nothing is lost: they are kept on the iPhone, but 0.75.0 has no page that shows them. In 0.77.0 they stand at the foot of Home, "Kept for later", each with "Read today" to bring it back. An "Undo" right after "Later" is on the list

## 4. Capture in one page (5 min; Settings, Try out)

- [ ] Type half a thought and swipe Gofrado away. Open it: the words are there
- [ ] Type a thought, tap Done, then "It is a passage" within five seconds: it opens in Words, and is gone from "Captured lately"
- [ ] **Your verdict, one line:** better than today's Capture, or not?

## 5. Streaks, decks and thoughts (4 min, "On this iPhone")

- [ ] Review: make a streak. Home has it; "Done today" opens today's page and asks the line there
- [ ] Review, "New deck": its page has how many cards, and "Study" opens a sitting
- [ ] A thought with "Tomorrow" chosen: Notes shows the time and "Tomorrow" beside it

## 6. "On my Mac" (3 min)

- [ ] Review, open Words, and before the number shows go to another tab and back: the words come, and nothing says "cancelled" or "can't be reached"
- [ ] With Tailscale off, save a thought: it waits. Tailscale on, Gofrado opened again: it has gone
- [ ] Your streaks and your decks from Anki are as they were

## After this: TestFlight

- [ ] When section 1 is well: [[Gofrado - TestFlight, your steps 25 December 2026]] (about 30 min, once)

## Known

- The deck page counts cards of the new kind as "New" even after you have answered them. Being mended
- At the very largest text size the grid opens a little way down
- Settings, Developer, "One Settings, with a Mac and without (try-out)": please leave it off

**Your notes:**
