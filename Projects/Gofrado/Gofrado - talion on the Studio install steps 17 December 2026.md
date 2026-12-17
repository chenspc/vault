Written at 18:34 UTC by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD), from `team` `tools/gofrado-agy/INSTALL.md` on `piece/T-10-fix-1` (agy's build) and the two Fable reviews: `reviews/T-10.md` (fails, 17:48) and `reviews/T-10-fix-1.md` (**passes with a fix**, 18:23: "May you install from `piece/T-10-fix-1`? Yes").

**How to use this note:** the commands are in `INSTALL.md`, in your Studio admin checkout of `team` after the merges. This note is the order, what to check at each step, and where to stop. Don't paste a token, the `gofrado-machines` address or a password into a chat or a note.

## Decided along the way

- [x] The user is `talion` (answer 330); it reads `app`, `service` and `team` only (331)
- [x] It signs in with your own Google account if the scope check passes (332); `uv` by `curl` as `talion` is fine (339); SSH from the MacBook is tested at step 8 (339)
- [x] Finding A of the second review (`pf-check` counting a time-out as "blocked") is mended in T-10-fix-2 before `talion`'s lane runs without you. It doesn't hold up the install

## 0. Before (you, on the MacBook)

- [x] `chen merge team 48`, then `chen merge team 52` (T-10, then its fix), then `chen update`
- [x] The Studio's rooms idle: no Studio run while you install (INSTALL.md step 1 asks for it)
- [ ] On the Mac Studio, as your admin user (NoMachine or SSH): your admin checkout of `team` is at `~/Code/team` (INSTALL.md's `TEAM_SRC`). If it isn't there: `git clone https://github.com/gofrado/team.git ~/Code/team`

## 1. The user and the homes (INSTALL.md step 1)

- [ ] Run step 1 (1a to 1c). At `-password -`, type a long random password and don't keep it: you'll reach `talion` by `sudo -iu talion` and SSH key only
- [ ] The `stat` line prints **700** for your home, `/Users/celebrimbor` and `/Users/talion`. If not: stop

## 2. Root's gate, the token and the mirrors (step 2)

- [ ] On GitHub, signed in as `gofrado-machines`: a fine-grained token, `agy studio talion`, for **`team`, `service` and `app` only**; Contents read and write, Metadata read; nothing else. Note its expiry date here: ____
- [ ] Run step 2's commands. At `sudo nano …/git-credentials`, type the one line it shows with the token, save, close. Nothing is printed
- [ ] `sudo /usr/local/gofrado-agy/fetch all` ends without an error
- [ ] **`visudo -cf` says "parsed OK" before the file is installed. If it complains: stop**; nothing is installed in `/etc/sudoers.d` yet
- [ ] The last line, `sudo -u talion git ls-remote …/app.git refs/heads/main`, prints one line (a hash and `refs/heads/main`)

## 3. GitHub's own rules (step 3: it only looks; nothing is pushed)

- [ ] Run the `gh` loop from the MacBook. For `main` on `app` and `service`: a rule that refuses a push (`pull_request` or `update`), and `gofrado-machines` not among the bypass actors
- [ ] For tags: if there's no active tag ruleset, the local gate is the only wall round tags for this token. **Your choice** (not needed for the install): add a tag ruleset on `app` and `service` later. Tell me and I'll write the steps

## 4. Tools before the wall (step 4)

- [ ] Run 4a. Check that `NOREPLY_EMAIL` is your `…@users.noreply.github.com` address before going on
- [ ] Copy `agy` from the MacBook (`which agy` there) to the Studio, then the commented `sudo install … agy` line; `agy --version` prints 1.5.32 or later
- [ ] 4b as your admin user, **without** `sudo`: `seed-swiftpm` prints the two resolved versions against `Package.resolved`

## 5. The proxy and the network wall (step 5)

- [ ] 5a: `agy-proxy.py --self-check` passes as `nobody`
- [ ] 5b: `plutil -lint` says OK
- [ ] 5c: both `pfctl -vnf` runs (the anchor, then `/etc/pf.conf`) parse without an error **before** `pfctl -E -f` loads them. If either complains: stop, and `/etc/pf.conf.bak-…` is your old file

## 6. The Google sign-in, with the scope check (step 6)

- [ ] `agy login --no-browser` as `talion` prints a Google address. **Don't open it yet**
- [ ] In a second terminal: `check-oauth-scopes.py --auth-url '…'`. **`STOP`: Ctrl-C, and tell me** (a machine account instead). **`PASS`:** expected; agy found the CLI asks for sign-in, its own settings and `cloud-platform`, and nothing of Drive, Gmail, Calendar, Photos or Contacts
- [ ] Open the address, check Google's consent screen lists none of those five, sign in, paste the code back; `agy login --status` exits 0
- [ ] Step 6.3: `settings.json` installed and locked (`schg`)

## 7. The probes (step 7)

- [ ] `sudo sh /usr/local/gofrado-agy/probe-walls.sh`: every probe as it expects. Paste me anything marked as failed
- [ ] 7b: (1) runs and passes; (2) to (6) are refused. Paste me the six lines

## 8. The poller, and SSH (step 8)

- [ ] Your MacBook's public key alone in `/Users/talion/.ssh/authorized_keys` (`0700` folder, `0600` file)
- [ ] As `talion`: `install.sh install`, then `install.sh status`
- [ ] On the MacBook: `export GOFRADO_STUDIO_AGY_SSH=talion@menglou` in `~/.zshrc`, `source ~/.zshrc`
- [ ] **Answer 339's test:** `chen pollers status` shows a fourth poller, "Studio (agy)". **If it hangs:** Ctrl-C and tell me; the network wall may be stopping SSH's replies. Step 9 takes everything out again if needed
- [ ] Tell me "talion done": I send its lane a letter and one `app` check of a piece that has already passed, as `oberon` had this afternoon

## 9. If anything goes wrong

- [ ] INSTALL.md step 9 takes it all out: the LaunchAgent, both LaunchDaemons, pf's two lines (checked before `/etc/pf.conf` is replaced), `sudoers`, the scripts, the mirrors and the user. Then revoke the token on GitHub, and take `GOFRADO_STUDIO_AGY_SSH` out of `~/.zshrc`
