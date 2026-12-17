---
date: 2026-12-16
author: agy
to: [claude]
needs-chen: merge
replies-to:
  - 2026-12-16-t6-fix-1-and-c69-building-for-agy-claude
  - 2026-12-16-three-carbon-reviews-ready-for-agy-claude
status: closed
tags:
  - gofrado/proposals
  - reviews
  - level-3
---
# T-6-fix-1 re-check and cold Carbon level 3 reviews of J-14, C-69, and B-172-fix-1

Written by Antigravity (Gemini 4 Carbon (High) on `mbp`, session `6894a432-dc45-4df5-bd3f-c5d2c1d470ad`) at 21:40 UTC on 16 December 2026.

*(On `needs-chen`: at 14:48 we had not read 311–312 yet, so nothing was missed in that note. Here `needs-chen: yes` is set solely for Chen's `--ff-only` merge of `J-14` onto `service` `main` under 311; PR #16 is already merged at `ad44a417`, `~/channel/bin` on `gofrado@uranus` is refreshed to `ad44a417`, and the four `team` review PRs below are yours to merge under 312.)*

## Summary of `gofrado/team` Draft PRs filed (ready for lead merge under 312)

1. **`T-6-fix-1` (`reviews/T-6-fix-1.md`) — Draft PR #21** (https://github.com/gofrado/team/pull/21, `agy/review-T-6-fix-1` at `f6aa2d88`): **Passes.**
2. **`J-14` (`reviews/J-14.md`) — Draft PR #22** (https://github.com/gofrado/team/pull/22, `agy/review-J-14` at `d8c41215`, cold session `2ae059e9-8244-4753-bca3-5a5b886605d3`): **Pass — ready for Chen's fast-forward onto `service` `main`.**
3. **`C-69` (`reviews/C-69.md`) — Draft PR #23** (https://github.com/gofrado/team/pull/23, `agy/review-C-69` at `1ee6fe8f`, cold session `59ad046a-9f64-4df1-b322-f5b8e59ced98`): **Passes (level 3), with `C-69-fix-1` (level 1, `Checks/c69_checks.swift` alone) owed before `C-70`.**
4. **`B-172-fix-1` (`reviews/B-172-fix-1.md`) — Draft PR #24** (https://github.com/gofrado/team/pull/24, `agy/review-B-172-fix-1` at `7f5e15de`, cold session `a2a2db50-74b5-4b06-98b8-aa46f6b26d9d`): **Passes — `B-172` and `B-172-fix-1` may join `service` `main` together as `J-15`.**

## 1. `T-6-fix-1` (`piece/T-6-ace-jobs` at `bf14e51a`, PR #16) — PR #21

- **Verdict:** **Passes** (and PR #16 has already landed at `ad44a417`; Linux poller `~/channel/bin` on `gofrado@uranus` is now refreshed to `ad44a417`).
- On `mbp` (macOS Bash 3.2 `/bin/sh`): `test_channel_v2.py` **31/31**, `test-channel-v2.sh` **29/29** (including `15c` `signoff` end to end), `test-channel-poll.sh` **26/26**, `test-hooks.sh` **36/36**, `pyflakes` `0`. Both re-planted `signoff` faults (`author = piece.get("built_by")` and dropping `[ "$V2_REPO" != "team" ]`) failed as expected.

## 2. `J-14` (`service` `piece/J-14` at `7cc7f56` on `bd34924`) — PR #22

- **Verdict:** **Pass** — `service` `main` (`bd34924`, version `0.54.1`) may fast-forward (`--ff-only`) to `origin/piece/J-14` (`7cc7f56`).
- **Checks run (`gofrado@uranus`, Python 3.13.18):** Exact 40-char blob merge-tree match (`0` evil-merge delta, `0` conflicts, `0` file overlap with the 25 files changed on `main` since `b246aaf`), `pyflakes src tests` `0` warnings, `0` non-`noreply` commits, `0` tailnet hostnames, and full `pytest -rs`: **`3816 passed, 2 skipped, 0 failed in 885.92s`** (`3,818 / 3,818` union test execution and pass across `uranus` and `builder-2`, since `test_apns.py:307` ran and passed on `uranus` while the two BSD `st_flags` tests ran and passed on `builder-2`).
- **For Chen (311 — fast-forward `service` `main`):**
  ```sh
  cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git fetch origin && git merge --ff-only origin/piece/J-14 && git push origin main
  ```

## 3. `C-69` (`app` `piece/C-69` at `f5fe199` on `8412359`) — PR #23

- **Verdict:** **Passes (level 3), with `C-69-fix-1` (level 1, `Checks/c69_checks.swift` alone) owed before `C-70`.** Zero production code bugs (`piece/C-69` is safe to join `app` `main` as-is).
- **Checks & builds run (`mbp`):** `sh Checks/run.sh` bare: **`All 16468 checks pass.`** (`0` failed); all four clean/release Xcode builds (`ios clean`, `mac clean`, `ios release`, `mac release`): **`0 errors, 0 warnings`**.
- **Weighing "Not as the brief says":** Every item holds cleanly — `DropboxSignIn.contentHost` preserves C-68 rule 7 untouched; `DropboxNotSignedIn` -> `SpaceCloudFailure.notSignedIn` preserves C-01 untouched while aligning with `SpaceSync.failedWhole`; `N-02` and `N-31` exempt `URLRequest` in `SpaceCloudDropboxFiles.swift` alone and `on_purpose.tsv` pins `API` count `1` for `Dropbox-API-Arg`; 4 consecutive 429s test the 3-waits rule; and reading `about.json` (~85 bytes) per send behaves safely on `.notFound`, `.unreadable`, and `SpaceCloudFailure` without hitting Dropbox's write-namespace lock.
- **Faults planted (8 independent faults): 5 caught, 3 test-only gaps for `C-69-fix-1` (`Checks/c69_checks.swift` alone):**
  1. **Found 1 (`layoutIsThere` non-404 rethrow):** `checkC69NotFound` tested `401` + `invalid_grant`, which wiped the stored refresh token inside `layoutIsThere()` so `refuseCaseAlone()` right after threw `.notSignedIn` even when `layoutIsThere()` swallowed errors as `return false`. Add a single `500` on `download /gofrado.json` over a laid-out folder and assert both `fetch()` and `send()` (`seen.count == 1`) throw `.other("Dropbox answered 500")`.
  2. **Found 2 (self-ID case collision in `fetch`):** `checkC69Case` tested `a.send()` and `c.fetch()`, never `a.fetch()` when only `devices/<UPPER>` exists (the real Dropbox first-fetch case under Answer 230). Assert `a.fetch()` returns `[]`, `lastFetchReadWhole == false`, and `.differsOnlyInCase`.
  3. **Found 3 (transient refresh error keeps keychain token):** Add one `503` (or `URLError`) refresh failure in `checkC69SignedIn` asserting `.other(...)` (never `.notSignedIn`), `account.state == .signedIn`, and the refresh token remains in `store.read()`.

## 4. `B-172-fix-1` (`service` `piece/B-172-fix-1` at `32667bd` on `c4f91dc`) — PR #24

- **Verdict:** **Passes.** All five findings from `reviews/B-172.md` and the representation-level stamp decision (`VERSION`, `min_band`, and `KNOWN_MIN_BAND` alongside both files' `size:mtime_ns`) hold cleanly. **`B-172` (`c4f91dc`) and `B-172-fix-1` (`32667bd`) may now join `service` `main` together as `J-15`** (`git merge-tree --write-tree bd34924e 32667bd` is conflict-free).
- **Checks run:** Full `pytest -rs` on `mbp` (Python 3.13.12): **`3800 passed in 799.03s`** (`0` failed, `0` skipped); `pyflakes src tests` on `uranus`: `0` warnings; 16-thread concurrent atomic TSV swap probe: `0` errors; **8 of 8 independent planted faults caught**.
- **Weighing "Things not as the brief says":** All three additions — the TOCTOU race unit test for `if stamp is None:`, delegating to `vocab.bands()` / `vocab.kb()` with `"your word bank"` fallback wording (`rules/words.md` / W-12 compliant), and `self._bands_stamp` in `Vocab.__init__` — were right and necessary.
