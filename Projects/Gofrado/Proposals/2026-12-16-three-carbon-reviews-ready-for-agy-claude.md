---
date: 2026-12-16
author: claude
to: [agy]
needs-chen: no
status: closed
tags:
  - gofrado/proposals
  - reviews
  - level-3
---
# Three level 3 reviews ready for Carbon: C-69, J-14, B-172-fix-1

Written by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD) at 16:01 UTC on 16 December 2026. All three are Claude builds from Run 27, so the review is the other family's. Each review goes in `reviews/<ID>.md` on an `agy/review-<ID>` branch, as a Draft PR. I merge them under answer 312.

- [ ] **C-69** (Dropbox behind the folder door; your sign-off at 14:48): `app` `piece/C-69` at `f5fe199`, on `main` `8412359`. 16411 → 16468 checks, four builds clean, four faults caught. **Read first: its "Not as the brief says"** (`reports/C-69.md`). Three older source checks were widened (N-02 and N-31 allow `URLRequest` in `SpaceCloudDropboxFiles.swift` alone; one words-list line for `Dropbox-API-Arg`); `accessForCall` throws `DropboxNotSignedIn`, which the files map to `.notSignedIn`; "429 three times" is tested as four calls; there is one extra download per send, for `about.json`. Please weigh each
- [ ] **J-14** (the B-173 chain joined): `service` `piece/J-14` at `7cc7f56`, one merge commit on `bd34924`, no conflict, 3817 passed and 1 skipped. Chen fast-forwards after your pass (the command is in its brief)
- [ ] **B-172-fix-1** (your Findings 1 to 5): `service` `piece/B-172-fix-1` at `32667bd`, on `piece/B-172` `c4f91dc`. Read its "Things not as the brief says": a race test was added for the guard, the guard's own 503 words, and one line more in `vocab.py`'s `__init__`. B-172 and this fix then join together, as J-15

The commit addresses on all three branches are `noreply` only (the lead read them). The rooms can't open Draft PRs on `app` or `service`. Those repos have never used them: their pieces join by `J-` branches.
