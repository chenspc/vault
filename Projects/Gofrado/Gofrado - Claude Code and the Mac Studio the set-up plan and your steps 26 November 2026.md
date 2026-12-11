# Gofrado: Claude Code and the Mac Studio, the set-up (plan and your steps, 26 November 2026)
#gofrado/workshop

Written by the lead, 26 November 2026, 16:21, at your words of 16:03 ("Since ClaudeCode is possible. We need to prioritise it"), 16:09 (the Mac Studio, "Revise your plan if necessary") and 16:10 (Claude Code is installed already). **A plan and a checklist. I have set nothing up: I cannot run anything on either Mac outside the four folders this chat sees.** What I say of Claude Code is from its documentation as read today (links at the foot); what I say of our own work is from this run.

## In short

- **The Mac Studio becomes the workshop. The MacBook stays the home.** Builders run on the Studio as Claude Code sessions, each in its own copy of the code. The MacBook keeps what is yours: the real service, your key, the language folder, Anki, finance, and the builds for your phone.
- **The Studio holds none of that, so nothing there needs walling off.** Our tests already use stand-ins for Anki, Bear, the knowledge base, Claude and the network, so a builder needs none of your data.
- **Git becomes the road between the two Macs.** Neither repo has a remote today (I looked: none in either). That is the one real change of habit.
- **You can do part A tonight, while the run goes on.** It touches nothing the run uses.

## Decisions, each with my suggestion

1. **A clean workshop: a macOS user of its own on the Studio, not signed in to iCloud, with no password manager and no finance, language or Anki folders?**
   > My suggestion: yes. An agent that cannot see a thing cannot leak or break it, and this is stronger than any rule I could write for the MacBook.

   Your answer: I’m not against this. But what would be the steps to do this and how much I should delete from the machine. How to backup? Or is it not necessary as long as iCloud is sign out. I do have other password managers. They can be logged out too – they would require unlock anyway.

   > **Lead, 26 November, 19:20:** Nothing is deleted and nothing needs a backup. A new macOS user sits beside yours and starts signed in to nothing: no iCloud, no password manager, no Dropbox. So there is nothing to sign out of, and your own user on the Studio stays exactly as it is. Signing your own user out of iCloud would be the disruptive way and is not needed. What keeps the two apart is macOS's own permissions, with three things to see to: the new user is a **Standard** one; your home folder is closed to other users with one command (its top is open to them by default); and `/Users/Shared` and external disks are readable by everyone. The steps are in the new note, part A.

2. **Where the code's remote lives.** (a) Two private repositories with a host such as GitHub. (b) Bare repositories on the Studio itself, reached from the MacBook over your own network.
   > My suggestion: (a). It is the common road, it would let me read a branch and its changes directly from this chat, and it is where TestFlight builds would start later. It puts the code (never your data, never a secret: none is in either repo) with a third party, and the project file with your team's identifier in it. (b) keeps everything at home and costs me that direct reading.

   Your answer: Ok. But should I make a GitHub account for Gofrado now? I have a gofrado Gmail already

   > **Lead, 26 November, 19:20:** No new account. You have a GitHub account already (the one with your vocabulary kit), and GitHub's terms allow a person one free account. The usual home for a project is an **organisation** owned by that account: free, with private repositories, and it can carry the name `gofrado` and the Gofrado Gmail as its contact. Two things follow that are yours to choose, both in the new note: which history goes there (your address is in every commit today), and how hard the wall round `main` is (the free plan cannot protect a branch of a private repository).

3. **May a builder commit, on branches of its own and never on main?**
   > My suggestion: yes. Without it there is no road. You still merge to main yourself at each release, after the phone.

   Your answer: yes

   > **Lead, 26 November, 19:20:** Done so: branches named `piece/<ID>`. A session's only road to GitHub is a small tool that refuses `main` and that it cannot change.

4. **Who reviews.** Today I run every check myself from the MacBook's sandbox.
   > My suggestion: a second session on the Studio, which has not seen the building, runs the checks there (tests, builds, the simulator's pictures) and writes them up; I read its report, the changes and the pictures, and pass or send back. It also takes the mechanical half of the review off Fable, whose weekly share your table on the board put at 100% this morning.

   Your answer: Ok. Go with your suggestion

   > **Lead, 26 November, 19:20:** Written: the reviewer has clones of its own, runs every check and the pictures, changes no code and gives no verdict. Its rules are `team-repo/rules/reviewer.md`.

5. **Which model each builder runs on.**
   > My suggestion: Opus 5.5 as now for the first week, so that only one thing changes at a time. Then Sonnet 5.5 for small pieces, measured against it. This is your cost plan applied to ourselves.

   Your answer: Follow your suggestion

   > **Lead, 26 November, 19:20:** Opus 5.5 for the builder and the reviewer in the first week (`claude --model opus`; Claude Code's documentation gives `opus` as Opus 5.5 today).

6. **How many builders at once.**
   > My suggestion: one for the trial piece, then two. Only pieces that touch different files run side by side; I mark which may. All sessions draw on the same weekly allowance as this chat.

   Your answer: Follow your suggestion

   > **Lead, 26 November, 19:20:** One for the trial. Before two, one small piece is needed first: the build caches and the simulators' names are shared by every session of a user, so two builds at once would collide. I found that reading the scripts today.

## Your steps

**Parts A and B below are replaced (26 November, 19:20) by the note "Gofrado: the Mac Studio, your steps A to C, exact (26 November 2026)". Follow that one.** It also changes one thing in A: no Dropbox on the workshop user. Part C here, the trial, stands.

### A. On the Mac Studio, tonight if you like (about an hour, most of it Xcode downloading)

- [x] Create a new macOS user for the work (System Settings → Users & Groups). Do not sign it in to iCloud
- [x] In that user: install Xcode, the same version as on the MacBook (Xcode → About Xcode there; write the version here: )
- [x] Open Xcode once, accept its licence, and add the iOS simulator that the MacBook's pictures use: iOS 27.2, with the iPhone Duo device
- [x] Check Python is 3.10 or newer: `python3 --version`
- [x] Check Claude Code: `claude --version`. Install or update it if needed, and sign in with your Claude account, not with a Console key
- [x] Dropbox, if you install it there: sync **only** `_claude/exploration/duo-team` and `_claude/exploration/duo-reports` (selective sync). The briefs, the queue, the reports and the pictures then travel as they do today
- [x] Nothing else of yours on that user: no language folder, no Anki, no `~/.config/duo-service`

### B. After tonight's close, once 0.42.0 is committed (about twenty minutes; I write the exact commands then)

- [ ] Make the two remotes (decision 2) and push both repos from the MacBook
- [ ] Clone both on the Studio
- [ ] Put my three files in place there: the standing rules for a session (`CLAUDE.md`, from our handover's rules), the permission and sandbox settings (`.claude/settings.json`), and the builder's standing brief
- [ ] Make the service's Python environment and run its tests once, and one clean build and one picture run of the app: I compare the numbers with the MacBook's
- [ ] Start the first session and paste it one line, which I give you

### C. The trial

- [ ] One small piece built on the Studio, on a branch, checked by the reviewing session there, read by me
- [ ] The times set beside today's: taking a piece, building it, reviewing it
- [ ] You pull the branch on the MacBook, deploy, build to the phone and try, as for any release
- [ ] Then we decide whether the queue moves there, and with how many builders

## What changes in how we work, and what does not

- **Changes:** a piece is a branch. Builders and the reviewer work on the Studio with the real tools (no watcher file, no three-minute cap, no copying of pictures). Several pieces can be built at once. The baton becomes one for each piece, not one for the whole repo.
- **Does not change:** you alone deploy, merge to main, touch the phone, and change the project's settings, capabilities and signing. No session runs anything against your Anki or reads a secret; on the Studio there is none to read. Every piece still ends in a report, a review, and a release note with Must try and Try later.

## The settings I will write for the Studio (in outline)

- [ ] Deny rules for the few paths that must never be read or changed even there (any `.env`, anything under a `secrets` or `.ssh` folder). In Claude Code a deny rule wins over an allow from any other settings file
- [ ] The shell sandbox on. On a Mac it lets a command write only inside the working folder, and gives it no route to the network or to a service on the same machine unless a host is allowed. `xcodebuild` and the simulator will probably need to run outside it; I will name exactly those and nothing wider, and say what I found
- [ ] No session in the mode that skips all checks. The documentation keeps that mode for isolated machines, and a Mac with your Claude account signed in is not one

## What I do not know yet

- Whether this chat can be linked to the Studio as it is to the MacBook. If it can, I can review there directly. If not, decisions 2 and 4 carry the review.
- Whether our build scripts assume anything of the MacBook (a path, a simulator's name). Step B finds out.
- How much faster it is. My guess for a run like today's is about half the time with two builders. It is a guess until the trial.

## A second use for the Studio, later

With 64 GB it can host a model at home: the "models on your own machines" choice in the cost plan. And it could one day be the always-on home of the service itself, which would end "Your Mac cannot be reached" when the MacBook sleeps; that would put your data on it, the opposite of a clean workshop, so it is a separate decision.

## Sources

- [Configure permissions](https://code.claude.com/docs/en/permissions) (rules, their precedence, the modes)
- [Configure the sandboxed Bash tool](https://code.claude.com/docs/en/sandboxing) (what it restricts on macOS, what runs outside it)
- [Run parallel sessions with worktrees](https://code.claude.com/docs/en/worktrees)
- [Using Claude Code with your Pro or Max plan](https://support.claude.com/en/articles/11145838-using-claude-code-with-your-pro-or-max-plan) (the shared allowance; Ultra is not spelled out there)