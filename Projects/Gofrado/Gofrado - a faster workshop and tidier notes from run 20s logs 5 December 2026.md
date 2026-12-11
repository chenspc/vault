# Gofrado: a faster workshop and tidier notes, from run 20's logs (5 December 2026)
#gofrado/workshop

**The lead's chat, from run 21: https://claude.ai/code/session_01AyWSDd9qcg2MvuhismCRya** (Claude Fable 5.2; its first reply ran on Opus 5.5). Written on 5 December 2026 at 14:25, at your words of 13:57 ("any improvements you see") and 14:21 ("keep still rely on the Bear notes so that things are more organised"). This note asks nothing: its decisions are ==questions 165 to 171==, in [[Gofrado - questions for you 30 November 2026#34. A faster workshop, and tidier notes (5 December 2026)|section 34 of the question list]]. It follows two earlier notes on the same matter, [[Gofrado - building Apple apps with Claude Code on several machines what others do and what I would change 28 November 20|Gofrado: building Apple apps with Claude Code on several machines, what others do and what I would change (28 November 2026)]] and [[Gofrado - the leads reviewing what it costs and how to spend less 30 November 2026|Gofrado: the lead's reviewing, what it costs and how to spend less (30 November 2026)]]. The rules it would touch are in [[Gofrado - the leads handover|Gofrado: the lead's handover]].

## In short

- **Reviewing is the workshop's bottleneck, and most of a review is one script.** In run 20 the reviewers' rooms were busy nine tenths of the time, the builders' two thirds to three quarters. ==Over half of a reviewer's time== went into `run.sh`, which compiles everything again at every run and takes four times as long as nine days ago
- **The lead's two-hour wakes are probably the dearest spacing,** if this chat's stored copy lasts an hour as Claude Code's does. Run 21 can measure it
- **Three small things:** mechanical rules moved from prose into the runner; one current routine for the lead; the disk, which waits for your test
- **The notes work.** Four changes would make them lighter: the old States out of the handover, one note that says what is waiting for you, no more worklog parts in the Project, and tags
- **Nothing here is a reason to change the runner, the queue or the rooms**

## What run 20's logs say

From `team/logs/runner.md` (each session's start and end) and from the lists of calls of the run's 74 sessions in `team/logs/`. A call's time is counted from its start to the start of the next call, so it includes the model reading the result: the shares are upper estimates.

| What | Figure |
|---|---|
| Sessions | 74: 40 builders', 34 reviewers'; 43 hours of sessions in 11.1 hours |
| How busy each room was | `reviewer` 90%, `reviewer-2` 97%; `builder-1` 65%, `builder-2` 63%, `builder-3` 77% |
| A report waits for its reviewer to start | median 67 minutes; 26 of 34 over half an hour; 9 over two hours; the longest 505 minutes (B-138) |
| From a builder's end to its check being in | median 114 minutes |
| Checks still owed at the end | D-10, P-17, P-20 |
| `run.sh` in the reviewers' time | 53%: 269 runs, 145 seconds each on average, about eight a session |
| `run.sh` in the builders' time | 28%: 237 runs, 98 seconds each |
| Picture runs | 13% of the reviewers' time, 15% of the builders' |
| Release builds | 11% of each |
| Clean Debug builds | 2% and 3% |
| `run.sh`, the median run by day | 42 seconds on 27 November; 68 on 30 November; 105 on 3 December; 119 on 4 December; 163 on 5 December |
| What `run.sh` does | A row of small checks in shell and Python, then one `swiftc` call over the app's logic and all 232 check files, then the run. It takes no word to run a part |
| The nine days together | 526 sessions; 2 ended with an exit other than 0; about 1,500 dollars at API prices by Claude Code's own count (builders 1,036, reviewers 462) |

Some of the growth of `run.sh` is five rooms compiling at once (run 20 was the first with five), not the suite's size alone. I have not told the two apart.

## What I would change, in order

- [ ] **1. The check suite made fast** (question 165). One workshop piece at the head of run 21's app line: `run.sh` keeps what has not changed between two runs, and can run named checks alone. The piece measures first how much of a run is compiling. What I count on: a reviewer's session back under about 25 minutes (the median was 41 in run 20), and a report waiting under half an hour
- [ ] **2. Planted faults against their own check, and none at level 1** (question 165). The reviewer runs the whole suite once; each planted fault runs the check that should catch it, not all 232. Words and versions (level 1) get none. Planted faults stay: by 30 November they had shown a missing test in 6 of 35 pieces. Anthropic's own account of such a set-up says the same of the checker as a whole: it earned its cost on work at the edge of what the building model did reliably, and was overhead elsewhere
- [ ] **3. The lead's wakes measured** (question 166). Claude Code's own page says that a subscription chat's stored copy lasts one hour and that each use renews it; after the hour the whole chat is read again at full price, and a change of model does the same once. The note of 30 November put such a cold wake at about twenty ordinary steps. If the hour holds for this kind of chat, six two-hour wakes in a night cost about as much as 120 ordinary steps before any work is done, and wakes inside the hour would cost less in total though there are more of them. Run 21 can show it: one half at about 50 minutes, the other at two hours
- [ ] **4. Mechanical rules into the runner** (question 167). The free space at a session's start and end, the list of calls, and a push before the ninety-minute stop are told to every session in prose. Anthropic's advice is that a rule which must hold every time belongs in the harness (a hook, a refusal, a setting), because a rule the model reads is followed nearly always and not always. Here the runner can do all three itself. The gain is small (2 of 526 sessions ended badly; one piece was lost, B-80), so it waits for the runner's next install
- [ ] **5. One routine for the lead** (mine; no question). `rules/lead.md` says a wake every 30 to 40 minutes, `plans/2026-12-05/next-run.md` says two hours, `runs/README.md` still says one session at a time and eight a day, and the rules made in run 20 stand in the handover's State. I fold them into `rules/lead.md` at run 21's close, so that a new lead reads one file
- [ ] **6. The disk.** Your Time Machine test (in [[Gofrado - release 0.52.0 your steps 5 December 2026|Gofrado: release 0.52.0, your steps (5 December 2026)]], the block of 05:18) still decides the cause. If it is the snapshots: one writer, read by my helper and not by me, says that leaving a folder out of the backup does not keep it out of the snapshots, and that a volume of its own, left out of backups, does. That would be your step on the Studio, with the runner stopped

## What I would leave alone

- **The runner, the queue and the rooms.** Nothing I read does nights better
- **Agent teams.** Still experimental; my helper read that they do not run in the mode the runner uses
- **A scheduled task as the lead.** Your rule on triggers stands, and the feature is a preview
- **A cheaper model for the reviewers.** Their time goes to compiling, not to thinking
- **A `CLAUDE.md` in `app` and `service`.** The sessions already get their rules; it would say them twice
- **Pictures compared by a new tool.** `keep=before` and `compare=before` already do it

## Our notes

What I found on 5 December:

- **Bear's tools now change one section of a note,** and refuse the change if that section was altered since it was read. The routine's line "Write once: Bear sends every note back in full" is out of date: only a new note comes back whole
- **The question list** is 155 KB in 33 sections, 28 of them answered and folded. Open at 14:25: 165 to 171. (I first wrote 161 and 162 here as open, from a reading of 13:35. They had been answered, and taken by the other chat at 14:16. Corrected at 14:55.) Two chats write in it: the number 164 was taken by the other chat while the handover still gave it as the next
- **The handover** is 64 KB, of which about 47 KB are four States from before runs 14 to 20
- **A run's record has four homes:** `plans/<date>/lead-state.md` in `team`, the release note, the handover's State, and the worklog in the Project "Exploration" (nine parts for this week)
- **What waits for you stands in five notes or more:** the two Must try lists and the Time Machine test in the 0.52.0 note; the questions; the Oxford file under 164; the shelf photograph in the 0.51.0 note; two screenshots (S-26); "a tester is near" (144)
- **Tags:** 95 notes have Gofrado in their title and none has a tag. Of all your notes, 958 are tagged and 203 are not
- **Whose chat:** the hub and the question list say at their top "the chat that reads this note is the lead's", with the link of the chat before mine. With a new chat for each run, that line is out of date at every run

What I do from now, with no question, as the lead's own practice:

- [ ] A change to a note is made one section at a time, with that section's fingerprint from my last reading, so that neither your edit nor another chat's is written over. I no longer keep "notes mine since"
- [ ] A new question's number is read from the list itself at the moment of writing, never from the handover
- [ ] A note carries the link of the chat that wrote it. The link of the chat that leads now stands in one place, the top of the handover: I put mine there when run 21 opens, and the hub and the question list point to it
- [ ] Bear's own features where they help, at your word of 14:52 and never forced: a highlight on the one thing you must not miss, a link that opens a long note at the right heading, a warning block before a step that cannot be undone. The forms are in the handover's "Start here"
- [ ] `rules/lead.md` says all of this from run 21's close

What needed your word (each answered (a) on 5 December; taken at 14:55):

- [x] **168.** The old States moved out of the handover into a note of their own
- [x] **169.** One note, "Gofrado: waiting for you"
- [x] **170.** No more worklog parts in the Project
- [x] **171.** A tag on each Gofrado note

### Links to headings: how they are kept whole, and what not to do

Added on 5 December at 15:02, at your words of 15:01: the link at the top of the question list jumps to section 34 on your Bear, and "we should find ways to avoid traps if possible". What Bear does, from its own pages and forum: when a note's title is changed in the Bear app, links to that note are mended by Bear; when a heading is reworded, links to it are not; a new note made under a title that already exists takes the old note's links.

How the lead keeps them whole (the same list is in [[Gofrado - the leads handover#Start here, if you are a new lead chat|the handover's "Start here"]]):

- A heading keeps its words once written. What changes (a status, a time, a count) stands in the line under it, never in it
- No two headings of one note share their words: "Must try: the app" and "Must try: the service", not "Must try" four times as in the 0.52.0 note
- No `/`, `|` or square bracket in a heading or a title, and no new note under a title that exists
- A link is written from the target note's list of headings, read in the same turn, and only into notes the lead wrote. Into your own notes I link the note, never a heading
- If a heading must be reworded, I search Bear for the old words, which finds every note that links there, and mend each link in the same turn. I tried that search today: it found both notes that link to section 34
- At each run's close, every heading link is checked against the headings it points to

> [!WARNING] In a note the lead wrote: what breaks a link (from the lead, 5 December, 15:02)
> - Rewording a heading
> - Giving two headings of one note the same words
> - A `/` or a `|` in a heading or in a note's title
> - Making a new note with the title of an existing one
> - Renaming a note in Bear's web version. In the app on the Mac or the phone, Bear mends the links itself

What is safe: everything under a heading, your ticks and answers, a new heading of your own, a whole section moved up or down. Folding a heading: not known yet; the link to section 27 in [[Gofrado - waiting for you|Gofrado: waiting for you]] tests it.

If you want other words in a heading: tell me the old words and the new, and I change it and mend the links in one go. Or change it yourself and tell me afterwards. A broken link loses nothing in the note it points to. Not known: what Bear does when such a link is tapped; if it ever makes an empty new note, delete that note and tell me.

## What I could not check

- Whether this kind of chat keeps its stored copy for an hour, as Claude Code's page says of a subscription's main conversation. The weights in the note of 30 November (a tenth for what is read again, double for what is stored) fit it: that is not proof
- How much of `run.sh`'s 163 seconds is compiling, and whether compiling in parts works inside the Studio's sandbox
- That Time Machine's snapshots took the Studio's space
- The runner's source: not read by me yet. Change 4 is drafted only after I have read it
- The test desk's own table of where things stand: I did not find a note of that name
- Who reads the worklog in the Project

## Sources

Read by me on 5 December 2026:

- Anthropic, how Claude Code uses prompt caching: https://code.claude.com/docs/en/prompt-caching
- Anthropic, best practices for Claude Code: https://code.claude.com/docs/en/best-practices
- Anthropic, on harness design for long-running work (24 March 2026): https://anthropic.com/engineering/harness-design-long-running-apps
- The workshop's own: `team/logs/runner.md`, the lists of calls in `team/logs/`, `app/Checks/run.sh`, `team/rules/`

Read by my helper (Claude Opus) and not by me:

- Eclectic Light on snapshots (9 September 2026): https://eclecticlight.co/2026/09/09/take-control-of-snapshots/
- Apple, about Time Machine local snapshots: https://support.apple.com/102154
- Anthropic, a C compiler built by parallel sessions (5 February 2026): https://anthropic.com/engineering/building-c-compiler
- Claude Code's pages on hooks, on runs without a person, and on agent teams: https://code.claude.com/docs/en/hooks , https://code.claude.com/docs/en/headless , https://code.claude.com/docs/en/agent-teams
- The helper's whole list, with a ranking of its own that is not mine: `plans/2026-12-05/workflow-research.md` in `team`
## Fix pieces, run by run

The lead of run 21 (https://claude.ai/code/session_01AyWSDd9qcg2MvuhismCRya), 5 December 2026, 18:44, to your question of 18:43: "I'm seeing an increasing number of xxx-fix-x pieces today. Is this something to be concerned. Why are we seeing this phenomenon". Counted from `runs/queue.txt`: the pieces given to a builder in each run, and those named `-fix-`. Run 21 is counted as queued so far.

| Run | Pieces | Fix pieces | Share |
|---|---:|---:|---:|
| 12 | 42 | 4 | 10% |
| 13 | 20 | 2 | 10% |
| 14 | 15 | 4 | 27% |
| 15 | 21 | 1 | 5% |
| 16 | 26 | 4 | 15% |
| 17 | 4 | 4 | a short run of fixes only |
| 19 | 40 | 1 | 2% |
| 20 | 40 | 1 | 2% |
| 21, so far | 30 | 8 | 27% |

**Where run 21's eight come from**

- **Five are run 20's, carried over on purpose.** B-147-fix-1, N-40-fix-1, B-145-fix-1, B-138-fix-1 and B-142-fix-1 mend what run 20's reviews left over. Run 20 built 40 pieces with one fix because its left-overs were not mended in it: they were listed as Known limits of 0.52.0 and put first in this run
- **Three arose today:** B-148-fix-1, D-11-fix-1 and B-149-fix-1. Three of 30 is 10%, which is where runs 12, 13 and 16 stood
- **Two more are fixes under other names:** D-13 (from D-10's review) and B-151 (an older fault that B-145-fix-1's review found)

**Why today's three happened**

- **B-148-fix-1: the builder could not run what it built.** The word that runs named checks alone runs inside the sandbox, where compiling fails, so a missing line was never seen. Cause: a wall of the workshop, and a brief of mine that did not ask for one check through the whole path
- **D-11-fix-1: my brief left a case out.** It did not say what happens when a second, different file of the same edition is given, and it worded one decision of mine more narrowly than I meant it. The builder built what the brief said
- **B-149-fix-1: the piece's premise was wrong.** It was on the list I took over, and I briefed it to mend something seen only in the simulator. One look at your phone first (your answer 178) would have saved the piece

**Is it a concern**

- ==Not for what reaches your phone.== Both real faults of today (B-148 and D-11) were held at review, before any cut. That is the reviews doing their work
- **Yes for cost.** Each fix is a builder's session, a reviewer's session and a review of mine, and the reviewers' rooms are the narrow place. Eight fixes are about a quarter of this run's sessions
- **And it shows where the workshop is weak:** in the briefs, more than in the building

**What I change**

- [ ] A level 3 brief names its edges in so many words (the same thing done twice, a file missing, a file damaged) and asks for one check that runs the whole path, not only each half
- [ ] Nothing seen only in the simulator is briefed as a mend before you have looked at your phone once
- [ ] The permission that lets a room run named checks, at this run's close: a builder must be able to run what it builds
- [ ] At each run's close this table gets its line, so that the share can be watched
