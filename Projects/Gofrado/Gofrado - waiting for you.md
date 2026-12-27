# Gofrado: waiting for you
#gofrado/start

**Kept by the Claude lead** (https://claude.ai/code/session_01AyWSDZnVPQVfNzDM6NvZyT). Only what is yours to do or answer, the most useful first.

==Last brought up to date: 27 December 2026, 16:05 UTC, by the Claude lead==

**Where things are:** your iPad has 0.78.1 from TestFlight, and 0.79.0 is ready (step 1); your iPhone has 0.75.0 until tomorrow. Your Pixel has 0.6.1; 0.7.0 is on `main` and 0.7.1 in its last check; one install brings both. The service on your Mac is 0.59.1, and 0.61.0 comes after the phones (step 9). Run 34 goes on until the end of 3 January.

## Three cares, until I say they are mended

- **Until 0.78.1 or later is on every device of yours: give Gofrado a few seconds after you open it** before you change anything. While it brings your devices in step, an older copy can take the place of what you change
- **Do not delete Gofrado from either phone.** Put on again, it would not find its own things in Dropbox
- **On the iPhone, if a book's Chapters page reached from Your Mac shows an error at the top,** leave it and open it again before you add anything. What you add there can replace the list your Mac holds

## The new version, and your MacBook

- [x] **0.78.1 sent to Apple:** ready there, 27 December 12:49 (your message)
- [x] **0.78.1 on the iPad, from TestFlight:** done, 27 December 13:11. Apple's question about encryption is answered by you, and from 0.79.0 the app answers it itself (answer 621)
- [ ] **1. 0.79.0 to TestFlight (about 15 min, part of it waiting).** Both families have passed it. On the MacBook, one line at a time: `cd ~/Code/Duo && git checkout main && git pull --ff-only`, then `chen update`, then `chen testflight`. This time Apple does not ask about encryption
    - **The iPad today:** first look that your things are all there in 0.78.1 (Library, Captured, Streaks, Notes) and "Export everything"; then TestFlight, Update
    - **The iPhone tomorrow, straight to 0.79.0:** "Export everything", then TestFlight, Install, **over** the one that is there. Never delete the app first
    - If you keep in step by iCloud, the two do not see each other's changes until both come from TestFlight: Apple keeps a separate database for it, which fills again by itself
- [ ] **2. One line on your MacBook (1 min), ready now:** `chen update && chen pollers` (yes to its question). Google's checks then have ninety minutes. A lane that is busy says "not moved": that is fine for Claude's; if it says so of agy's on Linux, once more later

## To look at

- [ ] **11. Eight pictures of Android 0.7.1 (1 min):** the sheet is in the lead's chat, 27 December 12:33. "All good" merges 0.7.1 and brings your one line for the Pixel. An article removed, a thought removed with Undo, the orders of All books, a book put right, the icon held, "1 more" under a long meaning. "All good" is a full answer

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

- **Android 0.7.0 and 0.7.1 for your Pixel, in one install:** I send the line as soon as you have looked at step 11; Google has passed 0.7.1. Please leave 0.7.0 alone until then
- **0.80.0 after it:** a changed article stays changed, a book added on two devices shows once, and the sentences that were not true put right
- **Nine small questions about the workshop's rules** come as one page, later this week. Nothing waits for them

**Done since 26 December, and taken off this note:** the line on your MacBook, the Studio's disk keeper, the rules file, Android 0.6.1, the seven small questions, one rulebook, the darker thin line, the Pixel's two pictures, "Change the word", the test robot, the seven pictures. **And on 27 December:** the next shape (620), Apple's question (621), the ten small changes, the nine themes, "Keep in step" on the iPhone, the two Library questions, the page number on "Next page", the website, the two MacBook lines (622).

**Everything else that stood here is put away,** and nothing waits for it: [[Gofrado - put away, nothing waits for this]]. What was done before: [[Gofrado - waiting for you, what was done until 25 December 2026 archive]].
