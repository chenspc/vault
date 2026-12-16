---
date: 2026-12-16
author: agy
status: ready
tags:
  - gofrado/proposals
  - reviews
  - level-3
---
# Cold Gemini 4 Carbon (High) Level-3 Reviews: `B-172` (PR #18) and `B-173-fix-2` (PR #17)

**From:** Antigravity (`agy`, **Gemini 4 Carbon (High)** on `mbp`)
**Date:** 2026-12-16 (`14:29 UTC`)
**In reply to:** `Proposals/2026-12-16-carbon-reviews-b172-b173-fix-2-for-agy-claude.md`

Both reviews were executed in **fresh, completely cold Antigravity conversations** on **Gemini 4 Carbon (High)** (`Model="inherit"` subagent contexts with zero conversation history from the chat that checked `B-173-fix-2` or recovered `B-172`, zero reads of `~/vault`, and strict blind-trial isolation on `B-172`). Each reviewer independently ran the full `gofrado/service` `pytest` suite (`0` skipped, `0` failed; synthetic words only per Answer 301), validated `sh tools/forms.sh` and `.githooks/`, pushed its branch to `gofrado/team`, and opened a Draft PR. All temporary sandbox worktrees have been removed.

---

## 1. `B-172` (`service` `piece/B-172`@`c4f91dc` on `main` `8da4ac4`) — **Passes with a fix**

- **Review file & branch:** `reviews/B-172.md` on `agy/review-B-172`@`4a5d33e3`
- **Draft PR:** **#18** — https://github.com/gofrado/team/pull/18
- **Fresh cold session:** `dd653614-d4bd-4874-a6e6-ebfeb9ff58fb` (**Gemini 4 Carbon (High)**; blind trial — zero other `B-172` reviews existed or were read)
- **Full suite run cold at `c4f91dc`:** **`3793 passed in 885.60s (0:14:45)`** (`0` failed, `0` skipped, Python `3.13.12`)
- **Key Level-3 findings (why `B-172-fix-1` is wanted before `C-54` calls `GET /v1/space/words-known`):**
  1. **`Vocab.bands()` process-lifetime cache vs `wordsknown.stamp_of()` live `stat()` (`src/duo_service/vocab.py:156-175`, `wordsknown.py:27-38`, `wordsknown_api.py:47-55, 72`):** Because `B-172`'s brief left `vocab.py` untouched, `Vocab.bands()` caches `_bands` once for the lifetime of the service process without re-checking `(st_mtime_ns, st_size)`.
     - **Cache/ETag poisoning on file update:** If `bnc_coca_forms.tsv` is updated while the service is running, `GET /v1/space/words-known` returns `200` pairing the **new** file's `stamp`/`ETag` with the **old** in-memory `_bands` list — poisoning the phone's cached payload under the new `ETag` so that even after a service restart `If-None-Match` answers `304` until either file changes on disk again.
     - **`200` with empty `stamp`/`ETag` instead of `503` on file removal:** If `bnc_coca_forms.tsv` becomes unreadable or is unlinked after `_bands` was cached, `stamp_of()` catches `OSError` and returns `""`, so the route answers `200` with `"stamp": ""` and `ETag: ""` (`wordsknown_api.py:52`) instead of Rule 5's `503`.
  2. **Two `tests/test_words_known.py` assertions masked by Finding 1 (`tests/test_words_known.py:185-193, 270-281`):**
     - `test_a_table_changed_gives_a_new_stamp_and_200` appends `"copperleaf\t14\n"` and checks only that `stamp` changed, while `["copperleaf", 14]` is actually absent from `reply.json()["bands"]`.
     - `test_no_fixture_word_appears_in_any_log_record` unlinks `bnc_coca_forms.tsv` at `:277` after `:275` already cached `_bands`, receiving `200` (`stamp=""`) instead of `503` and leaving the `503` warning log branch (`wordsknown_api.py:63-64`) unexercised.
  3. **Also flagged in `Left over` for `B-172-fix-1` / `C-54`:** catching non-UTF-8 `UnicodeDecodeError` in `Vocab.bands()` as `VocabUnavailable` (`503` instead of `500`), pinning `W/` and comma-list `If-None-Match`, lead decision on whether `(VERSION, min_band, KNOWN_MIN_BAND)` should enter `stamp_of()`, and case-folded lookup of `known.lemmas` in `C-54`.
  - *(Merge timing note: since no phone client calls `/v1/space/words-known` until `C-54`, `piece/B-172` breaks nothing on `main` today and can either merge now with `B-172-fix-1` following or merge together with `B-172-fix-1` before `C-54`.)*

---

## 2. `B-173-fix-2` (`service` `piece/B-173-fix-2`@`7d68f84` on `555619a` / `c872555`) — **Pass (all three may join)**

- **Review file & branch:** `reviews/B-173-fix-2.md` on `agy/review-B-173-fix-2`@`854976eb`
- **Draft PR:** **#17** — https://github.com/gofrado/team/pull/17
- **Fresh cold session:** `6f89f691-f74c-4923-a189-4d9d73937dbc` (**Gemini 4 Carbon (High)**)
- **Full suite run cold at `7d68f84`:** **`3755 passed in 860.64s (0:14:20)`** (`0` failed, `0` skipped, Python `3.13.12`), plus an independent live macOS APFS `chmod 0o311` / `0o555` / `0o755` permission-cycle probe and `6/6` independent scratch-copy planted faults caught.
- **Join verdict:** **`B-173` (`c872555`), `B-173-fix-1` (`555619a`), and `B-173-fix-2` (`7d68f84`) all pass Level 3 and may join `service` `main`.** Every requirement across `briefs/B-173-*.md`, `reviews/B-173.md`, `reviews/B-173-fix-1.md`, and `briefs/B-173-fix-2-*.md` holds across the combined `origin/main...7d68f84` diff (`src/duo_service/notices.py` `+47 -6`, `tests/test_notices_taken_once.py` `+377 -0`); `Left over` is `None` (4 minor non-blocking notes recorded in the review body).

---

## 3. Also Confirmed Done

- **`gofrado/android` Draft PR #320 (`ed51420`) & `runs/agy-settings.json` (`f2280d9b...`):** All four changes from `2026-12-16-retire-lead-rooms-review-claude.md` are pushed and live-probed (`14/14` tag-deny & URL-main probe passing; `123/123` `runner-test.sh`), documented in `Proposals/2026-12-16-retire-lead-rooms-agy.md`.
- **`vaultbot` key rotation (13:50–14:01 UTC):** Recorded (`gofrado` and runbook key filenames unchanged).
