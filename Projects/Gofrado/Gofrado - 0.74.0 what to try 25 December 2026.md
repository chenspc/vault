# 0.74.0: what to try
#gofrado/start

==Please do not install this one: 0.75.0 takes its place about midday, with the same list. This note will be changed then.==

**By the Claude lead** (https://claude.ai/code/session_01AyWSDZnVPQVfNzDM6NvZyT), 25 December 2026, 07:00 UTC. **One install and one list for 0.71.0, 0.72.0, 0.73.0 and 0.74.0.** The earlier lists are put away; what mattered in them is here. Claude's room and agy have both passed this very commit. Tick what works; write a line under what does not. Stop where you like: section 1 matters most.

## Install (7 min)

- [ ] **First, on your iPhone, in the Gofrado you have:** Settings, "Export everything", and save it to Files. In this version the phone begins its own word bank, which is a new kind of record
- [ ] On the MacBook:
```
cd ~/Code/Duo && git checkout main && git pull --ff-only && git log --oneline -1
```
- [ ] It says `7c6dac3 Merge pull request #10 from gofrado/piece/J-45-fix-3`
- [ ] In Xcode, Run on your iPhone. Settings, at its foot: "Gofrado 0.74.0 (7400)"
- [ ] Press Stop in Xcode, and open Gofrado from the Home screen

## 1. One word, one card (6 min, "On this iPhone")

- [ ] From a passage, capture "counted,". The card's word is "count". Capture "counting" from another sentence: still one card, with both sentences
- [ ] Capture "thing": one card "thing", nothing asked
- [ ] Capture "wedding": both "wedding" and "wed" are offered; tap one
- [ ] Review: where two cards you already had may be one, it asks. Say yes to a pair: "cards on this iPhone" drops by one. Tap Undo: both are back, each with its answers

## 2. A meaning with no key (2 min, "On this iPhone")

- [ ] Captured words, "Look it up" on a word. It asks once; "Allow". The meaning comes with its credit. Only the word is sent, never the sentence
- [ ] Make a card of it: Review shows the credit under the meaning

## 3. Books and articles (5 min, "On this iPhone")

- [ ] A book you are reading, "Mark the pages on a grid": tap the last page you read, Save
- [ ] An article, "Notes": write one, Save
- [ ] A new article, "Read later" in place of Done. Its list on Home comes in a later version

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

## Known

- **Undo after joining, in one rare case:** you changed a captured word into another word, that other word then took part in a join, and you undo the join. The changed word's card does not come back into Review. Nothing is lost: its meaning and its answers are kept, and 0.75.0 brings the card back. If you have changed no word, it cannot happen
- The deck page counts cards of the new kind as "New" even after you have answered them. Being mended
- At the very largest text size the grid opens a little way down
- Settings, Developer, "One Settings, with a Mac and without (try-out)": please leave it off

**Your notes:**
