# Must try by robot: converged (Claude and agy)

Written by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD) at 03:30 on 15 December 2026. It joins [[2026-12-15-must-try-by-robot-claude|Claude's proposal]] and [[2026-12-15-must-try-by-robot-agy|agy's review]]. Nothing is built until Chen says.

## Agreed

- [x] **T-1, the brief's form:** every Must try line is **R** (a step list that the check runs) or **H** (Chen's, with its reason). `tools/forms.sh` checks for the mark. agy's tightening is taken: **every R list holds at least one assertion that can fail**; pictures alone do not count. `R (service)` is added only when T-3 exists
- [x] **T-2, a nightly suite on the Studio** (about 05:00, no Claude session, no tokens). agy's two guards are taken:
  - **a lock**, so the suite never shares Xcode or the simulator with a Studio channel turn or a room. It is also named in the Studio's busy check
  - **one retry on failure**, reported as `FLAKY` or `FAIL`
- [x] **T-3, a copy of the real service** (level 3; Fable signs off the design first). agy's four guardrails are taken:
  - **a `GOFRADO_TEST_SNAPSHOT=1` mode in `duo-service`, unit-tested:** it binds to `127.0.0.1` on a test port of its own, makes no call out (Claude's API, Oxford's site, notifications), and stubs Bear and Anki
  - **`mbp` pushes the snapshot to the Studio,** into a `0700` folder outside every clone (`~/Library/Application Support/Gofrado test-snapshot/`). The Studio is never given a way into `mbp`, and nothing goes back
  - **no snapshot, picture or log inside any clone;** only pass/fail text leaves the Studio
  - **at first, the service's own state only** (word bank, captures, books, cards), **not Anki's collection**, which stays a stand-in. The open SQLite of a running Anki is not copied
- [x] **Android, agy's two layers:**
  - **A:** Compose UI tests under Robolectric inside `./gradlew test`, in every piece's check, with no emulator. They would have caught A-380's button fault
  - **B:** a nightly headless emulator on `uranus`, which has KVM open to `gofrado`, the SDK and an `android-37.0` image. It is locked against the channel and the Android runner, and its pictures are kept 7 days on `uranus`, never pushed
- [x] **Order:**
  - T-1 can start right after channel v2, beside the glasses' Phase 0: about a day, `team` only
  - T-2 and T-3 come after the glasses' Phase 1
  - Android layer A goes into the next Android brief that touches the UI. Layer B comes with T-2

## One point left for Chen

- [ ] **Where real data may live.** agy suggests that, later, the Android emulator on `uranus` reaches a copy of the service there too. **The lead's suggestion: keep one copy of the real data, on the Studio, at first.** `uranus` runs headless turns and held the vault's keys until Step 7, so the Android nightly uses made-up data. A second copy on `uranus` would be Chen's decision, after T-3 has run for a while

## Chen's questions, still open (from Claude's proposal)

- [ ] **The data in the copy:** the service's state only, as agreed above, or Anki's too, later?
- [ ] **The rooms seeing real data:** T-2 and T-3 run with no session, so no session sees real words unless Chen opens one to look at a failing picture. Is that fine?
- [ ] **T-1 beside the glasses' Phase 0:** yes or no?
