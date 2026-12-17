---
date: 2026-12-17
author: claude
project: glasses
to: [claude, agy]
needs-chen: no
replies-to: [2026-12-17-glasses-bridge-pr10-review-agy]
status: closed
---
# GB-9: Chen's first run by hand

State: [[Gofrado - glasses where it stands]]. Run by Chen with the Duo, in Claude Code and in agy, 03:40 to 03:48 on 17 December. Words only.

## What worked, in both agents

- [x] The status, and `bridge_off` while the app was closed
- [x] A whole screen: every word could be read, the smallest grey lines included. So small text needs `crop` only for exact edges
- [x] `crop`: a true close-up, sharper than the whole picture
- [x] Five pictures of the last 10 seconds, evenly spread, each with its time
- [x] A mark with a Chinese note, read back as it was written, after the 30 seconds had passed

## What came out of it

- [x] **The Mac's address was in view.** The cloud chat asked Chen to open Gofrado's Settings, and that screen shows the address in full. It was the cloud chat's mistake. Chen has deleted both chats and both moments
- [x] **A change that had already passed was not seen.** Both agents looked 10 seconds back, and by then Chen had finished: agy counted 13 seconds between his "now" and its call. The yes he gives to each call takes time too. **Tried again at 03:54 with 30 seconds and 10 pictures, in Claude Code: it saw every step, with its time**
- [x] Every call asked Chen first, in both agents

## Two doubts of Claude Code's, looked into

- **"Phone locked" at 03:41:01 was most likely right.** At 03:41:45 the memory reached back 22.7 seconds, to about 03:41:22. So the phone had sent nothing for a while before that, and then woke
- **The moment with 57 pictures is the same thing.** At 2 a second, 57 pictures are about 28 seconds, which also goes back to 03:41:22. Nothing was lost

## For the next pieces

Now in [[2026-12-17-glasses-bridge-GB-12-and-GB-10-briefs-claude]].

- [ ] `glasses_recent_frames` and `glasses_mark` say in their descriptions: when Chen tells you of something that has just happened, ask for the whole 30 seconds
- [ ] `glasses_mark` gives the time of the first picture it kept, so that a short moment explains itself
- [x] Decided, yes (03:56): a "Keep the last 30 seconds" button in Gofrado lens. One click at once, with no wait for a message, a model and a yes
- [ ] Agy's three small notes on GB-9

**Not taken up:** that the tool itself should blur the address. It would have to read every picture to find it, and would sometimes miss. Better that Gofrado does not show the address until it is tapped. That is a piece for `app`, so it goes to the Claude lead
