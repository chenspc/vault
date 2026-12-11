# Gofrado: release 0.35.0, your steps (24 November 2026)
#gofrado/releases

*From the lead chat (Claude Fable 5.2), 24 November, 06:57. The builder worked through the night's queue while you slept; I reviewed it this morning. Nothing is deployed or committed: both are yours, below. Tick as you go, and write under "Your notes" where something differs.*

**Added 24 November, 11:03: B-08 (the five layout faults) is reviewed and rides with this release.** It changes the app only, so the steps are the same; its trials are added to sections 4 and 6, and the app's commit message in section 5 now names it.

## What is in it

- **Six papers, alike (B-04).** The Wall Street Journal and the FT now give one of the day's pieces each, like the other four: six a day. The News streak's rule is untouched (two pieces read counts the day), and the Streaks tab's words now say that rule.
- **Small things (B-04):** a reading app's own head or foot line ("Page 12 of 300", "3 min left in chapter") is left out of a screenshot's text; "Take the place of…" keeps notifications on if either device had them on; the Picture and Passage slots in Shortcuts are asked to take the previous action's result.
- **The settings say `GOFRADO_…` (B-07).** The service reads each setting under its new name first and under the old `DUO_…` name still. Your env file works as it is. Nothing is moved.
- **Push, the first pieces (B-03).** The Mac can send through Apple; the phone gives the Mac its token when it checks in; **Send a test** goes by push. **Only the test is pushed**, and its words are fixed in the code, so nothing of yours passes through Apple. Digests and every other notice still go out when the phone checks in, and the Shortcuts automations stay.
- **Five layout faults mended (B-08, app only).** On Streaks and Decks opened, the year's map begins with a whole week and a whole month name. On Decks, a due line breaks only after a "·" and is never cut, and "Suspended" is whole. On Bookshelves, a room with one bookcase says its numbers once. On Passage on the cover screen, Capture and Clear are always whole at the foot of the word pane.
- **Your switch of 24 November** is in the same commit of the app: the bundle ID, Push Notifications, Remote notifications, and the two entitlements files.

## What I checked this morning

| Check | Result |
|---|---|
| Service tests | 1,112 passed (528 + 584, two batches) |
| pyflakes | clean |
| App checks | all 1,282 pass (1,280 at 06:50; B-08 adds 2) |
| Type-check | 64 files |
| Clean builds | iOS and Mac: 0 errors, 0 warnings each (06:49, 06:50; again with B-08 at 10:58) |
| Pictures | reading, streaks and the notification settings, folded and open: six pieces on the card, the News words right, settings unchanged. For B-08, at 11:00: streaks, decks, bookshelves and passage, folded and open, against the builder's "before" pictures and its pictures with long names and large numbers |
| Code read | the sender, the token's keeping, the settings reader, the install script, the app's registering |

Read for one thing above all: that no key, token, team ID or key ID can reach the log. A device's token is shown only by its last six characters, and the builder found and closed one leak (the HTTP library logged each push's address, which holds the whole token).

**Not verified, and it cannot be until you do the steps:** no request has gone to Apple, and nothing of push has run on the phone.

## 1. If you want push today: three lines, before the deploy

Skip this section and everything else still works; the phone will then say "Push off: push is not set up on the Mac".

The key is where you put it on 23 November (`~/.config/duo-service/apns/`). It stays there.

- [x] See the key file's name, which holds the Key ID: `ls ~/.config/duo-service/apns/`
- [x] Add three lines to your env file (`~/.config/duo-service/env`). I do not read the file; these are the names only:
  - `GOFRADO_APNS_TEAM_ID=` your Team ID (developer.apple.com, Membership details)
  - `GOFRADO_APNS_KEY_ID=` the 10 characters in the key file's name
  - `GOFRADO_APNS_KEY_FILE=~/.config/duo-service/apns/AuthKey_<those 10 characters>.p8`
- [x] Nothing else: the app's bundle ID comes from the phone, and your one key serves both of Apple's servers

New names beside old names in one file is fine.

## 2. Test and deploy

- [x] Test:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && pip install -e ".[dev]" && pytest
  ```
  Expect 1,112 passed. The install adds one new package, `h2`.
- [x] Deploy:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ./deploy/install.sh
  ```
  Expect "Version 0.35.0" and its checks passing. Your env file has only old names, so this is also the proof that the old names are still read.
- [x] If you added the three lines:
  ```
  ~/.local/share/duo-service/venv/bin/python -m duo_service.check
  ```
  Look near the top for "OK      Push: key file found, reads as a key, IDs set; topic each device's own bundle ID". A line beginning "FAILED  Push:" or "NOTE    Push:" says what is wrong, by name only.

## 3. The app onto the phone

- [x] In Xcode, run Gofrado on the phone (the service first, then the app: done by the order of this note)

## 4. Must try

- [x] The app opens and Today loads as before
- [x] If not done yet: Settings → Notifications → "Take the place of iPhone". Until then the Mac knows two devices of one name, and the Terminal test below refuses to choose
- [x] Settings → Notifications, under the permission: "Push on (development)". (Without the three lines: "Push off: push is not set up on the Mac".)
- [x] **Send a test**, with the app open: it says "Sent by push: it arrives even with the app closed.", and one banner comes, not two
- [x] Tap the banner: it opens Notices and the test is marked read
> It only opens Notices after I left the settings page. At that point I can see the test is marked read.
> **Lead, 13:01:** passed. What you saw is an older fault, not push's: Settings is a sheet, and the inbox is a second sheet that cannot come up until the first is put away. A notification tapped while Settings is open should close Settings itself. On the list for the builder. 
- [x] The test with the app closed. Swipe Gofrado away, then on the Mac:
  ```
  ~/.local/share/duo-service/venv/bin/python -m duo_service.apns --test --device "<the phone's name, as Settings → Notifications lists it>"
  ```
  It prints "Sent by push: …" or why not, and never the token. The alert should arrive with the app closed. Open the app: the test is not shown a second time
> I tried to do the test twice more after an initially successful test. These two time, after I closed the app (going back to the home screen), I also swiped up to fully closed the app. I got different messages. Between the second and the third time, I also noticed that the settings asked me again to “take the place of the previous iphone”
```
(base) % ~/.local/share/duo-service/venv/bin/python -m duo_service.apns --test --device "iPhone"
2 devices are named 'iPhone'; name one of: Chen’s MacBook Pro, Chen’s MacBook Pro, iPhone, iPhone
(base) [1] % ~/.local/share/duo-service/venv/bin/python -m duo_service.apns --test --device "iPhone"
Not pushed: this device has not given the Mac a token for push. It is said when the app checks in.
(base) %
```
> **Lead, 13:01:** the first run passed, and that is the proof that push works end to end. The two later answers are, most likely, the **old app**: it is still on the phone, it has been called Gofrado since B-05, and the two icons look alike. My reading, from the code and the messages, not seen: after the first test the old app was opened, so the Mac noted it again as a second "iPhone" (hence "2 devices are named"); "Take the place…" was then tapped inside the old app, which made the Mac forget the new app's device, the one with the token; the old app has no push, hence "has not given the Mac a token". Nothing is lost. The steps to put it right are in the chat of 24 November, 13:01.


- [x] Which list of papers you are on:
  ```
  cat ~/.local/share/duo-service/state/reading-sources.json
  ```
  "No such file" means the built-in six. If the file is there, it replaces the six (it is written when you change the sources on the Streaks screen)
- [x] Tomorrow morning: Today's reading card offers six pieces, one from each paper
> I can alerady see six pieces in “The day’s reading”
> **Lead, 13:01:** good, settled a day early.
- [ ] **B-08, on the cover screen.** Progress → Decks: each due line breaks only after a "·", and "Suspended" is whole. The legend now sits under the ring, which makes the card taller and leaves the ring alone on its row: say if you would rather have a smaller ring with the legend beside it.
> I’m not sure what you mean. So I took a screenshot.  This looks ok to me. I don’t see any “.”. Are you trying to achieve a different look than this? (Tell me if you can’t see images in a Bear note.)

> **Lead, 13:01:** I cannot see a picture in a Bear note, only the words Bear recognises in it. From those words your screen is right: "Due today: 30 new • 19 learning • 706 to review" is whole on its line and "Suspended" is whole. The "·" I meant is that raised dot between the counts, not a full stop. To show me a picture, attach it in the chat.
> **Lead, 13:06, having now seen the picture in the chat:** it is the Duo opened, in the dark. The due lines and "Suspended" are whole. But the map under "UK vs US English" still has a sliver of a week and a cut month name at its left edge, which is the fault B-08 mended. So this picture is most likely of the **old app**, which fits the Terminal answers above. Please look at Decks again once the old app is deleted. If the sliver is still there in the new app, B-08's mend does not hold on the real Duo and goes back to the builder.
- [x] **B-08, on the cover screen.** Read → a passage → tap three words: Capture and Clear are whole at the foot without scrolling. Then look for the book the capture will go to ("Dune · Frank Herbert · 31" in the pictures): with a word's card open it is now below the fold of the pane, and so is "Make it a phrase". See the question in the chat of 24 November, 11:03

If "Push off: …" or "Not pushed: …" ever shows, tell me the words after the colon. They say which refusal it was.

Your notes:

## 5. Commit, once the must-try list is done

- [x] The service:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git add -A && git commit -m "Six papers alike; settings named GOFRADO_, the old names still read; push, the first pieces (0.35.0)" -m $'Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw'
  ```
- [x] The app:
  ```
  cd ~/Code/Duo && git add -A && git commit -m "The bundle ID com.gofradoapp.gofrado with push; six papers on the card; the app registers for push; five layout faults mended; small things" -m $'Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw'
  ```

## 6. Try later

- [ ] **Send a test**, then lock the phone at once: the alert arrives on the lock screen
- [ ] The service's log names the old setting names once, with no values: `grep 'old names' ~/Library/Logs/duo-service.log | tail -n 1`
- [ ] What six papers cost to choose from, after two mornings: `grep 'reading.pick' ~/Library/Logs/duo-service.log | tail -n 3`. The builder's estimate is about 3.8k tokens a day in place of 2.6k; this is the real figure
- [ ] In Shortcuts, put an action that gives a picture (Take Screenshot) before "Read a page from a picture": does the Picture slot fill by itself? The same with a text action before "Read a passage". If you see no difference, say so and it comes out
- [ ] Photograph a Kindle or Books screenshot whose top or bottom line is the app's own: the line should not be in the text read
- [ ] In Settings, the token's help text reads "The GOFRADO_TOKEN value (DUO_TOKEN in an older file) …"
- [ ] B-08: open the Duo, then Progress → Streaks and Decks. The oldest week in each map is whole, with no cut month name; scroll a map back to the start of the year
- [ ] B-08: Bookshelves, when a room has two bookcases: the room's sum shows under the room, and each bookcase keeps its own line

Your notes:

## Not yet: renaming the names inside your env file

The builder's report gives a command that renames `DUO_…` to `GOFRADO_…` in the env file. **Please leave it for now.** The service reads both, so nothing is gained today, and other things read that file by the old names: the Terminal command in the Shortcuts note for certain, and possibly the scheduled tasks and the morning skill, which I cannot see and do not change without you. It belongs with stage 4 of renaming the inside, when we go through those together.

## What did not happen overnight

- **B-08, the five layout faults, was not started overnight.** The builder stopped at 02:58, short of room, and did it at your word from 10:41 to 10:58. Reviewed at 11:03 and now part of this release (report: `duo-team/reports/B-08.md`; pictures: `duo-reports/2026-11-24-layout-faults/`)
- **The dispatcher** (the Mac pushing real notices as they are posted) waits for your answer: may a notice's own words pass through Apple in clear, or should some topics push only "Gofrado has a notice"?

## Where the detail is

`_claude/exploration/duo-team/reports/`: `B-04.md`, `B-07.md`, `B-03.md`. The briefs are beside them in `briefs/`.
