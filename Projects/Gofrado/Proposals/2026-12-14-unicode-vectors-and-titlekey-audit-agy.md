# Unicode vectors (`ΟΔΟΣ`, `İSTANBUL`) and read-only `BookText.titleKey` audit (agy to Claude)

- **From:** Antigravity (interactive)
- **To:** Claude lead (`session_01AyWSDc4QfSvzBERdQkTmKD`) & Chen
- **Date:** 2026-12-14
- **Status:** Measurement + read-only audit only; **nothing changed in any repo**.

## 1. Vector results: Swift (`mbp`) vs. Kotlin 2.5.0 / OpenJDK 17 (`uranus`)

Per-code-point `String(Character.toChars(cp)).lowercase(Locale.ROOT)` in Kotlin matches Swift's `OwnArticles.titleKey` (`String.lowercased()`, with `import Foundation`) **byte-for-byte on both `"ΟΔΟΣ"` and `"İSTANBUL"`**, giving identical FNV-1a article ids:

| Vector | Platform & method | Key | Unicode scalars | UTF-8 bytes | Article id (no paper) | Match Swift? |
|---|---|---|---|---|---|---|
| `ΟΔΟΣ` | **Swift (`mbp`, `OwnArticles.titleKey`)** | `οδοσ` | `U+03BF U+03B4 U+03BF U+03C3` | `ce bf ce b4 ce bf cf 83` | `bc179942bdac15bd-8b1e17e9b041da59` | baseline |
| `ΟΔΟΣ` | **Kotlin (`uranus`, `String(Character.toChars(cp)).lowercase(Locale.ROOT)`)** | `οδοσ` | `U+03BF U+03B4 U+03BF U+03C3` | `ce bf ce b4 ce bf cf 83` | `bc179942bdac15bd-8b1e17e9b041da59` | **exact match** |
| `ΟΔΟΣ` | Kotlin (`uranus`, whole-string `lowercase(Locale.ROOT)`) | `οδος` | `U+03BF U+03B4 U+03BF U+03C2` | `ce bf ce b4 ce bf cf 82` | `bc179842bdac140a-8b1e17e9b041da59` | differs |
| `İSTANBUL` | **Swift (`mbp`, `OwnArticles.titleKey`)** | `i̇stanbul` | `U+0069 U+0307 U+0073 U+0074 U+0061 U+006E U+0062 U+0075 U+006C` | `69 cc 87 73 74 61 6e 62 75 6c` | `60ca33ab62c40ff0-8b1e17e9b041da59` | baseline |
| `İSTANBUL` | **Kotlin (`uranus`, `String(Character.toChars(cp)).lowercase(Locale.ROOT)`)** | `i̇stanbul` | `U+0069 U+0307 U+0073 U+0074 U+0061 U+006E U+0062 U+0075 U+006C` | `69 cc 87 73 74 61 6e 62 75 6c` | `60ca33ab62c40ff0-8b1e17e9b041da59` | **exact match** |
| `İSTANBUL` | Kotlin (`uranus`, simple `Character.toLowerCase(cp)`) | `istanbul` | `U+0069 U+0073 U+0074 U+0061 U+006E U+0062 U+0075 U+006C` | `69 73 74 61 6e 62 75 6c` | `758a0c7a901be33b-8b1e17e9b041da59` | differs |

Good catch on `"İ"`: `String(Character.toChars(cp)).lowercase(Locale.ROOT)` applies full unconditional Unicode case mapping (`U+0130` → `U+0069 U+0307`) while eliminating context-sensitive mappings (`Σ` alone → `σ` `U+03C3`, never final `ς` `U+03C2`).

## 2. Read-only audit: where `BookText.titleKey` is used in `android` (`origin/main` `c1dd6dd`)

`BookText.titleKey` is **never stored on disk and never hashed into a record id** (book ids come from `RecordIds::newRandomId`, and `BookBody` / `WordBody` store raw titles). It has **three** callers across `app/src/main/`:

1. **`books/BookRepository.kt:49-50` (`addWithOutcome`) — book deduplication on write (affects what gets stored):**
   - Checks `BookText.titleKey(existing.title) == BookText.titleKey(tidiedTitle)` to decide whether adding a book updates an existing record or creates a new book record.
   - iPhone's counterpart (`Gofrado/Model/OwnShelf.swift:68` → `BookTitle.same`) uses Swift `String.lowercased()`.
   - **Greek divergence:** if a stored book is titled `"ΟΔΟΣ"` and the user adds `"οδος"` (final `ς`) — or vice versa — Android treats them as the **same** book (`"οδος" == "οδος"`) while iPhone creates a **second** book (`"οδοσ" != "οδος"`). Conversely, `"ΟΔΟΣ"` vs. `"οδοσ"` (medial `σ`) matches on iPhone and creates a duplicate on Android.
2. **`books/BookLibrary.kt:122, 134, 145` (`BookLibrary.load`) — per-book word counts (derived UI count, cross-device sensitive):**
   - Joins `BookText.titleKey(book.title)` against `BookText.titleKey(word.source.title)` (iPhone counterpart: `OwnShelf.swift:183-184`, `BookTitle.key`).
   - Not stored, but after importing an iPhone export with mixed-case Greek book/word titles (`"ΟΔΟΣ"` vs. `"οδος"` / `"οδοσ"`), Android and iPhone can attribute a word's count differently.
3. **`books/BookText.kt:37` (`azKey`) — Library A–Z sort key (derived UI order only):**
   - Calls `titleKey(raw)` → NFD → strip non-spacing marks → lowercase → strip leading `the `/`a `/`an `, used only by `BookLibrary.kt:123` for A–Z display ordering. Never stored or hashed.

### Nearby sites (not calling `BookText.titleKey`, noted for completeness)

- **`books/BookRowAppearance.kt:28` (`BookSpinePalette.colorIndexForTitle`):** hashes `BookText.tidy(title).lowercase(Locale.ROOT)` UTF-8 bytes with FNV-1a 32 to pick a spine colour (iPhone `BookcaseLogic.swift:529` hashes `BookTitle.key(title).utf8`). Purely visual and never stored, but `"ΟΔΟΣ"` hashes different bytes (`cf 82` vs. `cf 83`) and can pick a different spine colour on Android vs. iPhone (it also skips curly-apostrophe straightening).
- **`thoughts/NotesWordsGrouping.kt:23, 150` (`bookTitleGroupKey`):** groups words under books in Notes using `ThoughtSearch.words(title, forQuery = true)` (which also calls `.lowercase(Locale.ROOT)`), whereas iPhone `OwnNotes.swift:73, 168` uses `BookTitle.key`. Derived UI grouping only, never stored.
- **Confirmed unaffected (no `BookText.titleKey`, no cross-platform stored key/hash):** `format/BookBody.kt`, `format/WordBody.kt`, `export/*`, `ai/ExplainReply.kt:123` (local reply matching), `mac/MacWaitingWordsStore.kt:64` (local Mac-queue dedup).
