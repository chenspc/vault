# Gofrado: a second reviewer's room, and five sessions at once; your steps (4 December 2026)
#gofrado/workshop

From the lead (Claude Fable 5.2), 4 December 2026, 02:01. The lead's chat: https://claude.ai/code/session_01AyWSDbMdy611Yg3YsR3utc

At your questions of 4 December, 00:47 to 01:28, on a second reviewer. Listed in [[Gofrado - all the notes|Gofrado: all the notes]]. The run it is for: [[Gofrado - the run after run 19 towards no Mac of your own 4 December 2026|Gofrado: the run after run 19, towards no Mac of your own (4 December 2026)]].

> [!NOTE] Claude
> **The lead, 4 December, 22:15: run 19's line is done and no session is under way, so you can begin step 1 now** (your answer of 22:15: install it first). Step 2, the room, is already ticked. Left for you: step 1 (Ctrl-C, the copy, the install and its four lines) and step 3 (the runner, five at once). The folder on your MacBook still has the digests named in step 1: I read them again just now. **I push run 20's queue only after you say "second reviewer made"**, so that the old runner starts nothing while you install. Run 20 then stays open until 12:00 on 5 December (your answer).

**In short:** one install on the Studio and one new room, with the runner stopped once. About ten minutes of yours. **Not before run 19 has closed:** stopping the runner ends every session under way. I tell you in the chat when the line is done.

## What changes, and what does not

- **The runner** knows a reviewer's rooms `reviewer` and `reviewer-2` to `reviewer-9`, as it knows `builder-1` to `builder-9`. A queue line names its room, as before. Three lines of code and its comments changed. I read the whole change
- **The standing rules** (`CLAUDE.md`), one sentence: a session's role is its folder's name, a builder's room or a reviewer's room of any number
- **Sessions at once: five**, for three builders and two reviewers. Tonight the limit of three made the cards line wait twenty minutes
- **Not changed:** the settings (`192367aa`), the push, the fetch, the fold tool
- **Tried:** the runner's own check, in my Linux container, by a helper on Opus: every case holds, the old ones and the new. The new check fails against the old runner, as it should
- The record is the last entry of `README.md` in `duo-team/claude-code/` on your MacBook. The files as they were are in its `_to_delete/`

## Your steps

**1. The install (your own user on the Studio)**

- [x] In the runner's window in tmux: Ctrl-C. Only after I have said that run 19's line is done
- [x] On the MacBook:
  ```
  cd ~ && scp -r ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-team/claude-code STUDIO:claude-code-1204
  ```
  STUDIO is what you type after `ssh` for your own user there
- [x] On the Studio, as yourself:
  ```
  cd ~/claude-code-1204 && sudo sh install-as-admin.sh
  ```
  It ends with four lines. They should read as below. Tell me if any differs
  - the settings: `192367aa`
  - the standing rules: `1a48a391`
  - the runner, the push and the fetch: `878ccba7 4c25e193 32e7d25e`
  - the fold tool: `d41d045c`

**2. The room (as `celebrimbor`, in a second tmux window: Ctrl-B then C)**

- [x] The three clones, from the addresses the reviewer's clones use:
  ```
  cd ~/Code && mkdir reviewer-2 && cd reviewer-2 && for r in app service team; do git clone "$(git -C ~/Code/reviewer/$r remote get-url origin)" $r; done
  ```
  It says "Cloning into" three times. If `mkdir` says the folder is there already, stop and tell me
- [x] Its Python, with the packages the reviewer's has:
  ```
  cd ~ && python3.13 -m venv ~/.venvs/reviewer-2 && ~/.venvs/reviewer/bin/pip freeze --exclude-editable > ~/Code/reviewer-2/packages-of-reviewer.txt && ~/.venvs/reviewer-2/bin/pip install -q -r ~/Code/reviewer-2/packages-of-reviewer.txt && ~/.venvs/reviewer-2/bin/pip install -q -e "$HOME/Code/reviewer-2/service[dev]"
  ```
  It prints nothing, or a notice about a newer `pip`
- [ ] You need not run the room's check yourself

**3. The runner, five at once (as `celebrimbor`, in the runner's window: Ctrl-B then 0)**

- [x] Start it:
  ```
  cd ~ && GOFRADO_RUN_AT_ONCE=5 GOFRADO_RUN_A_DAY=100 caffeinate -is /usr/local/gofrado/run
  ```
  Its line that begins "watching" should end "at most 100 a day, 5 at once, one in a room"
- [ ] Tell me "second reviewer made"

## What I do with the room

- [ ] Its first check is of a small piece of the next run. I read that check before any other for three things: that the session took `reviewer-2` as its role, that it used its own Python, and that its counts are the first reviewer's
- [ ] From then on I name a reviewer's room on each queue line, turn about

## Not verified

- The changed runner on the Studio, with the real Claude Code. It was tried with a stand-in for Claude Code on Linux
- Five sessions at once on the Studio: memory, heat and time. Three at once ran tonight
- That the reviewer's Python is `~/.venvs/reviewer`, as the rule for every room says. If the second command says there is no such file, stop and tell me
- A hundred sessions a day may be reached if the next run opens on the same day as run 19. The runner then says so and starts nothing more that day; a larger number is yours to give