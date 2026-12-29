# Gofrado: waiting for you
#gofrado/start

**Kept by the Claude lead** (https://claude.ai/code/session_01AyWSDZnVPQVfNzDM6NvZyT). Only what is yours to do or answer, the most useful first.

==Last brought up to date: 29 December 2026, 03:33 UTC, by the Claude lead==

**Where things are:** 0.79.0 is with Apple; then the iPad, and the iPhone (0.75.0) a day after it (step 1). Your Pixel has 0.7.1. The service on your Mac is 0.59.1, and 0.61.0 comes after the phones (step 9). Run 34 goes on until the end of 3 January.

## Three cares, until I say they are mended

- **Until 0.78.1 or later is on every device of yours: give Gofrado a few seconds after you open it** before you change anything. While it brings your devices in step, an older copy can take the place of what you change
- **Do not delete Gofrado from either phone.** Put on again, it would not find its own things in Dropbox
- **On the iPhone, if a book's Chapters page reached from Your Mac shows an error at the top,** leave it and open it again before you add anything. What you add there can replace the list your Mac holds

## The new version, and your MacBook

- [x] **0.78.1 sent to Apple:** ready there, 27 December 12:49 (your message)
- [x] **0.78.1 on the iPad, from TestFlight:** done, 27 December 13:11. Apple's question about encryption is answered by you, and from 0.79.0 the app answers it itself (answer 621)
- [x] **The MacBook's line for the ninety minutes:** done, 27 December 16:20
- [x] **0.79.0 sent to Apple** from Xcode's Organizer, 27 December 18:24 (your message). When Apple's email comes, or TestFlight shows 0.79.0, step 1
**28 December asks nothing of you.** The iPad when it suits you; the iPhone a day after it; the service after both. All of it can wait until the 29th or later.

- [ ] **1. 0.80.0 to TestFlight, on the MacBook (5 min of yours):** `chen testflight`, answer its two questions. If it ends with "NOT CONFIRMED SENT", as on the 27th: Xcode, Window, Organizer, the archive 0.80.0 (8000), Distribute App, "TestFlight Internal Only"
    - Then, when TestFlight shows it: the iPad first, the iPhone a day after. "Export everything", then Install, **over** the one that is there. Never delete the app first. If 0.79.0 is not on a device yet, skip it
    - If you keep in step by iCloud, the two do not see each other's changes until both come from TestFlight: Apple keeps a separate database for it, which fills again by itself
- [x] **Android 0.7.1 on the Pixel:** done, 27 December 18:25
- [x] **The four answer buttons:** the calm ones for the eight new themes; Gofrado keeps its own (answer 625)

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

- [x] **Book covers:** answered, 27 December 18:45 (629)
- [ ] **10. A new lead chat, by your hand (1 min).** The hand-over is written. This evening after 19:00 or tomorrow before 19:00 is a quiet moment; nothing goes wrong if it is later. The five lines are in [[Gofrado - the lead chat made light 26 December 2026]]

## What comes to you next (nothing to do yet)

- **Android 0.8.0:** a tap says what a word means, "Next page", e-book parts, chapters and names; its pictures come to you first. The faults that three readings found are mended and it is on `main` since 27 December, 23:25. **Google is checking it since 03:04 on the 29th;** your Pixel comes after that
- **Android 0.9.0** is on `main` too since this evening: nine themes, a cover for every book, and the book you are reading on Home, if you want it there. Your Pixel takes 0.8.0 and 0.9.0 in one go, after Google's check
- **0.80.0:** Google has read it and passed it, 29 December, 03:20. It is ready for TestFlight (step 1)
- **"Read first", to try:** the design you went through, built behind one switch under Try out, in three steps. The first comes after 0.81.0
- **Nine small questions about the workshop's rules** come as one page, later this week. Nothing waits for them

**Done since 26 December, and taken off this note:** the line on your MacBook, the Studio's disk keeper, the rules file, Android 0.6.1, the seven small questions, one rulebook, the darker thin line, the Pixel's two pictures, "Change the word", the test robot, the seven pictures. **And on 27 December:** the next shape (620), Apple's question (621), the ten small changes, the nine themes, "Keep in step" on the iPhone, the two Library questions, the page number on "Next page", the website, the two MacBook lines (622).

**Everything else that stood here is put away,** and nothing waits for it: [[Gofrado - put away, nothing waits for this]]. What was done before: [[Gofrado - waiting for you, what was done until 25 December 2026 archive]].
