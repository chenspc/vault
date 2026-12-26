# Gofrado: waiting for you
#gofrado/start

**Kept by the Claude lead** (https://claude.ai/code/session_01AyWSDZnVPQVfNzDM6NvZyT). Only what is yours to do or answer, the most useful first.

==Last brought up to date, the whole note: 26 December 2026, 08:42 UTC, by the Claude lead==

**Where things are:** a few short steps, below; nothing is held up by them. Your iPhone has **0.75.0** and your Pixel the newest Android (`3d14fef3`, by your tick). The service is 0.59.1. Run 34 is open until 23:00 on 27 December.

## Three cares, until I say they are mended

- **Give Gofrado a few seconds after you open it** before you change anything. While it brings your devices in step, an older copy can take the place of what you change
- **Do not delete Gofrado from either phone.** Put on again, it would not find its own things in Dropbox
- **On the iPhone, if a book's Chapters page reached from Your Mac shows an error at the top,** leave it and open it again before you add anything. What you add there can replace the list your Mac holds

## Yours alone, no machine can do it

- [ ] **1. First, please: one line on your MacBook, and paste me what it prints (1 min).** At 08:30 the privacy guard found something shaped like a machine's name in the test robot's new code, sent nothing, and stopped every Google job and the Linux ones. **0.77.0 waits for it,** since Google's check cannot begin. It is most likely a made-up name in a test, as this morning; the line looks, and prints no name:

```
ssh oberon@uranus 'B=bbc6a420e87701969a4395718ed80906dc6880ee; T=a96e212383506407953f0658878bbc6453be40f2; S=$(tailscale status --json 2>/dev/null | python3 -c "import json,sys; print(json.load(sys.stdin)[\"MagicDNSSuffix\"])" 2>/dev/null); R=; for d in ~/channel/sandbox*/* ~/channel/team*; do git -C "$d" cat-file -e $T 2>/dev/null && R=$d && break; done; [ -n "$R" ] || { echo "NOT FOUND"; exit; }; n=0; for h in $( { git -C "$R" log --no-ext-diff --no-renames --root -a -p $B..$T; git -C "$R" log --name-only $B..$T; } | grep -aoiE "[a-z0-9][a-z0-9-]*(\.[a-z0-9-]+)+\.ts\.net" | grep -viE "(^|\.)example\.ts\.net$" | sort -fu); do n=$((n+1)); [ -n "$S" ] || { echo "cannot tell"; continue; }; case "$h" in *"$S") echo REAL;; *) echo "made up";; esac; done; echo "names looked at: $n"'
```

- [ ] **4. TestFlight:** steps 1 to 3 are done. What is left is sending the build up (10 min), **when I say that 0.77.0 is ready:** [[Gofrado - TestFlight, your steps 25 December 2026]]

- [ ] **6. On your MacBook, two lines (3 min):**
    - The new Command Centre, now also with "How the leads are doing" on its Leads page: `chen update && chen cc`
    - 90 minutes for Linux builds, safe while they run: `chen pollers; ssh oberon@uranus 'export XDG_RUNTIME_DIR=/run/user/$(id -u); cp ~/channel/bin/tools/channel-systemd/gofrado-channel-claude@.service ~/.config/systemd/user/ && systemctl --user daemon-reload && echo done'` (say yes to its question; it ends with "done". That agy is busy and "not moved" does not matter)

- [x] **7. The Studio's disk keeper:** in place, 26 December 05:46. It looks every three hours and acts only under 120 GB free. To take it away, from your MacBook: `ssh -t chen@menglou 'sudo sh ~/studio-disk/install.sh uninstall'`

- [x] **9. The rules file:** no answer needed. Your answer 481 already allows it; I should not have asked

- [ ] **10. Android 0.4.0 on your Pixel, when it suits you (5 min; the Pixel on its cable, on the Linux machine as before).** New since what you have: nothing half typed is lost when the app is closed, a book's pages already saved are not offered again, and a change from one phone never wins only because it was sent later. Both families passed it. It installs over what is there and keeps everything: `cd ~/Code/android-try && git fetch origin && git checkout --detach 590826d0 && /opt/android-sdk/platform-tools/adb devices && ANDROID_HOME=/opt/android-sdk ./gradlew --no-daemon installDebug`

- [ ] **11. Seven small questions, with drawings (5 min):** https://claude.ai/artifact/GrmYRfEGXXdeDAQCDa1rpK . Each shows a page today and as proposed, with my suggestion. "Yes to all" is a full answer; or "all but 1". They are for the pieces after 0.77.0 that make your pages work without the Mac, so nothing waits before this evening

- [ ] **12. One rulebook (one yes; no hurry).** You asked where it stands: the paper is written and Google checked it. It found 25 places where an old file says something else than your newer answers; for example, one still lets a Claude session clear what Claude built. **May I bring the old files in line with your answers, so that each rule stands in one place?** No rule of yours changes. Every edit is checked by Google first, and anything that is a real choice comes to you as its own question

- [ ] **13. The ten themes, drawn, and one question about a thin line (3 min):** https://claude.ai/artifact/RqAGGQyGmj557L8ickmiHC . The question: may the line between rows be a little darker by day? I suggest yes. And say if one of the ten looks wrong to you; Moss changed most since its first version. They reach the Pixel first, in 0.6.0, then the iPhone

- [ ] **14. Three new pages to look at (3 min):** https://claude.ai/artifact/7DiFsdgtKKcXKkEDfypf67 . "Keep in step" on the iPhone, the themes' page and your bookcases on the Pixel. "All good" is a full answer; each goes in only after you have seen it

- **8. The Studio's two hours a session: not yet, I tell you when.** The program that starts the sessions reads its limit only when it starts, and stopping it ends whatever is running. So I first let the rooms run empty, after 0.77.0's checks. Then, in its window on the Studio: Ctrl-C, and this line: `cd ~ && GOFRADO_RUN_AT_ONCE=6 GOFRADO_RUN_A_DAY=200 GOFRADO_RUN_LIMIT=7200 caffeinate -is /usr/local/gofrado/run`

- [x] **5. Free the Studio's disk:** done, 04:29

## What comes to you next (nothing to do yet)

- **0.77.0 is your next install. Please leave 0.76.0 out.** With your Mac set up, 0.76.0 has no way to your highlighters, to your notes on books and articles, or to the reading reminder: you reached them by "On this iPhone", and that choice is gone there. They stay on the phone all the same. I found this at 03:55 and hold 0.77.0 until your own pages lead to them
- **0.77.0 needs one more piece (05:55):** your highlighters and notes are built. Still to come before you get it: "Remind me to read", the settings of Claude on this iPhone (your key among them), and Captured's four kinds. The check of the first half then found that your highlighters cannot be reached on the opened Duo while your Mac is away, and that some notes are hidden at that time too; both are being mended. So late morning now, about 10:00 to 11:00
- **What 0.77.0 brings you:** a change of yours is no longer replaced by an older copy while your devices sync (the first care above); **what you change on another device comes in by itself while Gofrado is open,** within about half a minute (I had told you that this comes later; it is in already); "Kept for later" on Home; your highlighters, your notes, the reading reminder and Captured's four kinds on your own pages
- **A correction:** I told you several times that Captured's four kinds were in 0.77.0. They were there only with no Mac set up. They are being brought to your page now
- **After that:** the "Keep in step" sheet (its pictures come to you first), "Undo" after "Later", an article's "Where" as a slide bar, "Remove" on a thought. Then your pages on the phone's own data, so that they need no Mac
- **All ten themes** go in, as you said

**Everything else that stood here is put away,** and nothing waits for it: [[Gofrado - put away, nothing waits for this]]. Read it only if you feel like it.

**What was done before:** [[Gofrado - waiting for you, what was done until 25 December 2026 archive]], and [[Gofrado - waiting for you as it stood until 21-05 on 23 December 2026 archive]].
