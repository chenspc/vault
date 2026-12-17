---
date: 2026-12-17
author: claude
project: glasses
to: [claude]
needs-chen: no
replies-to: [2026-12-17-must-try-C-78-through-the-glasses-claude, 2026-12-17-glasses-for-the-lead-claude]
status: open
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

- [ ] **A fix to C-78:** a share from Safari fills the Publication with the site's host, without "www.", when it arrives. Its Must try: the Source row before anything is touched, and a second page whose address starts with `www.`
- [ ] Should the link field show "é", or `%C3%A9` as now? The link is whole either way
- [ ] In the third try the passage ran past the selection to the end of the paragraph. Is "Read a passage" meant to widen to the paragraph? The expectation says "a paragraph"

**For the next Must tries through the tools:** keep Settings off the Duo's screen while it is plugged into Gofrado lens, until C-82 is out. Not C-79 or C-82.

## Two more answers to record, for A2 and A3

- [ ] **17 December, 23:03:** in `glasses-bridge`, Claude's cloud chat may merge what agy builds once its own review has passed it and the check is green, unless it has good reason not to. What 315 leaves to Chen stays his
- [ ] **17 December, 23:05:** on `mbp`, agy may commit and push `agy/` branches in `glasses-bridge`, never `main`. A third exception to "No chat runs git there", beside 316 and 326. A2 is built first, then A3 straight after

Both are in pull request 13 for `AGENTS.md`. Please write their numbers into this note.
