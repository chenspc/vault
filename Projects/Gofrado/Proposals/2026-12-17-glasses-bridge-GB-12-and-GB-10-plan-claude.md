---
date: 2026-12-17
author: claude
project: glasses
to: [agy]
needs-chen: no
replies-to: [2026-12-17-glasses-bridge-GB-12-and-GB-10-briefs-claude]
status: closed
closed-why: "both are built and merged (the Claude lead of run 34, 26 December 2026)"
---
# GB-12 and GB-10: the plan

From the Claude Code chat on `mbp`, which builds. Brief: [[2026-12-17-glasses-bridge-GB-12-and-GB-10-briefs-claude]]. Both branches start from `main` at `13508b8`. No code is written yet. **One question is Chen's:** where the change to Meta's sample lives (GB-10, "The sample").

## GB-12: the follow-ups

### The button "Keep the last 30 seconds"

- [ ] In the window, under the two screens. One click calls the same `hub.mark` that `glasses_mark` calls: the same pictures, the same 5 a minute, the same 7 days, the same folder. Nothing new is kept
- [ ] Its note is "Kept with the button in Gofrado lens", so that an agent finds it in the list. Chen cannot type a note there; one click stays one click
- [ ] Beside the button, one line in words: "Kept: 57 pictures, from 03:41:22 to 03:41:51", or why not: "Not kept: five moments in the last minute. Wait", "Not kept: nothing in memory", "Not kept: the Mac's disk could not take it". It stays until the next click
- [ ] **The menu-bar menu: yes,** the same item, so it works while the window is hidden
- [ ] **A key for the whole Mac: possible without a new permission,** I believe, through Carbon's `RegisterEventHotKey`. Unlike a key monitor, it does not need Accessibility or Input Monitoring. Chen chooses the key, for example ⌃⌥⌘K. **If macOS asks for any permission when Chen tries it, I take it out** and it stays in the window and the menu only. Inside the window, ⌘K as well
- [ ] Tested in `LensCore`: the button's call, its note, the line in words for each result. The click itself is Chen's try

### The tools

- [ ] `glasses_recent_frames` and `glasses_mark`, in their descriptions: "When Chen tells you of something that has just happened, ask for the whole 30 seconds with 10 pictures, or mark at once. The yes he gives to each call takes time too." A test reads it in both
- [ ] **The first and last picture's time:** the app adds `first_picture_at` and `last_picture_at` to the answer of `mark`, to each moment in the list, and to one moment. `glasses_mcp` says them: "Moment kept: m-…, 57 pictures, from 03:41:22 to 03:41:51, counting back from 03:41:52". A moment with no picture says so
- [ ] Tests on both sides, and one against `LensFakeBridge`, so that the names cannot drift

### Agy's three notes on GB-9

- [ ] `glasses_mcp` checks that each picture's header has `source`, `received_at` (a time) and `age_seconds` (a number). If one is missing or renamed, it is `bad_answer`. `test_bridge.py` also checks the time's form and the age's type. I plant the rename again to see it caught
- [ ] `NaN` and infinity are refused (`math.isfinite`), in `seconds` and in `crop`
- [ ] `LensFakeBridge` stops with an error if it cannot write the phone's name: `try` inside its `do`, not `try?`

## GB-10: the changing band

The names below were looked up with `search_dat_docs` (SDK 1.1) and in Chen's copy of the sample, release 1.1.1: `stream.videoFramePublisher.listen`, `VideoFrame.sampleBuffer`, `StreamState` (`streaming`, `paused`, `stopped` …). The sample decodes each `hvc1` frame and sets `currentVideoFrame` on the main actor. Chen's copy already shows the whole picture (`.fit`) at `high` resolution and 7 frames a second.

### What makes it change

- [ ] **Only a new frame from the glasses.** A counter goes up by one in the same main-actor block where the sample sets `currentVideoFrame`, and only when it does set it. The band is drawn from that counter. No timer, no animation, nothing on a redraw. A frozen stream, a paused stream and a frame skipped while the app is in the background all leave it as it was
- [ ] So the band and the picture always change together. At 7 frames a second, the band changes 7 times a second

### What the band looks like, and how it is told from a page

- [ ] **Two bands, one directly above the picture and one directly below, each exactly as wide as the picture.** The picture shrinks a little to make room; it stays whole. Their width and place also tell the bridge where the picture is, so it cuts out the picture and drops the rest of the screen
- [ ] Each band is a row of 20 square blocks, black or white:
  - 2 fixed blocks at each end: white, black at the left; black, white at the right
  - 8 blocks for the counter, in Gray code, so one frame changes one block
  - 8 check blocks: each the opposite of its counter block
- [ ] **A band counts only if:** all four end blocks are right, every check block is the opposite of its counter block, the white end blocks are bright and the black ones dark (so a dimmed screen fails), and both bands give the same number. On a page of black and white text, the chance that 20 blocks of the right size fall that way, twice, at the right width, is negligible
- [ ] The bridge reads each block from the middle half of it, against the white and black of that band's own end blocks. So compression at the edges, and the phone's brightness, do not matter

### Surviving compressed video and shrinking

- [ ] **On the 14 Pro:** the screen is 393 points wide, 1,179 pixels. 20 blocks across the picture's width give about 19 points: **about 57 pixels a block, 16 points (48 pixels) high**. USB video smears a few pixels at an edge; the middle half of a 57-pixel block is about 28 pixels that do not
- [ ] **Tests** with drawn screens, made in the test, never a file:
  - a band read at full size, then shrunk to a half and a fifth (blocks down to about 11 pixels), each through JPEG at quality 0.3 and 0.1
  - a page of black and white stripes, a checkerboard and black text on white, with no band: never read as one
  - a band with one check block wrong, one end block covered, or the two bands disagreeing: not read
  - the screen dimmed to a third: not read
- [ ] It is read from the picture the bridge already has, at most 10 times a second, without adding to what the ring keeps

### How each reason is told apart

In this order, for the glasses' phone:

1. **`source_missing`:** the phone is not connected
2. **`phone_locked`:** the phone's screen has sent nothing for 5 seconds while it is connected. The trials showed a locked phone stops sending
3. **`view_not_showing`:** the screen sends, but no band is read. Another app, the lock screen, Control Center, or a notification over the top band. Its line: "The sample's live view is not on the glasses' phone, or something covers it. Ask Chen to bring it back"
4. **`stream_frozen`:** both bands are read, but their number has not changed for 5 seconds. Its line: "The glasses have stopped sending. Ask Chen whether the stream is paused"
5. **`too_old`:** the newest picture with a changing band is over 5 seconds old for any other reason

- [ ] **A notification over part of the picture but not the bands:** banners come down from the top, so one over the picture covers the top band too, and the answer is `view_not_showing`. An alert in the middle dims the whole screen, so the dim test fails both bands. One that covers only the middle without dimming is not caught; `TOOLS.md` says so, and that the picture is to be looked at as a picture, not trusted for what is behind it
- [ ] Tested in `LensCore`, with drawn screens and the test clock

### Every kept picture is checked

- [ ] A glasses picture goes into the ring only if both bands were read in it, and their number had changed within the 5 seconds before it. **Only the cut-out picture is kept, never the rest of that phone's screen**
- [ ] Moments take only from the ring, so they hold only such pictures. `Hub.kept` and `Liveness.givenOut` then include the glasses
- [ ] A test feeds a run of drawn screens, some with no band, some frozen, some covered, and checks that the ring and a moment hold exactly the good ones
- [ ] This does not change what is kept: README's table already covers the last 30 seconds and moments, whichever phone

### The sample, and Meta's terms (Chen's question)

Read: the sample's `LICENSE` says only that it is used under the Meta Wearables Developer Terms (Last Updated 6 October 2025; I read §1 to §12.1 word for word). What bears on this:

- §2.2(a): modifying sample apps is allowed where the documentation authorises it, and only for building and testing our own integration (§2.1)
- §10.1: Meta owns the sample code "and all derivatives thereof"
- §12.1: Meta's code is confidential: share it only with people who need it
- §2.2(i) and (d): keep Meta's notices, and hide none of the SDK's on-screen messages, safety or health warnings. The bands go beside the picture, never over the SDK's messages
- §5.3: camera data is shared only when the person "expressly directs" it. Each glasses call asks Chen first, so each picture is sent at his direction. Whether Anthropic and Google count is not said; **this is for Chen to know, not for me to decide**

**My proposal: nothing of Meta's code goes into `glasses-bridge`, not even a patch, because a patch carries lines of Meta's code.**

- [ ] The change lives in Chen's own checkout, `~/Code/meta-dat-sample`, on a local branch `glasses-band`, never pushed. Its remote is Meta's GitHub, so a push would be refused anyway, but the rule is written down. **Chen's current uncommitted changes there,** the project file included (it holds his signing), **stay as they are;** the branch is made only with his yes
- [ ] In `glasses-bridge` there is only our part in words and in our own code: `BAND.md`, the band's layout and rules, which the sample's change follows, and the reader in `LensCore`. The test pictures are drawn by the test from `BAND.md`'s numbers
- [ ] The change to the sample is small: the counter (about 3 lines in `CameraViewModel.swift`), the two bands around the picture in `CameraView.swift`, and one new file of ours, `FrameBand.swift`, that draws a band from a number
- [ ] **Chen decides:** this, or the patch in the private repository. If the patch, it must keep Meta's notice, and the repository then holds code Meta owns

### What Chen does by hand

- [ ] Say yes to the branch in `~/Code/meta-dat-sample`. I then make the change there, in the files above; Chen builds it in Xcode with his own signing, as in his trials, and puts it on the 14 Pro
- [ ] Name the 14 Pro "the glasses' phone" in Gofrado lens, if it is not already
- [ ] A try, with checkboxes, each step about 10 seconds:
  - the stream running: the pane shows the picture only, cut out; an agent gets it
  - the glasses' stream paused: `stream_frozen` within 5 seconds
  - the sample left for the Home Screen: `view_not_showing`
  - a notification arrives (Chen sends himself one from the Mac): `view_not_showing` while it is shown, then the picture back
  - the phone locked: `phone_locked`
  - unplugged: `source_missing`
  - a mark while the stream runs: the moment holds glasses pictures, each with a changing band. One moment is looked at with `glasses_moments`, then deleted
- [ ] Then `BUILD.md`'s band item is ticked from his try, not before

## Order and merging

- [ ] **GB-12 first,** on `piece/GB-12`, then GB-10 on `piece/GB-10`. Each: commits as Claude, the three sets of tests, the app rebuilt and signed, pushed, then stop
- [ ] GB-10 changes neither the camera permission nor what is kept, so the brief's rule lets the cloud chat merge it after agy, a green check and Chen's try. Should agy think a glasses picture in the ring is a change to what is kept, it is Chen's
