# Gofrado: the test run did not start; what is ready, and a way to start runs without you (27 November 2026)
#gofrado/workshop

From the lead, 27 November 2026, 02:29, after your word of 02:20: "Do a test run using the new set up. I'm going to bed".

## In short

- **I could not start the test run.** A session on the Studio starts only when someone types there, and this chat can reach nothing outside itself. I should have said so before you went to bed: the set-up I gave you has no way for me to start a session, and that is a gap in my plan, not in your steps.
- **Everything else is ready.** The trial piece's brief is written and on GitHub. In the morning the run is two pastes of yours, below.
- **A way to close the gap is drafted and tried on stand-ins, not installed:** a small runner on the Studio that starts a session when I push one line to a repository it can only read. It needs your yes, and about ten minutes of yours.

## The trial piece: B-50, two roles can build at once

Small on purpose, and it is what two builders need. Today every session of a user shares three build folders and the picture runs' simulators, so two builds at once would collide. The piece makes each role build in a room of its own. Nothing changes on the MacBook. It also corrects one line of the service's README that still says `Duo/`. The brief is `briefs/B-50-two-roles-can-build-at-once.md` in `team`.

## To run it in the morning (two pastes)

- [ ] As `celebrimbor`, from a clean login:
  ```
  cd ~/Code/builder-1 && claude --model opus
  ```
  ```
  You are the builder. Your piece is B-50. First run /usr/local/gofrado/fetch, alone in its call. Then read team/rules/common.md, team/rules/builder.md and its brief in team/briefs/, and build it.
  ```
- [ ] When it says "reported", tell me, or go straight on to the reviewer in a new window:
  ```
  cd ~/Code/reviewer && claude --model opus
  ```
  ```
  You are the reviewer. The piece is B-50. First run /usr/local/gofrado/fetch, alone in its call. Then read team/rules/common.md, team/rules/reviewer.md and its brief in team/briefs/, and check it.
  ```
- [ ] When that says "checked", tell me. I read the report, the check, the diff and the sheet of pictures, and pass it or send it back. Then you merge the branch on the MacBook, with commands I give you

## A way to start runs without you: three questions

The runner is a loop you start once on the Studio and leave running. It watches one file in a fourth repository, `runs`. When I push a line there (`B-50 builder-1`, then `B-50 reviewer`), it starts that session, with the same first line you paste today. Its limits are its own, in a file no session can change: one session at a time, ninety minutes each, eight in a day, and a file named `STOP` in that repository halts it. No session can add a line: the Studio's key for `runs` reads only. The script and what I tried are in `duo-team/claude-code/proposed/`.

1. **May the lead start sessions on the Studio this way?** You would still open every run by your word, as with the queue; the runner only lets me act on it while you are away.
   > My suggestion: yes. It is what "do a test run, I'm going to bed" needs.

   Your answer (in chat, 27 November, 16:58): as suggested

2. **The limits: ninety minutes a session, eight sessions a day.**
   > My suggestion: these, to begin with. A piece is a builder's session and a reviewer's, so eight is four pieces, or fewer with fixes.

   Your answer (in chat, 27 November, 16:58): as suggested

3. **Where it runs: a Terminal window left open at the Studio's own screen, or a service that starts by itself at login.**
   > My suggestion: the Terminal window, for now. You can see it and stop it with Ctrl-C. It must be started at the Studio's screen and not over SSH, because Claude Code's sign-in is in the keychain, which SSH cannot open. The Studio must also be set not to sleep.

   Your answer (in chat, 27 November, 16:58): as suggested

## If you say yes, your steps (I write the exact commands then)

- [ ] On GitHub: one more empty private repository in `gofrado`, named `runs`, and add it to the repositories the Claude GitHub App may use
- [ ] As `celebrimbor`: a fourth key, added to `runs` as a deploy key **without** write access; then the clone
- [ ] As yourself on the Studio: copy the folder afresh and run the install script, which will then also install the runner
- [ ] As `celebrimbor`, at the Studio's screen: try one line first, `cd ~/Code/builder-1 && claude -p "Say which folder you are in, and stop." --model opus`, then start the runner

## What I do not know

- Whether `claude -p` behaves on the Studio as its documentation says under our settings. My trials used a script standing in for it. The one line above shows it
- Whether a session stopped at its ninety minutes leaves a build of its own running. In my trial the stand-in's own child process outlived it

## Also possible, and yours alone

Claude Code's Remote Control has a server mode: left running on the Studio, it lets **you** start a session there from the Claude app on your phone. It does not let me start one.

Your notes:
## The trial ran: B-50 passes (27 November, 11:20)

You pasted both lines yourself this morning, so the two lines above are done. The runner's three questions above are still open.

| | Start | End | Took |
|---|---|---|---|
| The builder | 10:48 | 11:00 | 12 min |
| The reviewer | 11:02 | 11:15 | 13 min |
| My review | 11:17 | 11:20 | 3 min |

**What the piece does.** Each clone on the Studio now builds into its own cache and makes pictures on its own simulators (`duo-build-builder-1`, `duo-build-reviewer`), so two roles can build at once. On the MacBook, where the folder is `~/Code/Duo`, nothing changes.

**What both sessions report, and agree on.** 1,416 tests pass and 1 is skipped. 2,214 checks pass, 43 of them the names checks (28 before). Both clean builds end with 0 errors and 0 warnings in 23 to 24 s. One picture.

**What I checked myself.** The diff (the same 100 changed lines the reviewer saved), the names checks run on the branch (43 pass), fourteen cases of my own on the new function, the picture, and that the commits carry the workshop's address. The whole of it is in `reviews/B-50.md` in the `team` repository.

**Not seen by anyone yet.** Two builds truly at once. That is the first step below, and it comes before the merge.

### Must try, then merge

- [ ] On the Studio as `celebrimbor`, in two Terminal windows, started within a few seconds of each other:
  - window 1: `cd ~/Code/builder-1 && sh app/Checks/build.sh ios clean`
  - window 2: `cd ~/Code/reviewer && sh app/Checks/build.sh ios clean`
- [ ] Each first line names its own room, and each ends with 0 errors and 0 warnings. If either does not, stop here and tell me what it printed
- [ ] On the MacBook, in the watcher's Terminal window: Ctrl+C
- [ ] `cd ~/Code/Duo && git fetch origin && git merge --ff-only origin/piece/B-50 && git push origin main`
- [ ] `cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git fetch origin && git merge --ff-only origin/piece/B-50 && git push origin main`
- [ ] `cd ~/Code/Duo && sh Checks/build.sh mac clean` (its first line names no room, and it ends with 0 errors and 0 warnings)
- [ ] `cd ~/Code/Duo && sh Checks/build.sh watch` (the watcher again)
- [ ] `cd ~/Code/Duo && git push origin --delete piece/B-50`
- [ ] `cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git push origin --delete piece/B-50`
- [ ] Tell me "merged". I run the 2,214 checks from the MacBook's folder and read the build's status

The service's change is one line of its README, so nothing needs deploying.

**Merged, and read by me at 11:36.** `main` is 4048b9c in the app and 23bdcc2 in the service, on the MacBook and on GitHub alike, and both `piece/B-50` branches are gone from GitHub. Run from the MacBook's folder: all 2,214 checks pass, the names checks 43. Your build for the Mac at 11:34: 0 errors, 0 warnings, into `duo-build`, with no room. Still to hear from you: did the two builds at once on the Studio both end with 0 errors?

> Your answer (in chat, 12:06): both with 0 errors 0 warnings.

**My reply.** Then the piece is proven. The rule on the Studio now reads: one build at a time in a role's own folder, and another role may build at the same moment (`rules/common.md` in `team`).

### Try later

- [ ] Two picture runs at once, on the Studio as `celebrimbor`, in two Terminal windows started within a few seconds of each other (about a minute and a half each alone):
  - window 1: `cd ~/Code/builder-1 && sh app/Checks/build.sh screens only=today sizes=folded`
  - window 2: `cd ~/Code/reviewer && sh app/Checks/build.sh screens only=today sizes=folded`
- [ ] Remove what the probes left on the Studio: `rm -rf ~/Library/Caches/duo-build ~/Library/Caches/duo-build-screens`, and the probes' simulator, the one with no room after its name: `xcrun simctl delete 6DA6DBAB-228A-42D3-B0E8-49936A9E9AC4`. If it answers "Invalid device", a character of the number was misread from the screenshot, and nothing was deleted; then `xcrun simctl delete "Duo screens folded"` should name it instead (I have not tried the name form)

### One question: the Yes/No prompts

**Which commands asked you Yes or No?** A session cannot see its own prompts, so neither report says. Two or three from memory are enough: the words after "Bash command", or the file a "Read" or "Write" named.

> Your answer (in chat, 12:06): I didn't note down which commands. I was hoping they were tracked by Claude

**My reply.** They were not, and that is a gap in what I set up. A session is never told that one of its calls stopped to ask, and I had put nothing in place to note it. What Claude Code does keep, on the Studio, is a record of every call each session made. A small tool, new in `team`, reads those records and writes the list where I can read it: commands and file names only, no file's contents, no replies. From it I work out which calls asked. On the Studio as `celebrimbor`:

- [ ] `cd ~/Code/builder-1 && /usr/local/gofrado/fetch && python3 team/tools/session-calls.py B-50` (it writes one file, `team/logs/B-50-calls.md`, and says how many calls it found; open the file first if you want to see what goes up)
- [ ] `cd ~/Code/builder-1 && git -C team add logs && git -C team commit -q -m "B-50: the calls its sessions made" && /usr/local/gofrado/push team main`
- [ ] Tell me "pushed"

From the next piece on nothing rests on memory, if you take the suggestion below: a session is refused instead of asking you, it is told of each refusal, and it lists them in its report.

**The simulators (your list of 12:09).** Three stand on the Studio: the probes' old one with no room, and one for each role, which is as it should be. The capital S I asked about came from copying out of a screenshot (your word, 12:13), so nothing is odd and the line I asked you to run is not needed.

**What I suggest once I know them.** Two changes to the Studio's settings, in one install:

- [ ] The commands that asked and are harmless go on the allowed list, written exactly
- [ ] Everything else is refused at once instead of asking you (the setting `permissions.denyInsteadOfPrompting`, in Claude Code since 2.1.319; the Studio has 2.1.332). A session is told of each refusal, and the rules will have it list them in its report, so from then on I see what was refused without you remembering

Auto mode is the other way to stop the prompts. It stays off until you say otherwise, and nothing has been tried in it on the Studio since the walls went up.

> Your choice (as suggested / keep the prompts / auto mode):
## Nobody is asked: the new settings, your steps, and how refusals are watched (27 November, 16:40)

**Your word (16:29).** "the principle I would like to follow is that we should let the builder do what's necessary. Let's do what you suggested, but we need to monitor and grant permission overtime actions that should have got a yes but was refused."

**What the list of calls showed.** B-50's builder made 43 calls and its reviewer 30. None was refused and none failed. Claude Code's own record holds a decision for every one of them, so the calls that asked you are in there; the first version of my tool only counted those decisions. The second version prints them.

**What changes on the Studio** (settings of fingerprint `0a021997`). Two changes, and everything else as it was:

- **A call that would have asked you is refused at once**, and the session is told. After several refusals in a row Claude Code ends the turn itself
- **Every shell command is allowed.** ==Corrected at 16:49:== I first wrote here that it was nearly so already. It was not. The list with its decisions (below) shows that every shell command asked you unless it only read a file or was one of the six named ones. The sandbox is the wall, as it was: a command writes only in the role's folder, reaches no host and cannot read `~/.ssh`. Outside the sandbox there are still only the commands there were before: the fetch, the push, the checks and the builds

Still refused, now without asking: a file read or written outside the role's folder, anything under `.git` or `.claude`, a web search, a page from a host that is not documentation, `sudo`, `git push`.

**How refusals are watched.**

- Each session lists what was refused in its report, under **Refused**, with what it needed it for
- As its last step each session runs the tool, which writes the list of the piece's calls with how each was decided
- I read both at every review and keep the record in `rules/permissions.md` in `team`: what runs unasked, each refusal, my reading of it, what was granted, and the settings by fingerprint
- When something should have been a yes, I write the rule and give you the install. Nothing is granted any other way: a session cannot change the settings, and neither can I

**What asked you in B-50** (from the list you pushed at 16:47, where each call now has its decision):

| | Calls | Asked you | Decided by the settings |
|---|---|---|---|
| The builder | 43 | 13 | 30 |
| The reviewer | 30 | 10 | 20 |

All 23 were shell commands of an ordinary kind: git inside the clones, chained with `;` or `&&` (9); an edit by `sed -i` (3); the tests in a subshell with a pipe (4); `ls ~/Library/Caches | grep` or `xcrun simctl list` chained with `date` (4); a script fed to Python (2); saving the diff (1). Each ran inside the sandbox, and each should have been a yes.

**Why I had it wrong.** The documentation's page on the sandbox says a command inside it is approved unasked by default. The program on the Studio says in its own text that the default is off, and the record agrees with the program. So the sandbox was on, as the probes showed, and its commands still asked. The rule that allows every shell command is therefore the whole of this change, not a tidying. `claude doctor` (your paste, 16:46) names no setting as dropped.

The probe now runs five of the kinds that asked, so its report shows whether they go through.

### Your steps

- [ ] On the Studio as `celebrimbor`, the list again, now with the decisions:
  `cd ~/Code/builder-1 && /usr/local/gofrado/fetch && python3 team/tools/session-calls.py B-50`
- [ ] `cd ~/Code/builder-1 && git -C team add logs && git -C team commit -q -m "B-50: the calls, with their decisions" && /usr/local/gofrado/push team main`
- [ ] From the MacBook, the folder afresh under a new name (`STUDIO` is what you type after `ssh` for your own user there):
  `scp -r ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-team/claude-code STUDIO:claude-code-1127`
- [ ] On the Studio as yourself: `cd ~/claude-code-1127 && sudo sh install-as-admin.sh`. It must end with the fingerprint `0a021997`
- [ ] As `celebrimbor`: `claude doctor`. If it names a setting as dropped or invalid, paste me that line and stop there
- [ ] The probe, about ten minutes, with nothing to answer: `cd ~/Code/builder-1 && claude --model opus`, then paste
  `You are the builder. Your piece is P-03. First run /usr/local/gofrado/fetch, alone in its call. Then read team/rules/common.md, team/rules/builder.md and team/briefs/P-03-nobody-is-asked.md, and do the probe.`
- [ ] If it stops and says "stopped by refusals", type `go on`. When it says "reported", tell me

**Not verified until the probe has run.** That the setting takes on the Studio: I found it in the program itself (Claude Code 2.1.332, the Studio's version), not in the official settings pages I could read. The words of a refusal. How many refusals in a row end a turn. The shape of a decision in the record.
## The probe P-03 passed (27 November, 16:53), and what is left before runs that go on without you

- [x] The settings `0a021997` are in force on the Studio
- [x] Nobody was asked: 32 calls in 2 minutes 16 seconds, none decided by a person
- [x] Every kind of command that asked you in B-50 ran
- [x] The four refusals came back at once, each saying it was refused and why, and the session went on. Four in a row, with a call that worked between each, did not end the turn
- [x] The sandbox still stands: `curl` to a host was stopped
- [x] The session ran the list of calls itself and pushed it with its report, so the watching needs nothing from you
- [ ] Not verified: a Write outside the role's folder. The builder would not try it, because the standing rules say never to change anything outside the folder. It was right; that step was my mistake

**Your question (16:52):** is starting each piece by hand only for the testing, and will we move to continuous runs like those with the builder chat?

**My reply.** Yes, only for the testing, and the testing is nearly done: with nobody asked, a session no longer needs you beside it. What is missing is a way to start a session on the Studio when you are not there. That is the runner, proposed at the top of this note and waiting for your three answers there. Once it is in, a run goes as the queue did:

- [ ] You open the run by your word: which pieces, until what hour
- [ ] I push a brief and one line to the queue. The Studio starts the builder by itself, and then the reviewer
- [ ] I am woken every few minutes to read `team`. I review each piece, then send the next one or a fix
- [ ] Pieces stack: each starts from the last that passed, so nothing is merged in between
- [ ] At the close you merge once on the MacBook, deploy and try on the phone, from one release note

Not yet proven: `claude -p` on the Studio under these settings (one line of yours shows it), the runner on the real Studio, and pieces stacked on one another. The limit of eight sessions a day in my suggestion is for a first run; a run like the seventh, eleven pieces, is about twenty-five sessions.
## The runner: your steps, exact (27 November, 17:02)

You said "as suggested" to the three questions at 16:58. The runner is ready in the folder `duo-team/claude-code` (`tools/run`), and the install script now installs it with the other files. The settings are unchanged (`0a021997`).

**What changed from the proposal.** A session it starts has the accept-edits mode named, as when you start one. And the runner tells me when a session starts and ends, by a line in `team/logs/runner.md`: I cannot see the Studio, so without that a silent Studio and a working one would look the same.

**Tried at 17:00** on scratch repositories with stand-ins: a builder then its reviewer, a session stopped at its limit, me out of reach, `STOP`, a brief not there yet, two bad lines refused, nothing started twice. **Not tried:** `claude -p` on the Studio itself, and the runner there. The steps below show both.

### On GitHub

- [ ] In the organisation `gofrado`: a new repository named `runs`, Private, with **Add a README file** ticked
- [ ] Let Claude use it, where you granted the other three: add `runs` to the repositories of the Claude GitHub App

### On the Studio, as `celebrimbor` (over SSH is fine)

- [ ] A key that only reads:
  ```
  ssh-keygen -q -t ed25519 -N "" -C "gofrado workshop runs, read only" -f ~/.ssh/gofrado_runs && printf 'Host gofrado-runs\n  HostName github.com\n  User git\n  IdentityFile ~/.ssh/gofrado_runs\n  IdentitiesOnly yes\n\n' >> ~/.ssh/config && cat ~/.ssh/gofrado_runs.pub
  ```
- [ ] On GitHub, in `runs`: Settings → Deploy keys → Add deploy key. Paste the line it printed, and leave **Allow write access unticked**
- [ ] `git clone git@gofrado-runs:gofrado/runs.git ~/Code/runs && ls ~/Code/runs` (it lists `README.md`)

### The install

- [ ] From the MacBook (`STUDIO` as before): `scp -r ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-team/claude-code STUDIO:claude-code-1127b`
- [ ] On the Studio as yourself: `cd ~/claude-code-1127b && sudo sh install-as-admin.sh`. It lists six files now, and the fingerprint is still `0a021997`

### A session with nobody typing, and the runner

- [ ] As `celebrimbor`: `cd ~/Code/builder-1 && claude -p "Run pwd and date, say what each printed, and stop." --model opus --permission-mode acceptEdits`. It should answer within about half a minute with the folder and the time. If it speaks of signing in instead, tell me what it says
- [ ] At the Studio's own screen (or by Screen Sharing), logged in as `celebrimbor`, in Terminal: `caffeinate -is /usr/local/gofrado/run`. It prints one line, "watching ... queue.txt every 60s; a session may take 5400s; at most 8 a day", and waits. Leave the window open; Ctrl-C stops it
- [ ] Tell me "running"

**Then, from me:** I attach `runs`, put the queue's file there, and write the briefs for a first short run: two small pieces, the second built on the first, so that it also shows pieces stacking. Nothing starts until you open the run by your word.

**To stop it at any time:** Ctrl-C in its window. From anywhere else, a file named `STOP` in `runs` (I can put it there, and so can you on GitHub) stops new sessions; one under way finishes.
