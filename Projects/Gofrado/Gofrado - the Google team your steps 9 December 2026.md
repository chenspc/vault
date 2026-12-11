# Gofrado: the Google team, your steps (9 December 2026)
#gofrado

Written by the lead of run 24 (https://claude.ai/code/session_01AyWSDb3hxS1J1WxF5uZTBg) at 13:29 on 9 December 2026, by your answers 295 to 297 (13:27); **rewritten at 13:38 so that every step is here, with nothing to look up elsewhere.** [[Gofrado - waiting for you|Gofrado: waiting for you]]

**The team:** one lead and six flex rooms (each builds or checks, as the queue needs), Google's agent (`agy`) in each. **Linux:** the lead and `flex-1` to `flex-4` (the service, `team`'s files, checks with no Xcode). **Studio:** `flex-5` and `flex-6` (the app). On both machines a user of its own, **`gofradoteam`**, so that the Android team (`gofrado` on Linux) and the Claude rooms (`celebrimbor` on the Studio) are untouched. Its rules: `team/lead/google-start.md`; its queue: `runs/google-queue.txt`; its runner: G-01 (part E).

**About two hours**, most of it downloads and the agent's own work in part E. Where a line says "as gofradoteam" on Linux, type it in that user's terminal (part B says how); "as yourself" means your own user, with `sudo`.

## A. Two tokens on GitHub (about 10 minutes, in a browser)
Done as for the Android agent's token on 8 December: the agent pushes as `gofrado-machines`, which cannot pass the lock on `main` of `app` and `service`.
- [x] Signed in at GitHub as `gofrado-machines`: profile picture → Settings → Developer settings → Personal access tokens → Fine-grained tokens → **Generate new token**
- [x] Name `agy team linux`; expiry 90 days; Resource owner `gofrado`; Repository access "Only select repositories": `team`, `runs`, `service`, `app`; Repository permissions: **Contents "Read and write"** (Metadata "Read-only" comes with it). Generate, and copy it into a note you delete at the end of part C (nowhere else)
- [x] The same again, named `agy team studio`, with the same four repositories and the same permission. Keep it the same way until part F
- [x] If either shows as pending: signed in as yourself, the organisation `gofrado` → Settings → Personal access tokens → Pending requests → Approve
- [ ] Check the lock is there (it was on 8 December): `gofrado` → `app` → Settings → Rules: a rule on `main` that only "Organization admin" passes. The same for `service`. If either has none, stop and tell me

## B. A Linux user of its own (as yourself, about 5 minutes)
- [ ] Make the user (choose its password and keep it):
```
cd ~ && sudo adduser gofradoteam
```
- [ ] Python's virtual environments and tmux, for your own user to install:
```
cd ~ && sudo apt update
cd ~ && sudo apt install python3-venv python3-pip tmux
```
- [ ] Its home closed to other users. The second line must print a line ending in `---`:
```
cd ~ && sudo chmod o-rwx /home/gofradoteam
cd ~ && stat -c '%A %n' /home/gofradoteam
```

## C. The agent and the clones on Linux (as gofradoteam, about 30 minutes)
**Log in as `gofradoteam` at the screen or through NoMachine, not over SSH:** Google's tool keeps its sign-in in the desktop's keyring. Every line below in a terminal there.
- [ ] Git's name, your GitHub `noreply` address (GitHub → Settings → Emails; it ends in `users.noreply.github.com`), and the token kept in a file of this user's alone:
```
cd ~ && git config --global user.name 'Gofrado team agent'
cd ~ && git config --global user.email 'YOUR-NOREPLY-ADDRESS'
cd ~ && git config --global credential.helper store
```
- [ ] The first clone asks once: at "Username" type `gofrado-machines`, at "Password" paste the token `agy team linux` (nothing shows as you paste):
```
cd ~ && mkdir -p Code
cd ~/Code && git clone -q https://github.com/gofrado/team.git g01/team
cd ~ && chmod 600 .git-credentials
```
- [ ] The rooms' clones (asks nothing now). The last line must list `runs service team` under each of the five, and `app` too under `lead`:
```
cd ~/Code && for r in lead flex-1 flex-2 flex-3 flex-4; do for x in team runs service; do git clone -q https://github.com/gofrado/$x.git $r/$x; done; done
cd ~/Code && git clone -q https://github.com/gofrado/app.git lead/app
cd ~/Code && ls lead flex-1 flex-2 flex-3 flex-4
```
- [ ] No token in any clone's address. Must print `0`:
```
cd ~/Code && grep -rl 'github_pat' */*/.git/config | wc -l
```
- [ ] The service's Python for each flex room (a few minutes each):
```
cd ~ && for r in flex-1 flex-2 flex-3 flex-4; do python3 -m venv ~/.venvs/$r && ~/.venvs/$r/bin/pip install -q -e "$HOME/Code/$r/service[dev]" pyflakes; done
cd ~ && ls ~/.venvs
```
- [ ] Install Antigravity's command-line tool with the one line on Google's page https://antigravity.google/docs/getting-started?tab=cli , "Download and install", step 2, the tab for macOS and Linux. Then open a new terminal:
```
cd ~ && agy --version
```
- [ ] Start it once, sign in with the Google account that holds Google AI Ultra, then leave it (Ctrl-C or `/quit`):
```
cd ~ && agy
```
- [ ] **Leave its permission setting as it comes** ("request-review"). Never start it with the flag that skips all permissions; never choose "always-proceed" or "Turbo"
- [ ] Its rules and trusted folders, merged into its settings file (paste the whole block; it prints `done`):
```
cd ~ && python3 - <<'EOF'
import json, os
p = os.path.expanduser('~/.gemini/antigravity-cli/settings.json')
s = json.load(open(p)) if os.path.exists(p) else {}
rooms = ['lead', 'flex-1', 'flex-2', 'flex-3', 'flex-4', 'g01']
s['trustedWorkspaces'] = sorted(set(s.get('trustedWorkspaces', []) + [os.path.expanduser('~/Code/' + r) for r in rooms]))
s['permissions'] = {'allow': ['command(git)', 'command(sh)', 'command(python3)'], 'deny': ['command(git push -f)', 'command(git push --force)', 'command(git config)']}
json.dump(s, open(p, 'w'), indent=2)
print('done')
EOF
```
- [ ] It answers with nobody at the keys. The second line must print 1 or more:
```
cd ~/Code/flex-1 && script -q -e -c 'agy -p "Reply with the one word PONG" --output-format json --print-timeout 2m' /tmp/agy-trial.txt </dev/null
cd ~ && grep -c PONG /tmp/agy-trial.txt
```
- [ ] Delete the note holding `agy team linux`
```
<REDACTED_GITHUB_PAT>
```

## D. The service's tests on Linux (about 10 minutes; nothing pushed)
- [ ] One room's tests, whole. On your Mac: 3,770 (3,769 passed, 1 skipped). Paste me the five lines it prints at the end:
```
cd ~/Code/flex-1/service && ~/.venvs/flex-1/bin/python -m pytest 2>&1 | tail -n 5
```
- [ ] **Right:** all pass, or a few fail that need macOS, Bear or Anki (I name them from the lines). Anything else: stop here and tell me

## E. G-01, the runner, written by the agent (as gofradoteam, about 30 to 60 minutes, watched)
- [ ] The Android runner (v6.5) beside it, read from where you installed it:
```
cd ~/Code/g01 && cp /usr/local/gofrado-android/runner.sh runner-v6.5.sh
cd ~/Code/g01/team && agy
```
- [ ] Give it this, word for word:
```
You are a builder of Gofrado's workshop. Read team/rules/common.md and team/rules/builder.md, then build the piece in team/briefs/G-01-the-google-teams-runner.md. The Android runner v6.5 is ../runner-v6.5.sh. Work on a branch piece/G-01 of this clone; write team/reports/G-01.md on it; push piece/G-01 of team and nothing else.
```
- [ ] It asks before each command: allow what it needs to read, write, test and push `piece/G-01`; refuse anything that touches `main`, another repository, or a file outside `~/Code/g01`
- [ ] When it says it has pushed, tell me here: I read the diff (a few minutes of Claude) and give you the file's `sha256` for part G. Then merge it, on GitHub: `gofrado/team` → branch `piece/G-01` → Compare & pull request → Merge (or tell me your usual line for `team`)

## F. The Studio's user (about 30 minutes; at the Studio's screen or Screen Sharing for the first part)
- [ ] As yourself on the Studio: System Settings → Users & Groups → **Add User**: "Standard", full name `Gofrado team`, account name `gofradoteam`, a password you keep
- [ ] System Settings → General → Sharing → Remote Login → the (i) → "Allow access for": add `gofradoteam`, so that you can reach it by SSH as you reach `celebrimbor`
- [ ] Log in as `gofradoteam` once at the screen (Screen Sharing is enough): the agent's sign-in needs its keychain. In Terminal there:
```
cd ~ && echo 'export PATH="/opt/homebrew/bin:$HOME/.local/bin:$PATH"' >> ~/.zprofile
cd ~ && source ~/.zprofile && command -v tmux python3 git
cd ~ && xcode-select -p && xcodebuild -version
```
- [ ] Right: three paths; then `/Applications/Xcode.app/Contents/Developer` and Xcode's version. If `tmux` is missing: as yourself, `brew install tmux`
- [ ] Git, as on Linux; at the first clone type `gofrado-machines` and paste the token `agy team studio`:
```
cd ~ && git config --global user.name 'Gofrado team agent'
cd ~ && git config --global user.email 'YOUR-NOREPLY-ADDRESS'
cd ~ && git config --global credential.helper store
cd ~ && mkdir -p Code
cd ~/Code && for r in flex-5 flex-6; do for x in team runs app; do git clone -q https://github.com/gofrado/$x.git $r/$x; done; done
cd ~ && chmod 600 .git-credentials
cd ~/Code && ls flex-5 flex-6
```
- [ ] The app's checks run for this user. Its last line says how many passed, none failed:
```
cd ~/Code/flex-5/app && sh Checks/run.sh only=n01
```
- [ ] Antigravity's tool: the same page and line as in part C (the macOS tab), then `agy --version`, then `agy` once to sign in, then leave it
- [ ] Its rules: the block from part C, with the rooms line changed to `rooms = ['flex-5', 'flex-6']`; it prints `done`
- [ ] The PONG trial from part C, run in `~/Code/flex-5` (on the Mac `script` takes other flags: use `cd ~/Code/flex-5 && agy -p "Reply with the one word PONG" --output-format json --print-timeout 2m < /dev/null | grep -c PONG`, right: 1 or more)
- [ ] Delete the note holding `agy team studio`
```
<REDACTED_GITHUB_PAT>
```
## G. Install and start (after my reading of G-01)
**On GitHub (a browser):**
- [ ] `gofrado/runs` → Add file → Create new file → name `GOOGLE_UNTIL`; its one line the hours you allow, e.g. `2026-12-13 22:00`; Commit directly to `main`

**Linux, as yourself:**
- [ ] Bring the lead's clone of `team` to `main` (as gofradoteam): `cd ~/Code/lead/team && git pull -q`
- [ ] The file's sum, which must be the one I give you after part E:
```
cd / && sudo sha256sum /home/gofradoteam/Code/lead/team/tools/google-runner.sh
```
- [ ] Install it, owned by root (the copy in the repository is how it travels; the installed one is what runs):
```
cd / && sudo mkdir -p /usr/local/gofrado-team
cd / && sudo install -o root -g root -m 755 /home/gofradoteam/Code/lead/team/tools/google-runner.sh /usr/local/gofrado-team/runner.sh
```
**Linux, as gofradoteam (over SSH is fine from here on):** one tmux window a room; Ctrl-b c makes the next; Ctrl-b d leaves them running. If G-01's header gives different lines, its header wins
- [ ] `cd ~ && tmux new -s team`
- [ ] `cd ~ && STAGGER_SECONDS=30 HOST_KIND=linux ROOM=lead /usr/local/gofrado-team/runner.sh`
- [ ] `cd ~ && STAGGER_SECONDS=30 HOST_KIND=linux ROOM=flex-1 /usr/local/gofrado-team/runner.sh`
- [ ] `cd ~ && STAGGER_SECONDS=30 HOST_KIND=linux ROOM=flex-2 /usr/local/gofrado-team/runner.sh`
- [ ] `cd ~ && STAGGER_SECONDS=30 HOST_KIND=linux ROOM=flex-3 /usr/local/gofrado-team/runner.sh`
- [ ] `cd ~ && STAGGER_SECONDS=30 HOST_KIND=linux ROOM=flex-4 /usr/local/gofrado-team/runner.sh`
- [ ] A window to watch: `cd ~/runner/shared && tail -f runner.log`

**The Studio:** as yourself, the same sum and install, from `/Users/gofradoteam/Code/flex-5/team/tools/google-runner.sh` (after `cd ~/Code/flex-5/team && git pull -q` as gofradoteam). Then as gofradoteam over SSH:
- [ ] `cd ~ && tmux new -s team`
- [ ] `cd ~ && STAGGER_SECONDS=30 HOST_KIND=mac ROOM=flex-5 /usr/local/gofrado-team/runner.sh`
- [ ] `cd ~ && STAGGER_SECONDS=30 HOST_KIND=mac ROOM=flex-6 /usr/local/gofrado-team/runner.sh`

**Right:** within a quarter hour the lead room's first session ends, and `team/plans/google/log.md` on its branch `lead-google/2026-12-09` has its first lines.

## H. While it runs
- [ ] Its requests: `team/plans/google/requests.md` on its branch (G-Q1, …). Answer there or in its terminal; it acts only after your answer is in the file
- [ ] Its record: `plans/google/log.md` (one line an action) and `state.md`: the Claude lead reads them first on Monday
- [ ] Merge its branch `lead-google/<date>` of `team` when you like (its briefs, reviews, log). Nothing of `app` or `service` is joined or merged before the Claude lead's review on Monday
- [ ] To stop every room gently: push `runs/GOOGLE_STOP` (GitHub → `runs` → Add file, any one line), or on that machine as gofradoteam `cd ~/runner/shared && touch STOP`. To go on: delete it
- [ ] If a room's log shows "denied" or a refused command: the agent's rules (part C) are a first guess; tell the Google lead or me which command, and we widen them by one line
