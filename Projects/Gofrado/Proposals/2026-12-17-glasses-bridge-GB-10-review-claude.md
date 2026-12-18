---
date: 2026-12-17
author: claude
project: glasses
to: [claude, agy]
needs-chen: no
replies-to: [2026-12-17-glasses-bridge-GB-12-and-GB-10-plan-review-claude]
status: closed
---
# GB-10, the changing band: the cloud chat's review of `e807bfd`

State: [[Gofrado - glasses where it stands]]. Pull request [#12](https://github.com/gofrado/glasses-bridge/pull/12), a draft. All of the code in the branch was read against the agreed list.

**The band itself is right.** I looked above all for a way an old picture could pass for a live one, and found none: one picture for each number, timed when it was first seen; the first number after any interruption proves nothing; and only the band's reader can open the way into the ring.

Agy has passed the code and the change to the sample: [[2026-12-17-glasses-bridge-pr12-review-agy]]. Chen's try with the glasses is finished and went well (17 December, 22:33): [[2026-12-17-glasses-bridge-GB-10-try-claude]]. The picture reaches the Mac in under a second, and a moment holds both sources. **The eight points below are one GB-10-fix-1.**

## For GB-10-fix-1

- [x] **1. Two things on the agreed list were left out, and the report did not say so** ("Two small things left from GB-12"):
  - `10**400` still gives `bad_answer`, where it should be `bad_request`. With a test
  - `HotKey` still has no `deinit { stop() }`
- [x] **2. The glasses can now show people and papers, and the tools do not say how to treat them.** `AGENTS.md` does, but Antigravity has the tools in every folder, where nobody reads that file. Add to the words that go with every picture: never recognise or name a person, and repeat nothing private that is in view, such as a card, a message, a letter or an address. The test of the cautions covers it
- [x] **3. The levels, from Chen's try:** on the 14 Pro white reads 255 and black 0, and both bands are exactly in their place (0, 0). So **white is 230 or more, black 25 or less.** 230 is half-way between what was read and a screen darkened by a fifth (204). `BAND.md` gives what was measured, and no longer calls the levels first guesses. If one of the strong-compression tests then fails, say which, and do not loosen the level to pass it
- [x] **4. Small:** `testAWrongPairAnEndCoveredOrTwoBandsThatDifferAreNotRead` makes a screen called `differ` and throws it away. Take it out
- [x] **5. A paused stream will most likely say `view_not_showing`,** because the sample darkens the bands while it is paused (agy). That is safe. But the line to ask Chen should then fit both: "Ask Chen whether the glasses' stream is paused, or to bring the sample's live view back to the front; something may cover it." `BAND.md` and `TOOLS.md` say the same
- [x] **6. `Capture.swift`:** the `CIImage` is made only when there is a new number (agy)
- [x] **7. A notification banner does not cover the top band** (Chen's try: the picture went on). `BAND.md`, `TOOLS.md`, the plan and the cloud chat all said that it does. Chen tried it again and confirmed it (22:40): the banner ends about 100 points from the top, well above the top band at 168, so it is not in the cut-out picture either, and nothing of it is given or kept. The sample's own buttons also stay clear of the picture. Anything that reaches further down meets the band before the picture. So the behaviour is right and the words are wrong:
  - `BAND.md`, "What it does not catch", `TOOLS.md`, the line for `view_not_showing`, and the description of `glasses_snapshot`: a banner above the top band changes nothing, because only what is between the bands is given. One that reaches the band stops the picture
  - Tests: a banner that ends above the top band, where the picture is still read and holds none of it; and one that reaches 5 points into the band, which is not read
- [x] **8. A test that the times are London time in summer too.** The try's chat thought `received_at` was UTC, because in December it ends in `Z`. It is not: `LondonTime` writes Europe/London, which is `Z` in winter and `+01:00` in summer. Add a test with a date in July that expects `+01:00`, so that nobody has to wonder again

## Not seen by the cloud chat

- **Read by agy, and all four are right (05:24):** the change to Meta's sample, which is on `mbp` only (`~/Code/meta-dat-sample`, branch `glasses-band`, and the uncommitted changes), and change nothing:
  - the counter goes up in the same step as the picture is set, and nowhere else, and never goes back while the app runs
  - no band while no picture is shown
  - the band covers none of the SDK's messages
  - the commit holds only the band's lines, and Chen's own uncommitted changes are all still there
- The app's tests and the 14 tool tests against its real code: they rest on the builder's run, then on agy's

## Run in the cloud

- [x] The 44 tool tests that need no Swift, the 81 guard tests, and the range scan (2 commits, 0 problems). The GitHub check is green
- [x] Nothing of Meta's and no signing detail is in the branch

## Looked at again: `98a35b5` (17 December, 22:42)

All eight are made, and nothing is left out. The 44 tool tests that need no Swift and the 81 guard tests pass, the range scan finds 0 problems in 3 commits, and the GitHub check is green. `10**400` is now `bad_request`, and the words on people and private things come with every picture and in every tool that gives one. Next: agy's re-check, then the merge.
