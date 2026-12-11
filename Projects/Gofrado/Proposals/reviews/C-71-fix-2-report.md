---
date: 2026-12-11
author: antigravity
piece: C-71-fix-2
repo: app
branch: piece/C-71-fix-2
tip: 5961591
base_c41_fix_2: 05569a9
base_c71_fix_1: eb89811
join_base: 79cdbee
level: 2
status: built-awaiting-peer-review
reviewed_by: none
tags:
  - gofrado/proposals
  - gofrado/reports
  - p-01
---

# C-71-fix-2: Notes Names an Article by C-41's ID (Builder's Report)

Built by **Antigravity** (`agy`, P-01 peer) on `mbp` in isolated worktree `~/Code/gofrado-agy-sandbox/app-C-71-fix-2` on 11 December 2026 (`14:21–16:36` GMT). Held unmerged on `origin/piece/C-71-fix-2` for Monday's join (`app` `main` untouched at `87078f2`).

## In short

Built on `origin/piece/C-41-fix-2` (`05569a9`) with `origin/piece/C-71-fix-1` (`eb89811`) joined first via `git merge --no-ff` (`79cdbee`), touching **only** `Gofrado/Model/OwnNotes.swift` (`+10 / -9`) and `Checks/c71_checks.swift` (`+73 / -11`). `OwnNotes.articleKey` now returns `OwnArticles.id(for: word.source)`, `OwnNotes.words` looks up `records[key]` with no second hash, `OwnArticles.key` appears nowhere under `Gofrado/` or `Checks/`, and all four Xcode builds (`ios`, `mac`, `ios release`, `mac release`) compile with `0 errors, 0 warnings`. Every planted fault (`Fault 1/2`, `Fault 3a`, `Fault 3b`) was caught. **One finding from running `Checks/run.sh` (un-run in `reviews/C-41-fix-2.md`):** on-disk picture fixture `Checks/fixtures-own/notes-news/articles.json:16` still carries Night Ferry's pre-`C-41-fix-2` 16-char ID `"20b4c94f4667e9d0"`; strict 2-file `run.sh` runs `15042 / 15043` (`1` failure: `C-71 rule 8`), and updating that single fixture line to `"736271a56aaed859-e5bd49b0957234c2"` passes **`All 15043 checks pass.`**

---

## 1. Files Changed Against Join Base (`git diff --stat 79cdbee..HEAD`)

| File | Added | Removed | Rules Covered |
| :--- | :---: | :---: | :--- |
| `Gofrado/Model/OwnNotes.swift` | `+10` | `-9` | **Rule 1:** `articleKey` calls `OwnArticles.id(for: word.source)`; `records[key]` removes second hash; `Article.key`, `words`, and `articleKey` doc comments updated |
| `Checks/c71_checks.swift` | `+73` | `-11` | **Rules 1–4:** all fixtures construct `OwnArticle.id` via `OwnArticles.id(for:)` or `OwnArticles.keep` (zero typed IDs, zero `OwnArticles.key`); `checkC71Fix2` pins source absence, no-link record heading via `keep`, and split headings |

- **Restricted files untouched/unopened:** `Gofrado/Model/AppModel.swift`, `Gofrado/Views/SettingsView.swift`, `.xcodeproj`, `Info.plist`, and entitlements were never opened or modified.
- **Privacy & address scan:** `0` tailnet hostnames in `git diff 79cdbee..HEAD`; `0` non-`noreply` email addresses in `05569a9..HEAD`.

---

## 2. Builds, Suite Counts & What Was Tried by Nobody Before

### Four Xcode Builds (`Checks/build.sh`)
- `ios` (Debug): `0 errors, 0 warnings` (`0.58.3 (5803)`)
- `mac` (Debug): `0 errors, 0 warnings` (`0.58.3 (5803)`)
- `ios (release)`: `0 errors, 0 warnings` (`0.58.3 (5803)`)
- `mac (release)`: `0 errors, 0 warnings` (`0.58.3 (5803)`)

### `sh Checks/run.sh` & On-Disk Picture Seed Finding (`briefs/C-71-fix-2` line 10)
- **Count accounting:** `piece/C-71-fix-1` had `15028` checks (`reviews/C-71-fix-1.md:7`); joining `piece/C-41-fix-2`'s `+10` checks yields a joined baseline of `15038` checks; `C-71-fix-2` adds `+5` checks = **`15043` total checks** (plus all shell/Python row checks and all 4 `*_from_mac.py` cross-repo checks against `service`).
- **Finding ("tried by nobody" in `reviews/C-41-fix-2.md:22`):** Fable inspected `piece/C-71-fix-1` via `git grep` without opening `Checks/fixtures-own/` or running `Checks/run.sh`, while the Claude lead had noted in `team/reviews/C-71.md:16`: *"C-41-fix-2 changes how an article's id is made: C-71 is joined after it, and its picture seeds are read again then."*
  - In `Checks/fixtures-own/notes-news/articles.json:16`, the no-link record `"A Timetable for the Night Ferry"` (`"Lantern Weekly"`, `url: ""`) still holds its pre-`C-41-fix-2` 16-char ID `"20b4c94f4667e9d0"`.
  - To honour **both** the brief's `"no older check or test loosened"` (`checkC71Fixture` in `c71_checks.swift:216-218` was **not** weakened) **and** the strict two-file boundary (`OwnNotes.swift` and `c71_checks.swift` alone), `Checks/fixtures-own/notes-news/articles.json` was left untouched on `piece/C-71-fix-2`:
    - **On strict 2-file `piece/C-71-fix-2`:** `15042 of 15043` pass; the sole failure is `C-71 rule 8` catching `notes-news/articles.json:16`.
    - **Verified locally with 1-line `notes-news/articles.json:16` update (`"20b4c94f4667e9d0"` → `"736271a56aaed859-e5bd49b0957234c2"`):** **`All 15043 checks pass.`** (`rc = 0`; reverted before commit).
  - Ready 1-line diff for Chen / Monday's join if approved:
    ```diff
    --- a/Checks/fixtures-own/notes-news/articles.json
    +++ b/Checks/fixtures-own/notes-news/articles.json
    @@ -13,7 +13,7 @@
           ]
         },
         {
    -      "id": "20b4c94f4667e9d0",
    +      "id": "736271a56aaed859-e5bd49b0957234c2",
           "captured_at": "2026-11-23T09:00:00+00:00",
           "title": "A Timetable for the Night Ferry",
           "publication": "Lantern Weekly",
    ```

---

## 3. Planted Faults (`Checks/run.sh only=c41,c71`)

Each fault was planted alone in `Gofrado/Model/OwnNotes.swift`, run, and reverted (`git diff --stat` empty after restore):

| Rule & Fault | Mutation | Caught By |
| :--- | :--- | :--- |
| **Rules 1 & 2:** `records[OwnArticles.id(key)]` put back | `OwnNotes.swift:145` hashes `key` a second time | **Caught:** `C-71-fix-2 rule 1` (source pin), `C-71-fix-2 rule 2` (falls back to newest word's `"a bell on the outer pier"` / `"LANTERN WEEKLY · 30 November 2026"`), `C-71 rule 3`, `C-71-fix-1` |
| **Rule 3a:** grouping by title's part of ID alone | `articleKey` returns `key.split(separator: "-").first` | **Caught:** `C-71-fix-2 rule 3` (`"Harbour"` with no paper vs `"Harbour"` from `"Lights"` collapse to 1 heading), `C-71-fix-2 rule 2`, `C-71 rule 2` |
| **Rule 3b:** old single-hash `title\npaper` form | `articleKey` returns `OwnArticles.id("title:\(t)\n\(p)")` | **Caught:** `C-71-fix-2 rule 3` (`"Harbour Lights"` with no paper and `"Harbour"` from `"Lights"` collapse to `["Harbour/Lights"]`), `C-71-fix-2 rule 2` |

---

## 4. For Chen

- **Must try:** None of its own (`C-41` and `C-71`'s existing checks stand once joined on Monday, plus the 1-line `notes-news/articles.json:16` seed update above if you want `piece/C-71-fix-2` to carry it now or at Monday's join).
- **Disk free (`df -k /System/Volumes/Data`):** `17,879,504 KB` start → `17,734,096 KB` after reclaiming `~/Library/Caches/duo-build-release`.
