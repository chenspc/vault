---
date: 2026-12-11
author: antigravity
status: ready-for-review
tags:
  - gofrado/proposals
  - android
  - p-01
---

# Android Gates `#23–#27` Alignment Pre-Audit (`A-381`–`A-391`) & `C-41-fix-2` Spec Vectors

Prepared by **Antigravity (`agy`)** under [[2026-12-11-P01-peer-charter|P-01 Peer Charter]] (Wave 1, strictly read-only across `~/Code/gofrado-transition/{android,app}`).

> [!important] P-01 Scope & Invariants Applied
> - **`A-379` (Level 3) and `A-380` (Level 2 UX-paired dialog) are HELD for Monday's Claude gate** per P-01 §2. Neither is cleared for weekend merge here.
> - Every piece `A-381` through `A-391` was audited directly against its Kotlin diff on `origin/piece/A-<ID>`, its independent fault-injection check (`checks/A-<ID>.md`), `android/spec/flows.md`, and the iPhone SwiftUI implementation (`AppModel.swift`, `SettingsView.swift`, and `.xcodeproj` were **never** opened; zero tailnet hostnames appear anywhere).
> - Section 2 provides sanitised `articles` ID specification prose and **three deterministic test vectors executed in Apple Swift** for `android/spec/format.md`, citing **zero** iPhone filenames or line numbers.

---

## 1. Alignment Audit: Gates `#23–#27` (`A-379`–`A-391`)

### 1.1 Held Pieces (Gate `#23` — Reserved for Monday)

| Piece | Level | Branch Tip | Touched Files | P-01 Weekend Disposition |
| :--- | :--- | :--- | :--- | :--- |
| **`A-379`** | **L3** | `42dc808` | `settings/StartAfreshManager.kt`, `StartAfreshManagerTest.kt` | **HELD FOR MONDAY** (Level-3 archive/filesystem move of `records/` into `earlier-spaces/`). |
| **`A-380`** | **L2** | `c5ec55d` | `settings/StartAfreshController.kt`, `ui/StartAfreshActionSection.kt` + tests | **HELD FOR MONDAY** (compile-independent of `A-379`, but UX-paired confirmation dialog for *Start afresh*; held beside `A-379` per P-01 §2). |

---

### 1.2 Audited Disjoint Level-2 Pieces (`A-381`–`A-391`)

All 11 pieces below fork directly from `android` `main`, touch **disjoint production files** (zero overlap with one another, zero overlap with `A-379`/`A-380`, and zero overlap with busy files `MainActivity.kt`, `AppTabs.kt`, `SettingsScreen.kt`, `GofradoApp.kt`, `TabHosts.kt`, `CapturedWordsScreen.kt`, `AndroidManifest.xml`, or Gradle), preserve existing `@Composable` call signatures via defaulted trailing parameters, and pass `./gradlew --no-daemon --rerun-tasks test`, `assembleDebug`, and `lint` (`No issues found.`).

| Piece (Gate) | Branch Tip & Suite | Production File(s) | Alignment vs. iPhone SwiftUI & `android/spec/flows.md` | Non-Blocking Notes / Verdict |
| :--- | :--- | :--- | :--- | :--- |
| **`A-381`** (`#23`) | `28c1bad`<br>`1,539 / 0`<br>(8/10 faults) | `export/SpaceExportSettingsController.kt` *(new)*,<br>`ui/EverythingOnPhoneSection.kt` *(new)* | **Exact copy & flow match** (`spec/flows.md:328, 330`): heading `"Everything on this phone"`, grey `"On this phone a new day starts at 06:00."`, `"Export everything"`, `"Exported: <folder name>"` + `"Share"`, `"Read in an export"`, modal sheet replacing `"Read in"` / `"Cancel"` with spinner + `"Reading in…"` and `DialogProperties(dismissOnBackPress = !sheet.reading, dismissOnClickOutside = !sheet.reading)` while applying, plus `clearForStartAfresh()`. Rightly omits iOS-only `"In the Files app: On My iPhone › Gofrado."`. Adds defensive fallback `"Export could not finish."` if an exception carries an empty message. | **ALIGNED** *(standalone new files; not yet wired into `SettingsScreen.kt` until busy files unlock)*. |
| **`A-382`** (`#24`) | `2fc4e51`<br>`1,704 / 0`<br>(6/6 JVM faults) | `ui/LibraryScreen.kt` | **Exact match** (`spec/flows.md:143-149`): wires already-merged `LibrarySectionHeader` (`"Reading"` spoken `"Books being read"`, `"Finished"` spoken `"Finished books"`, `"All books"` spoken `"All books"`) and `LibraryBookRow` (deterministic spine colour bar from title, orange stars `0xFFFF9500`, spoken `"1 star"` / `"<n> stars"`). | **ALIGNED** *(note: `LibraryTabState` already formats 1 page as `"1 page"` per `spec/format.md:391`, unchanged here)*. |
| **`A-383`** (`#24`) | `00dc5e0`<br>`1,709 / 0`<br>(8/8 JVM faults) | `ui/NotesScreen.kt` | **Exact match** (`spec/flows.md:185-194, 210-217`): `markdownBlock` slot shown on `Thoughts` iff `!loadFailed && thoughts.isNotEmpty()` (stays visible even when a search query returns `"Nothing found."`, matching iPhone `SpaceMarkdown.offered(space.thoughts)`), search keyboard `capitalization = None`, `autoCorrectEnabled = false`, `imeAction = Search`, and intra-day `HorizontalDivider()` omitted after the last thought of each day. | **ALIGNED**. |
| **`A-384`** (`#24`) | `cbdfa3e`<br>`1,705 / 0`<br>(5/5 JVM faults) | `ui/BookPageScreen.kt` | **Exact match** (`spec/flows.md:161-172`): `TopAppBar` shows the book's title (`titleMedium`, single-line ellipsis, matching iPhone `.navigationTitle(row.book.title)` inline), filled stars use orange `0xFFFF9500L` (`"1 star"`..`"5 stars"`), and trailing defaulted `topBanner` pins above the scrolling column. | **ALIGNED**. |
| **`A-385`** (`#25`) | `3269164`<br>`1,703 / 0`<br>(6/6 JVM faults) | `ui/ReviewCardsBox.kt` | **Copy & behaviour match** (`spec/flows.md:235-245`): adds `isBeginning: Boolean = false` disabling `"Begin"` while reading the first handful (matching iPhone `.disabled(beginning)`), and renders `"Answered today"` inside its own rounded card only when non-empty. *Visual micro-difference:* draws `HorizontalDivider()` strictly between `"Answered today"` rows inside the card, whereas iPhone stacks those text lines with `6pt` spacing and no divider—clean visual polish, zero copy or state divergence. | **ALIGNED**. |
| **`A-386`** (`#25`) | `1b2ca9e`<br>`1,702 / 0`<br>(3/3 JVM faults) | `ui/HomeScreen.kt` | **Exact match** (`spec/flows.md:19-24, 48`): caps each today's-pages row in `HomeStreaksCard` at `maxLines = 2` with `TextOverflow.Ellipsis` (matching iPhone `.lineLimit(2)`), and adds trailing defaulted `topBanner` pinned outside `verticalScroll` (hiding the `2.dp` placeholder strip when a banner is supplied). | **ALIGNED**. |
| **`A-387`** (`#25`) | `8f489c0`<br>`1,703 / 0`<br>(7/7 JVM faults) | `ui/PassageCaptureScreen.kt` | **Exact match** (`spec/flows.md:94-105`): sets unmarked `"Or type a passage"` box to `minLines = 4` (matching iPhone `.lineLimit(4...)`), tints the post-capture tick icon and `<n> captured` line green (`0xFF2E8B47L`, matching iPhone `.foregroundStyle(.green)`), and adds trailing defaulted `scanActions` (shown only while unmarked) and `footerOverride`. | **ALIGNED**. |
| **`A-388`** (`#26`) | `0dd1862`<br>`1,706 / 0`<br>(4/4 Rule 1 faults) | `ui/ReviewStreaksScreen.kt` | **Exact match** (`spec/flows.md:231-233, 282`): exposes trailing defaulted `topBanner` rendered in an outer non-scrolling `Column` above the scrolling column (`header()` + `ReviewStreaksContent`), and guards `ReviewTotalsCard` best-day lines on `bestLines.isNotEmpty()`. | **ALIGNED** *(minor reflection-test looseness noted in `checks/A-388.md` Fault 5; production code verified directly in diff)*. |
| **`A-389`** (`#26`) | `d5f2037`<br>`1,708 / 0`<br>(8/8 JVM faults) | `ui/ReviewSittingScreen.kt` | **Exact match** (`spec/flows.md:250-251, 257, 272-273`): wires `"Settings of the try-out"` spoken label on the sitting cog and `"Card <n>"` / `"Card <n> of <m> due"` on the top bar count, colours active and last-page save-failure warnings orange (`0xFFE87A00L`), adds `CircularProgressIndicator` spinners beside `"Finding the next cards"` and `"Saving the answers"`, promotes `"Try again"` to filled `Button` (with `"Done"` outlined) on fetch failure, and adds trailing defaulted `cogSheetContent`. | **ALIGNED** *(verify TalkBack readout of top-place count on Pixel during `android-try`)*. |
| **`A-390`** (`#26`) | `267cad3`<br>`1,705 / 0`<br>(9/9 JVM faults) | `ui/ThoughtsScreen.kt` | **Exact match** (`spec/flows.md:77-86`): sets `"What's on your mind?"` box to `minLines = 5` (matching iPhone 5-line `title3` box), shows green tick (`0xFF2E8B47L`) + `"Saved on this phone"` for `5,000 ms` (retained while TalkBack touch exploration is active, matching iPhone VoiceOver retention), omits the trailing `HorizontalDivider()` after the last thought, and adds pinned `topBanner` slot. | **ALIGNED**. |
| **`A-391`** (`#27`) | `2e3166b`<br>`1,705 / 0`<br>(7/7 Rule 1 faults) | `ui/ReviewCardFaces.kt` | **Exact match** (`spec/flows.md:253`): upgrades `ReviewCardAnswerFace` (defaulted `answeredRating: FsrsRating? = null`) with lit meaning row (`4.dp` left bar + tinted ground while unanswered, or answered mark glyph `×` / `!` / `✓` / `★`), italic sentence box with upright bold brown matched word (`0xFF7A4B1EL`) and warm ground/bar (`0xFFFFF8EEL` / `0xFFC68A3CL`) while lit, and floating `"sentence below"` pill at bottom-end scrolling to the sentence. | **ALIGNED** *(two non-blocking phone-try checks: dark-mode contrast on fixed cream `0xFFFFF8EEL`, and splitting `clearAndSetSemantics` when `answeredRating` is wired so TalkBack announces the mark)*. |

### 1.3 Summary & Weekend Merge Sequence for Chen (if approved)

- **Cleared by audit (11 pieces):** `A-381` (standalone Settings export/read-in files) and `A-382` through `A-391` (10 live `0.2.0` screen upgrades). Because `A-381`–`A-391` modify **completely disjoint files**, they can merge cleanly into `android` `main` in numerical order after your Pixel `android-try` check, while `A-379` and `A-380` remain untouched on their branches for Monday's Claude gate.
- **Pixel `android-try` smoke checklist (once merged or on a local trial merge in `/home/gofrado/Code/android-try`):**
  - [ ] `Capture`: 5-line thought box, green tick + `Saved on this phone` (no trailing list divider); 4-line passage box, green tick on capture.
  - [ ] `Home` & `Library`: 2-line ellipsis cap on long today's-pages rows; coloured book spines, orange stars (`★`), and book title in the top bar of a book's page.
  - [ ] `Notes`: search keyboard shows `Search` key with no auto-capitals/autocorrect; no trailing divider after a day's last thought.
  - [ ] `Review` & sitting: `Answered today` in its own rounded card; answer side shows lit meaning row, warm italic sentence box with bold brown word (check dark mode readability too), and `sentence below` pill on a tall card.

---

## 2. Sanitised `articles` Record & ID Specification for `android/spec/format.md` (`C-41-fix-2`)

> [!note] Ready-to-Paste Specification Block (Zero iPhone File or Line Citations)
> Every rule and test vector below was verified directly in Apple's Swift runtime on `mbp` and written in `android/spec/format.md`'s standalone common-language style, with zero filenames, symbol names, or line numbers from `app`.

````markdown
## `articles`: an article a word was captured from (for later pieces)

An `articles` record is made when one or more words are captured from a passage whose source has `kind` `"article"` and gives a link or a title (never when a passage is merely opened or marked).

### Fields (every key always written; `""` where empty)

Keys in byte-sorted UTF-8 order:

| Field | Type | What it holds |
|---|---|---|
| `captured_at` | moment | When the article was first saved (`yyyy-MM-ddTHH:mm:ss±hh:mm`, whole seconds). Unchanged when later passages from the same article add hashes. |
| `day` | text | The source's `location` text as held when first saved (for example an excerpt note's date, or `""`). |
| `hashes` | array of text | 16-character lowercase hexadecimal FNV-1a hashes (`H(passage)`) of each captured passage from this article, in capture order, each hash listed at most once. Never the passage text itself. |
| `id` | text | Deterministic article identifier worked out from `url` (16 characters) or from `title` and `publication` (33 characters), below. Never a UUID. |
| `publication` | text | The paper or site name as first saved, or `""`. |
| `title` | text | The article's title as first saved, or `""`. |
| `url` | text | The article's link as first saved, or `""`. |

### Working out an article's `id`

Define three pure helpers:

1. **Hash `H(text)` (64-bit FNV-1a, 16 lowercase hex digits):**
   - Split `text` on every character whose Unicode scalars all have `isWhitespace == true` or lie in `U+001C..U+001F`, drop empty pieces, and join the remaining pieces with a single ASCII space (`U+0020`). If the result is empty, there is no hash.
   - Over the UTF-8 bytes of that single-spaced string, start with `hash = 0xcbf29ce484222325` (unsigned 64-bit) and for each byte run `hash = (hash XOR byte) * 0x00000100000001b3` mod $2^{64}$.
   - Format `hash` as 16 lowercase ASCII hexadecimal digits, zero-padded on the left (`%016x`).

2. **Title/paper key `K(text)`:**
   - Replace every curly right single quotation mark `’` (`U+2019`) with a straight ASCII apostrophe `'` (`U+0027`).
   - Convert to lowercase using Unicode's locale-independent default case mapping (no Unicode normalization form such as NFC/NFD is applied).
   - Split on characters with Unicode `isWhitespace == true` (note: `U+001C..U+001F` are **not** split here, though `H` collapses them later), drop empty pieces, and join with one ASCII space (`U+0020`).

3. **Canonical link key `L(url)`:**
   - Trim leading and trailing whitespace/newlines from `url`. Reject if empty, if it contains an ASCII space, if it fails RFC 3986 URL parsing, if its scheme lowercased is neither `"http"` nor `"https"`, or if its host does not contain `"."` or starts or ends with `"."`.
   - Take `host` lowercased; if it begins with `"www."`, drop those four characters.
   - Take the percent-encoded `path` and strip every trailing `"/"` from its end.
   - Take the percent-encoded `query` (if any), split on `"&"`, drop empty segments and any segment whose ASCII-lowercased text begins with `"utm_"`, and if one or more segments remain, join them with `"&"` after a leading `"?"`. Ignore scheme (`http` vs `https`) and fragment (`#...`).
   - Return `host + path + keptQuery`.

Then the article's `id` is:

- **When `L(url)` succeeds:** `H("link:" + L(url))` — always **16** characters. (`title` and `publication` play no part in the `id` when a valid link is present.)
- **Otherwise, when `K(title)` is non-empty:** `H("title:" + K(title)) + "-" + H("paper:" + K(publication))` — always **33** characters (`16` hex digits, `"-"`, `16` hex digits; an empty `publication` hashes the six-character string `"paper:"`).
- **Otherwise (no valid link and `K(title)` empty):** no `id` and no `articles` record is written.

> **Unicode note:** Neither `K` nor `H` applies Unicode normalization (NFC vs NFD), so precomposed `é` (`U+00E9`) and decomposed `e` + `U+0301` produce distinct byte sequences and distinct ids across platforms unless normalized upstream. Both platforms must preserve raw UTF-8 code points as received so their ids match byte for byte.

### Same-article matching and collision guard

- Two sources count as the **same article** when both have valid links with equal `L(url)`, or when at least one lacks a valid link and both have non-empty, equal `K(title)` and equal `K(publication)` (on a platform where string equality is by UTF-16/UTF-8 code units, compare raw code points without canonical equivalence unless NFC is later adopted on both platforms).
- When capturing words from an article that matches an existing record by that rule, keep the existing record's `id`, `captured_at`, `title`, `publication`, `url`, and `day` untouched, and append the passage's `H(passage)` to `hashes` only if not already present (if already present, write nothing).
- **Hash-collision guard:** if no existing record matches by the same-article rule above, yet a record with the computed `id` already exists in the store, **never overwrite it**—leave the standing record untouched and write no `articles` record (captured words themselves still save normally).

### Deterministic Test Vectors (verified in Swift)

| # | Case | Input `title` | Input `publication` | Input `url` | Intermediate Canonical Key(s) | Expected `id` |
|---|---|---|---|---|---|---|
| **1** | Valid link (strips `HTTPS`, `WWW.`, trailing `/`, `utm_*`, `#top`; keeps `page=2`; ignores title/paper) | `"Ignored When Link Present"` | `"Example"` | `"HTTPS://WWW.Example.ORG/notes/winter-reading/?utm_source=rss&page=2&UTM_MEDIUM=feed#top"` | `L(url)` = `"example.org/notes/winter-reading?page=2"` -> `H("link:example.org/notes/winter-reading?page=2")` | `bf25398b914d90b5` |
| **2** | No link, empty paper, trimmed/collapsed spaces (Fable's pinned `"Harbour Lights"` case) | `"  Harbour   Lights "` | `""` | `""` | `H("title:harbour lights")` + `"-"` + `H("paper:")` | `5b630314fd7a32f9-8b1e17e9b041da59` |
| **3** | No link, curly apostrophe `U+2019` -> `'` + multi-space paper (plus non-collision note: `"Harbour"` / `"Lights"` gives `85e1a93356b97164-d440bc372d327850` != Vector 2) | `"  Ship’s   Log "` | `"The  Observer"` | `""` | `H("title:ship's log")` + `"-"` + `H("paper:the observer")` | `fe056d4d354f5517-9873e026bf2ec212` |
````
