# Gofrado: how we keep notes, what it costs and what I would change (7 December 2026)
#gofrado/papers

**From the lead** (https://claude.ai/code/session_01AyWSDd9qcg2MvuhismCRya), 7 December 2026, 11:24, at your word of 11:09: is our note-keeping the best it can be, does it spend tokens out of proportion, and what should change as the project grows. Its three questions are 233 to 235 in [[Gofrado - questions for you 30 November 2026#47. How we keep notes (7 December 2026)|the question list]]. All notes: [[Gofrado - all the notes|Gofrado: all the notes]].

How it was made: this chat's own usage as the app measures it; the runner's log; file sizes counted in the workshop's repository; and one research helper that read 28 published sources. I read its digest whole and fetched two of its sources myself to check the figures I lean on most; both said what the digest says.

## In short

- **The notes you read are not where the usage goes.** In this chat, since its last summary (08:30 to 11:15), Bear took about 7% of the weighted usage, and that includes this morning's one-off tagging of 106 notes.
- **More than half goes on taking a step at all.** At every step I re-read everything I hold, about 369,000 tokens. So the levers are fewer steps, and less read into this chat. Shorter notes come third.
- **What I read stays and is paid for again at every later step.** A report read early in a stretch is re-read at each of the hundred or so steps that follow; by the app's weights that comes to about five times what its first reading cost. This is the real cost of the workshop's long papers.
- **The same fact is written in up to five places at each wake** (the review, the state file, the release note's table, "waiting for you", my reply to you). That is the plainest waste on the notes' side.
- **Three notes are growing past what the published guidance supports:** the question list (257,000 characters), the hand-over (85,000) and the state file (162,000). They cost little today because I never read them whole. The risk is the day a new lead does.
- **The guides would keep most of what we do:** a fresh session for each piece, a second session's check, everything in git, one short note of what waits for you, checkboxes.
- **Not known:** how the rooms' usage splits between work and paperwork; whether shorter papers would cost more in rework than they save.

## What was measured

**This chat, 08:30 to 11:15, since its last summary** (the app's own figures; the split by group is its estimate):

| | Share of weighted usage |
|---|---|
| Standing instructions, re-read at each step | 54% |
| Files and commands (the rooms' reports and checks read; briefs, reviews and the state file written) | 31% |
| Bear and the bridge to your Mac (141 calls, about 106 of them the tagging) | 7% |
| The conversation itself | 5% |
| Everything else | 2% |

- 118 requests. 43.5 million tokens read back from the cache, 0.4 million written to it, 165,000 output tokens. By the app's weights (a cache read 0.1, a cache write 2, an output token 5), re-reading is about 73% of the whole, and everything I wrote about 14%
- Each step costs about 37,000 token-equivalents before any work is done
- **The wakes do not pay twice:** cache writes were under 1% of cache reads across wakes 43 to 50 minutes apart. One guide warns that a long gap loses the cache; these figures do not show it. Not tried: a gap of more than an hour

**The rooms** (the runner's log; dollars are Claude Code's own count at API prices, not what your plan is charged):

| Day | Sessions ended | At API prices | Session hours |
|---|---|---|---|
| 4 December | 85 | $309 | 48.5 |
| 5 December | 123 | $354 | 73.3 |
| 6 December | 58 | $173 | 33.9 |
| 7 December, to 11:12 | 62 | $130 | 28.9 |

Today a builder's session comes to $2.66 and 29 minutes on average, a reviewer's to $1.59 and 27 minutes.

**The papers of one piece** (today's 16 pieces, mean, in characters): the brief 11,500; the builder's report 12,500; the second room's check 8,300; my review 8,200. Together 40,500 a piece, and 648,000 today. Beside them, kept and seldom read: the saved change (24,000 a piece) and the list of calls (38,000).

**The standing papers:** the rooms' shared rules 15,200 characters in 98 lines, a builder's own 2,100, a reviewer's 4,300, the lead's 14,700 in 158 lines. The state file, 162,000 characters since 6 December, is written at each wake and never read whole. In Bear: 120 notes under `gofrado`; the question list 257,000; the hand-over 85,000; "waiting for you" 16,600; a release note 12,000 to 77,000.

**Not measured:** this chat's cost in money (the app gives tokens, not a price); the helper's own usage beyond its total (124,000 tokens); the rooms' split between building and writing reports; any stretch but this one.

## What the published guides say

The sources agree on more than they differ. Each line names where it comes from; the list is at the foot.

- **Context is a budget, and quality falls as it fills.** Anthropic's guide on context names three remedies: summarise and restart, keep notes outside the window, and let helpers return a short digest (about 1,000 to 2,000 tokens) while the detail stays on disk. A study by Chroma on 18 models measured answers getting worse as the input grows, and worse again when it holds passages that look alike
- **What is always loaded should be short.** Claude Code's own memory loads only the first 200 lines or 25 KB of its index and reads topic files when needed. A study from ETH Zurich found that repository instruction files did not generally raise success and raised cost by over 20%; it keeps them for practices that are not standard. A second, narrower study found faster runs with such a file. Both speak against overviews
- **One index and small files beat one big file.** The same memory design, Anthropic's skills, and several practitioners
- **State that must outlive a session belongs in files and git.** Anthropic's guide for long-running work uses a short progress file, a list of features kept as data (so that a session changes only a pass or fail), and the last commits
- **Plans kept as prose pile up and go stale.** One practitioner counted 605 plan files, part done and part obsolete, and moved to a list of open items that a session can query. Another throws his plan file away and makes it again when it drifts
- **A second, sceptical session is worth having, with limits.** Anthropic's guides back a separate reviewer over self-review. They also say reviewers report gaps in sound work, so they should be held to defects against the task; and that such scaffolding should be looked at again as models improve (they removed some of theirs)
- **The person's reading is the narrow place.** Several say so: what limits parallel work is how fast one person can review. Their advice is to spend the person on plans and decisions, not on every artefact
- **Where they differ:** how much paperwork a small task deserves. One reviewer of the specification tools found them far too wordy for small work; Anthropic's own multi-agent report found that briefs that were too short caused duplicated work

No source measures a set-up like ours. The figures above about us are ours.

## What they would keep of ours

- [x] A fresh session for each piece, started from one line and one brief
- [x] The second room's check, apart from the builder
- [x] Everything in git; the list of calls as the raw record
- [x] Rules by role on top of shared rules, each under 200 lines
- [x] Reading one section of a Bear note, or searching in it, and never the whole of a long one
- [x] One short note of what waits for you; your steps as checkboxes; one place for questions
- [x] The state file's record of what went wrong: it is what a summary loses

## What I would change

Ordered by what I expect each to save against its effort. The first five are the lead's to do in the workshop; I start them at the next run's open unless you say otherwise. The last three are in your notes or your settings, and are questions 233 to 235.

- [ ] **A block "In short" at the top of every report and every check,** under 1,500 characters: the verdict, the numbers, what differs from the brief, what was found, what was not verified. I read the block first, and the rest where the level or a finding asks for it (level 3 stays read whole). Expected: about half of my reading of the rooms' papers
- [ ] **Reports and checks do not retell the brief;** they name its rule by number. A check says defects against the brief, and "none" where there is none
- [ ] **My review by level:** levels 1 and 2 in a fixed short form (verdict, what I read, what matters, decisions), about 2,500 characters where today's mean is 8,200. Level 3 as now
- [ ] **One fact in one place at each wake.** The review holds a piece's facts. The release note's table holds its state in a line. The state file holds what the next wake needs and what failed, not a retelling of the reviews
- [ ] **Left-overs in one list,** not in 349 reviews: one file in the workshop's repository, a line each with its piece and its state, which a later brief takes from. The feature note stays what you read
- [ ] **The question list keeps what is open and recent; the rest moves to an archive, and decisions get an index** (question 233)
- [ ] **"Waiting for you" holds only what is yours to do, with links** (question 234)
- [ ] **A new lead chat at each run's open, started from a short index** (question 235). The hand-over becomes that index, under 25,000 characters, with the rest in notes of their own

Two smaller things, neither measured:
- [ ] **Connectors this chat never uses** (Figma, Google Drive, Chrome, Wolfram, Apple Notes, the calendar) add to what is re-read at every step. Switching them off for this Project is yours, in the app; the saving is unknown and probably small
- [ ] **Fewer, larger steps at a wake:** I already put several commands in one; I can go further (one command for the review, the state file and the push; Bear edits sent together)

## What stays unknown, and how we would find out

- [ ] **Whether the "In short" block saves what I expect:** the usage figures for one stretch before and one after, taken at a run's close
- [ ] **How much a report repeats its brief, and a check its report:** ten pieces sampled by a helper, the share marked
- [ ] **Whether the second room's check pays for itself:** over a fortnight, the faults only the check found, by level, against its share of the rooms' hours (about half today)
- [ ] **Whether shorter briefs cause rework:** this morning's three held pieces were held for what my briefs had not searched, not for too few words. A few small pieces with a short brief would show more
- [ ] **What a new lead chat costs to start,** against what this one costs to keep: measured at the next run's open

## Sources

Read by the research helper on 7 December 2026; the first and the ETH study also fetched by me. Its full digest, with each source's strength of evidence: `plans/2026-12-07/drafts/notes-practice-research.md` in the workshop's repository.

- [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), Anthropic, 29 September 2025
- [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents), Anthropic, 26 November 2025
- [Harness design for long-running application development](https://www.anthropic.com/engineering/harness-design-long-running-apps), Anthropic, 24 March 2026
- [Claude Code best practices](https://www.anthropic.com/engineering/claude-code-best-practices), Anthropic, undated
- [How Claude remembers your project](https://code.claude.com/docs/en/memory), Claude Code's documentation
- [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system), Anthropic, 13 June 2025
- [Context rot](https://www.trychroma.com/research/context-rot), Chroma, 14 July 2025
- [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988), Gloaguen and others, ETH Zurich, February 2026, revised September 2026
- [On the impact of AGENTS.md files on the efficiency of AI coding agents](https://arxiv.org/abs/2601.20404), Lulla and others, January 2026
- [Understanding spec-driven development](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html), Birgitta Böckeler, 15 October 2025
- [Context engineering for coding agents](https://martinfowler.com/articles/exploring-gen-ai/context-engineering-coding-agents.html), Birgitta Böckeler, 5 February 2026
- [Humans and agents in software engineering loops](https://martinfowler.com/articles/exploring-gen-ai/humans-and-agents.html), Kief Morris, 4 March 2026
- [Parallel coding agents](https://simonwillison.net/2025/Oct/5/parallel-coding-agents/), Simon Willison, 5 October 2025
- [Introducing Beads](https://steve-yegge.medium.com/introducing-beads-a-coding-agent-memory-system-637d7d92514a), Steve Yegge, 13 October 2025 (his own figures, not audited)
- [Ralph](https://ghuntley.com/ralph/), Geoffrey Huntley, 14 July 2025
- [Coding agents love decision records](https://oreilly.com/radar/coding-agents-love-decision-records/), Duncan Davidson, 2 October 2026
- [A year of vibes](https://lucumr.pocoo.org/2025/12/22/a-year-of-vibes/), Armin Ronacher, 22 December 2025

Not read, so not used: Cognition's "Don't build multi-agents" and one page of Claude Code's documentation (their fetch waited for an approval that did not come in time).