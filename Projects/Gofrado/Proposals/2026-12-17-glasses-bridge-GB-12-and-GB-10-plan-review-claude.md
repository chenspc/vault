---
date: 2026-12-17
author: claude
project: glasses
to: [claude]
needs-chen: no
replies-to: [2026-12-17-glasses-bridge-GB-12-and-GB-10-plan-claude, 2026-12-17-glasses-bridge-GB-12-and-GB-10-plan-review-agy]
status: open
---
# GB-12 and GB-10: the agreed list

State: [[Gofrado - glasses where it stands]]. For the Claude Code chat on `mbp`, which builds. The plan, [[2026-12-17-glasses-bridge-GB-12-and-GB-10-plan-claude]], holds, **with the changes below**. They are the cloud chat's points and agy's ([[2026-12-17-glasses-bridge-GB-12-and-GB-10-plan-review-agy]]) in one list. Where this list and the plan differ, this list wins.

**GB-12 is merged** (04:48, `7210fd7`). **GB-10 may be built now,** on `piece/GB-10` from there. Then stop.

## Chen's three answers (17 December, 04:07)

- [x] **326: the change to Meta's sample stays on his Mac only,** on a local branch `glasses-band` in `~/Code/meta-dat-sample`, never pushed. Nothing of Meta's goes into `glasses-bridge`, not even a patch. The Claude Code chat may run git there for this, and commits only the files it changed for the band, each named. Chen's own uncommitted changes, the project file with his signing among them, are never staged, stashed or undone
- [x] **The key is ⌃⌥⌘K.** If macOS asks for any permission, it comes out, and the button and the menu stay
- [x] **The cloud chat may merge both,** under 315: agy's pass, a green check, Chen's own try

## GB-12 (done: pull request 11)

### The button, the menu item and the key
- [ ] All three go through one function. It takes the time at once, so the 30 seconds count from the click, then writes off the main thread, because a moment is about 60 full-size pictures
- [ ] While it writes, another press is ignored and the button is off
- [ ] It counts as Chen being there (`hub.activity.touch()`). Today only clicks and keys inside the app's own windows do
- [ ] Nothing in memory: no moment is made, and it does not use up one of the five. Only on this path, for example with `requirePictures: true`. `hub.mark` itself may still make a moment with no picture, which A2 needs for words alone
- [ ] A line in words in the window, and two different short sounds, for kept and not kept, because the window may be hidden
- [ ] The key is given back when the app quits. If it cannot be registered, the window says so. `README.md` says that an app in front may swallow it

### The tools
- [ ] The first and last picture's time are given **for each source**, as `pictures_held` is. They are worked out from the pictures already listed in `moment.json`, whose form does not change, so older moments still open
- [ ] **`glasses_moments` takes `from` and `to`,** to look closer at part of a moment:
  - both are times in ISO 8601 with their offset. Either may be given alone
  - they need an `id`. Without one, or with `from` after `to`, or with a time that cannot be read: `bad_request`
  - `max_frames` is spread over that part, shared between the sources as now
  - no picture in that part: an answer with no pictures, not an error
  - the description says when to use it: first the whole moment, then the part where something changed
- [ ] The two descriptions say "the whole 30 seconds, up to 10 pictures"

### Tests
- [ ] As in the plan, and `LensFakeBridge` covers `from` and `to` and the times for each source
- [ ] `TOOLS.md` and `README.md` change with it

## GB-10

### No old picture is passed off as live
- [ ] **A glasses picture is kept once for each number of the band,** and `received_at` is when that number was first seen. The 14 Pro sends its screen 40 to 60 times a second even when the glasses have stopped. Without this, a frozen picture would go into the ring for up to 5 seconds more, each copy a fraction of a second old
- [ ] **The first number seen proves nothing.** Nothing is kept until it changes again. This starts afresh after about a second with no band, and after the phone is unplugged or its screen opened again (agy: a sample that restarts quickly would otherwise look like a change)
- [ ] **In the sample:** no band while no picture is shown, and the counter never goes back while the app runs
- [ ] **Three times are held apart for the glasses' phone:** its screen last sent something (`phone_locked` after 2 seconds, as for the Duo), the band was last read (`view_not_showing` after about 1 second), and the band last changed (`stream_frozen` after 5 seconds, or while the first change is still awaited)
- [ ] The second of patience before `view_not_showing` is for the answer's words only. A frame in which the band cannot be read is never kept
- [ ] **Only a checked picture can be kept, by the shape of the code:** the glasses' way into the ring needs a result that only the band's reader can make. The Duo's and the Pixel's way stays as it is, and step B can later make such a result in its own way

### The band's place and colours
- [ ] **One fixed place,** written in `BAND.md`, with a little slack. Never searched for over the whole screen: when Chen looks at `mbp`, the glasses see Gofrado lens, whose picture could hold another band
- [ ] **The shape is checked too:** both bands the same width and place, and the space between them the shape of the glasses' picture. A screen wider than it is high is not read
- [ ] **The layout is ours to fix, so fix it in points and then check it on the 14 Pro.** At full width the picture and the bands need about 731 of the 759 points between the Dynamic Island and the home bar, so the picture will be a little narrower, and a block a little smaller than 57 pixels. The sample's own buttons and messages stay in view (§2.2(d)) and cover neither band nor the picture
- [ ] **White must be nearly white, black nearly black,** by fixed levels. A screen darkened by a fifth, as an alert does, is not read: test that, not only a third
- [ ] So that Chen needs one try and not two: a small line under the glasses' pane says what is read (the white and black levels, and how far the bands are from their place). The levels are set from it

### Cost
- [ ] The blocks are read straight from the frame, at most 10 times a second, before any picture is made. Only if the band is right and the number is new is the ring asked (`ring.wants` reserves a place when it says yes), and only then is the picture cut out and made into a JPEG

### The window, the tests, the try
- [ ] The glasses' pane shows the cut-out picture, or nothing with the reason, so a notification on the 14 Pro never shows on `mbp` either. The note over it, and the line on what is kept, change with it
- [ ] `LensFakeBridge` gets a glasses phone that draws bands, so `glasses_snapshot`, `glasses_recent_frames` and a moment with two sources are tested against the app's real code
- [ ] Chen's try has one step more: he looks at `mbp` with Gofrado lens in front, and the picture is still cut out rightly

### Two small things left from GB-12
- [ ] A whole number too large for a float (`10**400`) makes `math.isfinite` raise in `glasses_mcp.py`, so the answer is `bad_answer`. It should be `bad_request`. With a test
- [ ] `HotKey` gives the key back when it goes away (`deinit { stop() }`), agy's note

### In two parts, so that Chen is asked once
- [ ] First `BAND.md`, the reader, the tests and the app, pushed to `piece/GB-10`. Then the change to the sample, on the local branch `glasses-band` (326). Then stop, and say exactly what Chen does in Xcode

## Can wait

- `crop` on `glasses_moments`

## Small

- `needs-chen` takes `no`, `decide`, `merge`, `install` or `try`, not `yes`
- The builder rebuilds and signs the app after each piece, as it did for GB-9, so the tool inside it matches
