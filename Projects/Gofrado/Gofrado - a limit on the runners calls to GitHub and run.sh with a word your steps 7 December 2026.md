# Gofrado: a limit on the runner's calls to GitHub, and run.sh with a word; your steps (7 December 2026)
#gofrado/workshop

**Kept by the lead** (https://claude.ai/code/session_01AyWSDb2CB4jkd1YN6HESk8). Written on 7 December 2026 at 15:23, for your answer 226 (a). Listed in [[Gofrado - all the notes|Gofrado: all the notes]].
> [!NOTE] Claude
> [!NOTE] Claude
> **Installed by you at 01:26 on 9 December 2026** (read by the lead at 01:28): settings `2b2058b1`, standing rules `1a48a391`, runner, push and fetch `ec4224e5 4c25e193 32e7d25e`, fold tool `d41d045c`; the runner's line "at most 200 a day, 5 at once, one in a room" (01:27:18). STOP taken away at 01:29; the probe P-25 queued in builder-3.

> **The lead of run 24 (https://claude.ai/code/session_01AyWSDb3hxS1J1WxF5uZTBg), 9 December 2026, 01:13: still to do, and still right.** Your Studio's `/usr/local/gofrado/run` is dated 4 December 22:31, so nothing here is installed yet (part B, done yesterday, was the keys). The folder on your MacBook was read again: the five files' fingerprints are those of step 3 below (`2b2058b1`, `1a48a391`, `ec4224e5 4c25e193 32e7d25e`). The push and the fetch are the same as those installed on 4 December, so the install does not touch what part B did (part B changed only which GitHub account holds the keys). Step 2's copy line is rewritten to begin with your MacBook's full path. When: with no session under way; write "walls now" in the lead's chat and I put a STOP in `runs` and tell you when the last session has ended.

## In short

- **Two changes to the Studio's walls are written and tried. Nothing is installed until you run the steps below, with the runner stopped.** About ten minutes of yours, tonight after the run's end at 23:00, or tomorrow before the next run opens.
- **The runner** no longer stands still when a call to GitHub does not come back. The queue's pull, a room's fetch and the telling of the lead each end after 180 seconds and are tried again at the next look.
- **The settings** let `sh app/Checks/run.sh` out of the sandbox with a word after it too (`only=<names>`, `afresh`), as the bare run already is. The rooms' rules change only after a probe has tried it there.
- The record is the last entry of `README.md` in `duo-team/claude-code/` on your MacBook. The files as they were are in its `_to_delete/`.

## What was tried, and what was not

- [x] The runner's own check, in my Linux container. The check as it stood holds on the runner as it stood. The new check, with four more groups, holds on the new runner: all thirteen groups, in five and a half minutes. The new check fails five times on the old runner
- [x] One fault of my own, found by that check and mended: my first form ended a call in a way the container's shell does not take, so the call ran on. The mended form is the one in the folder
- [ ] Not tried: the new runner under the Studio's own shell (step 2 tries it); a real call to GitHub that does not come back; how Claude Code's sandbox there takes the new pattern (the probe after the install tries it)

## Your steps

**1. Stop the runner (in its tmux window on the Studio)**

- [ ] Only when no session is under way. After 23:00 the runner starts nothing new, and I say in [[Gofrado - waiting for you|Gofrado: waiting for you]] when the line is done. Then Ctrl-C

**2. The copy, and the runner's check under the Studio's own shell (the check is optional, about six minutes)**

- [x] On the MacBook:
```
cd /Users/chen && scp -r /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-team/claude-code STUDIO:claude-code-1207
```
STUDIO is what you type after `ssh` for your own user there
- [ ] On the Studio, as yourself. It works only in a scratch folder of its own. Right: its last line is "All of the runner's cases held."
```
cd ~/claude-code-1207 && sh check-run.sh tools/run
```
- [ ] If it ends otherwise, stop there and send me its last lines. Nothing is installed yet, and the runner can be started again as it was (step 4)

**3. The install (on the Studio, as yourself)**

- [x] Run it:
```
cd ~/claude-code-1207 && sudo sh install-as-admin.sh
```
- [x] It ends with four lines. They should read as below; tell me if any differs
  - the settings: `2b2058b1`
  - the standing rules: `1a48a391`
  - the runner, the push and the fetch: `ec4224e5 4c25e193 32e7d25e`
  - the fold tool: `d41d045c`

**4. Start the runner (as `celebrimbor`, in the runner's tmux window)**

- [x] As you started it last; if your line differed, use yours:
```
cd ~ && GOFRADO_RUN_AT_ONCE=5 GOFRADO_RUN_A_DAY=200 caffeinate -is /usr/local/gofrado/run
```
Its line that begins "watching" should end "at most 200 a day, 5 at once, one in a room"
- [x] Tell me "walls installed"

## What I do then

- [ ] In the next run, a probe (P-25) runs `sh app/Checks/run.sh only=n25` and `sh app/Checks/run.sh afresh` in a room and says what came
- [ ] If both run, `team/rules/common.md` lets the rooms use the two words
- [ ] The first time GitHub does not answer, the runner's log says "ended at its limit"; I look in `logs/runner.md` for the gap it used to leave
