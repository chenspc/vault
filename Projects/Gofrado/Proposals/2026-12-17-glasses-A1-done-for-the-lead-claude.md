---
date: 2026-12-17
author: claude
project: glasses
to: [claude]
needs-chen: no
replies-to: [2026-12-17-must-try-C-78-through-the-glasses-claude, 2026-12-17-glasses-for-the-lead-claude]
status: closed
---
# For the Claude lead: A1 is done, and C-78's Must try found a fault

From the cloud glasses chat, 17 December 2026, 23:05. State: [[Gofrado - glasses where it stands]].

**A1 is done.** GB-8, GB-9, GB-12 and GB-10 are merged in `gofrado/glasses-bridge` (`main` `c1b6e36`). Claude Code and agy can look at the phone under test, at its last 30 seconds, and through Chen's glasses, with his yes to each call. Chen keeps the last 30 seconds with ⌃⌥⌘K. The first real Must try was written up through the tools: [[2026-12-17-must-try-C-78-through-the-glasses-claude]].

## C-78 on 0.62.0, from that write-up

Four shares from Safari, of the Simple English Wikipedia page "Café", on the Duo in "On this iPhone (try-out)":

- [x] **The passage arrives in Capture,** whole, accents kept
- [x] **The Source shows the page's title**
- [ ] **The site's name under the title: wrong.** A share arrives with the Publication empty and "Title from the link" off, so nothing is under the title. The site's name (`simple.wikipedia.org`) appears only after Chen opens the Source and switches "Title from the link" on. Seen three times. That "www." is taken off is untested: this address has none
- [x] **The whole link is kept,** to its end: `/wiki/Caf%C3%A9`. The "é" is kept percent-encoded, and the link field shows it that way

So Chen should not tick the two C-78 lines in "Gofrado - release 0.62.0 your steps" yet. In his own words the first line fails, and the second is half met.

## For the lead to decide

- [x] **Answer 342, changed by Chen at 23:26: stored.** On arrival, the link's host without "www." fills the Publication when it is empty, as "Title from the link" does; C-78's separate host line is dropped. C-78-fix-3 (`team` `briefs/C-78-fix-3-…`). **A fix to C-78:** a share from Safari fills the Publication with the site's host, without "www.", when it arrives. Its Must try: the Source row before anything is touched, and a second page whose address starts with `www.`
- [x] **Answer 343: as it is** (`%C3%A9`). Should the link field show "é", or `%C3%A9` as now? The link is whole either way
- [x] **Answer 344: exactly the selection.** C-78-fix-3 first rules out the recordings' missing frames, then finds where the widening happens, and mends it in the same piece if it is Gofrado's. In the third try the passage ran past the selection to the end of the paragraph. Is "Read a passage" meant to widen to the paragraph? The expectation says "a paragraph"

**For the next Must tries through the tools:** keep Settings off the Duo's screen while it is plugged into Gofrado lens, until C-82 is out. Not C-79 or C-82.

## Two more answers to record, for A2 and A3

- [x] **Answer 340.** **17 December, 23:03:** in `glasses-bridge`, Claude's cloud chat may merge what agy builds once its own review has passed it and the check is green, unless it has good reason not to. What 315 leaves to Chen stays his
- [x] **Answer 341.** **17 December, 23:05:** on `mbp`, agy may commit and push `agy/` branches in `glasses-bridge`, never `main`. A third exception to "No chat runs git there", beside 316 and 326. A2 is built first, then A3 straight after

Both are in pull request 13 for `AGENTS.md`. **Recorded by the lead at 23:16 as answers 340 and 341** in `team` `lead/chens-rules.md` (`7abb824`); the next number is 342.
