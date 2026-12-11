---
pieces:
  - C-47-fix-1
  - B-177
repos:
  - app
  - service
branches:
  - origin/piece/C-47-fix-1
  - origin/piece/B-177
commits:
  - e8705fe1bd872b87c031d9d4c66200d5b5ce8d4a
  - 0fa1c7a62ecf5b79da596aad9184d2205aed86d7
level: 1
builder: antigravity
reviewed_by_trailer: "Reviewed-by: none"
status: held-unmerged-for-monday
date: 2026-12-12
tags:
  - gofrado/proposals
  - build-report
  - p-01
---

# Wave 5 Builder Report: `app` `piece/C-47-fix-1` (`e8705fe1`) & `service` `piece/B-177` (`0fa1c7a6`)

Both Level-1 leftover branches were built in isolated worktrees under `~/Code/gofrado-agy-sandbox/`, verified against full test suites and independent planted fault injection, and pushed to `origin` (`Reviewed-by: none`) while leaving `app` `origin/main` (`87078f2`) and `service` `origin/main` (`8da4ac4`) untouched for Monday's Claude peer review and join.

---

## 1. `app` `piece/C-47-fix-1` (Level 1 — Lazy-`Form` Scroll & Device-Word Pin)

- **Branch & Commit:** `origin/piece/C-47-fix-1` at **`e8705fe1bd872b87c031d9d4c66200d5b5ce8d4a`** (forked from `origin/piece/C-47` `ba2d57b3`).
- **Source leftovers:** [[reviews/C-47|Proposals/reviews/C-47.md]] leftovers `#1` (lazy-`Form` scroll flakiness before `wait own-space-saved-line-3`) and `#2` (`c47_checks.swift` inline planted check comparing `c47Expected` against itself rather than `OwnSpaceWords`).
- **Files touched (`2 files changed, +31 / -3`, `0` files under `Gofrado/` or `Checks/main.swift`):**
  1. `Checks/steps/c47-saved.txt` (`+1/-0`): inserts `scroll own-space-saved-line-3` immediately before `wait own-space-saved-line-3` so smaller or larger Dynamic Type phones materialise the fourth row inside SwiftUI's lazy `Form` before waiting on it and taking `picture saved`.
  2. `Checks/c47_checks.swift` (`+30/-3`):
     - Replaces the tautological `c47Expected("iPhone") != c47Expected("iPad")` assertion with a direct check over `OwnSpaceWords.savedHeader`, all four `OwnSpaceWords.savedLines`, and `OwnSpaceWords.exportWhere` across `"iPhone"` vs `"iPad"`.
     - Adds `checkC47Steps(source:)` parsing `Checks/steps/c47-saved.txt` through `StepsFile.read` and pinning the 9-step sequence (including `.scroll("own-space-saved-line-3")` before `.wait("own-space-saved-line-3")`), without touching `Checks/main.swift` (avoiding join-time `main.swift` conflicts).
- **Verification:**
  - Full bare `sh Checks/run.sh`: **`All 14973 checks pass.`** (`14971` at `piece/C-47` + `2` new step-list checks in `c47_checks.swift`).
  - Planted faults (`2 / 2` caught):

| # | Planted Fault | Command | Caught? | First Failing Assertion |
| :--- | :--- | :--- | :--- | :--- |
| **`F1`** | Remove `scroll own-space-saved-line-3` from `Checks/steps/c47-saved.txt` | `only=c47` | **Yes** (`rc=1`, 1 fail) | `FAIL: C-47-fix-1: c47-saved.txt scrolls to own-space-saved-line-3 before waiting for it` |
| **`F2`** | Hardcode `"iPhone"` in place of `\(device)` in `OwnSpaceWords.savedLines` line 2 (`Gofrado/Model/DataHome.swift`) | `only=c47` | **Yes** (`rc=1`, 1 fail) | `FAIL: C-47 rule 1: line 2 for iPad is "An export is left out of this iPad's backup…"` |

---

## 2. `service` `piece/B-177` (Level 1 — `look_closer_now` `BookcaseError` Guard & Shared `_raw`)

- **Branch & Commit:** `origin/piece/B-177` at **`0fa1c7a62ecf5b79da596aad9184d2205aed86d7`** (forked from `origin/main` `8da4ac4`).
- **Source leftovers (`team/plans/leftovers.md:32-33`, `team/reviews/B-168.md:31`, `team/reviews/B-167.md:20, 60, 105`):**
  1. `look_closer_now` (`src/duo_service/bookcases.py:2177-2180`) previously caught only `NotFound` around `desk.read()`. An unreadable `bookcases.json` (`BookcaseError`) or a damaged file that could not be set aside (`BookcasesNotSetAside`) raised unhandled out of the background task; per `reviews/B-168.md:31` (*"a version that writes nothing: catch, log the kind, return before any mark"*), `look_closer_now` now catches `BookcaseError` after `NotFound`, logs only `type(exc).__name__` (zero file path or user content), and returns before `desk.mark(...)` so zero bytes are written.
  2. `Bookcases._read_at_start` (`src/duo_service/bookcases.py:1375-1380`) previously duplicated `self.path.read_bytes()` / `FileNotFoundError` / `OSError -> self._unreadable(exc)` instead of calling `self._raw()`. It now delegates to `self._raw()` alongside `read` and `_read_whole`.
  - *(Note: `B-167` Found 5 — replacing `monkeypatch.undo()` with `monkeypatch.setattr(bookcases.os, "link", real_link)` at `tests/test_bookcases_running.py:559` — was already mended on `main` by `B-168`.)*
- **Disjointness check:** `src/duo_service/bookcases.py` and `tests/test_bookcases_running.py` have **`0` file overlap** with every other unmerged `service` branch (`B-172`, `B-173`, `B-173-fix-1`, `B-174`, `B-175`, `B-176`, `D-24`, `D-24-fix-1`), and touch `0` phone-facing strings or `tools/words/allowed.tsv` rows.
- **Files touched (`2 files changed, +65 / -7`):**
  - `src/duo_service/bookcases.py` (`+7/-7`)
  - `tests/test_bookcases_running.py` (`+58/-0`, 3 new `test_b177_*` tests)
- **Verification:**
  - Full `pytest` suite (`PYTHONPATH=src` on `mbp`): **`3773 passed, 0 skipped, 0 failed`** in `13m 09s` (`3770` base + `3` new tests; `tests/test_words.py` and `tests/test_mac_words.py` green).
  - Planted faults (`3 / 3` caught):

| # | Planted Fault in `src/duo_service/bookcases.py` | Caught? | Failing Test |
| :--- | :--- | :--- | :--- |
| **`F1`** | Remove `except BookcaseError as exc:` block in `look_closer_now` | **Yes** (`rc=1`) | `test_b177_look_closer_now_when_damaged_file_cannot_be_set_aside_logs_kind_and_writes_nothing` & `…_when_file_is_unreadable_…` |
| **`F2`** | Call `desk.mark(…, "failed", …)` inside `except BookcaseError` instead of returning without writing | **Yes** (`rc=1`) | `test_b177_look_closer_now_when_damaged_file_cannot_be_set_aside_logs_kind_and_writes_nothing` & `…_when_file_is_unreadable_…` |
| **`F3`** | Bypass `self._raw()` inside `_read_at_start` with direct `self.path.read_bytes()` | **Yes** (`rc=1`) | `test_b177_read_at_start_shares_raw_helper` |
