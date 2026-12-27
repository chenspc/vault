# Gofrado: waiting for you
#gofrado/start

**Kept by the Claude lead** (https://claude.ai/code/session_01AyWSDZnVPQVfNzDM6NvZyT). Only what is yours to do or answer, the most useful first.

==Last brought up to date: 27 December 2026, 18:22 UTC, by the Claude lead==

**Where things are:** 0.79.0 is built and read clean on your MacBook but not confirmed at Apple (step 0); then the iPad, and the iPhone (0.75.0) a day after it (step 1). Your Pixel has 0.6.1, and 0.7.1 is ready for it (step 2). The service on your Mac is 0.59.1, and 0.61.0 comes after the phones (step 9). Run 34 goes on until the end of 3 January.

## Three cares, until I say they are mended

- **Until 0.78.1 or later is on every device of yours: give Gofrado a few seconds after you open it** before you change anything. While it brings your devices in step, an older copy can take the place of what you change
- **Do not delete Gofrado from either phone.** Put on again, it would not find its own things in Dropbox
- **On the iPhone, if a book's Chapters page reached from Your Mac shows an error at the top,** leave it and open it again before you add anything. What you add there can replace the list your Mac holds

## The new version, and your MacBook

- [x] **0.78.1 sent to Apple:** ready there, 27 December 12:49 (your message)
- [x] **0.78.1 on the iPad, from TestFlight:** done, 27 December 13:11. Apple's question about encryption is answered by you, and from 0.79.0 the app answers it itself (answer 621)
- [x] **The MacBook's line for the ninety minutes:** done, 27 December 16:20
- [ ] **0. 0.79.0 to TestFlight, from Xcode's own window (5 min, then Apple's wait).** `chen testflight` made the archive and read it clean, but Xcode's command line could not use your Apple account, so nothing is confirmed sent
    - Xcode, Window, Organizer, Archives, Gofrado: the one that says **0.79.0 (7900)**. Distribute App, **"TestFlight Internal Only"**, Distribute
    - If it says that build 7900 is there already, it had arrived: nothing more to do. If it asks you to sign in, do it in Xcode, Settings, Accounts, then Distribute again
    - Then Apple's email, or TestFlight itself showing 0.79.0
- [ ] **1. The iPad today, the iPhone tomorrow (5 min each).** The iPad: "Export everything", then TestFlight, Update, and look that your things are all there. The iPhone tomorrow, straight to 0.79.0: "Export everything", then TestFlight, Install, **over** the one that is there. Never delete the app first
    - If you keep in step by iCloud, the two do not see each other's changes until both come from TestFlight: Apple keeps a separate database for it, which fills again by itself
- [ ] **2. Android 0.7.1 on the Pixel (5 min).** On the Pixel first: Settings, "Export everything". Then the Pixel on its cable at the Linux machine, `ssh chen@uranus`, and this one line; it ends in `BUILD SUCCESSFUL`:
```
cd ~/Code/android-try && git fetch origin && git checkout --detach ec40d516 && /opt/android-sdk/platform-tools/adb devices && ANDROID_HOME=/opt/android-sdk ./gradlew --no-daemon installDebug
```
    - It goes over 0.6.1 and keeps everything. **If it says `INSTALL_FAILED_UPDATE_INCOMPATIBLE`: stop,** and paste it to me; never uninstall Gofrado

## To look at

- [ ] **13. The four answer buttons, in the nine themes (2 min):** the picture `four-answer-buttons.jpg` is in the lead's chat, 27 December 17:04. Two choices: **(1)** the calm way or the bolder way, for the eight themes that are new to you; I suggest calm. **(2)** Gofrado, your default: leave its buttons as your phones have them now, or take the calm ones too

## Once the iPhone and the iPad both come from TestFlight (tomorrow, most likely)

- [ ] **9. The Mac's service 0.61.0 (about 5 min).** It was tried beside 0.77.0 and 0.78.1, not beside the 0.75.0 that your iPhone has now, and it writes your phone's articles to the Mac; so it goes last. One line at a time, each only if the one before went well:
    - `cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git rev-parse --short HEAD && git pull --ff-only && grep '^version' pyproject.toml`
        - Keep the seven letters it prints first: they are the way back. The last line must say `version = "0.61.0"`
    - `cd /Users/chen && launchctl bootout gui/$(id -u)/local.duo-service ; sleep 2 ; if [ -f /Users/chen/.config/gofrado-service/env ]; then grep -Ec '^[[:space:]]*(GOFRADO|DUO)_STATE_DIR=' /Users/chen/.config/gofrado-service/env || true; else grep -Ec '^[[:space:]]*(GOFRADO|DUO)_STATE_DIR=' /Users/chen/.config/duo-service/env || true; fi`
        - It must print `0`. If it prints anything else, stop and tell me
    - `cd /Users/chen/.local/share/duo-service && test ! -e state-before-0.61.0 && cp -Rp state state-before-0.61.0 && cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ./deploy/install.sh`
        - It ends with "Done. duo-service 0.61.0 now starts at login"
    - What it brings: a title you correct in an article stays corrected; the phone can be given every book your Mac holds; pages logged late are counted on their own day (the last two are used by the next versions of the app)

## No hurry

- [ ] **10. A new lead chat, by your hand (1 min).** Not today: tell me when you would like it, and I will say when the moment is quiet. The five lines are in [[Gofrado - the lead chat made light 26 December 2026]]

## What comes to you next (nothing to do yet)

- **Android 0.8.0:** a tap says what a word means, "Next page", e-book parts, chapters and names; its pictures come to you first. **Not before 29 December, evening:** a second reading found 15 faults, now being mended, and Google's check waits for its week
- **0.80.0 after it:** a changed article stays changed, a book added on two devices shows once, and the sentences that were not true put right. **The same evening at the earliest:** 22 faults found by a second reading; the ones new in it are mended first
- **Nine small questions about the workshop's rules** come as one page, later this week. Nothing waits for them

**Done since 26 December, and taken off this note:** the line on your MacBook, the Studio's disk keeper, the rules file, Android 0.6.1, the seven small questions, one rulebook, the darker thin line, the Pixel's two pictures, "Change the word", the test robot, the seven pictures. **And on 27 December:** the next shape (620), Apple's question (621), the ten small changes, the nine themes, "Keep in step" on the iPhone, the two Library questions, the page number on "Next page", the website, the two MacBook lines (622).

**Everything else that stood here is put away,** and nothing waits for it: [[Gofrado - put away, nothing waits for this]]. What was done before: [[Gofrado - waiting for you, what was done until 25 December 2026 archive]].
