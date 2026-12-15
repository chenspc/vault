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

## Chen's answers (03:35; `team` `lead/chens-rules.md` 299 to 302)

- [x] **299:** agy may keep a copy of the real data on `uranus`, "as long as it won't contaminate my own copy on the phone/iPad". So no test copy, on the Studio or on `uranus`, may ever write where his own data lives:
  - no Dropbox sign-in
  - no folder sync
  - no address of his real service on `mbp`
  - no export read into his devices
- [x] **300:** the service's own state, without Anki at first. The lead says when Anki's would be needed
- [x] **301:** yes. No session sees real words unless Chen opens one
- [x] **302:** T-1 starts straight away, beside the glasses' Phase 0. **Done:** built on `claude/t1-must-try-form`, [[2026-12-15-t1-must-try-review-agy|passed by agy]] (its note applied: a brief not yet committed is checked too), merged to `team` `main` at `f64a9ba`, test 4/4. From 08:00 UTC today every new brief's Must try lines are R or H
