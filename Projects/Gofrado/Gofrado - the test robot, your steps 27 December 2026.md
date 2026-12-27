# Gofrado: the test robot, your steps
#gofrado/start

**By the Claude lead** (https://claude.ai/code/session_01AyWSDZnVPQVfNzDM6NvZyT), 26 December 2026, 23:22 UTC. You said yes to the merge and to these steps at 23:14. **On the Studio, in your own admin account** (in front of it, or `ssh chen@menglou` from the MacBook). About 10 minutes, most of it waiting. No hurry, and **by day rather than tonight:** it has never run on a Mac, so the first install is also its first trial, and I would like to be there for it.

**What it is:** a program with no AI that tests each new commit of the app once, so that the Claude rooms and Google need not each do it again. All its files are in `team/tools/robot/`.

## What you allow by typing step 2

- [ ] A new user, `gofrado-robot`: no admin, no login
- [ ] A rule of the Mac's firewall: nothing that this user sends leaves the Studio. Two lines are added to `/etc/pf.conf`; the file as it was is kept
- [ ] **A small program that runs as root every minute.** It fetches `app`, `service` and `team` from GitHub into copies for the robot. It uses the token that is already on the Studio for Google's copies; it reads it and never writes it. No new token, no key
- [ ] The robot itself: up to about 45 minutes of the Studio's processor for each commit, beside the rooms. If the rooms become slow, tell me; it is taken away in one line (below)

## The steps

Stop at anything you do not expect, and send me what it printed.

- [ ] **1. The user.** It asks for your own password, then for a new one for the robot: type anything long, it is never used again
```
cd ~
sudo sysadminctl -addUser gofrado-robot -fullName "Gofrado robot" -home /Users/gofrado-robot -shell /usr/bin/false -password -
sudo createhomedir -c -u gofrado-robot
sudo dscl . -create /Users/gofrado-robot IsHidden 1
```
    You see: that the user was created, then its home (or nothing); the last line prints nothing

- [ ] **2. The install.** It checks first, prints nine numbered lines, and changes nothing until you type `yes`
```
cd ~/Code/team
git fetch -q origin && git checkout -q main && git merge -q --ff-only origin/main && ls tools/robot/install.sh
sudo sh tools/robot/install.sh install
```
    You see: the name of the file; the nine lines; after `yes`, a pause of a minute or more; "all 5 caches ready"; "the wall stands: nothing leaves but the loopback"; and at the end **"robot: in place, behind its wall."** If it stops earlier, its last line says why, and nothing runs

- [ ] **3. Two minutes later, a look**
```
cd ~/Code/team
sh tools/robot/install.sh status
```
    You see: "robot: in place", and "mirrors:" with "fetched: team, service, app". Send me these lines

**To take it away,** at any time: `cd ~/Code/team && sudo sh tools/robot/install.sh uninstall`, then `yes`. Google's own things on the Studio stay as they are.
