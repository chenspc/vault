# Gofrado: a second seat for the machines, why, and your steps (7 December 2026)
#gofrado/workshop

**From the lead** (https://claude.ai/code/session_01AyWSDb2CB4jkd1YN6HESk8), 7 December 2026, 23:45, after your answer 244 (a): "I will trust your judgement here and get a second seat. However, I would like to have more explanation on why we need the lock, why two, and what are the risks even if such issues haven't appeared. Give me the instructions to set up the second seat." What I say of GitHub's pages is from its documentation, read tonight in search extracts. I cannot see your account's or the organisation's settings pages, so a label may differ a little.

The question: [[Gofrado - questions for you 30 November 2026#52. What runs as gofrado can push to main of android (7 December 2026)]]. What waits for you: [[Gofrado - waiting for you|Gofrado: waiting for you]]. All notes: [[Gofrado - all the notes|Gofrado: all the notes]].

## In short

- The lock on `main` tells accounts apart and nothing else. Today every machine pushes as your account, so the lock lets all of them through. A second account for the machines gives the lock something to tell apart: you may change `main`, the machines may not
- **Part A** below, about ten minutes, makes that account and gives it its place. It changes nothing for the machines yet and breaks nothing
- **Parts B and C** move the machines' keys to it. I write them once I know how the Studio's rooms sign in: two questions at the end
## Why a lock at all

- **What the workshop rests on:** nothing reaches your phone, the service on your Mac or a tester unless you merged it, and you merge only what was reviewed. `main` is the one place where that is decided
- **Without a lock that is a habit, not a property.** Every room and the agent has the same power over `main` as you have: to push to it, to rewrite it, to delete it. What keeps them from it is a sentence in their rules
- **What could go wrong, though it has not:**
  - A session misled by something it read. The rooms and the agent read text they did not write: dictionary files, the output of tools, and for the agent the web. An instruction hidden in such text is the commonest way an AI session is turned against its task. A session so turned, holding a key that reaches `main`, can put code there with no review
  - A plain mistake: a wrong name in a push, a forced push, a clean-up that deletes. More than a hundred sessions ran today
  - Another maker's agent: Google's decides by itself which commands it runs unattended, and it is the newest and least known part of the workshop
  - What such code could reach: the service runs on your MacBook beside your word bank, your Anki and your keys; the app holds your reading and your notes
- **How likely:** low. In 22 runs no room has pushed to `main` that I know of. The lock is for the case that is rare and costly. It costs one more seat and one setting-up

## Why two accounts

- GitHub decides who passes the lock by the account that pushes, and the lock's one exemption is the organisation's owner: you
- A key added to your account, or added to a repository by you, counts as you. Seen today: the agent's key went through the lock, and GitHub's record shows every push of every machine under your one account
- So the machines need an account that is not you and not an owner. GitHub's terms allow exactly one such "machine account" beside your own

## What it will not do

- It does not stop a machine pushing bad code to a branch: the reviews are for that
- It does not stop what acts as your own account: your MacBook, and the lead's chat, which pushes through your Claude connection to `team`, to `runs`, and its own files to `android`'s `main` (your answers 220 and 236)
- It does not guard your MacBook: what you merge and pull there runs there

## Part A: the account and its place (about ten minutes; you, in a browser)

- [ ] In a private window, create a new account at github.com, with an email address of yours that your own account does not use and a name that says what it is (for example `gofrado-machines`). Turn on two-factor sign-in for it. Its password and codes stay with you; I never see them
- [ ] As yourself: the organisation `gofrado`, Settings, "Member privileges", "Base permissions": choose "No permission". A member then sees only the repositories it is given; you are an owner and lose nothing
- [ ] As yourself: the organisation's People page, "Invite member": the new account, role **Member**, not Owner. This is the step that adds the seat
- [ ] As the new account: accept the invitation
- [ ] As yourself, in each of `app`, `service`, `team`, `runs` and `android`: Settings, "Collaborators and teams", "Add people": the new account, role **Write**
- [ ] Tell me "seat made" and the new account's name (a name is no secret)

> [!NOTE] Claude
> **The lead, 8 December, 00:28.** Your word at 00:28: "seat made. account name: `gofrado-machines`". Taken as done; I cannot see it from here (the lists of members and collaborators are closed to this chat), so one look of yours settles it: signed in as `gofrado-machines` in a private window, the page github.com/gofrado should show five repositories (`app`, `service`, `team`, `runs`, `android`) and no settings. The lock on `android` reads as before (active, the owner alone exempt). On the way you renamed the account from `gofradoapp`, which is free again unless you have taken it as an organisation.

Nothing changes for the machines by part A: they push as you until parts B and C are done.

## What I need for parts B and C (two answers in your own words; no key text)

- **How do the Studio's rooms sign in to GitHub?** An SSH key (one for all rooms, or one each) or a token? And where is it registered: under your account's "SSH and GPG keys", or as "Deploy keys" of the repositories? The titles in those lists are enough
- **Is the script `/usr/local/gofrado/push` the only way a room can push?**
> [!NOTE] Claude
> **The lead, 8 December, 00:33, on your answers, and a correction of mine.**
> - **Your answers:** you see the five repositories as `gofrado-machines`, so part A is proven; the Studio's rooms were set up with deploy keys, as you believe; and you made a free organisation `gofradoapp`, which holds that name
> - **The second question is answered by the workshop's own rules, which I should have read before I wrote this note.** `team/rules/permissions.md` says: a room may push only with `/usr/local/gofrado/push`, a tool owned by root that refuses `main` of `app` and of `service`; and a plain `git push`, `git remote` and `sudo` are refused to a session by a rule of the Studio since 26 November
> - **So what I wrote above under "Why a lock at all" overstates the Studio's case.** For the Studio's rooms it is not "a sentence in their rules" alone: two walls on the Studio itself already stand between a room and `main` of `app` and `service`. A room would have to get past both to reach `main`
> - **What the second seat still adds.** For the Linux machine, everything: there the agent runs git itself, holds its key in its own folder, and nothing but its rules and the runner's watch keeps it from `main` of `android`. For the Studio, a second wall of a different kind: GitHub itself refuses, even if the Studio's own walls were got round or changed by mistake
> - **If you would not have taken the seat on that picture,** say so: the seat can be removed again under the same Licensing page, and the agent on the Linux machine could then be kept off `main` by a free GitHub App instead (more setting-up). I think the seat is still the simpler way; it is your decision, and I gave you too strong a reason for it
> - **Part B, now that deploy keys are named:** each of the Studio's deploy keys is deleted from its repository and its public half added to `gofrado-machines`; nothing changes on the Studio. It is done with the Studio's runner stopped, best at the same sitting as the walls' install. The next lead writes the steps after one look of yours at each repository's "Deploy keys" list (the titles)

## What parts B and C will be, so that you see the whole

- **B, the Studio:** the public half of the rooms' key is taken off where it is registered now and added to the new account. Nothing changes on the Studio itself. Then a room is asked to push to `main` of `app`, and the push must be refused: you see GitHub's refusal before anything else is trusted
- **C, the Linux machine:** the agent's deploy key on `android` is deleted. The new account makes a token that reaches `android` alone, and the agent's folder uses it. Then the same proof: a push to `main` of `android` as the agent must be refused
- A helper checks each step of B and C on GitHub's own pages before I write them

## Where the facts are

- GitHub's terms, on a machine account beside one's own: https://docs.github.com/en/site-policy/github-terms/github-terms-of-service
- Base permissions of an organisation: https://docs.github.com/en/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/setting-base-permissions-for-an-organization
- A token limited to chosen repositories of one organisation: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens
- What was seen today (the agent's push through the lock; every push under one account): the lead's state file in `team`, entries of 19:27 and 20:26

## Part B: the Studio's keys move to `gofrado-machines` (written in run 23)

*By the lead of run 23 (https://claude.ai/code/session_01AyWSDaP2YDLGxQcssakCbw), 8 December 2026, 01:51.* Part C, the Linux machine, is in [[Gofrado - the Linux machine for the Android work your steps 7 December 2026#9. The runner of 8 December, the agent's rules, and its own account (part C), run 23]]; do it first.

**Why, in one line:** a deploy key with write access counts as an admin, so the lock on `main` lets it past (GitHub's documentation; the rulesets read by me at 01:48 let only "Organization admin" past). A key on `gofrado-machines`, a Member with Write, does not pass. On the Studio the push tool already refuses `main` of `app` and `service`; this makes GitHub refuse too. **What I could not see:** the deploy keys' list (closed to my chat). **What stays:** `runs`' own key, which is read-only and so cannot push at all; leave it as it is.

**When:** with no session under way on the Studio. Write "part B now" in the chat; I put a STOP in `runs`, and tell you when the session under way has ended. Best in the same sitting as the walls' install: [[Gofrado - a limit on the runners calls to GitHub and run.sh with a word your steps 7 December 2026|Gofrado: a limit on the runner's calls to GitHub, and run.sh with a word; your steps (7 December 2026)]].

**On the Studio, as the user the rooms run as**
- [x] `cd ~ && grep -n "Host \|IdentityFile" .ssh/config` (key file names and aliases only, nothing secret)
```
celebrimbor@menglou-6 ~ % cd ~ && grep -n "Host \|IdentityFile" .ssh/config
1:Host gofrado-app
4:  IdentityFile ~/.ssh/gofrado_app
7:Host gofrado-service
10:  IdentityFile ~/.ssh/gofrado_service
13:Host gofrado-team
16:  IdentityFile ~/.ssh/gofrado_team
19:Host gofrado-runs
22:  IdentityFile ~/.ssh/gofrado_runs
celebrimbor@menglou-6 ~ %
celebrimbor@menglou-6 ~ %
```
- [x] For each `IdentityFile` it names: `cd ~ && ssh -T -o IdentitiesOnly=yes -i <that file> git@github.com`. A deploy key answers with a repository's name (e.g. "Hi gofrado/app!"); note which file answers for which repository
```
celebrimbor@menglou-6 ~ % cd ~ && ssh -T -o IdentitiesOnly=yes -i ~/.ssh/gofrado_app git@github.com
cd ~ && ssh -T -o IdentitiesOnly=yes -i ~/.ssh/gofrado_service git@github.com
cd ~ && ssh -T -o IdentitiesOnly=yes -i ~/.ssh/gofrado_team git@github.com
cd ~ && ssh -T -o IdentitiesOnly=yes -i ~/.ssh/gofrado_runs git@github.com
Hi gofrado/app! You've successfully authenticated, but GitHub does not provide shell access.
Hi gofrado/service! You've successfully authenticated, but GitHub does not provide shell access.
Hi gofrado/team! You've successfully authenticated, but GitHub does not provide shell access.
Hi gofrado/runs! You've successfully authenticated, but GitHub does not provide shell access.
```
**For each of `app`, `service` and `team` (not `runs`), one at a time**
- [x] At GitHub, signed in as yourself: the repository → Settings → Deploy keys. Note its title, then delete it. Afterwards no deploy key with write access stands on that repository
- [x] On the Studio, copy the public half of the same key (the file ending `.pub`; it is not secret, and this does not print it): `cd ~ && pbcopy < .ssh/<the file>.pub`
- [x] Signed in as `gofrado-machines`: profile picture → Settings → SSH and GPG keys → New SSH key. Title `studio <repository>`, type "Authentication Key", paste, Add SSH key
- [x] On the Studio: `cd ~ && ssh -T -o IdentitiesOnly=yes -i <that file> git@github.com` must now say "Hi gofrado-machines!"
```
celebrimbor@menglou-6 ~ % cd ~ && ssh -T -o IdentitiesOnly=yes -i ~/.ssh/gofrado_app git@github.com
cd ~ && ssh -T -o IdentitiesOnly=yes -i ~/.ssh/gofrado_service git@github.com
cd ~ && ssh -T -o IdentitiesOnly=yes -i ~/.ssh/gofrado_team git@github.com

Hi gofrado-machines! You've successfully authenticated, but GitHub does not provide shell access.
Hi gofrado-machines! You've successfully authenticated, but GitHub does not provide shell access.
Hi gofrado-machines! You've successfully authenticated, but GitHub does not provide shell access.
```
**The lock's test, once** (what we want: refused)
- [x] `cd /tmp && git clone --depth 1 git@<the alias for app>:gofrado/app.git lock-test-app` (the alias as `.ssh/config` names it)
```
celebrimbor@menglou-6 ~ % cd /tmp && git clone --depth 1 git@gofrado-app:gofrado/app.git lock-test-app
Cloning into 'lock-test-app'...
remote: Enumerating objects: 1483, done.
remote: Counting objects: 100% (1483/1483), done.
remote: Compressing objects: 100% (1302/1302), done.
remote: Total 1483 (delta 149), reused 999 (delta 131), pack-reused 0 (from 0)
Receiving objects: 100% (1483/1483), 2.83 MiB | 3.80 MiB/s, done.
Resolving deltas: 100% (149/149), done.
```
- [x] `cd /tmp/lock-test-app && git commit --allow-empty -m "lock test, to be refused"`
- [x] `cd /tmp/lock-test-app && git push origin HEAD:main`: **right:** refused, naming a rule. If it goes through, tell me at once: `main` of `app` then holds one empty commit, which harms nothing, and I write the line that takes it out
```
celebrimbor@menglou-6 lock-test-app % cd /tmp/lock-test-app && git push origin HEAD:main
Enumerating objects: 1, done.
Counting objects: 100% (1/1), done.
Writing objects: 100% (1/1), 216 bytes | 216.00 KiB/s, done.
Total 1 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)
remote: error: GH013: Repository rule violations found for refs/heads/main.
remote: Review all repository rules at https://github.com/gofrado/app/rules?ref=refs%2Fheads%2Fmain
remote:
remote: - Cannot update this protected ref.
remote:
To gofrado-app:gofrado/app.git
 ! [remote rejected] HEAD -> main (push declined due to repository rule violations)
error: failed to push some refs to 'gofrado-app:gofrado/app.git'
```
- [x] `cd /tmp && rm -rf lock-test-app` (afterwards nothing of the test stands on the Studio)
> The steps above were done for `app`, `service`, and `team`, but not for `runs`. There is a read-only deploy key “workshop” in `gofrado/runs`, should I delete it? 

> [!NOTE] Claude
> **The lead, 8 December, 03:36:** No, keep it: the Studio's runner reads the queue with it, and a read-only key cannot push, so the lock has nothing to stop there. **Part B is done, by your outputs above:** the three keys answer "Hi gofrado-machines!", and the push to `main` of `app` was refused by the rule (GH013, "Cannot update this protected ref"). The lock now stops the Studio's keys as well as the push tool does. I took `runs/STOP` away at 03:36; the queue goes on (D-18's check, C-26-fix-1).

**One narrowing I suggest** (your choice; it costs nothing)
- [x] `gofrado-machines` has Write on `runs`, which no machine needs: the Studio reads `runs` with its read-only key, and the Linux runner reads `android`. With Write there, a key of the Studio's could in principle queue sessions. As yourself: `gofrado/runs` → Settings → Collaborators and teams → `gofrado-machines` → Read. Afterwards it can read `runs` and not write it

Then tell me "part B done", and I write "runs/STOP" away again.
