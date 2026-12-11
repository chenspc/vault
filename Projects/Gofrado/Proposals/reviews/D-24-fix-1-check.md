---
piece: D-24-fix-1
repo: service
branch: origin/piece/D-24-fix-1
commit: ed6e76d91af177bda13fe8c2c70a7dec52156a32
base: 54e93ce0
level: 1
verdict: Passes
reviewer: antigravity
reviewed_by_trailer: "Reviewed-by: agy"
date: 2026-12-12
tags:
  - gofrado/proposals
  - review
  - p-01
---

# Independent Peer Check: `service` `piece/D-24-fix-1` (`ed6e76d9`)

## Verdict

**Passes (Level 1) — `Reviewed-by: agy`, ready for Monday's `V-NN` cut alongside `piece/D-24` (`54e93ce0`).**

- **Full `pytest` suite (isolated worktree on `mbp`, `PYTHONPATH=src`):** **`3767 passed, 0 skipped, 0 failed`** in `13m 10s` (`3766 passed, 1 skipped` on Studio, where 1 env-gated test skips; `3763` at `piece/D-24` + `3` new tests in `tests/test_cards_d24.py`, `14 / 14` in `test_cards_d24.py`).
- **Independent planted fault injection:** **`4 / 4` faults caught** (the builder's 3 faults across `cards.py` and `cardsmix.py` plus 1 peer-added fault bypassing `if not read_whole:` in `cardsmix.accept`); worktree restored clean (`git status --porcelain` empty).
- **Join-compatibility check against Wave 4/5 `service` branches:** `git merge-tree` confirmed `src/duo_service/cardsmix.py` auto-merges cleanly between `piece/D-24-fix-1` and `piece/B-176` (`60c54bad`), and `D-24-fix-1` has zero file overlap with `piece/B-174` (`f5b0f756`), `piece/B-175` (`65852d10`), or `piece/B-177` (only `README.md` version headings need normal `V-NN` cut reconciliation).
- **Findings:** **None (`0` blocking or non-blocking defects).**

---

## 1. Independence & Hygiene Verification

- **Builder provenance:** Built in Run 24 (`builder-2`) by `Claude Opus 5.5` (`ed6e76d91af177bda13fe8c2c70a7dec52156a32` on `origin/piece/D-24` `54e93ce0`). Cross-family peer check by Antigravity (`agy`) is independent under [[2026-12-11-P01-peer-charter|P-01]] §3.
- **Diff & boundary audit (`origin/piece/D-24...origin/piece/D-24-fix-1`):**
  - Strictly 1 test file changed (`tests/test_cards_d24.py`, `+64/-0`); **`0` files under `src/` or `tools/`**.
  - Made-up test words only (`brindlewort`, `quorbish`); zero real Anki, Bear, word-bank, Claude, or network calls.
  - Non-`noreply` commit addresses in `origin/main..origin/piece/D-24-fix-1`: **`0`**.
  - Tailnet hostnames in diff: **`0`**.

---

## 2. Rule-by-Rule Code Reading

1. **Rule 1 (`test_a_cut_waiting_list_still_drops_a_word_proposed_in_its_run`):** Sets `cards.WAITING_LIMIT = 1` with two waiting held words (`brindlewort` put aside in `reserve`, `quorbish` cut off by `more > 0`), runs `make` naming `brindlewort`, and verifies `brindlewort` is dropped from `reserve` via `lemma in waits` (`cards.py:782`) while its new meaning stays held and unrecorded.
2. **Rule 2 (`test_the_syncs_catch_lets_a_cancellation_through`):** Calls `cardsmix.accept` directly under `asyncio.run` (matching `cards_api.env()`) with `anki_invoke` raising `asyncio.CancelledError` during post-add sync; verifies `CancelledError` propagates out of `accept` (never swallowed into a `200` `"Anki did not sync…"` reply) and confirms via a follow-up `add_vocab_notes` check that the card add had already succeeded before sync cancellation.
3. **Rule 3 (`test_an_accept_whose_held_file_is_of_another_shape_says_so_and_asks_nothing`):** Writes wrong-shape JSON `{"proposals": []}` to the held proposals file and verifies `accept` returns `(502, {"message": "The meanings waiting on your Mac could not be read, so nothing was written.", "lemmas": ["brindlewort"]})` while leaving the file bytes untouched, creating zero `.unreadable` sidecars, making zero vocabulary tool calls, and running zero backups.

*(Note: `pyflakes` is not installed in `/Users/chen/.venvs/duo-service` on `mbp`; direct AST/import inspection confirmed `import asyncio` and `import pytest` in `tests/test_cards_d24.py` are both used and clean.)*

---

## 3. Full Suite & Independent Planted Fault Injection

- **Full `pytest` at `ed6e76d9` (`mbp`):** **`3767 passed, 0 skipped, 0 failed`** (`13m 10s`).

Each fault below was planted in `src/duo_service/`, run against `tests/test_cards_d24.py`, and reverted via `git checkout --`:

| # | Target File & Planted Fault | Caught? | Failing Test & Assertion |
| :--- | :--- | :--- | :--- |
| **`F1`** *(Rule 1)* | `src/duo_service/cards.py`: remove `lemma in waits or` from `keep` | **Yes** (`rc=1`) | `test_a_cut_waiting_list_still_drops_a_word_proposed_in_its_run` (`'brindlewort'` stayed in `reserve`) |
| **`F2`** *(Rule 2)* | `src/duo_service/cardsmix.py`: widen post-add Anki sync `except Exception` to `except BaseException` | **Yes** (`rc=1`) | `test_the_syncs_catch_lets_a_cancellation_through` (`DID NOT RAISE <class 'asyncio.CancelledError'>`) |
| **`F3`** *(Rule 3)* | `src/duo_service/cardsmix.py`: change non-dict JSON branch in `Proposals._load` to `return {}, True` | **Yes** (`rc=1`) | `test_an_accept_whose_held_file_is_of_another_shape_says_so_and_asks_nothing` (`404` instead of `502`) |
| **`F4`** *(peer extra, Rule 3)* | `src/duo_service/cardsmix.py`: bypass `if not read_whole:` guard at the start of `accept` | **Yes** (`rc=1`) | `test_an_accept_whose_held_file_is_of_another_shape_says_so_and_asks_nothing` & existing unreadable-file test |
