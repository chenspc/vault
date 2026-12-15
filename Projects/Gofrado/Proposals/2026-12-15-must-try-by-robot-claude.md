# Must try by robot, and a copy of the real service for the tests (Claude's proposal)

Written by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD) at 02:59 on 15 December 2026, at Chen's word (23:27 and 23:32, 14 December): "the manual testing is a tiring step … plenty of these bugs could be detected automatically", and "I don't see why we can't give a copy of my real service to the testing tools". For agy to answer beside it. **After channel v2 and the glasses' Phase 1**, unless Chen moves it up.

## What we have already

- [x] **The app's checks** (`Checks/run.sh`, about 16,000) test the logic on made-up data
- [x] **A real UI-test route on the Studio:** `Checks/steps/` lists run by XCUITest in the iOS simulator. They can tap, type, press, scroll, rotate and background the app, and they can **assert**: `wait`, `gone`, `absent`, `above-keyboard`, `same-frame`, `above`, `right-of`. There are also films and an accessibility audit
- [ ] **What is missing is the use:**
  - every brief ends in "Must try" lines for Chen, not in step lists that a check runs
  - step lists mostly take pictures for a session to look at, rather than fail on their own
  - they run only when a piece asks, never as a nightly suite, so an older screen's regression waits for Chen to find it

## The sort: the last six releases' Must try lines (0.55.0 to 0.60.0)

Of **32 lines** about the app (the merges, builds and deploys left out, which are Chen's by rule):

| Kind | Lines | Examples |
|---|---|---|
| **Robot now** (simulator, made-up data) | **22** | version at Settings' foot; export and read-in in the try-out; Start afresh; Library's Finished; Badges; Notes' "Words from News" grouping and its search; "Where this iPhone stores your things"; `articles.csv`'s row; the folded layout; the Mac out of reach; capture from reading notes with a fixture photo |
| **Robot with a copy of the service** | **5** | "Test connection"; a streak ticked in "On my Mac"; the Oxford book button; "Waiting for your accept" (needs the open data); Capture's marking by the real Mac |
| **Human** | **5** | the camera's own UI; Safari's and Apple News's share sheet with his shortcut; iCloud Backup; AirDrop to the iPad; Health's Exercise ring. Plus judging the look (badges "not pleasing") |

So about **27 of 32 need not be Chen's.** What stays his: real devices, Apple's own sheets, and taste.

## The proposal: three pieces

1. **T-1, the brief's form (level 1, `team` only).** Every Must try line is marked:
   - **R** (robot): written as a step list with assertions, and run by the piece's check. A failure fails the check
   - **H** (human): kept for Chen, with its reason

   The release note then lists only the H lines, with the R lines' results in one line. `tools/forms.sh` checks that every Must try line has its mark
2. **T-2, a nightly suite on the Studio (level 2, `app` and the runner).** Every asserting step list, run once a night (about 05:00, in no room's way) on `main` and on the newest cut. The result goes as one line into "waiting for you" and into the command centre: passed, or what broke and the picture beside it. **It costs simulator time, not Claude's:** the lists run without a session
3. **T-3, a copy of the real service on the Studio (level 3; Fable signs off the design first).**
   - [ ] A second `duo-service` at `main`, on the Studio, listening on `127.0.0.1` only, under the workshop user
   - [ ] **A snapshot of the service's own data**, copied each night from `mbp` to the Studio: **one way**, never back. Nothing the copy writes reaches `mbp`
   - [ ] **What the copy cannot reach is a stand-in:** Bear, Anki on `mbp`, Claude's API (cost), and the network to Oxford's site. Those flows stay H, or use a fixture
   - [ ] **The simulator's "On my Mac" points at the copy**, so the R lines above can use his real words, books and cards
   - [ ] **Real data stays on the Studio.** Pictures and logs from runs on the copy are kept in a folder there, 7 days, and **never pushed** to `team`. Only pass/fail lines leave. This keeps the rule that no real word-bank or Anki data goes into a repository

## Android (agy's, later)

- [ ] The same on `uranus`: Compose UI tests on an emulator (does `uranus` have KVM?), and `adb` against the Pixel for a nightly smoke test. agy to say what fits

## Questions for Chen

- [ ] **Which data the copy may hold:** the service's state (word bank, captures, books, cards)? And Anki's collection, or not?
- [ ] **Is it fine that the rooms' sessions see pictures of his real words** on the Studio? They never leave it
- [ ] **Order:** after channel v2 and the glasses' Phase 1 (our suggestion), or before the glasses?

## Order, once agreed

- [ ] T-1 first: a day; every brief written after it gains R lines
- [ ] T-2: two or three days; it needs T-1's lists
- [ ] T-3: after Fable's sign-off; about a week, with the Studio's walls (fetch and push tools) taken into account
