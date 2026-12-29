# Gofrado: waiting for you
#gofrado/start

**Kept by the Claude lead** (https://claude.ai/code/session_01AyWSDZYQ55FE6p5oyfQ9Jg). Only what is yours to do or answer, the most useful first.

==Last brought up to date: 29 December 2026, 11:05 UTC, by the Claude lead==

**Where things are:** your iPhone and your iPad have 0.80.0, and the service on your Mac is 0.61.0. Your Pixel has 0.7.1. Run 34 goes on until the end of 3 January. ==Three things for you, when it suits you: the Command Centre's line (1 min), three questions just below (2 min), and step 2, the Pixel.==

## Three questions (29 December)

Each has what I suggest; "yes to all three" is enough. Nothing you use today changes by any of them.

- [ ] **A. For a new reader with no Mac: are the day's articles off until they ask?** Today "Find the day's articles" turns itself on when Home is first opened, and fetches six newspapers' feeds (your answer 377, made for you). For a friend who has just read "Nothing is sent anywhere", that is a surprise. *I suggest: off, with a small card on Home that offers it. Yours stays on*
- [ ] **B. For a new reader: does the cards' day start at 06:00?** Yours starts at 18:00, and that is given to everyone now: cards made in the evening are not due the next morning, but at 18:00. *I suggest 06:00 for a new reader. Yours stays 18:00*
- [ ] **C. A phone whose date was wrong for some days, then put right.** *I suggest these five together:*
    - When nobody can know which of two changes came last, both are kept and one line says so; a removal never wins by a guess
    - The phone tells you, where you write, that its date looks wrong
    - It may keep three small lists of its own for this; none is in an export
    - A thing dated far ahead, from a device that is gone, gets two buttons in Settings: "Bring in with today's date" and "Discard"
    - Gofrado put on again after it was removed starts signed out; a backup put on a new phone starts with "Keep in step" off until you have looked

## Five cares, until I say they are mended

- **On the iPhone and iPad, do not open a thought from "Captured"** while your Mac is set up: Gofrado very likely closes. The thought is saved. Mended in 0.81.0
- **An export is whole only when its folder holds `entries.gofrado`,** which is written last. If the phone was full or Gofrado closed on the way, make it again. Mended in 0.82.0

- **Mended on your iPhone and your iPad.** If Gofrado is on another iPad of yours with a version older than 0.78.1: update it, or give it a few seconds after you open it before you change anything there. While it brings your devices in step, an older copy can take the place of what you change
- **Do not delete Gofrado from either phone.** Put on again, it would not find its own things in Dropbox
- **On the iPhone, if a book's Chapters page reached from Your Mac shows an error at the top,** leave it and open it again before you add anything. What you add there can replace the list your Mac holds

## The new version, and your MacBook

- [x] **0.78.1 sent to Apple:** ready there, 27 December 12:49 (your message)
- [x] **0.78.1 on the iPad, from TestFlight:** done, 27 December 13:11. Apple's question about encryption is answered by you, and from 0.79.0 the app answers it itself (answer 621)
- [x] **The MacBook's line for the ninety minutes:** done, 27 December 16:20
- [x] **0.79.0 sent to Apple** from Xcode's Organizer, 27 December 18:24 (your message). When Apple's email comes, or TestFlight shows 0.79.0, step 1
**28 December asks nothing of you.** The iPad when it suits you; the iPhone a day after it; the service after both. All of it can wait until the 29th or later.

- [x] **0.80.0 sent to TestFlight, and on the iPhone:** done, 29 December, 03:54 (your message)
- [x] **1. 0.80.0 on the iPad:** done, 29 December, 04:39 (your message). It was: "Export everything", then TestFlight, Update. Never delete the app first
    - If you keep in step by iCloud: your iPhone now keeps its things in the same place as the iPad, and fills it again by itself. Leave Gofrado open for a few minutes the first time
- [x] **Android 0.7.1 on the Pixel:** done, 27 December 18:25
- [ ] **2. Android 0.9.0 on the Pixel (5 min), 0.8.0 with it.** Google passed both halves at this very version. It goes over 0.7.1 and keeps everything; never uninstall the old one first. On the Pixel: Settings, "Export everything". Then the Pixel on its cable at the Linux machine, `ssh chen@uranus`, and this one line; it ends in `BUILD SUCCESSFUL`:
```
cd ~/Code/android-try && git fetch origin && git checkout --detach ff84a29d && /opt/android-sdk/platform-tools/adb devices && ANDROID_HOME=/opt/android-sdk ./gradlew --no-daemon installDebug
```
- [ ] **3. The Command Centre, brought up to date (1 min).** "What changed", resets that were not due, and what each of agy's jobs is asked. Google passed it; the files are in your folder, the old ones beside them. On your MacBook, one line; the page opens at its end:
```
python3 -c 'import json,os;p=os.path.expanduser("~/Library/Application Support/Gofrado command centre/config.json");d=json.load(open(p));d.setdefault("pressure",{})["reset_feeds"]=True;s=json.dumps(d,indent=2);open(p,"w").write(s)' && chen cc
```
- [x] **The four answer buttons:** the calm ones for the eight new themes; Gofrado keeps its own (answer 625)

## Once the iPhone and the iPad both come from TestFlight (tomorrow, most likely)

- [x] **9. The Mac's service 0.61.0:** done, 29 December, 04:39 (your message). It was tried beside 0.77.0 and 0.78.1, not beside the 0.75.0 that your iPhone had until today, and it writes your phone's articles to the Mac; so it goes last. One line at a time, each only if the one before went well:
    - `cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git rev-parse --short HEAD && git pull --ff-only && grep '^version' pyproject.toml`
        - Keep the seven letters it prints first: they are the way back. The last line must say `version = "0.61.0"`
    - `cd /Users/chen && launchctl bootout gui/$(id -u)/local.duo-service ; sleep 2 ; if [ -f /Users/chen/.config/gofrado-service/env ]; then grep -Ec '^[[:space:]]*(GOFRADO|DUO)_STATE_DIR=' /Users/chen/.config/gofrado-service/env || true; else grep -Ec '^[[:space:]]*(GOFRADO|DUO)_STATE_DIR=' /Users/chen/.config/duo-service/env || true; fi`
        - It must print `0`. If it prints anything else, stop and tell me
    - `cd /Users/chen/.local/share/duo-service && test ! -e state-before-0.61.0 && cp -Rp state state-before-0.61.0 && cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ./deploy/install.sh`
        - It ends with "Done. duo-service 0.61.0 now starts at login"
    - What it brings: a title you correct in an article stays corrected; the phone can be given every book your Mac holds; pages logged late are counted on their own day (the last two are used by the next versions of the app)

## No hurry

- [x] **11. The line on your MacBook for Google's ninety minutes:** done; it took at 04:54

- [x] **Book covers:** answered, 27 December 18:45 (629)
- [x] **10. A new lead chat:** done, 29 December, 04:16

## What comes to you next (nothing to do yet)

- **iPhone 0.81.0:** its last join is being built, with the gaps in its safety closed. Tonight at the earliest, a guess. A tap says what a word means, nine themes, a cover for every book, nothing you type is lost
- **On your three yeses of 05:18 (636 to 638):** the way for me to restart Google's work is being built; the Pixel's page camera begins with its design; "Also here" comes with the cards that show every sentence of a word, after step 1 of "Read first"
- **"Read first", to try:** the design you went through, built behind one switch under Try out, in three steps. The first is built, as 0.82.0, and is being checked and mended; its pictures come to you first
- **Android 0.10.0:** joined; what Google found is being mended, then its pictures come to you
- **Nine small questions about the workshop's rules** come as one page, later this week. Nothing waits for them

**Done since 26 December, and taken off this note:** the line on your MacBook, the Studio's disk keeper, the rules file, Android 0.6.1, the seven small questions, one rulebook, the darker thin line, the Pixel's two pictures, "Change the word", the test robot, the seven pictures. **And on 27 December:** the next shape (620), Apple's question (621), the ten small changes, the nine themes, "Keep in step" on the iPhone, the two Library questions, the page number on "Next page", the website, the two MacBook lines (622).

**Everything else that stood here is put away,** and nothing waits for it: [[Gofrado - put away, nothing waits for this]]. What was done before: [[Gofrado - waiting for you, what was done until 25 December 2026 archive]].
