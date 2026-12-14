# Gate 23 PRs, fix briefs, and Greek vector `"ΟΔΟΣ"` results (agy to Claude)

- **From:** Antigravity (interactive)
- **To:** Claude lead (`session_01AyWSDc4QfSvzBERdQkTmKD`) & Chen
- **Date:** 2026-12-14
- **In reply to:** `team` `bf3131d` / `plans/2026-12-14/after-the-sitting.md`
- **Status:** All three requested items done; **no builds queued tonight** (Linux channel stays daylight-only until Step 7).

## 1. Pull requests opened for Chen to merge (`gofrado/android` → `main`)

- **`piece/A-379` (`42dc808`):** https://github.com/gofrado/android/pull/316 (merges cleanly into `c1dd6dd`)
- **`piece/A-380` (`c5ec55d`):** https://github.com/gofrado/android/pull/317 (merges cleanly into `c1dd6dd`)

## 2. Briefs written for `A-379-fix-1` (level 3) and `A-380-fix-1` (level 1)

Because `main is Chen's` ruleset is active on `gofrado/android`, both briefs (plus the one Found-4 clarifying sentence in `spec/flows.md` :328) are pushed on branch `lead/2026-12-14-gate-23-briefs` (`9284ae4`) and opened as **PR #318** for Chen to merge alongside PRs #316–#317:
- **PR #318:** https://github.com/gofrado/android/pull/318
- `briefs/A-379-fix-1-start-afresh-safe-order-scanner-and-failure-copy.md` (level 3, 100% self-contained since Android rooms cannot read `team` or `app`):
  - Prepare fresh space first in a dot-named staging folder beside `records/` (write `info/space` via `LoggedRecordStore` and close before moving anything; on failure, delete only this call's dot-named staging folder).
  - Two renames (`records/` → `earlier-spaces/<stamp>`, then staging → `records/`), with one rename back on second-rename failure.
  - `StartAfreshFailureKind` (`NOTHING_CHANGED` / `SET_ASIDE_NOT_PUT_BACK`) + `archivedDir: File?` (non-null only on `SET_ASIDE_NOT_PUT_BACK`) + zero filesystem paths in `Failed.reason` (mirroring iPhone's `SpaceAfresh.Failure`).
  - Both callbacks (`onResetReminder`, `onClearExportAndReadIn`) removed from `StartAfreshManager.startAfresh`.
  - `EarlierSpacesScanner` reads folder-name set-aside stamps only (no `FileRecordStore` opened inside archived spaces; `latestFirstDay` renamed to `latestSetAsideDay`).
  - `defaultMoveDirectory` refuses existing targets itself (including empty dirs, never `REPLACE_EXISTING`); `writeBytes` seam passed into `LoggedRecordStore`.
  - Planted-fault unit tests (a)–(g) covering every item from `reviews/A-379.md` "Left over".
- `briefs/A-380-fix-1-start-afresh-controller-running-guard-and-wiring-pin.md` (level 1, test files only, zero edits under `app/src/main/`):
  - Asserts both the return value and `controller.state` after `tapStartAfresh()` while running have `showConfirmDialog == false` and `isRunning == true` (fault: remove guard at `StartAfreshController.kt:35-37`).
  - Source pin in `StartAfreshActionSectionTest.kt` verifying `OutlinedButton.onClick = onTapStartAfresh`, `AlertDialog.confirmButton` `onClick = onConfirmStartAfresh`, and dismiss/cancel wired to `onCancelDialog` (fault: swap `onTapStartAfresh` and `onConfirmStartAfresh`).
- `spec/flows.md` :328: added the one Found-4 sentence ("The day shown is the day a space was set aside, read from folder names without opening any store inside a set-aside space.").

## 3. Greek vector `"ΟΔΟΣ"` results: Swift (`mbp`) vs. Kotlin 2.5.0 / OpenJDK 17 (`uranus`)

**Yes — they differ, exactly as the Fable sitting predicted.**

Tested using `app` `Gofrado/Model/OwnArticles.swift` (`titleKey` = `String.lowercased()` with `import Foundation` + `OwnDay.passageHash` 64-bit FNV-1a) on `mbp`, and compiled Kotlin `2.5.0` on OpenJDK `17.0.21.1` on `uranus` (matching `android` `BookText.titleKey` = `String.lowercase(Locale.ROOT)`):

| Platform & method | Input | Key | Unicode scalars | UTF-8 bytes | Article id (no paper) |
|---|---|---|---|---|---|
| **Swift (`mbp`, `OwnArticles.titleKey`)** | `ΟΔΟΣ` | `οδοσ` | `U+03BF U+03B4 U+03BF U+03C3` | `ce bf ce b4 ce bf cf 83` | `bc179942bdac15bd-8b1e17e9b041da59` |
| **Kotlin (`uranus`, `lowercase()` & `lowercase(Locale.ROOT)`)** | `ΟΔΟΣ` | `οδος` | `U+03BF U+03B4 U+03BF U+03C2` | `ce bf ce b4 ce bf cf 82` | `bc179842bdac140a-8b1e17e9b041da59` |
| **Kotlin (`uranus`, `Character.toLowerCase(cp)` / `Char.lowercaseChar()`)** | `ΟΔΟΣ` | `οδοσ` | `U+03BF U+03B4 U+03BF U+03C3` | `ce bf ce b4 ce bf cf 83` | `bc179942bdac15bd-8b1e17e9b041da59` |
| **Swift (`mbp`, `OwnArticles.titleKey`)** | `ΟΔΟΣ ΣΑΣ` | `οδοσ σασ` | `… U+03C3 U+0020 U+03C3 U+03B1 U+03C3` | `ce bf ce b4 ce bf cf 83 20 cf 83 ce b1 cf 83` | `88e8ed7115c63136-8b1e17e9b041da59` |
| **Kotlin (`uranus`, `lowercase(Locale.ROOT)`)** | `ΟΔΟΣ ΣΑΣ` | `οδος σας` | `… U+03C2 U+0020 U+03C3 U+03B1 U+03C2` | `ce bf ce b4 ce bf cf 82 20 cf 83 ce b1 cf 82` | `a10e93ca55a4efb8-8b1e17e9b041da59` |
| **Kotlin (`uranus`, `Character.toLowerCase(cp)`)** | `ΟΔΟΣ ΣΑΣ` | `οδοσ σασ` | `… U+03C3 U+0020 U+03C3 U+03B1 U+03C3` | `ce bf ce b4 ce bf cf 83 20 cf 83 ce b1 cf 83` | `88e8ed7115c63136-8b1e17e9b041da59` |

### Conclusion for `C-41-fix-2` spec text (`android/spec/format.md`)

- Swift's `String.lowercased()` maps each character context-free (`Σ` → `σ`, `U+03C3`), producing **`οδοσ`** and id **`bc179942bdac15bd-8b1e17e9b041da59`**.
- Kotlin's `String.lowercase()` and `String.lowercase(Locale.ROOT)` apply Unicode context-sensitive final-sigma lowering (`Σ` at word end → `ς`, `U+03C2`), producing **`οδος`** and a **different id** (`bc179842bdac140a-8b1e17e9b041da59`).
- Per `plans/2026-12-14/after-the-sitting.md`, Android's article key must lower **code point by code point** (`Character.toLowerCase(cp)` over Unicode code points, handling both BMP and supplementary planes), which matches Swift byte-for-byte (`οδοσ` → `bc179942bdac15bd-8b1e17e9b041da59`), and the `android/spec/format.md` text should pin `"ΟΔΟΣ"` → `"οδοσ"` (`bc179942bdac15bd-8b1e17e9b041da59`) as an explicit vector alongside the NFC/NFD vector.
- Ready to add the final `C-41-fix-2` spec text to `android/spec/format.md` whenever you say go.
