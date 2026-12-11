# Gofrado: Claude from the phone, the plan (2 December 2026)
#gofrado/plans

**The chat that reads this note is the lead's: https://claude.ai/code/session_01AyWSDbMdy611Yg3YsR3utc**

Written by the lead of run 15 on 2 December 2026, 02:45, at your word of 02:43 ("Yes. write the plan note"), after you asked at 02:32 what the next big part should be. A plan: nothing is built yet. You answered its four questions (112 to 115 in [[Gofrado - questions for you 30 November 2026|Gofrado: questions for you (30 November 2026)]]) at 02:49, all as suggested; its pieces are for the next run, after 0.48.0.

It stands on: [[Gofrado - without a Mac of its own a first map 25 November 2026|Gofrado: without a Mac of its own, a first map (25 November 2026)]], [[Gofrado - the phones own store paper S-12 25 November 2026|Gofrado: the phone's own store (paper S-12, 25 November 2026)]], [[Gofrado - where a sold app is served from and what it costs paper S-13 25 November 2026|Gofrado: where a sold app is served from, and what it costs (paper S-13, 25 November 2026)]], [[Gofrado - Apples models for the AI jobs paper S-11 25 November 2026|Gofrado: Apple's models for the AI jobs (paper S-11, 25 November 2026)]], [[Gofrado - a model behind each job with the switch built first draft plan 26 November 2026|Gofrado: a model behind each job, with the switch built first (draft plan, 26 November 2026)]] and [[Gofrado - a place of its own on the phone in pieces paper S-19 26 November 2026|Gofrado: a place of its own on the phone, in pieces (paper S-19, 26 November 2026)]]. Every note: [[Gofrado - all the notes|Gofrado: all the notes]].

## The short of it

- With "On this iPhone" chosen and your Mac switched off, you tap a word in a passage and Claude explains it in its sentence. That is the whole first aim
- The phone asks Claude itself, with a key that you paste on the phone. No chat, file or note of mine ever holds it
- Everything goes through one seam, so that a second door can be added later for readers who want no set-up, with nothing on any page changing
- Five pieces, about one run. Your Mac's mode is not touched by any of them

## What is there now

- **Your Mac has one door to Claude** (`claude.py`), with your Console key in a file on the Mac. Every call names its job from a list of 22 (a word explained, cards made, a scan read and so on), and each job has its model: a word is explained by Sonnet 5.5, cards are made by Opus 5.5, a scan is read by Fable 5.2, most of the rest by Haiku 5.5
- **Every call is written into a record of use that keeps no text**: the job, the model, the tokens, the cost (B-43, since 0.41.0)
- **The phone's own space sends nothing anywhere.** That is paper S-19's rule for its first six pieces, which this run finishes. It can hold a word you tapped and its sentence, and cannot say what the word means
- **You have already allowed the key** (your answer 5 of 25 November): "I'm happy to let my phone keep a Claude key."

## What Anthropic offers now

Read by me on 2 December in the Claude Platform's own documentation ("App Attest for iOS and macOS apps", "Authentication", "Apple Foundation Models"). In my words:

- **A Swift package from Anthropic, "Claude for Foundation Models"**, makes Claude answer through the same Apple interface that Apple's own on-device model uses. The request goes straight from the app to Anthropic; Apple does not see it
- **It has three doors:**
  - a key, which the page means for development: it warns that a key built into an app can be taken out of it. It says nothing about a reader pasting a key of their own
  - **App Attest**: a genuine copy of the app proves itself through Apple and is given a token for an hour, billed to the developer's workspace. No key in the app and no server of ours. The token names the app, not the person, and only a real device can do it, not the simulator
  - a relay: a server of ours adds the key
- It needs iOS 27 and Xcode 27. The page I read still calls the package a beta
- It is not a full client: no control of prompt caching, no batch work, no file uploads

**What that changes in our plan:** the two kinds of buyer you described at 21:21 on 1 December are the package's own three doors. A reader with their own key uses the first. A reader who wants no set-up is served by App Attest while there are few of them, and by a relay once use must be counted and capped for each reader, since App Attest does not say who is asking. Paper S-13 came to the same order.

## The design

- **One seam in the app** (a small protocol in `Model/`): a job goes in, with its text; an answer comes out, with what it cost. No page knows which door is behind it
- **The first door: your key**, kept in this device's Keychain
- **The prompts are your Mac's own files**, shared with the app and checked byte for byte, so that the phone and your Mac cannot drift apart (S-12's design)
- **The same list of jobs and models as your Mac's**, read from one table
- **A record of use on the phone that keeps no text**, as your Mac's does, and a monthly cap: at the cap nothing more is sent until you raise it
- **It asks first.** Before the first text leaves the phone, a page says what is sent (the word and its sentence), to whom (Anthropic), and that nothing else leaves. Apple's review rule asks for this, and so does yours
- **Only in the phone's own space**, and only for the job you tapped. Your Mac's mode goes on asking your Mac, exactly as today
- **Kept for later, behind the same seam:** App Attest for testers, a relay for a paid release, and Apple's own model for the small jobs (S-11)

## The pieces

Each ends with something you can try with your Mac switched off.

- [ ] **Your step, if question 112 is (a):** add Anthropic's package to the app in Xcode. I write the steps
- [ ] **N-08, the key's page.** In the space's Settings: paste a key, "Test the key" (one tiny call, your Mac's own test job), remove the key. The key is never shown again once pasted. *Try:* paste, test, and see "Claude answered"
- [ ] **N-09, the asking.** The page that says what will be sent and to whom, shown before the first call; a switch that turns Claude off in the space; the orange line says when the space may send. *Try:* refuse, and nothing is sent; allow, and the switch is on
- [ ] **N-10, a word explained.** The seam, and its first job: on a marked passage and in "Captured words", a tapped word is explained in its sentence, by your Mac's own prompt and model. The answer is kept with the word on the phone, so it is not asked for twice, and goes into the export. *Try:* with your Mac asleep, tap a word and read what it means here
- [ ] **N-11, the record and the cap.** One line a call with no text; a page "What Claude cost this month"; the cap. *Try:* set the cap to a few pence, pass it, and see the app stop and say why
- [ ] **N-12, the second job**, chosen once you have used the first. Candidates: the word of the day explained; a book's title and author from the text of its cover (the text read on the phone, so no picture is sent)

## What it does not do

- Cards made on the phone. They need a store of cards on the phone, which you have held back, and they are the part after this one
- Anything in your Mac's mode, your word bank, Anki or Bear
- Anything sent without your tap, or before you have allowed it
- A key for anyone but you. A reader's own key in a sold app is a question for Anthropic's terms and for a lawyer before it is offered

## The rules that hold

- The key is made and pasted by you on the phone, never through a chat or a file. I do not look at your Console
- Finance stays out of anything that calls Claude
- Before a reader's text goes to a third-party AI the app says so and has explicit permission
- No real word, sentence or card of yours in a fixture, a picture, a test or a report: the workshop builds and checks with a stand-in for Claude and never makes a real call
- Your day on your Mac is never made worse by a step

## Not sure

- Whether the package has left its beta, and whether its interface has changed since the page I read was written
- What the page means for a key that a reader pastes themselves: it speaks only of a key built into an app
- What a word explained costs you today. Paper S-13 put the screen's jobs at about $5.80 a month by estimate; N-11's page will show the real figure
- Whether your Mac's prompt for this job uses anything the phone lacks (your word bank's entry for the word, say). The piece's builder reads it first and says so

## Your decisions, answered at 02:49 on 2 December

All four "As suggested" (questions 112 to 115 in [[Gofrado - questions for you 30 November 2026|Gofrado: questions for you (30 November 2026)]]):

- [x] 112: Anthropic's package, behind a seam of our own
- [x] 113: the key in this device's Keychain only
- [x] 114: a key of its own for the phone, in a workspace with a spending limit
- [x] 115: a first cap of $5 a month inside the app

## When it is built

- [ ] **Not in the run that is open now.** Its pieces stand on the last piece of the phone's own space (N-07) and on your commit that adds the package. Both come after 0.48.0
- [ ] **The next run begins with a trial** (a small piece): the Studio builds the app with the package in it. The Studio must fetch the package from GitHub at its first build, and nobody has tried that there. If it cannot, I tell you what the Studio needs before anything else is built
- [ ] Then N-08 to N-11 in order, and N-12 once you have used a word explained
- [ ] I write the five briefs before that run opens, once this run's last piece of the space is reviewed

## Your steps

**1. Add the package. 0.48.0 is merged and read (2 December, 13:34), so this step is now free to take, at your own time.** It makes a commit of your own on `main`: tell me "package added" when it is pushed, and I read `main` before any piece is built on it. The app's targets are iOS and macOS 27.2, which the package's page allows.

> **The lead, 2 December, 21:50, at your question about Xcode 27's line on agents:** that line ("In Xcode 27, agents are becoming the primary way to interact with the coding assistant …") is about Xcode's own coding assistant, which Apple sets under Xcode, Settings, Intelligence. It is not this package and the package needs none of it: leave it as it is. Read today: the package's newest version is 0.2.3 (nine versions since 0.1.0), so that is what Xcode should offer; its page asks for no capability, no entitlement and no `Info.plist` key for the way we use it (a key of your own). The commit should hold two files: the project's file and a new `Package.resolved`.

- [ ] In Xcode, open the project in `~/Code/Duo`
- [ ] File, "Add Package Dependencies…", and paste `https://github.com/anthropics/ClaudeForFoundationModels.git`
- [ ] Dependency rule: "Up to Next Minor Version", from the version Xcode offers (the documentation names 0.1.0). A package this young may change its interface between minor versions
- [ ] Add the product `ClaudeForFoundationModels` to the target Gofrado
- [ ] Build once: 0 errors
- [ ] Commit and push, in Terminal:

```
cd ~/Code/Duo && git add -A && git commit -m "Add Anthropic's package Claude for Foundation Models (question 112)

Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01AyWSDbMdy611Yg3YsR3utc" && git push origin main
```

- [ ] Tell me "package added". I then read `main` on GitHub and check that only the project's file and the package's own lock file changed

These are the menu names as I know them; if Xcode 27 words one differently, the nearest one is meant.

**2. The phone's own key. N-08 is on your phone since 0.49.0 (merged 3 December), so this step is now free to take.**

Written out at 18:51 on 3 December, at your question "How to set up Claude key for the phone". The Console's button names are from Anthropic's help page "Create and manage Workspaces in the Claude Console" and its Platform page "Workspaces", read today; I have not seen your Console and will not. **Do all of it on the phone**, in Safari, so that the key is copied and pasted on the phone and nowhere else.

*In the Claude Console, on the phone (platform.claude.com, signed in as the owner of your organisation):*

- [x] Settings, Workspaces (platform.claude.com/settings/workspaces): "Create workspace", a name such as "Gofrado phone", a colour, then "Create workspace" again. Only an organisation's admin can make one
- [x] Select the new workspace; in its panel "Spend limits"; under Monthly limit, "Change limit" (it may read "Set limit"), and an amount of your choosing. It must be lower than your organisation's own limit. This is the wall; the $5 inside the app is the guard in front of it
- [x] Settings, API keys (platform.claude.com/settings/keys): "Create key", a name such as "Gofrado iPhone". In its dialog (added at 18:53, from Anthropic's page "Developer API keys"):
  - **Linked account:** yourself. That makes a personal key. "Not linked" would make a workspace key, which Anthropic now calls legacy
  - **Scope:** the phone's new workspace, so that its spending limit is the one that holds
  - **Expiration:** your choice, and it cannot be changed afterwards: 3 hours, 1 day, 7 days, 30 days, a date of your own, or "Never". When it passes, the key is refused and you make another and paste it
- [x] Copy the key there and then. As far as I know the Console does not show it a second time; if you lose it, delete it and make another
- [x] Your Mac's own key is not touched by any of this: it stays in its file and in its own workspace

*In Gofrado, on the phone, with "On this iPhone (try-out)" chosen:*

- [x] Settings, "Claude on this iPhone": paste the key, tap "Save the key". The field empties and "A key is saved on this iPhone." shows; no part of the key is shown again
- [x] **Copy something else at once** (any word), so that the key is no longer on the clipboard. Your phone's clipboard can be offered to your Mac while both are near each other
- [x] Tap "Test the key". First the page "Before Claude is asked" says what is sent and to whom; tap "Allow". Right: "The key works." in green within a few seconds
- [ ] If it says anything else (about Apple Intelligence, a region, the key refused), tell me the words on the screen. Never the key
- [ ] Then the Must try of 0.49.0, "Claude on this iPhone": a word explained, the month's cost, the limit

*What it costs and where it is billed:* each word explained is billed to your Console organisation, as your Mac's calls are, not to your Claude plan. The page "What Claude cost this month" in the app shows the real figure.

Nowhere else: not a note, not a chat, not a file.

> **The lead, 3 December, 18:53, at your question on "identity federation":** Workload Identity Federation lets code that runs where it already has a signed identity (GitHub Actions, AWS, Google Cloud, Kubernetes) prove itself to Anthropic and get a token that lasts minutes, in place of a long-lived key. It does not fit a phone or a Mac at home: neither has such an identity. Anthropic's pages give no date at which keys stop working; only keys linked to no one ("workspace keys") are called legacy, and they go on working. For an app on a phone the keyless way is App Attest, which this plan already keeps for later, behind the same seam. So the key of your own stands.

> **The lead, 3 December, 19:15:** you told me at 19:13: "I've finished the Claude part of the testing. So far it worked well." So a real key and a real call work on your phone, which nobody could try before you. What comes after this plan is question 124 in [[Gofrado - questions for you 30 November 2026|Gofrado: questions for you (30 November 2026)]].

I do not look at your Console, and I will not ask what the key or the limit is.