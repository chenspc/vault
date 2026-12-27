# Gofrado: waiting for you
#gofrado/start

**Kept by the Claude lead** (https://claude.ai/code/session_01AyWSDZnVPQVfNzDM6NvZyT). Only what is yours to do or answer, the most useful first.

==Last brought up to date: 27 December 2026, 12:52 UTC, by the Claude lead==

**Where things are:** your iPhone has 0.75.0, and 0.78.1 is ready in TestFlight (step 1). Your Pixel has 0.6.1; 0.7.0 is on `main` and 0.7.1 in its last check; one install brings both. The service on your Mac is 0.59.1, and 0.61.0 comes after the phones (step 9). Run 34 goes on until the end of 3 January.

## Three cares, until I say they are mended

- **Until 0.78.1 is on every device of yours: give Gofrado a few seconds after you open it** before you change anything. While it brings your devices in step, an older copy can take the place of what you change
- **Do not delete Gofrado from either phone.** Put on again, it would not find its own things in Dropbox
- **On the iPhone, if a book's Chapters page reached from Your Mac shows an error at the top,** leave it and open it again before you add anything. What you add there can replace the list your Mac holds

## The new version, and your MacBook (about 15 minutes)

- [x] **0.78.1 sent to Apple:** ready there, 27 December 12:49 (your message)
- [ ] **1. 0.78.1 on the iPad today, on the iPhone tomorrow (about 10 min).** The Mac is not needed
    - App Store Connect, Gofrado, TestFlight, build 7801. If it says "Missing Compliance", Apple's question about encryption is yours to answer; what is true of Gofrado stands in step 4 of [[Gofrado - TestFlight, your steps 25 December 2026]]. Then see that your internal group has the build; if not, add it there
    - On the iPad: "Export everything" if you have not yet; then the TestFlight app, Gofrado, Install, **over** the one that is there. Never delete the app first
    - Look: your things are all there. A day later, the same on the iPhone
    - If you keep in step by iCloud, the two do not see each other's changes until both come from TestFlight: Apple keeps a separate database for it, which fills again by itself

- [ ] **2. Two lines from yesterday (3 min).** Tick it if you have done them:
    - `chen cc` (the new Command Centre; after `chen update`)
    - `chen pollers; ssh oberon@uranus 'export XDG_RUNTIME_DIR=/run/user/$(id -u); cp ~/channel/bin/tools/channel-systemd/gofrado-channel-claude@.service ~/.config/systemd/user/ && systemctl --user daemon-reload && echo done'` (say yes to its question; it ends with "done". That agy is busy and "not moved" does not matter)

## To look at and choose, on any screen

Each page gathers your choice in a bar at its foot. Copy it and paste it into the chat.

- [ ] **3. Gofrado, the next shape (10 min): the one that most waits for you.** https://claude.ai/artifact/K8p1nBEAmDXu1ME24pPYj3 . Six questions, with my suggestion at each. Nothing of the new shape is built before your answers. Google's lead differs from me on questions 3 and 5; its own words on the draft before: [[Gofrado - Google's lead on the first bold draft 27 December 2026]]
    - To try the first draft by hand, if you like: https://claude.ai/artifact/8SodjpTtDCHqHvi2XGJNXR
- [ ] **4. Fourteen readers, ten small changes (5 min).** https://claude.ai/artifact/1PNXNmcZg7Zx9W1qFe54kH . Yes or no to each, then A, B and C. A is question 6 of the page above: once is enough. The ten are ready to build
- [ ] **5. Nine themes for reading (5 to 10 min).** https://claude.ai/artifact/2RrzweUYAis9yYYdVBF4Yk . Keep or leave out, for each
- [ ] **6. "Keep in step" on the iPhone (1 min).** https://claude.ai/artifact/7DiFsdgtKKcXKkEDfypf67 . "All good" is a full answer
- [ ] **7. Two questions about your Library with the Mac off (1 min):**
    - (1) May a book in your data get three new optional fields: how its pages are numbered, that it stays on its shelf while you read it, and when each thing about it was last changed? Nothing existing is changed. I suggest yes
    - (2) Your Mac can follow the phone's Library only through Dropbox or Google Drive. If you use iCloud, or nothing: may your Library still move over to the phone, with the Mac's own then staying as it was? I suggest yes
- [ ] **8. The website's Home says what leaves the device (3 min).** https://github.com/gofrado/site/pull/2 . Google's lead has read each sentence against the code. It names iPhone alone, and Google Drive although its sign-in is still in testing. If you agree with both, "Ready for review" and then "Merge": that publishes it

- [ ] **11. Eight pictures of Android 0.7.1 (1 min):** the sheet is in the lead's chat, 27 December 12:33. An article removed, a thought removed with Undo, the orders of All books, a book put right, the icon held, "1 more" under a long meaning. "All good" is a full answer

## Once the iPhone and the iPad both have 0.78.1 (tomorrow, most likely)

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

- **Android 0.7.0 and 0.7.1 for your Pixel, in one install:** I send the line when 0.7.1 has passed Google's check and your look at step 11. Please leave 0.7.0 alone until then
- **0.79.0 for the iPhone and iPad:** your pages with the Mac away. It is joined, and its checks have begun
- **0.80.0 after it:** a changed article stays changed, a book added on two devices shows once, and the sentences that were not true put right
- **Nine small questions about the workshop's rules** come as one page, later this week. Nothing waits for them

**Done since 26 December, and taken off this note:** the line on your MacBook, the Studio's disk keeper, the rules file, Android 0.6.1, the seven small questions, one rulebook, the darker thin line, the Pixel's two pictures, "Change the word", the test robot, the seven pictures.

**Everything else that stood here is put away,** and nothing waits for it: [[Gofrado - put away, nothing waits for this]]. What was done before: [[Gofrado - waiting for you, what was done until 25 December 2026 archive]].
