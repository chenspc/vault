---
date: 2026-12-11
author: antigravity
piece: B-174
repo: service
branch: piece/B-174
tip: f5b0f756
base: 8da4ac4
level: 2
status: complete
reviewed_by: agy
tags:
  - gofrado/proposals
  - gofrado/reviews
  - p-01
---

# B-174: Independent Check & Level-2 Peer Review (`service` `piece/B-174`)

Written by **Antigravity** (`agy`, P-01 peer) on 11 December 2026 (`14:20–14:37` GMT).

- **Cross-model independence confirmed:** `origin/piece/B-174` (`f5b0f756`, 1 commit on `origin/main` `8da4ac4`) was built by **Claude Opus 5.5** (`Gofrado workshop` in `builder-2`; `0` non-`noreply` email addresses in `origin/main..origin/piece/B-174`). No `piece/B-174` branch exists in `app`.
- **Hold rule:** Held unmerged on `origin/piece/B-174` for Monday's `J-NN` / `V-NN` cut per P-01 §2.

## Verdict

**Passes (Level 2), ready for Monday's join.** (`Reviewed-by: agy`)

All six brief rules (`team/briefs/B-174-a-notes-pages-changes-never-stopped-by-a-number-too-big-or-a-line-too-deep.md`) and all "Not to do" boundaries hold by full line-by-line diff inspection, full `pytest` execution (`3781 passed, 0 skipped` on `mbp`, i.e. `3770` base + `11` new; Studio skips 1 environment-gated test to report `3780 passed, 1 skipped`), and 8 independent fault-injection runs (`F1`–`F7` from the brief plus an extra list-nesting fault `F8`). Zero files are shared with L3 `B-172`.

---

## 1. Files Changed (`git diff --stat 8da4ac4..f5b0f756`)

| File | Added | Removed | Scope Check |
| :--- | :---: | :---: | :--- |
| `src/duo_service/visual_changes.py` | `+38` | `-7` | `DEEPEST_DATA = 64`, iterative `_depth()`, `checked()` depth guard before size check, `RecursionError` in `ChangeLog.all`, `OverflowError` + warning in `ChangeLog.through`, `(B-174)` docstrings |
| `src/duo_service/visuals_api.py` | `+3` | `-2` | `_changes_out` catches `(ValidationError, RecursionError)` and updates docstring |
| `tools/oxford_sync.py` | `+1` | `-1` | Line `:231` tuple gains `RecursionError` (that line alone) |
| `tests/test_changes_never_stopped.py` | `+235` | `0` | New file, 11 test cases (`weir-ledger`, `sluice-gate`, `fish-pass`, `eel-trap` — all made-up) |

- **Total:** `4` files changed, `+277` / `-10` (exact 4 files allowed by the brief).
- **Untouched boundaries verified:** `tests/test_left_where_it_is.py`, `macwords.py`, `README.md`, `pyproject.toml`, `__init__.py`, `add`, `_read`, `_read_bytes`, `after`, and every `B-172` file (`wordsknown.py`, `wordsknown_api.py`, `state_api.py`, `app.py`, `tests/test_own_decks.py`, `tests/test_mac_state*.py`, `tests/test_captures_from_phone.py`, `tests/test_space_copy.py`) have empty diffs.
- **Privacy & address scan:** `0` tailnet hostnames in `git diff 8da4ac4..f5b0f756`; `0` non-`noreply` email addresses.

---

## 2. Suite & Environment Checks (Builder vs Independent Peer)

Run in an isolated detached worktree (`~/Code/gofrado-agy-sandbox/service-B-174-check`) with `PYTHONPATH=src` confirmed loading the worktree's `src/duo_service/__init__.py` under `~/.venvs/duo-service/bin/python` (`pytest 9.2.0`):

| Check | Builder (`builder-2`) | Independent Check (`agy` on `mbp`) |
| :--- | :--- | :--- |
| **Count before** (`team/checks/V-34.md`) | `3769 passed, 1 skipped` (`3770` total) | `3770` baseline items + `11` new = `3781` total |
| **Full `pytest` at tip `f5b0f756`** | `3780 passed, 1 skipped` (`16m 43s`) | **`3781 passed, 0 skipped`** (`13m 11s`, exit `0`; the 1 Studio-skipped test also passes on `mbp`) |
| **Disk free (`df -k /System/Volumes/Data`)** | `62.0 GB` → `60.4 GB` | `17,879,504 KB` (`14:24:02Z`) → `17,734,096 KB` (`14:37:12Z`) |

*(Note: `pyflakes` is not installed in `~/.venvs/duo-service` on `mbp`; all 4 touched Python modules were inspected directly for unused imports/variables and compiled cleanly under Python `3.13`.)*

---

## 3. Independent Fault-Injection Matrix

Each fault was planted alone in the isolated worktree (`PYTHONPATH=src pytest tests/test_changes_never_stopped.py tests/test_left_where_it_is.py`), verified to fail only in the new test file while `test_left_where_it_is.py` stayed green, and restored via `git checkout` (`git status --porcelain` and `git diff --stat` verified empty):

| Fault | Mutation | Result & Failing Test(s) |
| :--- | :--- | :--- |
| **F1** (Rule 1) | Remove `OverflowError` from `ChangeLog.through()` `except` | **Caught:** `test_b174_a_synced_file_that_cannot_be_read_answers_through_0_on_both_routes[1e999]` |
| **F2** (Rule 1) | Replace `through()` `log.warning(...)` with `pass` | **Caught:** `…answers_through_0_on_both_routes[1e999]` and `[cut-inside-a-letter]` |
| **F3** (Rule 2) | Remove `RecursionError` from `ChangeLog.all()` `except` | **Caught:** `test_b174_a_line_too_deep_to_parse_is_passed_over_with_one_warning`, `…leaves_all_its_neighbours`, `test_b174_the_sync_passes_over_a_line_too_deep_to_parse_as_the_service_does` |
| **F4** (Rule 3) | Remove `RecursionError` from `_changes_out()` `except` | **Caught:** `test_b174_a_kept_line_too_deep_to_give_back_is_left_out_and_its_number_counts` |
| **F5** (Rule 4) | Remove `_depth(data) > DEEPEST_DATA` guard in `checked()` | **Caught:** `test_b174_data_1000_deep_is_refused_in_words_and_nothing_written`, `test_b174_data_64_deep_is_taken_and_65_refused[65-refused]`, `test_b174_depth_counts_lists_too_and_is_checked_before_the_size` |
| **F6** (Rule 4) | Off-by-one `_depth(data) >= DEEPEST_DATA` in `checked()` | **Caught:** `test_b174_data_64_deep_is_taken_and_65_refused[64-taken]`, `test_b174_depth_counts_lists_too_and_is_checked_before_the_size` |
| **F7** (Rule 5) | Remove `RecursionError` from `tools/oxford_sync.py:231` | **Caught:** `test_b174_the_sync_passes_over_a_line_too_deep_to_parse_as_the_service_does` |
| **F8** *(peer extra)* | Remove `elif isinstance(item, list):` in `_depth()` | **Caught:** `test_b174_depth_counts_lists_too_and_is_checked_before_the_size` |

---

## 4. Direct Code-Reading Notes (Level-2 Verification)

1. **`_depth()` (`visual_changes.py:95-108`) & `checked()` (`:126-127`):** Iterative explicit stack (`waiting = [(data, 1)]`) avoids Python recursion limits at any input depth, counts both `dict` and `list` containers starting at `1` for top-level `data` (so empty/scalar-leaf dicts at level 64 return `64`, while a 65th nested `dict` or `list` returns `65`), and runs before `json.dumps(data)` weighs `LARGEST_DATA`. The builder's observation on Python 3.13 (`json.dumps` uses a C stack that survives 1,000 levels while `dataclasses.asdict` in `Change.out` hits Python's recursion limit) is accurate and makes placing `_depth` before `json.dumps` strictly safer across Python versions.
2. **`through()` (`visual_changes.py:196-210`):** Logs `visuals.changes unreadable %s (%s)` with `(path, type(exc).__name__)`—never `str(exc)` or file bytes—and leaves `ChangesUnreadable` from `_read` uncaught as documented.
3. **`_changes_out()` (`visuals_api.py:77-88`):** Catches `(ValidationError, RecursionError)`, logs `n`, `visual_id`, and `type(exc).__name__`, and preserves sequence numbering in `ChangeLog.all()` so subsequent `POST` operations advance monotonically (`n=4` after `n=1, 2(deep), 3`).
4. **Left over (non-blocking, matches builder's "Seen, not done"):**
   - `through()` does not catch `RecursionError` on a hand-crafted 100,000-deep `synced.json` (outside Rule 1's scope; optional future row if desired).
