# Gofrado: runner v6.4 for the Linux rooms, your steps (9 December 2026)
#gofrado #gofrado/linux

The Android lead (https://claude.ai/code/session_01AyWSDcn6QZYwZ1Eck4nyhP), 02:23 on 9 December 2026. Your word: 01:56 and 01:58. On `android` main e97f348. [[Gofrado - all the notes|Gofrado: all the notes]] · [[Gofrado - waiting for you|Gofrado: waiting for you]]

## What changes
- Rooms by name: `builder-<n>`, `reviewer-<n>`, `flex-<n>` (n 1 to 99), and `lead`. No code change to add one.
- A `flex` room takes a check first and a build when no check can start; it never checks a piece it built itself.
- Adding a room: its own clone and a new tmux window. No other room stops.
- Pausing a room from anywhere: its name on a line of `runs/pause.txt` on `main`; it finishes its session and carries on when the line is gone. On the machine: `shared/PAUSE-<room>`.
- Tested by `runs/runner-test.sh`: 109 passed, 0 failed.

## Install, once (as gofrado: `cd / && sudo -iu gofrado`, unless it says "as yourself")
- [x] Stop new starts: `cd /home/gofrado/runner/shared && touch STOP`
- [x] Repeat until it prints nothing: `cd /home/gofrado/runner/shared && ls running`
- [x] Attach, then Ctrl-C in each of the six windows: `cd /home/gofrado && tmux attach -t rooms`
- [x] `cd /home/gofrado/Code/android && git fetch -q origin`
- [x] `cd /home/gofrado/Code/android && git show origin/main:runs/runner.sh > /home/gofrado/runner/runner-v6.4.sh`
- [x] As yourself; it must print `6135604fbe52ed8cb68744df43e825d0a004c6465b5c4061c9b65fbdf8852878`: `cd / && sudo sha256sum /home/gofrado/runner/runner-v6.4.sh`
- [x] As yourself: `cd / && sudo install -o root -g root -m 755 /home/gofrado/runner/runner-v6.4.sh /usr/local/gofrado-android/runner.sh`
- [x] Clone for flex-1: `cd /home/gofrado/Code/rooms && cp -a reviewer-2 flex-1`
- [x] Clone for flex-2: `cd /home/gofrado/Code/rooms && cp -a reviewer-2 flex-2`
- [x] builder-1 window: `cd /home/gofrado && DAILY_MAX=300 STAGGER_SECONDS=30 ROOM=builder-1 /usr/local/gofrado-android/runner.sh`
- [x] builder-2 window: `cd /home/gofrado && DAILY_MAX=300 STAGGER_SECONDS=30 ROOM=builder-2 /usr/local/gofrado-android/runner.sh`
- [x] builder-3 window: `cd /home/gofrado && DAILY_MAX=300 STAGGER_SECONDS=30 ROOM=builder-3 /usr/local/gofrado-android/runner.sh`
- [x] reviewer-1 window: `cd /home/gofrado && DAILY_MAX=300 STAGGER_SECONDS=30 ROOM=reviewer-1 /usr/local/gofrado-android/runner.sh`
- [x] reviewer-2 window: `cd /home/gofrado && DAILY_MAX=300 STAGGER_SECONDS=30 ROOM=reviewer-2 /usr/local/gofrado-android/runner.sh`
- [x] lead window (no `LEAD_CLONE_DIR` needed now): `cd /home/gofrado && DAILY_MAX=300 STAGGER_SECONDS=30 ROOM=lead /usr/local/gofrado-android/runner.sh`
- [x] New window (Ctrl-b c): `cd /home/gofrado && DAILY_MAX=300 STAGGER_SECONDS=30 ROOM=flex-1 /usr/local/gofrado-android/runner.sh`
- [x] New window (Ctrl-b c): `cd /home/gofrado && DAILY_MAX=300 STAGGER_SECONDS=30 ROOM=flex-2 /usr/local/gofrado-android/runner.sh`
- [x] Let them start: `cd /home/gofrado/runner/shared && rm STOP`
- [x] Within about 5 minutes the status page on GitHub says "runner v6.4" (the proof that the new script runs)

## Afterwards, without stopping anything
- Add a room: `cd /home/gofrado/Code/rooms && cp -a reviewer-2 <new name>`, then start `<new name>` in a new window as above.
- Pause or retire a room: its name on a line of `runs/pause.txt` on `main`, or Ctrl-C in its window.

## Open
- [ ] May the Android lead push `runs/pause.txt` (as it pushes `runs/STOP`), to pause and unpause rooms as the queue changes? Your answer: