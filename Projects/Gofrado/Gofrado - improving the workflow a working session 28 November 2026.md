# Gofrado: improving the workflow, a working session (28 November 2026)
#gofrado/workshop

**The chat that reads this note is the lead's: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw**

From the lead, 28 November 2026, 15:19, at your word (15:16): "I would like us to spend some time improving our workflow in our current set-up." No run is open, the runner is stopped, and nothing is queued.

## Where the six changes stand

These are the six you ticked in "Gofrado: building Apple apps with Claude Code on several machines".

| Change | State | What is left |
|---|---|---|
| 1. Pictures driven through MobileBuildMCP | Probed (P-05, 16:57 to 17:32). It runs under our rules and reads every screen as a list of what is on it. On the Duo's cover screen it can neither take a picture nor touch: the Duo's simulator has two displays and the tool names none | Its reading taken as a second witness that a picture is of our app and the right page: a later piece. The pictures stay our own |
| 2. The runner asks Claude Code for each session's own record | Shown today: each session's turns, cost and refusals reach me | Nothing |
| 3. A fix goes back to the session that built the piece | Shown today (P-09's fix went on in its builder's session and finished) | Nothing |
| 4. "Looks as it did" as a check | Half done. The comparing tool is built (B-68, B-61), but two picture runs of the same code do not yet give the same pictures | A picture run made still |
| 5. Claude Code joined to Xcode, on the MacBook | Tried by you today. It joins, asks once, builds (20.3 s against 13.4 s for `build.sh`), and draws a preview | Nothing. Not taken up for now; my replies are in that note |
| 6. The Studio watched from the phone | The wall held on all three (your test today) | A first piece done that way, when you like |

## The session, in the order I suggest

**With you. About an hour in all, and each stands alone.**

- [x] **A. The test of the wall for Remote Control.** Ten minutes at the Studio, as `celebrimbor`. It needs the runner stopped, which it is now. The steps are the last part of "Gofrado: Claude Code joined to Xcode, a twenty-minute trial, and Remote Control"
- [x] **B. MobileBuildMCP onto the Studio.** Five minutes, as yourself there: `cd ~ && brew tap getsentry/xcodebuildmcp && brew install mobilebuildmcp`, then `cd ~ && mobilebuildmcp --help`
```
(base) % cd ~ && brew tap getsentry/xcodebuildmcp && brew install mobilebuildmcp

==> Downloading Homebrew API data
✔︎ JSON API packages.arm64_golden_gate.jws.json      Downloaded   17.1MB/ 17.1MB
Error: Refusing to load formula getsentry/xcodebuildmcp/mobilebuildmcp from untrusted tap getsentry/xcodebuildmcp.
Run `brew trust --formula getsentry/xcodebuildmcp/mobilebuildmcp` or `brew trust getsentry/xcodebuildmcp` to trust it.
(base) [1] % brew trust --formula getsentry/xcodebuildmcp/mobilebuildmcp` or `brew trust getsentry/xcodebuildmcp
zsh: command not found: or
Already trusted formula: getsentry/xcodebuildmcp/mobilebuildmcpbrew
Usage: brew trust [options] [target ...]

Trust non-official tap formulae, casks or commands so Homebrew may load them.
Trusted entries are stored in ${XDG_CONFIG_HOME}/homebrew/trust.json if
$XDG_CONFIG_HOME is set or ~/.homebrew/trust.json otherwise.

      --tap, --taps                Trust the named tap.
      --formula, --formulae        Trust the named formula.
      --cask, --casks              Trust the named cask.
      --command, --commands        Trust the named external command.
      --json                       Print trusted entries as JSON. A version
                                   number is required. The only accepted value
                                   for version is v1.
  -d, --debug                      Display any debugging information.
  -q, --quiet                      Make some output more quiet.
  -v, --verbose                    Make some output more verbose.
  -h, --help                       Show this message.

Error: Invalid usage: Formulae must be fully-qualified as <user>/<tap>/<name>.
(base) [1] %
```
> **The lead (16:03):** Since June, Homebrew will not load anything from a tap outside its own until you say you trust it. Its hint held two commands joined by the word "or", and the whole line went in, so the shell ran something else: it asked to trust a formula named `…/mobilebuildmcpbrew`, which does not exist, and never trusted the real one. Nothing is installed and nothing is harmed. Trust the one formula, which is narrower than trusting the whole tap, then install it by its full name:
> - [ ] `cd ~ && brew trust --formula getsentry/xcodebuildmcp/mobilebuildmcp`
> - [ ] `cd ~ && brew install getsentry/xcodebuildmcp/mobilebuildmcp`
> - [ ] `cd ~ && mobilebuildmcp --help`
> - [ ] `cd ~ && brew trust --json=v1` and paste what it prints: it lists what is trusted, and shows whether the misspelt name was kept
> - If it was kept, `cd ~ && brew untrust --formula getsentry/xcodebuildmcp/mobilebuildmcpbrew` takes it out. It trusts nothing that exists, so leaving it does no harm either
>
> How sure I am: the first command is Homebrew's own hint, word for word, and `--json=v1` is in the usage text you pasted. `brew untrust` I have only read about, in write-ups of Homebrew 6.
> **The lead (16:28):** Done by you: `mobilebuildmcp --help` answers, with its groups for the simulator and for driving the screen. The trust list holds the real formula and the misspelt one; the misspelt one matches nothing and can stay. P-05 is queued after P-09. It tries the tool's command line only, started as a word of the picture run, because the Studio's settings refuse every MCP tool. Two things I told it to watch: outside the sandbox the network is open, so the tool's reporting to its maker is switched off first; and the tool has a daemon, which must not be left running.

- [x] **C. The runner's first real start, with probes only.** About fifteen minutes, mostly waiting. You start it (`cd ~ && caffeinate -is /usr/local/gofrado/run`, as `celebrimbor`) and tell me the line that begins "this Claude Code:". I queue a probe that changes nothing: a session that does next to nothing, to see the record the runner now gives me; a "fix" to it, to see a session gone on with; and a fetch of Anki's manual, by the session and by an agent it starts. And P-05, if B is done. It is a run in our rules' sense, so it needs your word and its hours
> **The lead (16:03):** The probe is written and held: P-08 (the settings' fingerprint, a fetch of Anki's manual by the session and by an agent it starts, and a word the session keeps to itself) and P-08-fix-1 (asks for that word, which only the same session can give). After them P-05, if B is done, and B-70, if you say yes to question 5. To open it I need your word and the hours, for example "run 10, until 19:00", and then the line the runner prints that begins "this Claude Code:".
> **The lead (16:24): done, and it became run 10** (your word at 16:10, until 23:00; started by you with the day's limit at 80, because 38 sessions were already started today). What the two probes showed:
> - The runner now gives each session's own record. P-08: 150 seconds, 15 turns, $0.41 at API prices by Claude Code's own count, 2 calls refused (the two the probe asked for)
> - Anki's manual is fetched, two pages, each through an agent. A session has no fetch of its own: it starts an agent that holds the tool. So the new rule serves agents, which was the open question
> - A fix does go on in its builder's session: P-08-fix-1 began there. It then ended with an error, and the fault was my probe's: I had told the first session to think of a word and write it nowhere, and the fix asked for it. The API will not hand over what a model only thought, and ended the session. P-09 and its fix ask the same of a number a command printed; they run after R-18's reviewer
> - Claude Code on the Studio is 2.1.332
- [x] **D. Claude Code joined to Xcode.** Done by you by 15:36. My replies are under your answers in that note. Two things there are for you: Xcode's destination was left on the iPhone 17 simulator, and the project says 1.0 (1) again

**Mine alone, while you do those or after.**

- [x] The probe for C, written and held (P-08 and P-08-fix-1, at 16:01)
- [ ] The briefs for the workshop's own pieces of the next run: a picture run made still; the list of calls reading what agents did; each screen's time to ready on the pictures' page
- [ ] The next run's pieces from your comments (section 7 of the release note), written and held

## What last night says we should change

Each has my suggestion. A word under "Your answer" is enough.

1. **Two builders at once.** The runner starts one session at a time. Last night the sessions ran for 468 of the 584 minutes between the first start and the last end. Of the rest, measured from the runner's own log: 30 minutes were the runner's pause of about 72 seconds between one session and the next that was already queued (24 times), and 79 minutes were the Studio waiting for a review or a release of mine, your two restarts among them. And for most of the night the app's pieces and the service's pieces did not depend on one another. A second builder's room would let one of each be built together. It needs two more clones on the Studio, made by you (about ten minutes); a change to the runner, mine, and so one more install; and the trial B-50 left open, two picture runs at the same moment. My suggestion: yes, once C has shown the new runner sound.

   Your answer: yes

   > **The lead (16:24):** Then it is built after this run, since the runner is not installed during one. From me: the runner changed to start one session in each builder's room at a time, and the steps for the second room (two clones and its own Python, about ten minutes at the Studio). I write both tonight; you install when run 10 has ended.

2. **Movement seen before it reaches you.** Four of last night's pieces were judged from stills: the lights merging, the sentences rising. A word for the picture script that records a few seconds of the simulator would let the reviewer and me watch a change move before you do. It has to run outside the sandbox, as the builds do, so it is one more line in the settings and one more install. My suggestion: yes, and the same install as question 1.

   Your answer: yes

   > **The lead (16:24):** A piece of this run or the next. I was wrong about the install: made as a word of the picture run (`build.sh screens ...`), a recording falls under a line the settings already have, so it needs none.

3. **Screenshots from your phone to me.** Your screenshot of the buttons reached the other chat and not me, and I wrote the next piece from its reading. If a picture of a fault is dropped into the lead's chat, I can measure from it. A screenshot of a sitting shows a real card of yours, and our rule is that those stay on your phone. So either crop to the fault or cover the card's words before you send it, or tell me that whole screenshots are fine in this chat: I would then describe only the fault and repeat none of the card. My suggestion: crop or cover.

   Your answer: I don’t mind particularly in this case. I will send the screenshot now. 

   > **The lead (16:24):** It reached me, and I repeat nothing of the card. Measured on it (466 by 678 points, three pixels to a point): Again's top is at 160, as built. The ring's four dots end at 160 exactly, and the ring's dark disc covers the top of Again down to 167.3 points at its middle, so 7.3 points of the button. The simulator draws no such disc and ends its ring at 151, which is why the pictures never showed it. R-18 (building now) puts the column at 184, which leaves 16.7 points clear on your phone. The piece after it (B-71) moves the highest place "Higher" can reach from 156 to 168, so that the column cannot be moved back under the disc. I take this as a yes for this screenshot only; for the next one the rule stands: crop or cover, unless you say again.

4. **Release notes in two.** Today's note is long, and nearly half of it is the workshop's own. I would split each release into "your steps" (the merges, Must try, Try later, what is yours to decide) and "the workshop" (read when you like). Each carries the lead's chat at its top, as this note does, so that answers reach the right chat.

   Your answer: Sounds good to me.

   > **The lead (16:24):** From run 10's release on.

5. **The version and the build, at each release.** **Changed at 16:03, at your word of 15:52** ("If you can set something up to automate the version/build numbers that would be great"). It can be automated, with nothing for you to do at a release.

   - The two numbers move out of the project file into a small file in the repository, `Config/Version.xcconfig`, which Xcode reads. It is Xcode's own way of taking settings from a file
   - Each release's version piece writes that file when it writes the service's version, so the app and the Mac always name the same release. Your merge brings it to the MacBook, and Xcode shows it without your typing
   - The Build follows from the Version and is never chosen: 0.43.0 gives 4300, 0.43.1 gives 4301, 0.44.0 gives 4400. A later release always has the higher build
   - Two checks keep it true. One fails if the project file ever carries numbers of its own again, which typing in Xcode's General tab would do. The other reads the numbers out of every app the Studio builds and fails the build if they are not the file's
   - The piece is written and held: B-70

   **It needs one yes from you.** Linking the file is one change to the project file: its two configurations are pointed at the file, and the target's own two lines come out. Nothing else. Our rule is that no session touches the project file. I suggest an exception for this piece alone, because the Studio can build the result and prove it before it reaches you, and the reviewer and I read that diff line by line. The other way is that you make the change in Xcode from steps of mine, which nobody could check before you ran them.

   **What I have not seen work:** how Xcode 27.2's new project file names such a file. I have read it in one write-up. The builder finds out on the Studio, and the build proves it or fails.

   **Meanwhile** the project says 1.0 (1) again: the last step of the Xcode trial put the project file back, and your 0.43.0 with it (my miss, see that note). Leave it. After B-70 it says 0.43.0 (4300) by itself.

   Your answer: as suggested. 

   > **The lead (16:24):** Thank you. Your words are written into B-70's brief as the exception, and the piece is queued at the end of the app's chain (after B-73), with a reviewer.

## Not for you to decide, but for you to know

- **The runner's own pause goes.** When a session ends it waits a minute before it looks at the queue again: half an hour a night for nothing. It should look at once. A small change of mine, in with the next install
- **I wait by the clock.** In a run I am woken every seven to twelve minutes to look whether a session has ended. It worked all night, but an idle Studio is waiting for me in between. Question 1 makes this matter less. I know of no better way that I have seen work; I will look for one and tell you what I find
- **Stamps.** Several times last night I wrote a time before reading the clock, and corrected each. I now read the clock in the same step that writes the time
