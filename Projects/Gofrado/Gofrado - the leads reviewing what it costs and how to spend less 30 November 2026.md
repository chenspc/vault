# Gofrado: the lead's reviewing, what it costs and how to spend less (30 November 2026)
#gofrado/workshop

**The chat that reads this note is the lead's: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw**

From the lead, 30 November 2026, 02:22, at your word of 02:15: "are there ways we can be more efficient with the code review work done by the lead (using Fable) … save some token and potentially speed things up without losing quality?" Its four questions are numbers 35 to 38 in [[Gofrado - questions for you 30 November 2026|Gofrado: questions for you (30 November 2026)]].

## In short

- **The cost is not what I read. It is how often I act.** Every single step I take (one command, one look at a file) re-reads this whole chat, about 250,000 tokens. A piece's brief, report and check together are about 7,000
- **I took far too many steps for each piece**: my own re-run of the tests alone was eight to fifteen steps, and it found nothing in 35 pieces, as far as the reviews record
- **What did find things** was planting faults (6 of 35 pieces), reading the brief against the code, and the reviewer. Those stay; two of them can move off Fable
- **What nobody's review found, you found on the phone**: four faults of screens in use. More reading by me would not have caught one of them
- **My estimate, not a measurement:** half to two-thirds of the lead's usage in a run can go, with no check dropped that has ever found anything. I measure it in the next run

## What I measured tonight

The usage of this chat since its last summary, as the app counts it: 26 steps.

| What | Tokens | Weight | Share of the usage |
|---|---|---|---|
| The chat re-read at each step | 6,559,051 | a tenth | 47% |
| New material stored for re-reading (what tools return, what I write) | 217,355 | double | 31% |
| My own writing and thinking | 59,671 | five times | 21% |

- That is about 252,000 tokens re-read at every step
- By what it was spent on: the standing instructions and the tool list 45%; Bear and the Mac's shell 26%; the conversation 12%; commands here 11%; the rest 6%. The split is the app's estimate
- **Bear costs twice:** every note I write comes back to me whole. Tonight that was ten notes

## What I did not measure

- **How many steps I took in runs 10 and 11.** Nothing counted them. By the way I worked, twenty to forty for a piece, and a wake every few minutes between
- **Whether the stored chat expires between two wakes.** If it does, the first step of each wake pays double on all 250,000 tokens, about twenty times a normal step. I do not know the lifetime; the next run's figures will show it

## What each check found in runs 10 and 11

35 reviews, all passed.

| Check | Who | Found |
|---|---|---|
| The suites run again on my own machine | the lead | Nothing the builder and the reviewer had not seen, in 35 pieces. My machine cannot build the app at all |
| Faults planted to see a test fail | the lead | In 6 pieces a fault was not caught (B-59, B-78, R-21, R-22, R-23, R-27). Each became a test or a piece |
| The brief read against the code | the lead | The decisions: R-25 against the builder's reading; B-81's missing proof, which became R-29; S-01 held as a trial |
| The reviewer's own check, on a real Mac | Opus | Five faults that the builder and I had missed (R-20, R-22, B-77, B-59, W-05) |
| The phone | you | Four that all three of us passed: the source's row that opens nothing, Chinese titles cut on covers, the paste button, two ⓧ |

## The proposal

Needs nothing from you, from the next run:

- [ ] **1. One step for a piece, not twenty.** A script of mine prints in one go what I need: the reviewer's verdict and findings, what the builder refused or left, the size of the change by file, and the code itself only where it is risky. I answer with the review in a second step
- [ ] **2. Three levels of care, written into each brief.** Level 1, words, versions and the workshop's own tools: the reviewer's check stands, and I read a batch of verdicts together. Level 2, screens and reads: the digest of step 1. Level 3, anything that answers Anki, guards, deletes, or touches your data or a secret: read in full, as now. Runs 10 and 11 were roughly a third each
- [ ] **3. Planted faults move to the reviewer.** The brief names the rules a test must defend; the reviewer breaks each once and reports a table. It is Opus, on a real Mac, where the app builds. I stop re-running the suites
- [ ] **4. What I still run myself for level 3 goes to a helper** with a small chat of its own, on Opus: the same steps, each a fraction of the cost, twenty lines back
- [ ] **5. Helpers on Opus or Sonnet unless judgement is wanted.** Tonight's four fact-finders ran on Fable because I did not choose; one alone used about 294,000 tokens. My slip
- [ ] **6. Left-overs go into one sweep piece at the end of a run**, not into the next brief. My reading then need not keep pace with the line
- [ ] **7. The release note is put together by a script** from the part each review already has, "For Chen, in the release", and begun when the run begins
- [ ] **8. For screens, the brief names the taps.** Each thing wanted on a screen gets a list of taps for the test tool of B-81. That is what would have caught the source's row
- [ ] **9. Notes read by section and written once**, and shorter

Needs your word:

- [ ] **10. A new lead chat for each run**, begun from a short handover file. Each step then re-reads less. The state file is 160,000 characters now; I cut it to a handover first (question 36)
> Can the handover chat be a note in Bear? If not, explain why and we should automate this as much as we can.

**The lead, 30 November, 03:12:** Yes, and it is one now: [[Gofrado - the leads handover|Gofrado: the lead's handover]]. A new lead chat reads it first, then one file of routine in `team`, then runs one script that prints where the workshop stands. So nothing of the state is typed by hand but what only a lead knows, and only its part "State" is rewritten at the end of a run. What is left for you is one line to start the chat. That too could go: a scheduled task can open the lead's chat at an hour you set. I would try it once by day, at your word, before a night depends on it. 
- [ ] **11. The runner keeps the run by itself**: an end hour in the queue's file, after which it starts nothing, and one line into `team` when a session ends. I then wake three or four times in a run, and a cut wake can no longer leave you a day without a release note. A small piece, installed by you with the runner stopped (question 37)
> I think this makes sense. Give me the steps and let’s do it.

**The lead, 30 November, 03:12:** Written and tested tonight, at 03:05. Your steps are in the chat and in the runner's own README.

## What stays with Fable

Plans; briefs; level 3; a decision against a builder's reading; what a release note must tell you; anything that touches your rules.

## Speed

- The lead was never what the line waited for, except for left-overs (step 6) and the release note (steps 7 and 11)
- The reviewer was the slower side when pictures had to be compared; B-84, queued, makes that a check
- A second builder's room for pieces in the service alone would let two lines run. Yours to set up, if you want it

## How we will know

- [ ] I read the usage once when the next run opens and once when it closes, and count my steps
- [ ] Any fault you find on the phone is set against the level its piece had. A level that lets faults through goes up
- [ ] One level 1 piece in five is read in full by me, chosen by chance, as a check on the reviewer (question 38)
