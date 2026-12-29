# Gofrado: waiting for you
#gofrado/start

**Kept by the Claude lead** (https://claude.ai/code/session_01AyWSDZYQ55FE6p5oyfQ9Jg). Only what is yours to do or answer, the most useful first.

==Last brought up to date: 29 December 2026, 04:51 UTC, by the Claude lead==

**Where things are:** your iPhone and your iPad have 0.80.0, and the service on your Mac is 0.61.0. Your Pixel has 0.7.1. Run 34 goes on until the end of 3 January. ==One line waits for you, with no hurry: step 11.==

## Three cares, until I say they are mended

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

- [ ] **11. One line on your MacBook, any time (you type it and say yes; it may wait up to 45 minutes by itself):** `chen update && chen pollers --wait`
    - Why again: the ninety minutes you gave Google's checks never reached the Linux machine. Your line of 27 December most likely met a check that was running, and left that machine as it was. One check of Android 0.9.0 was cut off at forty minutes tonight because of it
    - It is right when it says "Linux (agy): at team main". If it says "pushed since? run it again", that is fine too: I see from here whether it took

- [x] **Book covers:** answered, 27 December 18:45 (629)
- [x] **10. A new lead chat:** done, 29 December, 04:16

## What comes to you next (nothing to do yet)

- **Android 0.8.0:** a tap says what a word means, "Next page", e-book parts, chapters and names; its pictures come to you first. The faults that three readings found are mended and it is on `main` since 27 December, 23:25. **Google is checking it since 03:04 on the 29th;** your Pixel comes after that
- **Android 0.9.0** is on `main` too since this evening: nine themes, a cover for every book, and the book you are reading on Home, if you want it there. Your Pixel takes 0.8.0 and 0.9.0 in one go, after Google's check
- **0.80.0:** Google has read it and passed it, 29 December, 03:20. It is ready for TestFlight (step 1)
- **"Read first", to try:** the design you went through, built behind one switch under Try out, in three steps. The first comes after 0.81.0
- **Nine small questions about the workshop's rules** come as one page, later this week. Nothing waits for them

**Done since 26 December, and taken off this note:** the line on your MacBook, the Studio's disk keeper, the rules file, Android 0.6.1, the seven small questions, one rulebook, the darker thin line, the Pixel's two pictures, "Change the word", the test robot, the seven pictures. **And on 27 December:** the next shape (620), Apple's question (621), the ten small changes, the nine themes, "Keep in step" on the iPhone, the two Library questions, the page number on "Next page", the website, the two MacBook lines (622).

**Everything else that stood here is put away,** and nothing waits for it: [[Gofrado - put away, nothing waits for this]]. What was done before: [[Gofrado - waiting for you, what was done until 25 December 2026 archive]].
