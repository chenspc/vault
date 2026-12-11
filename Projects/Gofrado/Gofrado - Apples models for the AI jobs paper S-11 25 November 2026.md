# Gofrado: Apple's models for the AI jobs (paper S-11, 25 November 2026)
#gofrado/papers

You asked (12:48) whether Apple Intelligence could do what Claude does for the app now, with Claude staying the default. At 12:51 you said to commission the paper. This is its digest, written by the lead at 13:57. Nothing was built, run or installed, and no model was called.

- The whole paper (7,168 words, by a subagent on Opus): `_claude/exploration/duo-reports/2026-11-25-apple-models/S-11-apples-models-for-gofrados-ai-jobs.md`
- Its brief: `_claude/exploration/duo-team/briefs/S-11-apples-models-for-gofrados-ai-jobs.md`

## Questions for you

Write your answer under each. Nothing goes further until you have answered 1 to 6; nothing in today's run waits on them.

1. **Which next step?** (a) A bench on the Mac: the Mac's own Apple model against the true answers we already hold (page numbers, Scan with Claude's 16 photographs, page corrections). (b) One seam in the app that chooses "who answers" per job, with Claude behind it as now, and no job moved yet. (c) Both, the bench first. (d) Neither yet. My suggestion: (c).

Your answer:

2. **The Mac for the bench.** Is the MacBook on macOS 27, with Xcode 27? May the bench install Apple's Python package (`apple-fm-sdk`) into a new environment of its own (`~/.venvs/fm-bench`), apart from the service's?

Your answer:

3. **Your data in a bench.** A fair bench needs true answers from your own use: past thoughts with the place each belongs, captured words with their sentences, cover texts, contents pages. They would stay in `~/Code/Duo/Bench` on the Mac. May a bench set be made from them, or would you rather write stand-ins for the thoughts?

Your answer:

4. **Apple's server model (Private Cloud Compute).** It needs enrolment in the App Store Small Business Program, fewer than 2 million first-time downloads across all your apps, and an entitlement asked for on a form. Are you enrolled, or will you enrol? Is your developer account an individual's or an organisation's? (One developer in Apple's forums reports a request pending two weeks while a change of account type was also pending. I have not checked that post myself.)

Your answer:

5. **Builds for trials of the server model.** Apple says it can be tested through TestFlight or ad hoc builds, and says nothing about builds run from Xcode, which is how you run the app now. Would you install trial builds through TestFlight for this? And may page photographs go to Apple's server during a bench? That would be a new place for your pages to go, beside Anthropic.

Your answer:

6. **The Mac out of reach.** Which jobs must work when the Mac cannot be reached? The paper's guess: explaining a word while reading, capture routing, and page numbers as you scan. Making cards and the bookshelves can wait for the Mac.

Your answer:

7. **Others installing the app** (not urgent). Anthropic's Swift package lets an app call Claude with no key in the app and no server of yours ("App Attest"); Claude's cost then falls on you, and pricing would have to cover it. Is that the shape you want for the jobs Apple's models cannot do?

Your answer:

## The answer in short

- **The phone's own model can take the small text jobs.** Routing a capture, explaining a word, the word of the day, a book from its cover's text, a character's note, page numbers. Each is short text in and short text out, and a person sees the result.
- **Claude keeps the jobs that write to the knowledge base or Anki.** Make cards, Scan with Claude, a word's sentence for Record, a PDF asked about words. On 20 November Sonnet, a strong model, already fell to 23 of 28 words where Fable and Opus got 28 of 28.
- **Little money is saved soon.** The spend so far is the bookshelves ($4.04), Scan with Claude (about $0.06 a photograph) and Make cards ($0.18 a run). Those are the jobs Apple's on-device model suits least. What moving the small jobs gains is working without the Mac and without a key.
- **Apple's server model can only be an extra.** It has conditions (question 4), a daily limit per person with no numbers published, and an app without the entitlement crashes on its first prompt. Past 2 million downloads there are six months to move off it.
- **The Mac can bench the phone's model.** Apple lists the iPhone Duo, and Macs with M3 or later on macOS 27, as running the same on-device model ("AFM Core Advanced", 20 billion parameters, 8K tokens of context). One check on the Duo itself is still needed: Apple says the context size can differ within one model.
- **The checks are on the Mac, in Python.** Every answer of Claude's is checked there before anything is kept. A job that moves to the phone needs its checks written again in Swift, so jobs that write to the knowledge base or Anki should keep their checks on the Mac whichever model answers.

## A route for each job (the paper's proposal; nothing decided)

"Claude behind" means Claude answers when the first route fails, is unavailable, or answers outside its checks. Nothing switches until its bench passes and you say so.

| Job | Today | Proposed | To measure first |
|---|---|---|---|
| Capture routing | Haiku 5.5 | Phone, Claude behind | Agreement with your choice on past thoughts; how often "unsure" |
| Explain a word | Sonnet 5.5 | Phone when the Mac's senses are at hand, Claude behind | Right sense; the Chinese gloss, judged by you; refusals on violent sentences |
| Word of the day's meaning | Sonnet 5.5 | Phone, Claude behind | As above, on a few days |
| Book from its cover | Haiku 5.5 | Phone | Title and author right on kept cover texts |
| The day's reading | Haiku 5.5 | The Mac's Apple model, Claude behind | Your agreement with its picks for a week |
| A character's note | Sonnet 5.5 | Phone, Claude behind | Your reading of a few; no spoilers |
| Trim a list to tick | Sonnet 5.5 | The Mac's model, or Apple's server for long lists | Rows kept against your ticks |
| A contents page | Sonnet 5.5 | Phone (Apple's text reading plus its model), Claude behind | The 214 chapters you kept |
| Corrections to a page | Sonnet 5.5 | Apple's server, Claude behind | The 96 findings in the bench |
| A page read again | Sonnet 5.5 | Retire in favour of the phone's reading plus corrections | Words right per page |
| Page numbers | Sonnet 5.5 | Phone, Claude behind | The 32 numbers of the scan bench |
| A word's sentence for Record | Sonnet 5.5 | **Claude**; bench Apple's server | The 16 photographs |
| Scan with Claude | Fable 5.2 | **Claude**; bench Apple's server and a phone variant | The 16 photographs, 28 words |
| A PDF asked about words | Fable 5.2 | **Claude** | The 17 noted words of 20 November |
| Make cards | Opus 5.5 | **Claude** | Not to move |
| Bookcases and shelves | Fable 5.2 | **Claude**; bench Apple's server | Your corrections to the 11 shelves, once made |

## What I checked myself, and what I did not

- [x] Apple's table of models and devices (its page "Detecting available Apple Foundation Models"): the Duo and M3-or-later Macs on 27 run Core Advanced; 8K context; the server model 32K; the crash without the entitlement; Apple Intelligence on by default in 27 and no longer to be turned off.
- [x] Apple's page on Private Cloud Compute: the Small Business Program, the 2 million counted across all your apps, TestFlight or ad hoc, test installs not counted, six months to move, paid access "in the future", daily limits with no numbers. Nothing on Xcode builds.
- [x] Anthropic's page on its Swift package ("Claude for Foundation Models", beta, Apache 2.0): the same session interface as Apple's models; App Attest with no key and no server, tokens of one hour billed to one workspace, a physical device needed; Fable 5.2, Opus 5.5, Sonnet 5.5 and Haiku 5.5 on its list.
- [x] The costs and scores against our own notes: $4.04 for the shelves, $0.18 for the one Make cards run, 28 of 28 and Sonnet's 23 of 28.
- [ ] Not checked by me: the forum posts, the WWDC sessions, the Python package's pages, the App Review guideline's wording, the two Daring Fireball posts, and the counts taken from the state archive.

## A correction to what I told you at about 12:50

I said the on-device model has 4,096 tokens of context, 8,192 on newer devices. Apple's table is plainer: there are two on-device models. The smaller ("AFM Core", 3 billion parameters) has 4 to 8K. The larger ("AFM Core Advanced", 20 billion) has 8K, and that is the one on your Duo and, on macOS 27, on the MacBook. The iPhone 14 Pro has no Apple model at all.

## Things to know

- **One photograph nearly fills the phone's model.** A page photograph is about 5,000 tokens at Claude's count, and the on-device context is 8K. Apple's own count for a picture was not found. For fine print Apple itself pairs the model with its text reading, which the app already uses.
- **Chinese.** Apple Intelligence supports Chinese and English. Whether one answer can reliably mix an English explanation with a Chinese gloss was not found: to be benched, and judged by you.
- **Guardrails.** Apple's models refuse or throw an error on "harmful or sensitive content". A violent sentence from a novel could trip it: to be benched. Refusals are counted apart from wrong answers.
- **The model changes with OS updates** and cannot be pinned. Apple's advice is to run the bench again at each update.
- **`fm`, Apple's command-line tool on macOS 27.** A forum post quotes its legal notice as forbidding programmatic use "except as expressly permitted". If the bench or the service were ever to lean on `fm`, that notice is for you to read first. The Python package is Apple's published way in and is the safer ground.
- **App Review, once others use the app.** Guideline 5.1.2(i) asks for a plain disclosure and explicit permission before personal data goes to a third-party AI. A consent screen before anything of a user's goes to Claude.
- **One slip, reported by the subagent.** While checking the 20 November run and the cards log, its own tool output showed one printed sentence and some card headwords of yours. So those words passed through that subagent's own Claude session, which the rule about your cards does not allow. They went no further: none of it is in the paper, in a file or in this chat, and its scratch copy of the state was removed. For the next paper of this kind the brief will say to sum such files by a script that prints counts only, and never to print a line of them.

## If you say yes to the bench (steps, not started)

- [ ] You: macOS 27 and Xcode 27 on the MacBook, the licence accepted
- [ ] You: `python3 -m venv ~/.venvs/fm-bench && ~/.venvs/fm-bench/bin/pip install apple-fm-sdk`
- [ ] The builder: `tools/afm_bench.py` in the service repo. It reads the true answers already in `~/Code/Duo/Bench`, sends nothing to Claude, and writes its tables beside them
- [ ] You: one command to run it, and the tables come back as counts: right, close, wrong, missed, refused, could not be read, time
- [ ] A job passes when it matches Claude's row, or comes close enough that you accept it, with no more wrong answers

## If you say yes to the seam (steps, not started)

- [ ] One Swift type that chooses, per job, among the phone's model, Apple's server and Claude, and records why it fell back
- [ ] No job moved: every job still answered by Claude through the Mac, as now
- [ ] The phone sends its model's answer to the Mac when it can, so the Mac's checks still run before anything is written