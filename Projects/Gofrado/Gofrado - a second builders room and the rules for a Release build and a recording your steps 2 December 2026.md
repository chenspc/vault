# Gofrado: a second builder's room, and the rules for a Release build and a recording; your steps (2 December 2026)
#gofrado/workshop

From the lead (Claude Fable 5.2), 2 December 2026, 14:02. The lead's chat: https://claude.ai/code/session_01AyWSDbMdy611Yg3YsR3utc

At your answers 105, 106 and 109 in [[Gofrado - questions for you 30 November 2026|Gofrado: questions for you (30 November 2026)]], "As suggested" to each. The plan behind 105 is [[Gofrado - two builders and two reviewers the plan 2 December 2026|Gofrado: two builders and two reviewers, the plan (2 December 2026)]]. Listed in [[Gofrado - all the notes|Gofrado: all the notes]].

**In short:** one install on the Studio and one new room, with the runner stopped once. About ten minutes of yours, then a check that runs by itself for about a quarter of an hour. Nothing here is in use until you have done the steps. No run is open, so any time before run 16 suits.

## What changes, and what does not

- **A room `~/Code/builder-2`**, made by you as `celebrimbor`: three clones and a Python of its own. No new key, and nothing new on GitHub: the room clones from the same addresses as `builder-1`
- **The standing rules** (`CLAUDE.md`, the file every session on the Studio starts with), four changes:
	- a session's role is its folder's name (`builder-1`, `builder-2` or `reviewer`), and its Python is that role's
	- another room's folder is not read and not written
	- `sh app/Checks/build.sh ios release` and `mac release` are named among the commands that run outside the sandbox: a build only, nothing signed, installed or run (your answer 106)
	- a picture run may record a few seconds, by a word of the picture run that a brief names, and by nothing else; no `xcrun simctl` or `xcodebuild` of a session's own (your answer 109)
- **The settings are not changed. Their fingerprint stays `192367aa`.** This corrects what I wrote in questions 106 and 109, and in my replies under them at 13:54. I said the settings let three commands run outside the sandbox and that a rule had to be added. I had not re-read the file. Its rules are `build.sh ios*`, `mac*` and `screens*`, so `ios release`, `mac release` and any word of a picture run have been allowed by the settings since 26 November. Only the standing rules named `clean` alone, and the sessions kept to the rules. So the file that changes is the rules, not the settings
- **The runner, the push and the fetch are not changed.** The runner has known rooms named `builder-1` to `builder-9` and the number of sessions at once since 28 November. Three at once is its own word and has never been tried on the Studio
- **The install script** prints one more line: the standing rules' fingerprint
- The record is the last entry of `README.md` in `duo-team/claude-code/`. The files as they were are in its `_to_delete/`

## Your steps

**1. The rules (your own user on the Studio)**

- [x] On the Studio, in the runner's window: Ctrl-C. No session is under way
- [x] On the MacBook:
  ```
  cd ~ && scp -r ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-team/claude-code STUDIO:claude-code-1202
  ```
  STUDIO is what you type after `ssh` for your own user there
- [x] On the Studio, as yourself:
  ```
  cd ~/claude-code-1202 && sudo sh install-as-admin.sh
  ```
  It ends with three lines. They should read as below. Tell me if any differs
  - the settings: `192367aa`
  - the runner, the push and the fetch: `4f7338e8 4c25e193 32e7d25e`
  - the standing rules: `82afac83`
> All printed as expected.

**2. The room (as `celebrimbor`, in a Terminal window, not in Claude Code)**

- [x] The three clones, from the addresses `builder-1`'s clones use:
  ```
  cd ~/Code && mkdir builder-2 && cd builder-2 && for r in app service team; do git clone "$(git -C ~/Code/builder-1/$r remote get-url origin)" $r; done
  ```
  It says "Cloning into" three times. If `mkdir` says the folder is there already, stop and tell me
- [x] Its Python, with the packages `builder-1`'s has, each at the same version:
  ```
  cd ~ && python3.13 -m venv ~/.venvs/builder-2 && ~/.venvs/builder-1/bin/pip freeze --exclude-editable > ~/Code/builder-2/packages-of-builder-1.txt && ~/.venvs/builder-2/bin/pip install -q -r ~/Code/builder-2/packages-of-builder-1.txt && ~/.venvs/builder-2/bin/pip install -q -e "$HOME/Code/builder-2/service[dev]"
  ```
  It needs the network (PyPI), as on 26 November. When all is well it prints nothing, or one notice about a newer `pip`
- [x] The room's check, the one you ran for `builder-1` on 26 November. It runs by itself; the service's tests alone took eight to nine minutes in run 15's checks:
  ```
  cd ~/Code/builder-2 && sh team/tools/studio-check.sh
  ```
  **Paste me its lines.** What counts as right:
  - the first line ends "role builder-2"
  - the service's tests: `2517 passed, 1 skipped`
  - pyflakes lines: 0
  - the app's checks: exit 0 (8,098 checks at 0.48.0)
  - both builds: 0 errors, 0 warnings
  - pictures made: 1. The first picture run in a new room makes the room's own simulators, so it may take a minute or two longer
> Here’s the terminal outputs for commands run as `celebrimbor`
```
celebrimbor@menglou-6 ~ % cd ~/Code && mkdir builder-2 && cd builder-2 && for r in app service team; do git clone "$(git -C ~/Code/builder-1/$r remote get-url origin)" $r; done
Cloning into 'app'...
remote: Enumerating objects: 4055, done.
remote: Counting objects: 100% (558/558), done.
remote: Compressing objects: 100% (403/403), done.
remote: Total 4055 (delta 308), reused 335 (delta 148), pack-reused 3497 (from 2)
Receiving objects: 100% (4055/4055), 3.30 MiB | 5.88 MiB/s, done.
Resolving deltas: 100% (2541/2541), done.
Cloning into 'service'...
remote: Enumerating objects: 1043, done.
remote: Counting objects: 100% (206/206), done.
remote: Compressing objects: 100% (122/122), done.
remote: Total 1043 (delta 115), reused 142 (delta 67), pack-reused 837 (from 1)
Receiving objects: 100% (1043/1043), 1.73 MiB | 4.19 MiB/s, done.
Resolving deltas: 100% (542/542), done.
Cloning into 'team'...
remote: Enumerating objects: 7186, done.
remote: Counting objects: 100% (256/256), done.
remote: Compressing objects: 100% (184/184), done.
remote: Total 7186 (delta 182), reused 143 (delta 72), pack-reused 6930 (from 3)
Receiving objects: 100% (7186/7186), 61.04 MiB | 12.74 MiB/s, done.
Resolving deltas: 100% (5177/5177), done.
celebrimbor@menglou-6 builder-2 % cd ~ && python3.13 -m venv ~/.venvs/builder-2 && ~/.venvs/builder-1/bin/pip freeze --exclude-editable > ~/Code/builder-2/packages-of-builder-1.txt && ~/.venvs/builder-2/bin/pip install -q -r ~/Code/builder-2/packages-of-builder-1.txt && ~/.venvs/builder-2/bin/pip install -q -e "$HOME/Code/builder-2/service[dev]"

[notice] A new release of pip is available: 26.2.2 -> 26.3
[notice] To update, run: /Users/celebrimbor/.venvs/builder-2/bin/python3.13 -m pip install --upgrade pip

[notice] A new release of pip is available: 26.2.2 -> 26.3
[notice] To update, run: /Users/celebrimbor/.venvs/builder-2/bin/python3.13 -m pip install --upgrade pip
celebrimbor@menglou-6 ~ % cd ~/Code/builder-2 && sh team/tools/studio-check.sh
Gofrado, the workshop's check, 2026-12-02 19:59, role builder-2
macOS 27.2.1, arm64, 64 GB
Xcode 27.2 Build version 27B52
Python 3.13.17 (the role's), git 2.54.0, claude 2.1.332 (Claude Code)
iOS simulator runtimes: 2 (27.2 27.2 )
iPhone Duo among the device types: 1
app: B-118-fix-1: the switch tells the model of a swap itself (DataHomeTell
service: Z-04: test_record_place.py follows test_finish_api.py's made-up book (
team: The lead's state at 15:49 on 2 December: Tailscale off on the Mac in p

```

**3. The runner, three at once (as `celebrimbor`, in the runner's window)**

- [x] Start it:
  ```
  cd ~ && GOFRADO_RUN_AT_ONCE=3 GOFRADO_RUN_A_DAY=100 caffeinate -is /usr/local/gofrado/run
  ```
  Its line that begins "watching" should end "at most 100 a day, 3 at once, one in a room". `STOP` is in `runs`, so it starts nothing until you open a run
- [x] Tell me "room made"
> **The lead, 2 December, 21:40:** Room made, and every line is right. From what you pasted in the chat at 21:39: the settings `192367aa`, the standing rules `82afac83`, the runner, the push and the fetch `4f7338e8 4c25e193 32e7d25e`. The room's check, role `builder-2`: `2517 passed, 1 skipped` in 497 s; pyflakes 0 lines; "All 8098 checks pass." in 88 s; both clean builds 0 errors, 0 warnings (29 s and 28 s); 1 picture, no failed line (114 s, with the room's simulators made). The same counts as `builder-1` and the reviewer gave at 0.48.0. The runner's start is ticked by you; I cannot see it from here until its first line in `team/logs/runner.md`, which comes with the first session.

## What I do with the room

- [ ] In run 16 the room builds only the pieces of your Mac (the repository `service`), while `builder-1` builds the app's. Its first piece is a small one, and I read that report first for three things: that the session took `builder-2` as its role, that it used its own Python, and that its count of the service's tests is the room's check's
- [ ] Its briefs say that the app's checks, builds and pictures are not run there. Reason, read in `run.sh` today: every room compiles the app's checks to one and the same file in the user's temporary folder, so two rooms doing that at one moment could take each other's. `builder-1` and the reviewer already share it. A small piece of run 16 gives each room its own file, before any second room builds the app
- [ ] The pieces that give `build.sh` the word `release` and the picture run its recording are in run 16's line. Until they are merged, `build.sh ios release` passes the word over and makes an ordinary Debug build (read in `build.sh` today: only `clean` is looked for). The rules tell a session that this is no Release build

## Not verified

- Three sessions at once on the Studio: memory, heat and time. Two at once has been in daily use since the runner of 28 November went in
- That a session in `builder-2` takes its role from its folder: the runner's words to it are "You are the builder", the same as for `builder-1`
- The commands of part 2 on your Studio. They are built from the ones you ran on 26 November; I cannot run anything there
- The new rules in a session: the first sessions of run 16 show them
