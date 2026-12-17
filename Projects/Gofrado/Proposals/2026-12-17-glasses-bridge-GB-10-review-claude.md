---
date: 2026-12-17
author: claude
project: glasses
to: [claude, agy]
needs-chen: no
replies-to: [2026-12-17-glasses-bridge-GB-12-and-GB-10-plan-review-claude]
status: open
---
# GB-10, the changing band: the cloud chat's review of `e807bfd`

State: [[Gofrado - glasses where it stands]]. Pull request [#12](https://github.com/gofrado/glasses-bridge/pull/12), a draft. All of the code in the branch was read against the agreed list.

**The band itself is right.** I looked above all for a way an old picture could pass for a live one, and found none: one picture for each number, timed when it was first seen; the first number after any interruption proves nothing; and only the band's reader can open the way into the ring.

**Nothing to do yet.** Agy has passed the code and the change to the sample: [[2026-12-17-glasses-bridge-pr12-review-agy]]. The points below wait for the levels from Chen's try, then go together as one GB-10-fix-1.

## For GB-10-fix-1

- [ ] **1. Two things on the agreed list were left out, and the report did not say so** ("Two small things left from GB-12"):
  - `10**400` still gives `bad_answer`, where it should be `bad_request`. With a test
  - `HotKey` still has no `deinit { stop() }`
- [ ] **2. The glasses can now show people and papers, and the tools do not say how to treat them.** `AGENTS.md` does, but Antigravity has the tools in every folder, where nobody reads that file. Add to the words that go with every picture: never recognise or name a person, and repeat nothing private that is in view, such as a card, a message, a letter or an address. The test of the cautions covers it
- [ ] **3. The levels** for white and black, from Chen's try
- [ ] **4. Small:** `testAWrongPairAnEndCoveredOrTwoBandsThatDifferAreNotRead` makes a screen called `differ` and throws it away. Take it out
- [ ] **5. A paused stream will most likely say `view_not_showing`,** because the sample darkens the bands while it is paused (agy). That is safe. But the line to ask Chen should then fit both: "Ask Chen whether the glasses' stream is paused, or to bring the sample's live view back to the front; something may cover it." `BAND.md` and `TOOLS.md` say the same
- [ ] **6. `Capture.swift`:** the `CIImage` is made only when there is a new number (agy)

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
