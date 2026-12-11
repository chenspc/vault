# Gofrado: a model behind each job, with the switch built first (draft plan, 26 November 2026)
#gofrado/plans

Drafted by the lead, 26 November 2026, at your word of 15:51: "need the model to do this" → "Claude is one of the models that can do this" → "Use Claude but plan for a hot switch even before we plug Claude in". **A draft for discussion. Nothing is briefed or built from it.** What I say of the code I read today; what is a guess is marked.

## In short

- **The ground is better than "Claude baked in".** Every call the service makes passes through one file (`claude.py`), names its job from a list of 21 (`claudeuse.Jobs`), is one question and one answer with no tools, and leaves a line in the ledger (job, model, tokens, cost, time; no text). The model is a setting, not a constant.
- **The ties to Claude are three.** The two ways of calling are Anthropic's own (the Agent SDK, the Messages API). Every prompt was written and tried on Claude's models only. And nothing tells us whether another model does a job well enough: no job has a trial set.
- **So the plan is mostly the third tie.** The seam is a small piece. Knowing when a cheaper model is good enough is the real work, and it is what makes a switch quick.

## Questions first

1. **Is this about the app's own jobs, or also about how we build (the lead on Fable, the builder and the papers on Opus)?**
   > My suggestion: the app's 21 jobs here. The team's own models are a shorter note of their own, if you want one.

   Your answer:

2. **Which other models may see your reading?** (a) other hosted providers, under their terms; (b) models run on your own machines, where nothing leaves home; (c) Apple's on-device models (paper S-11).
   > My suggestion: (b) and (c) free to try on any job; (a) one provider at a time, at your word, beginning with jobs that carry no page photograph.

   Your answer:

3. **For jobs of taste (a word explained, the word of the day, cards made), will you mark blind pairs: two answers, no names, which is better?**
   > My suggestion: yes, about twenty pairs a job, on the phone. For jobs with a right answer (a page's words, page numbers, where a capture goes) a count does it.

   Your answer:

4. **Trial sets hold your books' text and your own words. May they be built and kept only on your Mac, by a tool you run, with the chats seeing scores alone?**
   > My suggestion: yes, as for the coverage trial (S-18): in `~/Gofrado-private/`, never in a repo or a chat. A small invented set lives in the repo for the tests.

   Your answer:

5. **What should a month cost at most: for your own use, and for one user of a sold app?**
   > My suggestion: give me your Console's rough monthly bill (S-13 asked too). The ledger counts every call since 0.41.0, so in two weeks it says which jobs the money goes to.

   Your answer:

6. **Which job first?**
   > My suggestion: let the ledger choose after two weeks. My guess before the data: reading a photograph (on Fable 5.2) and making cards (on Opus 5.5) are the dearest by the call, and routing a capture (on Haiku 5.5) the most frequent and already cheap.

   Your answer:

## Where things stand (read in the code, 26 November)

| What | How it is today |
|---|---|
| Jobs | 21, each named: a capture routed, a word explained, the word of the day, a book from its cover, the day's pieces, cards made, six jobs on a page or a contents page, a scan read, a sentence across two photographs, a PDF asked, three on bookcases and shelves, and a few more |
| The call | One question, one answer (`max_turns=1`), no tools. About half the jobs send a photograph |
| The model | Five settings: the general one (Haiku 5.5), explaining (Sonnet 5.5), scans (Fable 5.2), cards (Opus 5.5), shelves (as scans). Each can be changed in the env file today, with a restart |
| Prices in the ledger's table, dollars a million tokens in and out, read on Anthropic's page on 25 November | Haiku 5.5: 0.10 and 0.50. Sonnet 5.5: 2 and 10. Opus 5.5: 4 and 20. Fable 5.2: 8 and 40 |
| The ways | "sdk" (a Claude Code process, with a budget for each call) and "api" (the Messages API) |
| A refusal | Claude's content filter is its own kind of failure, and the rule is that it is never worked round |

Which setting each of the 21 uses I read quickly; the inventory in stage A makes it exact.

## The plan

### A. "The model needs to do this": a card for each job, naming no model

- [ ] One card a job: what goes in; what must come out, as a schema; the pass mark; the longest wait; the most a call may cost; what may leave the Mac or the phone; what the app does when no model answers
- [ ] The jobs sorted by kind: reading a photograph; sorting or judging a short text; writing for you to read; writing to a strict shape (cards); asking a PDF. The kind says which cheaper models can even try
- [ ] The cards live in one place that the Mac and, later, the phone both read (S-12's design for the prompt files)

### B. "Claude is one of the models": a seam and a table

- [ ] Callers say the job and hand over the content. They never name a model or a way. `claude.py` becomes one provider among others behind that seam; its two ways become two providers
- [ ] A table: job → provider, model, its limits. Defaults in the code; a file in the state folder overrides them and is read at each call. **That file is the hot switch: changed, and the next call goes elsewhere; changed back, and it is undone**
- [ ] A second provider wired in from the first day, to prove the seam is real. My suggestion: the "OpenAI-compatible" form, because one piece of code then reaches both a model run on your own machine and most hosted ones
- [ ] The ledger gains the provider, and a dated price table for each. A model at home costs time, not dollars; both are counted
- [ ] A fallback order for a job, off unless you turn it on
- [ ] **A switch is for cost, never for getting past a refusal.** A job refused for reproducing a book's text stays refused whichever model is behind it

### C. Knowing when a cheaper model will do: the bench

- [ ] A trial set for each job, by your answer to 4
- [ ] One tool, run by you: a job and a candidate in; the score, the cost and the time out, beside the model in use
- [ ] The rule for a switch: the candidate passes the card's mark on the set; then the table is changed; the old model stays as the fallback for two weeks; the ledger shows the saving
- [ ] The bench is run again when a provider retires or reprices a model

### D. "Plan for the switch before we plug Claude in": the rule for new jobs

- [ ] No new job is briefed without its card and its trial set. The brief names the job, never the model
- [ ] The builder builds against the stand-in first, as the tests already do, and the model is chosen in the table
- [ ] The rule goes into the team's common brief

### E. The phone without the Mac

- [ ] The same cards and the same table drive the phone's own calls, with Apple's on-device model as one provider for the small text jobs (S-11) and a server of ours as another (S-13)

## What it will cost, and what I do not know

- **Prompts do not carry over unchanged.** Expect a wording per model for some jobs. The card holds what is wanted; the provider holds how it is asked.
- **Reading book pages from a photograph is where models differ most.** That is my expectation, not a measurement. The bench exists to replace it with one.
- **Every hosted provider is one more party that sees your reading**, and for a sold app one more set of terms. Those are questions for a lawyer, as in S-13 and S-14.
- **Twenty-one benches is weeks of work.** Three or four jobs carry most of the cost, so the rest can wait on their defaults.
- Not known: which models run at home read a page well enough; what your present month costs; how often a model's reply breaks a job's schema.

## The first three pieces I would propose, after we have talked

- [ ] **1. The inventory and the cards** for the 21 jobs: a paper, with the ledger's first two weeks beside it
- [ ] **2. The seam, the table and the ledger's provider**: one piece for the builder. Nothing changes in what you see; Claude stays behind every job
- [ ] **3. The bench for one job, with a cheaper Claude model as the candidate** (a scan read on Sonnet 5.5 instead of Fable 5.2, say). It rehearses the whole path, from trial set to switch to saving, with no new provider and no new question of privacy

## Sources

The service's code as it stands on 26 November: `claude.py`, `claudeuse.py`, `config.py`, and the callers of each job. Papers S-11 (Apple's models), S-12 (the phone's own store), S-13 (where a sold app is served from, and what it costs).