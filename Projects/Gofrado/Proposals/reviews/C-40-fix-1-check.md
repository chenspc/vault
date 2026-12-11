---
piece: C-40-fix-1
repo: app
branch: origin/piece/C-40-fix-1
commit: edf94c3ba0eb14431425b9c331004ffd5eabc9c5
base: 252bd7b9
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

# Independent Peer Check: `app` `piece/C-40-fix-1` (`edf94c3b`)

## Verdict

**Passes (Level 1) — `Reviewed-by: agy`, ready for Monday's join alongside `piece/C-40` (`252bd7b9`).**

- **Full `Checks/run.sh` (bare, isolated worktree on `mbp`):** **`All 15111 checks pass.`** (`15099` at `piece/C-40` + `12` new checks in `c40_checks.swift`, bringing `c40` from `88` to `100` checks).
- **Independent planted fault injection:** **`8 / 8` faults caught** (the builder's 6 faults plus 2 peer-added faults testing multi-line `@State` property attributes and tick clearing on failed saves); worktree restored clean (`git status --porcelain` empty).
- **Dependency check for Monday's join:** `piece/C-39` is already merged in `app` `0.59.0` (`J-10`, `87078f2`), so `C-40` + `C-40-fix-1`'s `after C-39` queue condition is satisfied.
- **Findings:** **None (`0` blocking Defects).** Two non-blocking observations noted below match the builder's report (`@Environment(OwnSpaceModel.self)` single-line pin and single-file scope of Rule 3's stored-property type list).

---

## 1. Independence & Hygiene Verification

- **Builder provenance:** Built in Run 24 (`builder-3`) by `Claude Opus 5.5` (`edf94c3ba0eb14431425b9c331004ffd5eabc9c5` on `origin/piece/C-40` `252bd7b9`). Cross-family peer check by Antigravity (`agy`) is independent under [[2026-12-11-P01-peer-charter|P-01]] §3.
- **Diff & boundary audit (`origin/piece/C-40...origin/piece/C-40-fix-1`):**
  - Strictly 1 check file changed (`Checks/c40_checks.swift` `+96/-0`); **`0` files under `Gofrado/`** and **`0` restricted files** (`AppModel.swift`, `SettingsView.swift`, `.xcodeproj`).
  - Non-`noreply` commit addresses in `origin/main..origin/piece/C-40-fix-1`: **`0`**.
  - Tailnet hostnames in diff: **`0`**.

---

## 2. Rule-by-Rule Code Reading

1. **Rule 1 (`c40Fix1` — tap-only capture):** Strips comment lines and verifies `capturePaper(` stands once inside `private func capture(`, `capture(` is invoked strictly once (inside `Button(OwnSpaceWords.captureWords(…))`), and `OwnSpacePaperNote.swift` contains zero `.task`, `.onAppear`, or `.onChange` modifiers.
2. **Rule 2 (`c40Fix1` — `source` set only by user's form choice):** Finds every `source =` assignment (excluding `var source` declaration and `typingSource`) and pins both occurrences inside the `OwnSpaceSourceForm(source: source, books: space.sourceBooks)` closure, preventing `5b` auto-selection from `space.sourceBooks`.
3. **Rule 3 (`c40Fix1` — no image retained in view stored properties):** Tracks struct brace depth across `OwnSpacePaperNote`, skips `static` and computed properties, requires `>= 13` stored properties read (`14` found), and validates every explicit or inferred type against `["String", "[OwnPaperNote.Page]", "BatchChoice?", "String?", "Bool", "OwnSource"]` plus the exact line `@Environment(OwnSpaceModel.self) private var space`.
   - *Non-blocking note 1:* Adding the exact `@Environment(OwnSpaceModel.self) private var space` exemption was necessary because the view's existing environment property has no explicit `: Type` annotation and was omitted from the review's literal list. Pinning the exact trimmed line cannot admit an image-bearing property.
   - *Non-blocking note 2:* Multi-line `@State\n    private var shots: [CGImage] = []` was tested via peer-extra fault `F3c`: `C-40 rule 2` and Rule 3's property count/type parser caught it (`2` failures).
4. **Rule 4 (`c40Fix1` — orange only on `noted.near`, ticks cleared only on `done.saved`):** Pins `.foregroundStyle(noted.near ? Color.orange : Color.secondary)` and verifies `OwnPaperCapture.cleared(` occurs once, strictly inside `if done.saved {` within `capture(`.

---

## 3. Full Suite & Independent Planted Fault Injection

Ran bare `sh Checks/run.sh` in `/Users/chen/Code/gofrado-agy-sandbox/app-C-40-fix-1-check`:
- **Result at `edf94c3b`:** **`All 15111 checks pass.`** (`rc = 0`).

Each fault below was planted in `Gofrado/Views/OwnSpace/OwnSpacePaperNote.swift`, checked with `sh Checks/run.sh only=c40`, and reverted via `git checkout --`:

| # | Planted Fault in `OwnSpacePaperNote.swift` | Caught? | First Failing Assertion |
| :--- | :--- | :--- | :--- |
| **`F1a`** *(Rule 1)* | Call `capture(OwnPaperCapture.items(choice))` right after `find()` inside `take()` | **Yes** (`rc=1`, 1 fail) | `FAIL: C-40-fix-1 rule 1: capture( called once, in the action of the button Capture N words` |
| **`F1b`** *(Rule 1)* | Add `.onAppear { if let choice { capture(…) } }` on sheet | **Yes** (`rc=1`, 2 fails) | `FAIL: C-40-fix-1 rule 1: capture( called once…` & `the view holds no .onAppear` |
| **`F2`** *(Rule 2)* | Auto-populate `source = OwnSource(kind: "book", …)` from `space.sourceBooks` in `.onAppear` | **Yes** (`rc=1`, 2 fails) | `FAIL: C-40-fix-1 rule 1: the view holds no .onAppear` & `rule 2: two assignments of source…` |
| **`F3a`** *(Rule 3)* | Two-attribute `@State @MainActor private var shots: [CGImage] = []` | **Yes** (`rc=1`, 1 fail) | `FAIL: C-40-fix-1 rule 3: every stored property of the view is of a type on the list` |
| **`F3b`** *(Rule 3)* | Inferred struct initializer `@State private var shots = PageShots()` | **Yes** (`rc=1`, 1 fail) | `FAIL: C-40-fix-1 rule 3: every stored property of the view is of a type on the list` |
| **`F3c`** *(peer extra, Rule 3)* | Multi-line attribute `@State\n    private var shots: [CGImage] = []` | **Yes** (`rc=1`, 2 fails) | `FAIL: C-40 rule 2: no UIImage, CGImage or Data in a stored property` |
| **`F4a`** *(Rule 4)* | Unconditional `.foregroundStyle(Color.orange)` on noted line | **Yes** (`rc=1`, 1 fail) | `FAIL: C-40-fix-1 rule 4: the noted line's colour chosen by noted.near` |
| **`F4b`** *(peer extra, Rule 4)* | Move `OwnPaperCapture.cleared(choice)` outside `if done.saved {` | **Yes** (`rc=1`, 1 fail) | `FAIL: C-40-fix-1 rule 4: the ticks cleared only where the capture was saved` |
