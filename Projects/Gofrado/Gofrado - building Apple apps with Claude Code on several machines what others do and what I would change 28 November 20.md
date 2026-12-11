# Gofrado: building Apple apps with Claude Code on several machines, what others do and what I would change (28 November 2026)
#gofrado/workshop

From the lead, 28 November 2026, 00:53, at your word: "can you do a research on best practices of developing iOS/iPadOS/macOS [apps] with Claude/ClaudeCode and multiple machines? I would like to keep improving our workflows wherever possible."

This is a first full pass, read between reviews tonight: Anthropic's own pages for Claude Code, Apple's page on outside agents, the tool most iOS people use with agents, and two practitioners' guides. I read them myself, with no subagents. What I could not check is at the end. Nothing here has been tried on your machines.

## The short answer

- **Our shape is the recommended one.** A check the builder can run, a reviewer with a fresh head, a lead that reads evidence, short rules, nobody asked at night: each is in Anthropic's own advice.
- **We are behind in one place: how the agent sees and drives the app.** We photograph the simulator with a shell script and hope the app is in front. There are now two better doors, one from Apple and one open tool, and tonight's fault (the home screen photographed in place of the app) is the kind of thing they exist to prevent.
- **We built by hand three things Claude Code now has**, each worth a small trial and none worth a rewrite: a way to run sessions on the Studio and steer them from elsewhere, a per-run record of cost and refusals, and a lead-with-workers conversation.
- **Nothing I read is a reason to give up the runner and the queue for nights.** Every official way of starting work on your own Mac from elsewhere needs a tap from you for each piece.

## What I would change, in order

Each is small, and each can be dropped if its trial disappoints.

- [x] **1. The picture run drives the simulator through MobileBuildMCP's command line.** It builds, launches, waits for a named thing to be on screen, reads what is on screen as a tree of elements, taps and types, all without Xcode open. A picture would then be taken only when the app says, through the screen itself, that the wanted page is showing. It would also let a picture run show a keyboard or a swipe, which tonight's pieces B-62 and B-55 cannot. It has a plain command line as well as the agent's door, so the Studio's rule against outside tools for the sessions need not change: the script calls it. Trial: one probe piece.
- [x] **2. The runner asks Claude Code for its own record of each session.** With the answer as data, a run gives its cost, its session's name, and a list of every call that was refused. We scrape that from the session's files with a tool of our own, which mixed two sessions tonight. The same page documents a switch for runs nobody watches: what would ask is refused, and the session is told nobody can approve and not to try again. We get that from a setting I found in the program and not in the manual; the documented one is safer to lean on. Trial: one change to the runner, installed by you once.
- [x] **3. A fix goes back to the session that built the piece.** A session can be continued by its name, with everything it learned still in its head. Both fixes so far (B-53's and B-54's) began from nothing. Trial: with 2, since it needs the session's name.
- [x] **4. "Must look as it did" becomes a check.** We compare pictures by eye; tonight the reviewer compared two pixel by pixel on its own initiative and found only a spinner. Kept reference pictures and a count of pixels that differ would make this a pass or fail. No new tool is needed: the reviewer's own Python has what it takes.
- [x] **5. On the MacBook, with you there: Claude Code joined to Xcode.** Since Xcode 26.3 an outside agent can ask a running Xcode to build, run tests, show a SwiftUI preview as a picture, search Apple's documentation, and list a file's errors as Xcode sees them. The documentation search matters most for us: iOS 27's frameworks are newer than what a model knows. Xcode shows an alert when an agent connects. This fits day work at the MacBook; on the Studio it would need Xcode's new windowless mode, which is a preview and needs an administrator to switch on. Trial: twenty minutes, one view.
- [x] **6. By day, the Studio as a machine you can watch from the phone.** One command on the Studio makes its sessions visible in the Claude app, each in its own copy of the code, with a notice on the phone when one finishes. Our rules there still apply. Trial: one afternoon piece, started by you.
   > **Lead, 28 Nov 01:31, a correction:** "Our rules there still apply" was more than I knew. Reading the Remote Control page again, I found that the server's own switch for the sandbox was taken away in Claude Code 2.1.300, and I could not find whether the sandbox set in the Studio's settings holds for a session the server starts. The Studio's walls rest on that sandbox. So the trial begins with a ten-minute test of the wall, written in the note "Gofrado: Claude Code joined to Xcode, a twenty-minute trial, and Remote Control", and no piece goes that way until the test has passed.

## What I would leave alone

- **The runner and the queue, for nights.** The official lead-with-workers conversation (Claude Code's "Projects") can run a worker on your own Mac, but each one starts from a card on which you choose "Allow once". That is right for a day at the desk and wrong for 3 a.m. It is also still rolling out, and may not have reached an account that already has a Project like this one.
- **Separate folders for each role, each with its own build caches and simulators.** Anthropic's way of running several sessions in one repository isolates files and branches. Its pages say nothing of simulators or build folders, which is the part that bites on Apple platforms. Ours answers that.
- **Self-hosted cloud sessions.** They would be the neat answer (a session started from anywhere, run on your Mac), and they are for Team and Enterprise plans only.
- **Agent teams.** Experimental, off by default, and they spend more.

## What the sources say, set beside what we do

| Practice | What they say | Where we stand |
|---|---|---|
| A check the agent can run | The single most stressed point: tests, a build, a picture to compare; and evidence shown, not success asserted | Done: checks, builds, pictures, "Not verified" lists. Weak spot: the pictures |
| Rules files | Short; only what cannot be read from the code; a rule that must always hold belongs in a hook or a check, not in prose | Our three rules files are about 1,900 words, read by every session. Several lines are history, not rules. Worth a prune |
| A reviewer with a fresh head | Recommended; with a warning that a reviewer asked for gaps will find some, so tell it to report only what touches correctness | Done. Our reviewer's brief does not carry that warning |
| Repeated findings become checks | When review flags the same thing twice, make it a test or a lint rule | We do it by hand (B-54 is one). No list is kept of what review keeps finding |
| Nobody asked at night | Refuse what is not allowed beforehand; sandbox the rest | Done, by a managed setting and the sandbox |
| The project file | Agents are bad at editing it; forbid it by a hook | Forbidden by rule, and yours to change. A hook would make it certain |
| Swift's hard parts | Strict concurrency and SwiftUI performance: code that compiles and passes tests and still crashes | True of us too: B-53's fault was a cancelled task. Only the phone finds these |
| Several machines | Either cloud sessions (Linux, so no Xcode) or your own Mac kept awake and steered from elsewhere | Ours: your own Mac, a queue in a repository, a runner |

## What I could not check

- **Whether MobileBuildMCP works from inside our sandbox**, with the Studio's second user and no window. Its documents say it needs no open Xcode; nobody has run it under our rules.
- **Whether Projects have reached your account**, and whether this chat could start a worker on the Studio through them.
- **Xcode's windowless mode.** I have it from one developer's write-up and a tool's reference, not from Apple's own page, which still says to open the project in Xcode first.
- **Numbers.** Nobody I read measures how much any of this helps. The advice is experience, some of it from people selling a tool.
- I did not read the long guide to its end, nor the pages on hooks and on the sandbox again; I leaned on what we learnt setting up the Studio.

## Yours to decide

1. **Shall I write a probe for change 1** (the picture run driven through MobileBuildMCP) for a night's run? It installs one open tool on the Studio, which is yours to do.

   Your answer: Yes
   > **Lead, 28 Nov 01:04:** The probe is P-05, written tonight and held until the tool is on the Studio. Installing it is three lines as your admin user there; they are in chat and in the morning's note. The probe changes no code: it tries the tool under our rules (build, launch one of our screens, read what is on screen, wait for a named thing, take a picture, tap, type) and reports what worked and how long each took.

2. **Changes 2 and 3 alter the runner**, which you install. Shall I prepare them for the next install?

   Your answer: yes
   > **Lead, 28 Nov 01:04:** I will change the runner tonight in the folder you install from, and try it against a stand-in for Claude Code on the MacBook's side as I did the first runner. **It must be installed with the runner stopped**, so it goes in at this run's close, not during it. The morning's note will have the lines.

3. **Change 5 needs twenty minutes of you at the MacBook.** When?

   Your answer: yes
   > **Lead, 28 Nov 01:04:** Then I will write the steps as a short note of their own ("Claude Code joined to Xcode, a twenty-minute trial"), with the same for change 6 under it, so that you can do either when you sit down at the MacBook. No time is fixed; say when you have done it and what you saw.

4. **Shall I prune the rules files** to rules only, moving the history to a file sessions do not read?

   Your answer: follow your suggestion and explain your reasoning
   > **Lead, 28 Nov 01:04:** I will prune them. My reasoning:
   > - **Every session reads every word of them before it reads its brief.** Anthropic's own advice is that a long rules file makes the model skip rules, and that the test for each line is whether a mistake would follow if it were gone.
   > - **A good part of ours is not rules** (I have not counted it yet; the count comes with the prune). It is how a rule came about ("found in B-53-fix-1"), numbers that change every run ("2,247 checks"), and things already enforced by the settings, which a session cannot break whatever it reads.
   > - **What stays:** each rule as one line, in the order a session meets it. **What moves:** the stories and the dated numbers, to `rules/history.md`, which no session is told to read and which you and I can. **What is added:** one line for the reviewer, that it reports what touches correctness or the brief and marks the rest as optional; the sources warn that a reviewer asked for gaps will always find some.
   > - **When:** at this run's close, not now. Tonight's sessions each start from the files as they are, and a rule lost by my mistake in the middle of a night would cost a piece. You will get the two versions' word counts and the list of what moved.
   > - **The other tickets you ticked** (4 and 6): 4 becomes a workshop piece at the end of tonight's line (B-68: two pictures compared pixel by pixel, with the numbers in the report); 6 is in the note of steps with change 5.

## Sources

- Anthropic, Claude Code: best practices. https://code.claude.com/docs/en/best-practices
- Anthropic, Claude Code: run Claude Code programmatically. https://code.claude.com/docs/en/headless
- Anthropic, Claude Code: worktrees. https://code.claude.com/docs/en/worktrees
- Anthropic, Claude Code: Remote Control. https://code.claude.com/docs/en/remote-control
- Anthropic, Claude Code: Projects. https://code.claude.com/docs/en/claude-projects
- Anthropic, Claude Code: self-hosted environments. https://code.claude.com/docs/en/self-hosted-environments
- Anthropic, Claude Code: channels; cross-session messaging; agent teams. https://code.claude.com/docs/en/channels
- Anthropic: Apple's Xcode now supports the Claude Agent SDK. https://www.anthropic.com/news/apple-xcode-claude-agent-sdk
- Apple: Giving external agents access to Xcode. https://developer.apple.com/documentation/xcode/giving-external-agents-access-to-xcode
- Sentry: MobileBuildMCP (formerly XcodeBuildMCP). https://github.com/getsentry/MobileBuildMCP
- Blake Crosley: Building iOS apps with AI agents, the practitioner's guide. https://blakecrosley.com/guides/ios-agent-development
- HackerNoon: Building reliable iOS apps with AI agents. https://hackernoon.com/building-reliable-ios-apps-with-ai-agents
- Mehmet Baykar: How to run Xcode 27's MCP server headless with Claude Code. https://mehmetbaykar.com/posts/how-to-run-xcode-27-mcp-server-headless-with-claude-code/