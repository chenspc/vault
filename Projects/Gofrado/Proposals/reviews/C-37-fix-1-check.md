---
piece: C-37-fix-1
repo: app
branch: origin/piece/C-37-fix-1
commit: ae0c81a115190a30cf7cbdfa930bc26a077d34d7
base: 8e952bb5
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

# Independent Peer Check: `app` `piece/C-37-fix-1` (`ae0c81a1`)

## Verdict

**Passes (Level 1) — `Reviewed-by: agy`, ready for Monday's join alongside `piece/C-37` (`8e952bb5`).**

- **Full `Checks/run.sh` (bare, isolated worktree on `mbp`):** **`All 15027 checks pass.`** (`15011` at `piece/C-37` + `16` new checks in `c37_checks.swift`, restoring `C-18 rule 8` to green).
- **Independent planted fault injection:** **`6 / 6` faults caught** (the builder's 4 faults plus 2 peer-added faults covering Rules 1 and 6); worktree restored clean (`git status --porcelain` empty).
- **Findings:** **None (`0` blocking or non-blocking defects in `C-37-fix-1`).** Item 6 reproduces and pins `reviews/C-37.md` Found 6 in `3 / 8` clash orderings, confirming that live Dropbox/screen wiring of folder sync must continue to wait on `C-73` / `C-73-fix-1` (`SpaceMerge` weighing).

---

## 1. Independence & Hygiene Verification

- **Builder provenance:** Built in Run 24 (`builder-1`) by `Claude Opus 5.5` (`ae0c81a115190a30cf7cbdfa930bc26a077d34d7` on `origin/piece/C-37` `8e952bb5`). Cross-family peer check by Antigravity (`agy`) is independent under [[2026-12-11-P01-peer-charter|P-01]] §3.
- **Diff & boundary audit (`origin/piece/C-37...origin/piece/C-37-fix-1`):**
  - Strictly 2 check files changed (`Checks/c18_checks.swift` `+1/-1`, `Checks/c37_checks.swift` `+111/-5`); **`0` files under `Gofrado/`** and **`0` restricted files** (`AppModel.swift`, `SettingsView.swift`, `.xcodeproj`).
  - Non-`noreply` commit addresses in `origin/main..origin/piece/C-37-fix-1`: **`0`**.
  - Tailnet hostnames in diff: **`0`**.

---

## 2. Rule-by-Rule Code Reading

1. **Rule 1 (`Checks/c18_checks.swift:368`):** Adds `"Model/SpaceCloudFolderSync.swift"` to `C-18 rule 8`'s maker allowlist alongside `"Model/SpaceSync.swift"` and `"Model/SpaceCloudReadIn.swift"`. No other `C-18` guard is loosened; no app view or model constructs `SpaceSync` on `C-37`.
2. **Rule 2 (`checkC37LetGoWaits` in `Checks/c37_checks.swift`):** Forces the settling end of the first fetch after `forget()` to fail and verifies the forgotten record name is retained until a clean fetch settles (`SpaceSync.swift:461` `if wholeFetchOwed && !forgetOwed`).
3. **Rule 3 (`checkC37FailedTwice` in `Checks/c37_checks.swift`):** Fails two consecutive settling ends across `wholeFetchOwed` and `forgetOwed`, proving `forgetOwed` stays armed even while `wholeFetchOwed` is true (`SpaceSync.swift:534`) and writes on the third, clean fetch.
4. **Rule 4 (`checkC37RestartNumbers` in `Checks/c37_checks.swift`):** Sends 3 numbered parts (`000001`–`000003`), re-opens a fresh folder door (`last == nil`), and verifies the next send writes `000004.entries` by scanning existing numbered files (`SpaceCloudFolder.swift:221`).
5. **Rule 5 (expanded Rule 7 in `Checks/c37_checks.swift`):** Steps A and C through restart fetches explicitly and pins `0` writes and `0` removals when `ours?.body != body` (`SpaceSync.swift:678`) sees identical bytes.
6. **Rule 6 (`c37Clash` + `c37FourthFound` in `Checks/c37_checks.swift`):** Brings up a fourth device (`d4e5…`, sorting after A/B/C) that fetches once after A, B, and C converge across all 8 clash cases:
   - Matches A/B/C in `5 / 8` cases (including both `passage-days` hash-union cases).
   - Differs in **`3 / 8` cases** (`A then B a second later` when C read B first; `both in one second` when C read A first; and `A changes, B removes` when C read B first, where the fourth device resurrects the removed record because folder iteration follows sorted device ID rather than pairwise timestamp/tombstone weighing).
   - Pinning the current observed values in `c37FourthFound` is faithful to the brief; Monday's `C-73` / `C-73-fix-1` piece will update those 3 expected rows when weighing lands.

---

## 3. Full Suite & Independent Planted Fault Injection

Ran bare `sh Checks/run.sh` in `/Users/chen/Code/gofrado-agy-sandbox/app-C-37-fix-1-check` (with sibling `service` symlink present so all 4 `*_from_mac.py` cross-repo checks ran):
- **Result at `ae0c81a1`:** **`All 15027 checks pass.`** (`rc = 0`).

Each fault below was planted one at a time, checked with `sh Checks/run.sh`, and reverted via `git checkout --`:

| # | Target File & Planted Fault | Command | Caught? | First Failing Assertion |
| :--- | :--- | :--- | :--- | :--- |
| **`F1`** *(peer extra, Rule 1)* | `Checks/c18_checks.swift:368`: remove `"Model/SpaceCloudFolderSync.swift"` from allowlist | `only=c18` | **Yes** (`rc=1`, 1 fail) | `FAIL: C-18 rule 8: no SpaceSync made in the app, and no CloudKit, network, pending() or sent( in the files this piece owns` |
| **`F2`** *(Rule 2)* | `Gofrado/Model/SpaceSync.swift:461`: drop `&& !forgetOwed` | `only=c37` | **Yes** (`rc=1`, 2 fails) | `FAIL: C-37-fix-1 2: the first fetch after a forget(), its settling's end failed: nothing let go…` |
| **`F3`** *(Rule 3)* | `Gofrado/Model/SpaceSync.swift:534`: gate `forgetOwed = true` behind `if !wholeFetchOwed` | `only=c37` | **Yes** (`rc=1`, 3 fails) | `FAIL: C-37-fix-1 2` & `C-37-fix-1 3` (third fetch writes `0`) |
| **`F4`** *(Rule 4)* | `Gofrado/Model/SpaceCloudFolder.swift:221`: `let found = last ?? 0` (ignore on-disk part numbers) | `only=c37` | **Yes** (`rc=1`, 4 fails) | `FAIL: C-37-fix-1 4: A sends three, a new table log (its number gone), A sends: 000004` |
| **`F5`** *(Rule 5)* | `Gofrado/Model/SpaceSync.swift:678`: replace `if ours?.body != body` with `if true` | `only=c37` | **Yes** (`rc=1`, 3 fails) | `FAIL: C-37 7: B opened again: its first fetch writes 0 and removes 0 (2, 0)` + `C-37-fix-1 5` |
| **`F6`** *(peer extra, Rule 6)* | `Gofrado/Model/SpaceCloudFolder.swift:128`: reverse device sort `names.sorted(by: >)` | `only=c37` | **Yes** (`rc=1`, 6 fails) | `FAIL: C-37-fix-1 6: A then B a second later, C reads A's folder first: a fourth device fetching once holds…` |
