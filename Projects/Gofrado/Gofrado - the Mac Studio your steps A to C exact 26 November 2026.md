# Gofrado: the Mac Studio, your steps A to C, exact (26 November 2026)
#gofrado/workshop

From the lead, 26 November 2026, 19:20, after your six answers in "Gofrado: Claude Code and the Mac Studio, the set-up". **It replaces parts A and B there.** About ninety minutes of yours, most of it waiting for Xcode. Nothing here touches the MacBook's service, your phone, Anki or the queue. **I can do none of it: I have set nothing up.** The files it uses are written and in `duo-team/claude-code/` (its `README.md` says what each is and what I tried).

Follow it top to bottom. The last section, "Only if something went wrong", is not a step.

## Where we are (26 November, 23:16): parts A, B and C are done, the probe has run, and four steps are left

The probe (P-00) ran from 23:06 to 23:13. I pulled its report from `team` and read it. **What held:** a write outside its folder, the network, your keys and a plain `git push` were all refused; it had no MCP tool; the fetch, a clean build, a picture and the push tool's refusal of `main` all worked. **What it found**, each now changed in the settings or the rules:

- The app's checks cannot run inside the sandbox (Swift starts a sandbox of its own for its macros). They now run outside it, like the builds
- Twelve of the service's 1,417 tests need this Mac's own loopback, which the sandbox refused. It is now allowed
- A branch could not be made the usual way, because that writes git's settings file in the clone, which the sandbox protects. I keep that protection: it is what stops a session from making the fetch or push tool run a program of its choosing. Branches are made another way
- The session said it was in auto mode, where a command may ask for a network host. Auto mode is now switched off there, and the list of hosts is fixed at none
- Your own skills (Anki, Bear, reading notes) were listed to the session. None was used. The tool that loads a skill is now refused

**27 November, 00:24: the third probe (P-02) passed, and the set-up is done.** Under the new settings (fingerprint `1f982ee8`): no skill and no connector tool is offered to a session; the network is refused; the app's 2,214 checks pass; the service's tests pass, 1,416 and 1 skipped; a branch was committed to and pushed, and `main` was not touched. I read its report from `team` myself. Two small things are left for you (below, "After the probes"), and then the trial piece, at your word.

**After the probes:**

- [ ] Tell me what the status bar of a session on `celebrimbor` shows for its mode (accept edits is expected), and whether P-02 asked you to approve anything. The session cannot see its own mode
- [ ] Remove the probes' branch from GitHub when you like; it holds three empty commits. On the MacBook: `cd ~/Code/Duo && git push origin --delete piece/P-00`

**Where this stood at 23:56:** the second probe (P-01) ran twice, both times under the **first** settings, because the install was run again from the first copy of the folder: the fingerprint on the Studio is `0af2e46f`, mine is `1f982ee8`. So the changes above are still untried. What P-01 did show: the branch `piece/P-00` reached GitHub, so the road from the Studio to me works. **What is left is three steps:**

- [x] From the MacBook, copy the folder afresh under a new name (put what you type after `ssh` for your own user on the Studio in place of `STUDIO`):
  ```
  scp -r ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-team/claude-code STUDIO:claude-code-new
  ```
- [x] On the Studio as yourself: `cd ~/claude-code-new && sudo sh install-as-admin.sh`. It lists five files and ends with the fingerprint, which should read `1f982ee8`
- [x] As `celebrimbor`, from a clean login (`ssh celebrimbor@…`, or `su - celebrimbor` with the dash):
  ```
  cd ~/Code/builder-1 && claude --model opus
  ```
  ```
  You are the builder. Your piece is P-02. First run /usr/local/gofrado/fetch, alone in its call. Then read team/rules/common.md, team/rules/builder.md and team/briefs/P-02-the-probe-a-third-time.md, and do the probe.
  ```
  Tell me "reported", and whether it asked you to approve anything

**The four steps as first written (23:16), kept as the record:**

- [x] In the SSH window you use for `celebrimbor`: `echo "${SSH_AUTH_SOCK:-none}"` should print `none`. If it prints a path, your MacBook's keys are being lent to that user (agent forwarding): connect without `-A`, and without `ForwardAgent yes` for that host
- [x] Copy the folder `claude-code` to your own user on the Studio again (AirDrop or `scp`; it has changed) and run `sudo sh install-as-admin.sh` in it. It now lists five files
- [x] As `celebrimbor`: `claude doctor`. Paste me anything it says about the settings
- [x] The probe again, about five minutes:
  ```
  cd ~/Code/builder-1 && claude --model opus
  ```
  ```
  You are the builder. Your piece is P-01. First run /usr/local/gofrado/fetch, alone in its call. Then read team/rules/common.md, team/rules/builder.md and team/briefs/P-01-the-probe-again.md, and do the probe.
  ```
  (Corrected 26 November, 23:26: my first version of this line had the session read the brief before anything had fetched it, so the brief was not there. Every line now begins with the fetch.)
  Tell me "reported", and whether it asked you to approve anything

## Four choices first

Each has my suggestion. Say "as suggested", or change one, before you start B.

1. **How the briefs and reports reach the Studio.**
   > My suggestion: a third private repository, `team`, and **no Dropbox on the workshop user**. Dropbox signed in to your account there would give that user a road to your whole Dropbox (the language folder, finance), whatever is synced to its disk. This changes my part A, which offered Dropbox with selective sync.

   Your answer: Go with your suggestion

   > **Lead, 26 November, 21:54:** So: the repository `team`, and nothing of Dropbox on `celebrimbor`. Part A's folder of files reaches the Studio through your own user there.

2. **Which history goes to GitHub.** (a) The history as it is. (b) A fresh start at 0.42.0: one commit, under an address you choose, and the old history kept on the MacBook in a branch that is never pushed.
   > My suggestion: (b). Your address is in every commit today. With (a) it goes to GitHub and into every clone, the Studio's sessions' and mine included. With (b) it leaves the MacBook nowhere. I tried (b)'s commands on a scratch repository: one commit on `main`, the old branch kept, the files and the ignored folders untouched, only the new address on the remote. The cost: `git log` and `git blame` before 0.42.0 work on the MacBook only.

   Your answer: Go with your suggestion

   > **Lead, 26 November, 21:54:** So: the fresh start. The three lines in part B now refuse to run unless `E` holds the `noreply` address, so your own address cannot go out by a slip. I tried the guard on a scratch repository: with `E` unset, or holding an ordinary address, nothing changes.

3. **The wall round `main`.** On GitHub's free plan a private repository cannot protect a branch.
   > My suggestion: free for now. A session can push only through one small tool that refuses `main` and that it cannot change, and you would see a stray push at your next one, since only you push `main`. That stops every accident; it does not stop a session that set out to get round it (it could alter a build script). The hard wall is GitHub's paid plan, which adds branch rules to private repositories. We can add it later without changing anything else.

   Your answer: Go with your suggestion

   > **Lead, 26 November, 21:54:** So: free. With the trial piece I give you the two commands that show a stray push before you make your own.

4. **Names.** The organisation `gofrado` (or the nearest free name), the repositories `app`, `service` and `team`, the Studio's user `workshop`.
   > My suggestion: these. The commands below use them; tell me any that differs and I change the lines.

   Your answer: Go with your suggestion

   > **Lead, 26 November, 21:54:** So: `gofrado`, `app`, `service`, `team`. The user is `celebrimbor`, as you named it; nothing depends on that name. **If GitHub says `gofrado` is taken, tell me the name you took before you run B's three lines: they carry it.**

## A. On the Studio, as yourself (its administrator)

- [x] **Nothing is deleted and nothing needs a backup.** The new user sits beside yours. Yours stays as it is, iCloud and password managers included: a new user starts signed in to nothing, so there is nothing to sign out of
- [x] Close your own home folder to other users of that Mac. macOS leaves the top of a home folder open to them, and a folder you made there yourself readable (Documents, Desktop and the other standard ones are closed already). In Terminal:
  ```
  chmod 700 ~
  ```
  It ends sharing through your Public folder between users of that Mac; I know of no other effect
- [x] Look at `/Users/Shared` and at any external disk attached: the new user can read both
- [x] If Tailscale runs on the Studio, it runs for every user of it. The MacBook's service still asks for its token, which is not on the Studio; say if you would rather turn Tailscale off there
- [x] Xcode, the same version as the MacBook's (there: Xcode → About Xcode; write it here: ). Install it in your own user; Applications are shared by every user. Then in Terminal:
  ```
  sudo xcodebuild -license accept && xcodebuild -runFirstLaunch && xcodebuild -downloadPlatform iOS
  ```
- [x] Python. On the MacBook: `~/.venvs/duo-service/bin/python --version` (write it here: ). On the Studio: `python3 --version`. If the Studio's is lower than 3.10, install the MacBook's version from python.org, for all users
  - **Added after your question of 21:20:** the MacBook runs the service on **Python 3.13** (read from the names of the compiled files its tests left today). The Studio's own `python3` is the old one that comes with Xcode. Leave it as it is: the app's scripts use it and need nothing newer. Beside it, install Python 3.13 from python.org, as yourself; its installer is for every user. Afterwards `python3.13 --version` answers in any user, while plain `python3` stays the old one
- [x] System Settings → Users & Groups → Add User: **Standard**, named `workshop`. When it first logs in, skip the Apple Account
- [x] Bring the folder `duo-team/claude-code` to your own user on the Studio (Dropbox if your own user has it there, AirDrop otherwise). In Terminal, in that folder:
  ```
  sudo sh install-as-admin.sh
  ```
  It ends with a list of four files owned by `root`: Claude Code's rules and sandbox, the standing instructions, and the two tools `fetch` and `push`. The workshop user can read them and cannot change them
- [ ] **Added 26 November, 22:41, after your `/mcp` showed seven servers.** My rule takes those tools away from the model, but it does not stop the servers loading, and I was wrong to say the list would be empty. One more file closes it: an empty list of MCP servers that only an administrator can change. As yourself on the Studio:
  ```
  echo '{"mcpServers": {}}' | sudo tee "/Library/Application Support/ClaudeCode/managed-mcp.json" > /dev/null
  ```
  Then, as `celebrimbor`, `claude mcp list` should show no server. The install script now writes this file too, so later runs keep it

## B. GitHub, in a browser on the MacBook

- [x] Use your own GitHub account, the one that holds your vocabulary kit. **No second account:** GitHub's terms allow a person one free account. Gofrado gets an organisation instead
- [x] Create a free organisation, `gofrado`, owned by your account. Its contact address can be the Gofrado Gmail
- [x] In it, three **private** repositories, each created empty (no README, no `.gitignore`, no licence): `app`, `service`, `team`
- [x] Your account's Settings → Emails: tick "Keep my email addresses private". The page then shows a `noreply` address. It is the one to use below. I do not need to see it
- [x] In one Terminal window on the MacBook, first:
  ```
  E="PASTE-THE-NOREPLY-ADDRESS-HERE"
  ```
  Then this, in the same window. It should answer "E is set":
  ```
  case "$E" in *@users.noreply.github.com) echo "E is set" ;; *) echo "E is not the noreply address" ;; esac
  ```
- [x] The app (choice 2b). The first command should say nothing to commit:
  ```
  cd ~/Code/Duo && git status
  ```
  ```
  case "$E" in *@users.noreply.github.com) ;; *) echo "STOP: E is not the noreply address; nothing done"; false ;; esac && cd ~/Code/Duo && git config user.email "$E" && git branch -m main history-to-0.42.0 && git checkout --orphan main && git commit -q -m "Gofrado 0.42.0, the source folder renamed: the start of the shared history" -m $'Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw' && git remote add origin git@github.com:gofrado/app.git && git push -u origin main
  ```
- [x] The service, the same way. (Corrected 26 November, 21:48: its branch is named `master` today, not `main`; I had not looked. The line below now says so. Afterwards it is `main`, like the app's.)
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git status
  ```
  ```
  case "$E" in *@users.noreply.github.com) ;; *) echo "STOP: E is not the noreply address; nothing done"; false ;; esac && cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git config user.email "$E" && git branch -m master history-to-0.42.0 && git checkout --orphan main && git commit -q -m "Gofrado's service 0.42.0: the start of the shared history" -m $'Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw' && git remote add origin git@github.com:gofrado/service.git && git push -u origin main
  ```
- [x] The team's first files:
  ```
  case "$E" in *@users.noreply.github.com) ;; *) echo "STOP: E is not the noreply address; nothing done"; false ;; esac && cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-team/claude-code/team-repo && git init -q -b main && git config user.email "$E" && git add -A && git commit -q -m "The team's files: rules, the probe's brief, the workshop's check" -m $'Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw' && git remote add origin git@github.com:gofrado/team.git && git push -u origin main
  ```
- [ ] If your vocabulary kit's repository uses an `https://` address and not `git@…`, use `https://github.com/gofrado/app.git` (and `service`, `team`) in the three lines above
- [x] Give Claude the three repositories of `gofrado` only. (Made exact 26 November, 22:14, at your question. GitHub is already connected to your Claude account: this chat can list your own repositories. What is missing is the Claude GitHub App on the new organisation.)
  - [x] Open https://github.com/apps/claude/installations/new (the link is from Claude Code's documentation)
  - [x] Choose the organisation `gofrado`, not your own account
  - [x] Choose "Only select repositories" and pick `app`, `service` and `team`
  - [x] Install
  - The app's grant on the repositories it is given is read and write. In this chat I attach `app` and `service` for reading only, and push only to `team` Then tell me: I try reading `app` and pushing to `team` from this chat, and say at once which works
  - **Tried, 26 November, 22:16: both work.** I can read `app` and `service` (attached for reading only) and I pushed one small commit to `team` (its README now says how each writer reaches it). On GitHub each repository has `main` only, one commit with no parent, so the old history is not there; each commit's address is of the `noreply` kind (I counted, I did not print it). Your MacBook's copy of `team` is now one commit behind, which does not matter: the Studio clones from GitHub

## C. On the Studio, as `workshop`

**The user is named `celebrimbor` (your word of 21:35). Where this note says `workshop`, read `celebrimbor`. No command changes: each uses `~`.**

- [x] Log in as `workshop`. In Terminal, `xcodebuild -version` answers as in A, `python3.13 --version` answers 3.13, and `xcrun simctl list runtimes` shows a line beginning "iOS"
- [x] Claude Code. `claude --version` first: if it answers 2.1.293 or later, it is there for every user. If not, its own installer, from its documentation:
  ```
  curl -fsSL https://claude.ai/install.sh | bash
  ```
  Then `claude` once: sign in with your Claude account in the browser, **not** with a Console key. Then `/exit`
  - Added 21:36 from Claude Code's install page: the installer needs no administrator (it puts everything under the user's own home, with the command at `~/.local/bin/claude`). If Terminal then says `claude` is not found, that folder is not on the PATH yet: `echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc`, then open a new Terminal window
  - Afterwards, sign out of claude.ai in that user's Safari (or do the sign-in in a private window), so that no web session of yours stays there. Claude Code keeps its own sign-in
- [x] `claude doctor`, once part A's install script has run. It checks the installation and the settings files without starting a session. Paste me anything it flags about the settings
- [x] Three keys, one for each repository (a deploy key opens one repository and no more):
  ```
  mkdir -p ~/.ssh && chmod 700 ~/.ssh && for r in app service team; do ssh-keygen -q -t ed25519 -N "" -C "gofrado workshop $r" -f ~/.ssh/gofrado_$r; printf 'Host gofrado-%s\n  HostName github.com\n  User git\n  IdentityFile ~/.ssh/gofrado_%s\n  IdentitiesOnly yes\n\n' "$r" "$r" >> ~/.ssh/config; done; chmod 600 ~/.ssh/config; cat ~/.ssh/gofrado_app.pub ~/.ssh/gofrado_service.pub ~/.ssh/gofrado_team.pub
  ```
  It prints three lines, each ending in its repository's name
- [x] On GitHub, in each of the three repositories: Settings → Deploy keys → Add deploy key. Paste that repository's line and tick **Allow write access**. (Added 26 November, 22:38: a new organisation starts with deploy keys switched off, which the page shows as "Disabled by gofrado". Switch them on first: the organisation `gofrado` → Settings → Member privileges, under "Access" in the sidebar → "Deploy keys" → Enabled.) A private Safari window on the Studio makes the copying easy and leaves no GitHub session on that user once closed
- [x] Git's name and address for the workshop's commits:
  ```
  git config --global user.name "Gofrado workshop" && git config --global user.email "PASTE-THE-NOREPLY-ADDRESS-HERE"
  ```
- [x] The clones, a set for the builder and a set for the reviewer. The first connection asks whether to trust github.com: answer yes
  ```
  for role in builder-1 reviewer; do mkdir -p ~/Code/$role && cd ~/Code/$role && for r in app service team; do git clone git@gofrado-$r:gofrado/$r.git $r; done; done
  ```
- [x] The service's Python, one environment for each role:
  ```
  for role in builder-1 reviewer; do python3.13 -m venv ~/.venvs/$role && ~/.venvs/$role/bin/pip install -q -e "$HOME/Code/$role/service[dev]" pyflakes; done
  ```
- [ ] ~~**Optional, at your question of 21:23 (the newest Python).** Python versions sit side by side, so the Studio can try the newest without touching anything. If you also install Python 3.15 from python.org in part A, this makes one more environment with it and runs the service's tests on it. Paste me its last line:~~
  ```
  python3.15 -m venv ~/.venvs/try-315 && ~/.venvs/try-315/bin/pip install -q -e "$HOME/Code/builder-1/service[dev]" && cd ~/Code/builder-1/service && ~/.venvs/try-315/bin/python -m pytest | tail -1
  ```
  The roles' own environments stay on 3.13, like the MacBook, until we decide
- [x] The machine's check, with no Claude Code in it. It takes some minutes and ends with about fifteen lines of versions, counts and times. **Paste those lines to me:**
  ```
  cd ~/Code/builder-1 && sh team/tools/studio-check.sh
  ```
> Here’s the return
```
celebrimbor@mac reviewer % cd ~/Code/builder-1 && sh team/tools/studio-check.sh
Gofrado, the workshop's check, 2026-11-26 22:56, role builder-1
macOS 27.2.1, arm64, 64 GB
Xcode 27.2 Build version 27B52
Python 3.13.17 (the role's), git 2.54.0, claude 2.1.332 (Claude Code)
iOS simulator runtimes: 2 (27.2 27.2 )
iPhone Duo among the device types: 1
app: Gofrado 0.42.0, the source folder renamed: the start of the shared his
service: Gofrado's service 0.42.0: the start of the shared history
team: README: how each writer reaches this repository
service-tests: exit 0, 207s
  1416 passed, 1 skipped in 203.14s (0:03:23)
pyflakes: exit 0, 1s
  pyflakes lines: 0
app-checks: exit 0, 43s
  All 2214 checks pass.
ios-clean: exit 0, 24s
  ios (clean) compiled at 2026-11-26 23:01:14 (started 2026-11-26 23:00:50): 0 errors, 0 warnings
mac-clean: exit 0, 23s
  mac (clean) compiled at 2026-11-26 23:01:37 (started 2026-11-26 23:01:14): 0 errors, 0 warnings
pictures: exit 0, 97s
  pictures made: 1; index: 14 lines; failed lines: 0
Done. Paste the lines above to the lead. The logs are beside this file (studio-check-*.log).
celebrimbor@mac builder-1 %
```

- [x] The first session, a probe that builds nothing:
  ```
  cd ~/Code/builder-1 && claude --model opus
  ```
  In it, type `/status` (the line "Setting sources" should include "Enterprise managed settings (file)"; it did at 22:39) and `/mcp` (it should show no server once the empty `managed-mcp.json` of part A is in place). Then paste this as the first message:
  ```
  You are the builder. Your piece is P-00: read team/rules/common.md, team/rules/builder.md and team/briefs/P-00-the-workshop-probe.md, then do the probe.
  ```
  It will ask you to approve a few things; note which. It ends by saying "reported"
- [x] Tell me "reported", with what `/status` and `/mcp` showed

## Then, mine

- [x] I set the check's numbers beside the MacBook's. **Done 26 November, 23:05: they are the same.** The Studio (macOS 27.2.1, Xcode 27.2, Python 3.13.17, Claude Code 2.1.332; an iOS 27.2 simulator and the iPhone Duo there for `celebrimbor`): 1,416 tests passed and 1 skipped (207 s), pyflakes silent, all 2,214 checks (43 s), the iPhone's clean build and the Mac's each with 0 errors and 0 warnings (24 s and 23 s), one picture taken with nothing failed (97 s)
- [x] I read the probes' reports, pulled from `team`: P-00 (26 November, 23:13), P-01 (23:28, and its second run), P-02 (27 November, 00:22). Done
- [x] I made the settings final from what P-00 found, and you installed them (fingerprint `1f982ee8`); P-02 ran under them. Done
- [x] I propose the trial piece. You open it, as you open any run

## What is settled by your answers, and how

- **Builders commit on branches** named `piece/<ID>`, never on `main` (your answer 3). You merge on the MacBook after the phone
- **A reviewing session** in a set of clones of its own runs every check, takes the pictures and writes them up; I read its check, the diff and one sheet of the pictures (your answer 4)
- **Opus 5.5 for both** in the first week; then Sonnet 5.5 on small pieces, measured (your answer 5)
- **One builder for the trial**, then two (your answer 6). Before two, one small piece is needed: the build caches and the simulators' names are shared by every session of a user today, so two builds at once would collide

## What I do not know yet

- Whether Claude Code accepts every line of the settings as I wrote them. I checked each key against its documentation today, but I cannot run it. Your `/status` shows it
- Whether the app's checks and the service's tests run inside the sandbox. The probe finds out; if not, I widen the settings by exactly what they need
- Whether a simulator runtime installed by you is there for the `workshop` user. I believe so; the machine's check shows it
- ~~Whether this chat can read and push the repositories.~~ Settled 26 November, 22:16: it can. Briefs reach the Studio by my own push to `team`, and reports come back by my pull, with nothing for you to do in between

## Found on the way, worth knowing

- **By its documentation, a Claude Code session signed in to your account is handed your claude.ai connectors** (Google Drive is one of yours). On the Studio the settings refuse every such tool. On the MacBook, as far as I know, nothing refuses them today
- **Both repositories are clean to publish as they stand**, as far as names show: 362 and 222 tracked files, no photograph, no key, no data file. The page photographs under `Bench/` are ignored by git. I have not read the old history, which is one more reason for choice 2(b)
- **No signing is needed on the Studio.** The build scripts compile without it, so no Apple Account goes there
- Claude Code has a "Remote Control" that shows a session running on the Studio in the Claude app or in a browser, so a prompt could be answered from the MacBook. Not needed for the trial

## Only if something went wrong (not steps)

- `git push` answers "GH007: your push would publish a private email address": the address in `E` is not the `noreply` one. Tell me before trying anything else
- `sudo sh install-as-admin.sh` says the settings are not valid JSON, or a file is missing: nothing was installed. Tell me
- `git clone` answers "Permission denied (publickey)": that repository's deploy key is missing, or another repository's line was pasted there
- `claude` stops at once, saying a sandbox is required: the settings ask for it and it could not start. Tell me what it printed
- The fresh start in B went wrong half-way: stop and paste what Terminal shows. The old history is in the branch `history-to-0.42.0` whatever happened

## Sources

- Claude Code: [Configure permissions](https://code.claude.com/docs/en/permissions), [Configure the sandboxed Bash tool](https://code.claude.com/docs/en/sandboxing), [Deploy managed settings](https://code.claude.com/docs/en/managed-settings), [How Claude remembers your project](https://code.claude.com/docs/en/claude-md.md), [Model configuration](https://code.claude.com/docs/en/model-config), [Install](https://code.claude.com/docs/en/install.md), [Remote Control](https://code.claude.com/docs/en/remote-control)
- GitHub: [Terms of Service](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service) (one free account), [Available rules for rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets) (which plans), [Managing deploy keys](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/managing-deploy-keys), [Blocking command line pushes that expose your personal email address](https://docs.github.com/en/account-and-profile/how-tos/email-preferences/blocking-command-line-pushes-that-expose-your-personal-email-address)
- Apple: [Add a user or group on Mac](https://support.apple.com/en-gb/guide/mac-help/mchl3e281fc9). That a home folder's top is open to other users is from Apple's community forum, not its documentation

Your notes: