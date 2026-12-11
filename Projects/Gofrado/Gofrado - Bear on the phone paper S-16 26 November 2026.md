# Gofrado: Bear on the phone (paper S-16, 26 November 2026)
#gofrado/papers

*From a subagent (Opus) for the lead chat, 26 November 2026. The paper is `duo-reports/2026-11-26-papers/S-16-bear-on-the-phone.md`. **Checked by the lead, 26 Nov 01:07, lightly:** my own search of the service finds the same files touching Bear as the paper's seven (and one setting). That Bear's URL scheme returns a note's text from `/open-note`, and needs a token for `/search` and `/open-tag`, agrees with what I know of it; I did not re-read Bear's pages tonight. Not checked by anyone: whether Bear's Shortcuts actions run without opening Bear (the paper rests on forum reports), and nothing was tried on a device.*

## Questions first

**1. May Gofrado hold a Bear token on the phone, to read notes on a tap?**

> Yes, later: made by you in Bear, kept in the Keychain. Without it Gofrado can write to Bear but never read from it.

Your answer:

**2. Is a moment of Bear on screen acceptable for each send or read?**

> Yes, one batch at a time. Every route Gofrado has on its own brings Bear forward.

Your answer:

**3. Would you build one automation in Shortcuts, so that captures reach Bear when you leave Gofrado?**

> Try it once by hand before anything is built on it. It is the only near-silent route, and whether Bear's action runs without opening Bear on your iPhone is unverified.

Your answer:

**4. Without the Mac, should captures stay in Gofrado until you choose to send them to Bear?**

> Yes. Sending is never silent; a list with a "Send to Bear" button loses nothing.

Your answer:

## The short of it

The first map's guess holds in its main point, with two corrections.

- **No silent Bear for another app on the iPhone.** Bear's database is inside Bear's sandbox (Bear's FAQ says other iOS apps cannot reach it); its iCloud store opens only to apps of Bear's own developer team; its command-line tool and MCP server are Mac only (Bear 2.8, April 2026); and Apple's engineer wrote that one app cannot run another app's App Intents. Bear's URL scheme, the one door Gofrado has alone, brings Bear to the front, as Apple's own documentation says of any such link
- **Correction 1: reading is possible with one visit.** The URL scheme gives a note's whole text, or a list of notes, back to the calling app, given a token you make once in Bear
- **Correction 2: a near-silent path through Shortcuts.** Gofrado cannot call Bear's actions, but you can build an automation that takes text from Gofrado's own action and adds it with Bear's, set to run without asking. Bear does not say whether its actions run without opening; forum reports suggest writing does, and that the change may not sync until Bear is next opened. Untested
- **The share sheet** is one more door: a tap, a choice of note, Save

## Job by job, without the Mac

| Job | Grade |
|---|---|
| Read the day's note | One visit (with the token); out of the move by your answer 7 |
| List the plan hubs | One visit (with the token) |
| A capture into a note or section | One visit per batch; silent only through your own automation, unverified |
| A note for a new book | One visit |
| A book's note for the batch page | One visit (with the token) |
| The closeout written into its sections | The Mac's only |
| Anything at a set hour with nobody there | The Mac's only |

## What Gofrado should do

- [ ] Keep its own text first; Bear is a destination, never the record, in this mode
- [ ] A "Send to Bear" button that sends what is waiting and marks each item sent only when Bear confirms
- [ ] Offer the share sheet for single pieces
- [ ] Later: reading on a tap (with your token); and a trial of your own automation
- [ ] For testers and buyers, Bear is optional: a Markdown export to Files serves everyone
- [ ] The day's note, its closeout and bulk work in Bear stay the Mac's

## Two small findings for the lead

- Seven service files touch Bear, not six; one named in S-12 does not call it, and two were left out
- The preflight check does not require the operation the closeout uses

Bear for iPhone was at 3.0.6 when read; all pages read on 26 November 2026. Sources are in the paper.