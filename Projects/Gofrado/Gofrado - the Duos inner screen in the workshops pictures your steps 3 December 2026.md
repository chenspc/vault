# Gofrado: the Duo's inner screen in the workshop's pictures; your steps (3 December 2026)
#gofrado/workshop

From the lead (Claude Fable 5.2), 3 December 2026, 23:53. The lead's chat: https://claude.ai/code/session_01AyWSDbMdy611Yg3YsR3utc

At your answer 130 in [[Gofrado - questions for you 30 November 2026|Gofrado: questions for you (30 November 2026)]]: "(a) pick the best one and let's do it now". Listed in [[Gofrado - all the notes|Gofrado: all the notes]].

**In short:** one install on the Studio, with the runner stopped once. About five minutes of yours. Then a probe piece tries the picture run on the Duo simulator's inner screen. Nothing in the picture run uses the tool until that probe has reported and a piece is merged; until then "opened" stays the iPad stand-in, and I say so on every picture.

## The tool I picked, and what I read

- **duo-hinge**, one file of Objective-C, 146 lines, from `github.com/tosbaha/duo-fold-control` by Mustafa Dur (the commit of 10 October 2026), under the MIT licence. Its notice travels with it
- **I read all of it.** It finds a booted simulator through Apple's own simulator framework, opens the simulator's service for input from a developer's tool, sends one message (the hinge's angle, as the buttons in Xcode's Device Hub send it), waits for the answer, and ends
- **What it does not do:** it opens no file but Apple's framework, starts no other program, uses no network, and keeps nothing. I searched it for every such call as well as reading it
- **Why this one:** the other two I found (duoctl, hinge) are three to five times the code and also tap and turn the simulator, which our picture run already does with Apple's own test tools. I did not read those two whole
- **Its weakness:** it leans on interfaces Apple has not published. Any new Xcode may break it. Its author tried Xcode 27.1; the Studio has 27.2, and nobody has tried it there
- **How it is installed:** the install script builds it from the source on the Studio with Apple's compiler, and only if the source is, byte for byte, the file I read. Nothing is downloaded on the Studio

## What changes, and what does not

- **A new file on the Studio:** `/usr/local/gofrado/duo-hinge`, owned by the administrator, beside the runner
- **The standing rules** (`CLAUDE.md`), two changes: a picture run may open the Duo simulator's inner screen with the tool, by a word that a brief names; and no session calls the tool by a command of its own
- **Not changed:** the settings (`192367aa`), the runner, the push and the fetch
- The record is the last entry of `README.md` in `duo-team/claude-code/` on your MacBook. The files as they were are in its `_to_delete/`

## Your steps

**1. The install (your own user on the Studio)**

- [x] On the Studio, in the runner's window: Ctrl-C. No run is open, so no session is under way
- [x] On the MacBook:
  ```
  cd ~ && scp -r ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-team/claude-code STUDIO:claude-code-1203
  ```
  STUDIO is what you type after `ssh` for your own user there
- [x] On the Studio, as yourself:
  ```
  cd ~/claude-code-1203 && sudo sh install-as-admin.sh
  ```
  It ends with four lines. They should read as below. Tell me if any differs
  - the settings: `192367aa`
  - the standing rules: `39714805`
  - the runner, the push and the fetch: `4f7338e8 4c25e193 32e7d25e`
  - the fold tool: `d41d045c`
- [x] If the last line says "NOT installed", paste me that line and the lines under it. Everything else is installed all the same
- [x] A look that it runs, still as yourself:
  ```
  cd ~ && /usr/local/gofrado/duo-hinge; echo "exit $?"
  ```
  Right: a line beginning "usage: duo-hinge" and then "exit 2". It does nothing else without an angle

**2. The runner again (as `celebrimbor`, in the runner's window)**

- [x] Start it:
  ```
  cd ~ && GOFRADO_RUN_AT_ONCE=3 GOFRADO_RUN_A_DAY=100 caffeinate -is /usr/local/gofrado/run
  ```
  `STOP` is in `runs`, so it starts nothing until you open a run
- [x] Tell me "tool installed", and until when a run may go. Its first two lines are the probes: P-14 (the Studio builds with GRDB) and P-15 (the picture run on the Duo's inner screen)

> [!NOTE] Claude
> **The lead, 4 December, 00:28:** installed, by the lines you pasted in the chat at 00:23. All four read as they should: the settings `192367aa`, the standing rules `39714805`, the runner, the push and the fetch `4f7338e8 4c25e193 32e7d25e`, the fold tool `d41d045c`. The look gave the usage line and "exit 2". Run 19 is open until 08:00 at your word; P-14 started at 00:23 and P-15 follows it. The runner now runs in tmux, reached from your MacBook.

## What the probe finds out (P-15)

- [ ] Whether the tool works on the Studio with Xcode 27.2, and how long an opening takes
- [ ] The five tabs on the Duo's inner screen, upright and on its side, beside the same ten on the iPad, with a table of what differs: where the tabs stand, how many bars a page has, where titles and the cog stand
- [ ] Whether Apple's test tools can tap on the inner screen
- [ ] Whether the cover screen is as it was afterwards

Then, if it works: a piece that makes the Duo's inner screen the rule for everything the workshop calls "opened". And the titles piece from your answer 129 is built on what the probe shows, not blind.

## Not verified

- That the compiler builds the tool under `sudo` on the Studio
- That the tool works with Xcode 27.2
- Which display number the inner screen has for the simulator's screenshot there
- Whether a turn of the simulator works with the phone opened