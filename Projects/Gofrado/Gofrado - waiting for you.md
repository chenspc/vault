# Gofrado: waiting for you
#gofrado/start

**Kept by the Claude lead** (https://claude.ai/code/session_01AyWSDZnVPQVfNzDM6NvZyT). Only what is yours to do or answer, the most useful first.

==Last brought up to date: 27 December 2026, 02:24 UTC, by the Claude lead==

**Where things are:** a few short steps, below; nothing is held up by them. Your iPhone has **0.75.0**, **0.78.0 comes next, on Sunday (step 4),** and your Pixel `3d14fef3` by your tick; Android 0.6.0 is ready for it (step 10). The service is 0.59.1. Run 34 goes on until the end of 3 January.

## Three cares, until I say they are mended

- **Until 0.77.0 is on every device of yours: give Gofrado a few seconds after you open it** before you change anything. While it brings your devices in step, an older copy can take the place of what you change
- **Do not delete Gofrado from either phone.** Put on again, it would not find its own things in Dropbox
- **On the iPhone, if a book's Chapters page reached from Your Mac shows an error at the top,** leave it and open it again before you add anything. What you add there can replace the list your Mac holds

## Yours alone, no machine can do it

- [x] **1. The one line on your MacBook:** done, 14:24. The name was made up; I lifted the stop at 14:24, and Google's check of 0.77.0 begins

- [ ] **4. 0.78.0 to TestFlight: not yet, later on Sunday (one line, `chen testflight`).** If 0.77.0 is not up already, leave it: 0.78.0 holds all of it, with its icon and a mended fault of the sync. **Until then,** if something from another device seems missing, close Gofrado fully and open it again. The iPad first, the iPhone a day later. First step 6, which brings `chen testflight` to your MacBook

- [ ] **6. On your MacBook, two lines (3 min):**
    - The new Command Centre, now also with "How the leads are doing" on its Leads page: `chen update && chen cc`
    - 90 minutes for Linux builds, safe while they run: `chen pollers; ssh oberon@uranus 'export XDG_RUNTIME_DIR=/run/user/$(id -u); cp ~/channel/bin/tools/channel-systemd/gofrado-channel-claude@.service ~/.config/systemd/user/ && systemctl --user daemon-reload && echo done'` (say yes to its question; it ends with "done". That agy is busy and "not moved" does not matter)

- [x] **7. The Studio's disk keeper:** in place, 26 December 05:46. It looks every three hours and acts only under 120 GB free. To take it away, from your MacBook: `ssh -t chen@menglou 'sudo sh ~/studio-disk/install.sh uninstall'`

- [x] **9. The rules file:** no answer needed. Your answer 481 already allows it; I should not have asked

- [ ] **10. Android 0.6.0 on your Pixel, when it suits you (5 min; the Pixel on its cable, on the Linux machine as before).** One install instead of three: 0.4.0, 0.5.0 and 0.6.0 together. It goes over what is there and keeps everything; never remove the old one first. First, Settings, "Export everything".
```
cd ~/Code/android-try && git fetch origin && git checkout --detach 9352e182 && /opt/android-sdk/platform-tools/adb devices && ANDROID_HOME=/opt/android-sdk ./gradlew --no-daemon installDebug
```
    - New: ten themes (Settings, Look, "Theme"), your bookcases to look at, streaks of your own, articles in the Library with their notes, "Change the word" on a card, the settings of a sitting under its gear, thoughts shared as Markdown. Nothing half typed is lost when the app is closed

- [ ] **11. Seven small questions, with drawings (5 min):** https://claude.ai/artifact/GrmYRfEGXXdeDAQCDa1rpK . Each shows a page today and as proposed, with my suggestion. "Yes to all" is a full answer; or "all but 1". They are for the pieces after 0.77.0 that make your pages work without the Mac, so nothing waits before this evening

- [ ] **12. One rulebook (one yes; no hurry).** You asked where it stands: the paper is written and Google checked it. It found 25 places where an old file says something else than your newer answers; for example, one still lets a Claude session clear what Claude built. **May I bring the old files in line with your answers, so that each rule stands in one place?** No rule of yours changes. Every edit is checked by Google first, and anything that is a real choice comes to you as its own question

- [ ] **13. One question about a thin line (1 min; your yes of 18:01 to the themes on the Pixel stands):** https://claude.ai/artifact/RqAGGQyGmj557L8ickmiHC . The question: may the line between rows be a little darker by day? I suggest yes. And say if one of the ten looks wrong to you; Moss changed most since its first version. They reach the Pixel first, in 0.6.0, then the iPhone

- [ ] **14. One new page to look at (1 min):** https://claude.ai/artifact/7DiFsdgtKKcXKkEDfypf67 . "Keep in step" on the iPhone; you have said yes to the other two, the Pixel's. "All good" is a full answer; each goes in only after you have seen it

- [x] **15. "Change the word" on a card:** your yes, 18:01. Android 0.5.0 and 0.6.0 are on `main`

- [ ] **16. A new lead chat, by your hand (1 min).** The chat that should have opened by itself at 15:06 had not begun by 15:39. Open a new chat in the project and paste the five lines from [[Gofrado - the lead chat made light 26 December 2026]]. If the other one has begun by then, the second sees its name in the hand-over file and changes nothing

- [ ] **17. The test robot on the Studio (10 min, by day, no hurry).** Merged at 23:15 on your yes. Three steps: [[Gofrado - the test robot, your steps 27 December 2026]]

- [ ] **18. The four pictures, a yes to each or one to all (2 min).** They are in the chat: `N-329.jpg`, `N-330.jpg`, `A-573-sheet.jpg` (its reminder asks Android for two permissions: to show a notice, and to set it again after a restart), `A-574-sheet.jpg`. Nothing of them goes in before your word

- [ ] **19. Three more pictures, all in the chat (3 min):** `a575.png`, your own line of shelves on the Pixel; `a578.jpg`, a card asked meaning by meaning (a card joined from two is then due when either meaning is); `a579.jpg`, a highlight of any length, your idea of the 23rd. The themes on the iPhone (`n333.jpg`) need no answer yet: a tap does not change every colour at once, and a new picture comes when it does

- [x] **8. The Studio's two hours a session:** done, 27 December 02:19

- [x] **5. Free the Studio's disk:** done, 04:29

## What comes to you next (nothing to do yet)

- **0.78.0, on Sunday,** once both checks have passed: `chen testflight`. I tell you in the chat
- **The Mac's service 0.60.0 is on GitHub, not yet for you.** It gives the phone more of what the Mac holds, and the app that can read it comes some days later. **Please do not install the service until I send the steps**

- **0.77.0 is ready (14:52).** It is your next install; please leave 0.76.0 out
- **What 0.77.0 brings you:** a change of yours is no longer replaced by an older copy while your devices sync (the first care above); **what you change on another device comes in by itself while Gofrado is open,** within about half a minute (I had told you that this comes later; it is in already); "Kept for later" on Home; your highlighters, your notes, the reading reminder and Captured's four kinds on your own pages
- **Two things to know of 0.77.0:** on the opened Duo, "Captured words" beside Capture still shows words alone; folded, it opens all four kinds. And if your Mac is off on a morning before it chose that day's articles, the phone no longer chooses them by itself: it did so with no switch to stop it. The switch and the choosing come back together
- **After that:** the "Keep in step" sheet (its pictures come to you first), "Undo" after "Later", an article's "Where" as a slide bar, "Remove" on a thought. Then your pages on the phone's own data, so that they need no Mac
- **All ten themes** go in, as you said

**Everything else that stood here is put away,** and nothing waits for it: [[Gofrado - put away, nothing waits for this]]. Read it only if you feel like it.

**What was done before:** [[Gofrado - waiting for you, what was done until 25 December 2026 archive]], and [[Gofrado - waiting for you as it stood until 21-05 on 23 December 2026 archive]].
