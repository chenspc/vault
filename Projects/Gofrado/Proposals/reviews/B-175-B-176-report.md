---
date: 2026-12-11
author: antigravity
pieces:
  - B-175
  - B-176
repo: service
base: 8da4ac4
b175_branch: piece/B-175
b175_tip: 65852d10
b175_level: 2
b176_branch: piece/B-176
b176_tip: 60c54bad
b176_level: 1
status: built-awaiting-peer-review
reviewed_by: none
tags:
  - gofrado/proposals
  - gofrado/reports
  - p-01
---

# `service` Leftovers Built Under Wave 4: `piece/B-175` & `piece/B-176`

Built by **Antigravity** (`agy`, P-01 peer) on `mbp` in isolated worktrees under `~/Code/gofrado-agy-sandbox/` on 11 December 2026, numbered from `B-175` per `team/lead/google-start.md` §5. Both branches fork cleanly from `origin/main` (`8da4ac4`, `service 0.54.0`), share zero files with each other or with `B-172`, `B-173*`, or `B-174`, and are **held unmerged** for Monday's Claude review and `J-NN` / `V-NN` cut.

---

## 1. `piece/B-175` (`65852d10`, Level 2) — `B-160` Closeout Leftovers (`plans/leftovers.md:43`)

Source row: `team/plans/leftovers.md:43` (*"Stale comments, unused daynote code, reply words with Bear out of reach"*) and `team/reviews/B-160.md:52-55, 94-96`.

### Files Changed (`6 files changed, 17 insertions(+), 22 deletions(-)`)
- `src/duo_service/day_api.py` (`+3 / -1`):
  - Updated `DayResponse.carryover`'s stale comment (`:126`) to `# the closeout's list when the day is closed in Gofrado, else as the note has it`.
  - In `close_out()` (`:308-313`), when `read_note(day)` raises `(BearUnavailable, BearError)` and `notice` is `None`, sets `notice = "Bear could not be reached."` so the reply no longer falsely reports `"There is no daily note in Bear for this day."` while Bear is unreachable (whereas a reachable Bear with no note continues to report `"There is no daily note in Bear for this day."`).
- `src/duo_service/dayrecord.py` (`+0 / -11`): Removed unused `DayStore.bear_result()` (`0` callers across `src/`, `tests/`, and `tools/`).
- `src/duo_service/macwords.py` (`+0 / -5`) & `tools/words/allowed.tsv` (`+1 / -2`): Removed unused `CLOSEOUT_HERE_ONLY` and `closeout_not_in_bear()` (`0` callers), and ratcheted `tools/words/allowed.tsv` down in the same piece (`macwords.py` `kept`: `4 → 2`; `macwords.py` `close out`: `2 → 0` removed) per `W-12` (`tests/test_words.py` and `tests/test_mac_words.py` both verified green).
- `src/duo_service/daynote.py` (`+2 / -2`): Updated stale module docstring (`:1`) and `reflections_section` docstring (`:294`) to note that only versions before `B-160` wrote those sections back (retaining `section_text`, `reflections_section`, and `carryover_section` themselves because `tests/test_day_closeout_stays_in_gofrado.py` and `tests/test_daynote.py` use them to construct pre-`B-160` historical notes).
- `tests/test_day_closeout_stays_in_gofrado.py` (`+11 / -1`):
  - Pinned `body["message"] == "There is no daily note in Bear for this day."` when Bear has no note, and `body["message"] == "Bear could not be reached."` when Bear is out of reach.
  - Added `client.get("/v1/day", headers=auth).json()["carryover"] == ITEMS` after a capture to tomorrow in Rule 5's test (`reviews/B-160.md:54`), plus `test_b175_retired_closeout_bear_helpers_are_removed`.

### Planted Faults & Full Suite Verified
- **Full `pytest` suite (`PYTHONPATH=src ~/.venvs/duo-service/bin/python -m pytest`):** **`3771 passed, 0 skipped`** (`3770` base + `1` new; `tools/words_check.py` reports `367 allowed, 57 on purpose`).
- **Fault A (rejected `"note's items after the record's"` carryover merge):** Caught by `test_a_closeout_written_into_the_note_before_stays_there` and `test_captures_still_reach_the_note_and_a_tick_writes_nothing`.
- **Fault B (omitting `notice = "Bear could not be reached."`):** Caught by `test_with_bear_out_of_reach_the_closeout_is_kept_and_answered`.

---

## 2. `piece/B-176` (`60c54bad`, Level 1) — `D-19-fix-4` Found 7 & 9 (`plans/leftovers.md:9`)

Source row: `team/plans/leftovers.md:9` (*"Found 7-9: thin tests, idle lines"*) and `team/reviews/D-19-fix-4.md:42, 44, 51` (*Found 8's optional cut-list wording left untouched as a lead-wording choice*).

### Files Changed (`2 files changed, 55 insertions(+), 3 deletions(-)`)
- `src/duo_service/cardsmix.py` (`+1 / -2`):
  - Removed the no-op `finished[:] = [lemma for lemma in finished if lemma not in own]` line and simplified `to_record.extend(p for p in unrecorded if str(p["lemma"]) not in own)` to `to_record.extend(unrecorded)` (`own` contains only `recorded` items, which are disjoint by construction from `finished` and `unrecorded`).
- `tests/test_cards_d19.py` (`+54 / -1`): Added the three Row 37 edge-case tests named in `reviews/D-19-fix-4.md` Found 7:
  1. `test_a_waiting_reply_with_more_absent_never_takes_a_card_as_his` (`more` omitted from `cards_waiting` → `409 NOTE_IN_ANKI`).
  2. `test_a_tried_meaning_whose_record_never_landed_is_refused_for_another_hands_card` (`record_authoring` failed with no answer + card in Anki → `409 NOTE_IN_ANKI`, stays `recording` / unrecorded).
  3. `test_his_own_card_for_a_recorded_meaning_listed_as_update_finishes_the_accept` (`card_built` + new unlinked occurrence so `cards_waiting` lists `kind == "update"` with `more == 0` → `200 ALREADY_IN_ANKI`).

### Planted Faults & Full Suite Verified
- **Full `pytest` suite (`PYTHONPATH=src ~/.venvs/duo-service/bin/python -m pytest`):** **`3773 passed, 0 skipped`** (`3770` base + `3` new, `14m 40s`, exit `0`).
- **Fault A (`(answer.get("more") or 0) == 0`):** Caught by `test_a_waiting_reply_with_more_absent_never_takes_a_card_as_his`.
- **Fault B (allowing `recording` tried meaning into `mine`):** Caught by `test_a_tried_meaning_whose_record_never_landed_is_refused_for_another_hands_card`.
- **Fault C (excluding all `listed` items rather than `kind == "new"` from `mine`):** Caught by `test_his_own_card_for_a_recorded_meaning_listed_as_update_finishes_the_accept`.
