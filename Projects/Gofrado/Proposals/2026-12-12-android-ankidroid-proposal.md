---
date: 2026-12-12
author: antigravity
status: ready-for-l3-review
tags:
  - gofrado/proposals
  - android
  - ankidroid
  - p-01
---

# Android AnkiDroid Integration Proposal (`AddContentApi` / `FlashCardsContract`)

Prepared by **Antigravity (`agy`)** under [[2026-12-11-P01-peer-charter|P-01 Peer Charter]] for Monday's Level-3 architecture review with **Claude Lead** and **Chen**.

> [!important] Read-Only Discovery Baseline & Guardrails
> - All findings below come from a strictly read-only inspection of `team` (`9939ecd5`), `app` (`87078f2`, `0.59.0`), `service` (`8da4ac4`, `0.54.0`), and post-merge `android` `main` (`25d4b4b`, `0.2.0` + PRs `#248`–`#258` and `#269`).
> - Restricted files (`AppModel.swift`, `SettingsView.swift`, `.xcodeproj`) were never opened. Zero tailnet hostnames, tokens, or personal data appear in this document; all example cards and books use fictional data.

---

## 1. Current State & Existing Anki Surface

Across Gofrado's four repositories, Anki integration today splits sharply between **Mac-mediated live desktop Anki workflows** and **local-first ("On this phone") FSRS-6 parity**, with zero mobile-to-Anki direct push on either platform:

### 1.1 Mac Server (`service`)
- **Live desktop Anki bridge (AnkiConnect + stdio vocabulary MCP):**
  - Read-only AnkiConnect HTTP gate (`service` `src/duo_service/ankidoor.py:1-25, 72-85`) enforces `READS = frozenset({"findCards", "cardsInfo", "cardsModTime", "getDeckStats", "getDeckConfig", "retrieveMediaFile"})` and blocks any write before transmission.
  - Deck progress, due counts, and rollover-hour inference query AnkiConnect read-only (`service` `src/duo_service/ankidecks.py:1-30, 58-67, 148-185, 239-250`; daily review totals in `service` `src/duo_service/ankidays.py:1-45`; FSRS memory/terrain reads across `Vocabulary Card`, `MWVB Word`, `WPME Card`, and `Color Card` in `service` `src/duo_service/ankicards.py:1-60`).
  - Card authoring and live review writes flow exclusively through the vocabulary MCP server (`service` `src/duo_service/cards.py:1-28, 53-60` calling `add_vocab_notes` and `project_cards_v5` with tag `duo-cards`; `service` `src/duo_service/cardssitting.py:1-18, 40-85` calling `anki_tutor_queue`, `anki_answer_card`, and AnkiConnect `sync`).
- **`.apkg` / `.colpkg` package support (strictly read-only):**
  - `service` `src/duo_service/ankipkg.py:1-28, 128-250` parses `.apkg` and `.colpkg` archives (`collection.anki21b` zstd-compressed SQLite schema 18 protobufs and `collection.anki21` schema 11 JSON) from a temporary read-only copy. **No `.apkg` writer exists anywhere in `service`, `app`, or `android`**, and binary Anki deck-file generation is currently held on the legal review list (`team` `plans/2026-12-09/goal1-pieces.md:25, 86`; `team` `reviews/B-66.md:22`).
- **Tab-separated Anki import text (`anki_text`):**
  - `service` `src/duo_service/owndecks.py:1-9, 360-414` (and CLI `tools/own_decks.py <deck> --text` from `team` `briefs/B-69-a-decks-text-file-by-a-command-on-the-mac.md:18-24`) exports `own-decks.json` into Anki 2.1.54+ plain-text headered TSV (`separator:tab`, `html:true`, `notetype:Basic`, `deck column:3`, `tags column:4`, `columns:Front\tBack\tDeck\tTags`, tags `gofrado` + underscore-escaped deck name, filename `Gofrado - <stem>.txt`). Per `android` `spec/mac-mode.md:168`, `/v1/decks/own` routes are never called by the phone app.
- **Space-copy boundary:**
  - `GET /v1/space/copy` (`team` `plans/2026-12-05/review-drafts/B-138.md:23-25`) deliberately excludes all Anki state and review history when handing reading data to a phone's local space.

### 1.2 iPhone / Mac App (`app`) & `team` Roadmap
- **Mac-connected mode:** `AnkiTodayCard` (`app` `Gofrado/Views/AnkiView.swift:4-13, 44-92`) renders `GET /v1/anki/today` and launches sense-by-sense review sittings against the Mac; `DecksPanel` (`app` `Gofrado/Views/DecksPanel.swift:3-98`) displays Mac-fetched deck statistics and opens **AnkiMobile** on iOS via `DayLinks.anki(deck:)` (`app` `Gofrado/Model/DayLogic.swift:194-197`, emitting `anki://` or `anki://x-callback-url/study?deck=<escaped>`). Because iOS AnkiMobile offers only foreground-switching URL schemes (`anki://x-callback-url/...`) with no background `ContentProvider`, iOS cannot silently upsert or query local Anki notes.
- **Local-first `"On this iPhone"` mode:** `OwnCard` (`app` `Gofrado/Model/OwnCards.swift:3-49`, kind `cards`, 11 keys) explicitly states *"Nothing goes to Anki, the word bank or the Mac"*. `SpaceExport` (`app` `Gofrado/Model/SpaceExport.swift:7-21, 89-114`) exports `space.json`, `cards.csv`, `explanations.csv`, `reviews.csv`, and `entries.gofrado`.
- **Pending Goal-1 pieces (`team`):**
  - `piece/C-44` (`team` `briefs/C-44-decks-of-the-phone-s-own-in-on-this-iphone.md:18-24, 34, 50`, Level 3, held for Monday) adds kind `decks` (`OwnDeck` with `card_ids, id, made_at, name`) while keeping `OwnCard` at 11 keys so `SpaceCloudMapping.shape` stays `1`.
  - `C-62` (`team` `plans/2026-12-09/goal1-pieces.md:25, 53, 79`, Level 3, unbuilt; Q7 approved as `290 (a)` in `team` `plans/2026-12-09/lead-state-run-24.md:184`) plans to add `anki_text`-style tab-separated text to `SpaceExport.swift` while keeping binary `.apkg` generation on hold.

### 1.3 Post-Merge Android Baseline (`android` `main` at `25d4b4b`)
- **Schemas & local FSRS-6 engine:**
  - `CardRecord` (`android` `app/src/main/java/com/gofradoapp/gofrado/format/CardBody.kt:8-104`) encodes the exact 11 canonical UTF-8 JSON keys (`capture_id`, `created_at`, `id`, `made_from`, `made_from_id`, `meaning`, `model`, `note`, `sentence`, `word`, `zh`, with missing `note`/`zh` written as `null`).
  - `ExplanationRecord` (`android` `app/src/main/java/com/gofradoapp/gofrado/format/ExplanationBody.kt:7-100`) encodes 11 keys (`capture_id`, `created_at`, `form`, `id`, `meaning`, `model`, `note`, `phrase`, `sentence`, `word`, `zh`). Notably, `CardMaking.newCard` (`android` `app/src/main/java/com/gofradoapp/gofrado/cards/CardMaking.kt:86-106`) copies `meaning`, `model`, `note`, and `zh` onto `CardRecord`, leaving `phrase` and `form` solely on the linked `ExplanationRecord` (`CardRecord.madeFromId`).
  - `CardSchedule` (`android` `app/src/main/java/com/gofradoapp/gofrado/cards/CardSchedule.kt:153-738`) implements Anki-compatible FSRS-6 (21 default parameters, `0.9` desired retention, `1m` / `10m` learning steps, `10m` relearning step, `30` new/day, `9,999` reviews/day, `1,200s` learn-ahead, `18:00` default `cards-day` rollover per `android` `spec/format.md:457-469`), backed by append-only `ReviewLog` (`android` `app/src/main/java/com/gofradoapp/gofrado/cards/ReviewLog.kt:24-125`).
  - `ReviewCardFaces.kt` (`android` `app/src/main/java/com/gofradoapp/gofrado/ui/ReviewCardFaces.kt:125-499`, updated through `A-391` and `A-391-fix-1` PR `#269`) renders the Serif question face and the warm lit answer face (`0xFFFFF8EEL` cream ground / `0xFFC68A3CL` bar / `0xFF7A4B1EL` bold word in Light Theme; `0xFF282017L` dark umber ground / `0xFFE09F48L` bar / `0xFFF2ECE4L` body / `0xFFE8A85EL` amber bold word in Dark Theme at lines `176-203`).
- **Zero AnkiDroid surface today:**
  - `android` `spec/flows.md:302` describes the current `Review` boundary as *"The cards made here are reviewed here; your Anki deck and your word bank stay on your Mac."*
  - `EntriesExporter.kt` (`android` `app/src/main/java/com/gofradoapp/gofrado/export/EntriesExporter.kt:12-122`) and `ExportFolderPackager.kt` (`android` `app/src/main/java/com/gofradoapp/gofrado/export/ExportFolderPackager.kt:34-128`) emit only `entries.gofrado` and an optional Open Library `README.txt`.
  - `AndroidManifest.xml` (`android` `app/src/main/AndroidManifest.xml:1-37`) requests only `android.permission.INTERNET` (line `4`) with no `<queries>` element and no AnkiDroid permission.
  - `app/build.gradle.kts` (`android` `app/build.gradle.kts:39-93`, `compileSdk 37.1`, `minSdk 26`, `targetSdk 37`) and `settings.gradle.kts` (`android` `settings.gradle.kts:15-21`, `google()` and `mavenCentral()` only) include zero third-party non-AndroidX dependencies.

---

## 2. Android-Only Capabilities (`AnkiDroid` `AddContentApi` / `FlashCardsContract`)

Unlike iOS AnkiMobile, **AnkiDroid (`com.ichi2.anki`)** exposes a first-party Android `ContentProvider` under authority `com.ichi2.anki.flashcards` (`FlashCardsContract`), enabling six capabilities completely offline on the phone without a Mac server or `.apkg` file generation:

1. **Silent One-Tap & Bulk Note Push (Zero App-Switch):**
   - Push a single card silently from `CapturedWordsScreen` (`android` `app/src/main/java/com/gofradoapp/gofrado/ui/CapturedWordsScreen.kt:102-114`) upon or after *"Make a card"*, or bulk-push all unsynced `CardRecord`s (and later a chosen `C-44` deck) into an AnkiDroid deck (`Gofrado`, or `Gofrado::<DeckName>`) via `ContentResolver.insert(FlashCardsContract.Note.CONTENT_URI, ...)` / `AddContentApi.addNote` & `addNotes`.
2. **Custom Versioned `Gofrado` Note Type + Warm HTML/CSS Card Template:**
   - Auto-provision a custom 11-field AnkiDroid model (`Gofrado v1`) via `FlashCardsContract.Model.CONTENT_URI` (`addNewCustomModel`) with one card template (`Card 1`) whose HTML and CSS reproduce Gofrado's `ReviewCardFaces.kt:125-462` aesthetic inside AnkiDroid (and, once synced via AnkiWeb, on desktop Anki and iOS AnkiMobile):
     - **Front (`qfmt`):** Centred Georgia/serif `34px` headword (`{{Word}}`), optional subdued phrase cue if desired later.
     - **Back (`afmt`):** Semi-bold serif headword, primary-accent sense number `1`, `{{Meaning}}`, Simplified Chinese `{{#Zh}}…{{/Zh}}`, optional `{{#Phrase}}Part of: {{Phrase}}{{#Form}} ({{Form}}){{/Form}}{{/Phrase}}` and `{{#Note}}…{{/Note}}` (mirroring `android` `spec/explain.md:32`), and the italic warm sentence callout (`{{SentenceHtml}}`) with CSS light/dark parity (`#FFF8EE` / `#C68A3C` / `#7A4B1E` in light mode; `.nightMode` & `@media (prefers-color-scheme: dark)` `#282017` / `#E09F48` / `#F2ECE4` / `#E8A85E` matching `A-391-fix-1` at `ui/ReviewCardFaces.kt:176-203`).
3. **Idempotent Upserts Keyed by `CardRecord.id`:**
   - Store `CardRecord.id` (36-char uppercase UUID v4, `android` `spec/format.md:40-43`) in field `GofradoCardId` and tag `gofrado::card::<id_lowercase>`, paired with a device-local non-travelling link table (`files/ankidroid-links.json`, mapping `cardId -> ankiNoteId`).
   - Re-pushing a card queries `ContentUris.withAppendedId(FlashCardsContract.Note.CONTENT_URI, ankiNoteId)` (falling back to a `FlashCardsContract.Note.CONTENT_URI` selection query for `GofradoCardId`) and updates fields/tags in place (`updateNoteFields` / `ContentResolver.update`) rather than inserting duplicates.
4. **Structured Book, Source & Shelf Tagging:**
   - Join `CardRecord.captureId` → `WordRecord` (`android` `app/src/main/java/com/gofradoapp/gofrado/format/WordBody.kt:53-62`) → `Book` (`android` `app/src/main/java/com/gofradoapp/gofrado/format/BookBody.kt:67-79`, matched via `BookText.titleKey` as in `books/BookWordSources.kt:8-27`) at push time to attach clean hierarchical Anki tags (`gofrado`, `gofrado::source::book::<slug>`, `gofrado::shelf::reading` or `gofrado::shelf::finished`, `gofrado::provider::<provider>`).
5. **Direct Deck Study `Intent`:**
   - Launch AnkiDroid's reviewer directly into the `Gofrado` deck via `Intent().setClassName("com.ichi2.anki", "com.ichi2.anki.IntentHandler").putExtra("EXTRA_DECK_ID", deckId)` (with fallback to `Intent(Intent.ACTION_VIEW, Uri.parse("anki://x-callback-url/browser?search=deck%3AGofrado"))`), providing local-first parity with iOS `DecksPanel.swift:79-97` (`DayLinks.anki(deck:)`).
6. **Live Due-Count Badge:**
   - Read `FlashCardsContract.Deck.CONTENT_ALL_URI` (`DECK_ID`, `DECK_NAME`, `DECK_COUNTS` returning `[learn, review, new]`) on foreground resume / tab appearance (`A-353` refresh points) to display `<new> new · <learning> learning · <review> to review` in AnkiDroid alongside the *"Study in AnkiDroid"* action, with zero background timers or services.

---

## 3. Field Mapping Table

Because `CardMaking.newCard` (`android` `app/src/main/java/com/gofradoapp/gofrado/cards/CardMaking.kt:86-106`) snapshots `word`, `sentence`, `meaning`, `zh`, `note`, and `model` onto `CardRecord` while `phrase` and `form` remain on `ExplanationRecord`, and source/book metadata live on `WordRecord` + `Book`, the exporter resolves a read-only join `(CardRecord, ExplanationRecord?, WordRecord?, Book?)` at push time:

| Ord | Proposed `Gofrado v1` Field | Gofrado Source (`android` path & line) | Presence & Fallback | Escaping / Projection Rule |
| :--- | :--- | :--- | :--- | :--- |
| `0` | **`Word`** *(Anki sort field `sfld`)* | `CardRecord.word` (`format/CardBody.kt:14`) | Required non-empty | HTML-escaped (`&`, `<`, `>`, `"`); keeping `Word` at index `0` makes AnkiDroid's Browser sort column human-readable instead of showing raw UUIDs. |
| `1` | **`SentenceHtml`** | `CardRecord.sentence` + `word` (`format/CardBody.kt:14-15`, `ui/ReviewCardFaces.kt:63-84`) | Required (`""` if empty) | Runs split by `ReviewCardFaceText.sentenceParts(sentence, word)`: non-bold runs HTML-escaped; bold run wrapped in `<b class="gf-word">…</b>` (zero JS required in Anki). |
| `2` | **`SentencePlain`** | `CardRecord.sentence` (`format/CardBody.kt:15`) | Required | HTML-escaped plain sentence for full-text search and plain export compatibility. |
| `3` | **`Meaning`** | `CardRecord.meaning` (`format/CardBody.kt:16`) | Required | HTML-escaped; internal `\n` rendered as `<br>` (matching `service` `src/duo_service/owndecks.py:385`). |
| `4` | **`Zh`** | `CardRecord.zh` (`format/CardBody.kt:19`) | Optional (`null` → `""`) | HTML-escaped Simplified Chinese gloss (`spec/word-explained.txt:9`, e.g. `泥沼；困境`). |
| `5` | **`Note`** | `CardRecord.note` (`format/CardBody.kt:18`) | Optional (`null` → `""`) | HTML-escaped usage/idiom/register note (`spec/word-explained.txt:11`). |
| `6` | **`Phrase`** | `ExplanationRecord.phrase` via `CardRecord.madeFromId == ExplanationRecord.id` (`format/ExplanationBody.kt:17`) | Optional (`null` or missing explanation → `""`) | HTML-escaped verbatim multi-word span from sentence (`spec/explain.md:12`). |
| `7` | **`Form`** | `ExplanationRecord.form` via `CardRecord.madeFromId == ExplanationRecord.id` (`format/ExplanationBody.kt:15`) | Optional (`null` or no `phrase` → `""`) | HTML-escaped dictionary citation form (`<= 80` code points, e.g. `set store by`, `spec/explain.md:12`). |
| `8` | **`SourceLine`** | `WordRecord.source` via `CardRecord.captureId == WordRecord.id` (`format/WordBody.kt:7-15, 53-62`) | Optional (capture deleted per `spec/format.md:452` → `""`) | Formatted per `spec/format.md:438`: `""` for `kind == "none"`, `<title>` or `<title> · <author>` for `book` (+ ` · <location>` if non-empty), `<title> · <publication>` for `article`. |
| `9` | **`GofradoCardId`** *(idempotency key)* | `CardRecord.id` (`format/CardBody.kt:9`) | Required 36-char uppercase UUID | Exact ASCII UUID (`6F2C0D1E-…`); never rendered on card faces; queried for idempotent reconciliation. |
| `10` | **`GofradoProvenance`** | `CardRecord.captureId`, `madeFromId`, `model`, `createdAt` (`format/CardBody.kt:10-13, 17`) | Required | Compact metadata string `capture:<capture_id> explanation:<made_from_id> model:<model> created:<created_at>` (kept off faces; aids debugging without adding 3 extra Anki columns). |

### Proposed Tag Mapping (`FlashCardsContract.Note.TAGS`)

Anki tags forbid whitespace (`service` `src/duo_service/owndecks.py:378-380`). Each tag slug lowercases ASCII, converts whitespace/punctuation runs to `_`, and strips Anki-special characters (`*`, `"`, `\`):

| Metadata Source | Proposed Anki Tag(s) | Example (Fictional Data) |
| :--- | :--- | :--- |
| Base namespace | `gofrado` | `gofrado` |
| Deterministic card key | `gofrado::card::<id_lowercase>` | `gofrado::card::6f2c0d1e-3a4b-4c5d-8e9f-0a1b2c3d4e5f` |
| Book capture (`source.kind == "book"`) | `gofrado::source::book`, `gofrado::book::<title_slug>` | `gofrado::source::book` `gofrado::book::the_copper_orchard` |
| Article capture (`source.kind == "article"`) | `gofrado::source::article`, `gofrado::publication::<pub_slug>` | `gofrado::source::article` `gofrado::publication::harbour_gazette` |
| Matched `Book.state` (`format/BookBody.kt:74`) | `gofrado::shelf::reading` or `gofrado::shelf::finished` *(omitted if `null`)* | `gofrado::shelf::reading` |
| AI provider (`CardRecord.model`, `spec/explain.md:37-39`) | `gofrado::ai::claude` \| `openai` \| `gemini` \| `other` | `gofrado::ai::claude` |
| Future `C-44` deck (`team` `briefs/C-44-…md:18`) | `gofrado::deck::<deck_slug>` *(plus target deck `Gofrado::<DeckName>`)* | `gofrado::deck::maritime_terms` |

> [!note] Why `Word` is Field `0` (`sfld`) Instead of `GofradoCardId`
> Anki uses Field `0` (`sfld`) both as the Browser's default sort column and for `csum` duplicate highlighting, **but** `FlashCardsContract.Note.CONTENT_URI` `insert()` does not reject duplicate `sfld` values. Keeping `Word` at index `0` preserves clean alphabetical browsing in AnkiDroid while `GofradoCardId` (Field `9`) + `gofrado::card::<uuid>` + local `ankidroid-links.json` guarantee 1:1 idempotency even when two distinct sentence captures share the same surface word.

---

## 4. L3 Decisions & Risks for Monday Sign-Off

### 4.1 Decision 1 — Two-SRS Split-Brain: One-Way Push Target vs. Replacing Native `Review`

Gofrado on Android already ships a complete, deterministic FSRS-6 SRS (`cards/CardSchedule.kt:153-738`, `cards/ReviewLog.kt:24-125`, `ui/ReviewSittingScreen.kt`). Introducing AnkiDroid creates two independent FSRS schedulers unless their boundary is locked:

| Subsystem | Option A (Recommended): **One-Way Companion Push Target** | Option B: **Replace Native `Review` Tab with AnkiDroid** |
| :--- | :--- | :--- |
| **`files/records/reviews`** (`format/ReviewBody.kt:5-75`) | **Unchanged.** Native reviews continue writing canonical `ReviewRecord` JSON; AnkiDroid answers stay inside AnkiDroid/AnkiWeb. | **Starved (`0` records written)** unless Gofrado polls AnkiDroid's internal `revlog` and synthesizes fake `ReviewRecord`s (which would break FSRS replay determinism across time zones and manual Anki reschedules, `service` `src/duo_service/ankidecks.py:222-224`). |
| **`Review` Streak & Heat Map** (`spec/format.md:517, 520-535`) | **Intact** when reviewing in Gofrado; if user studies exclusively in AnkiDroid, native `Review` streak stays `0` unless an opt-in local read of AnkiDroid's daily review count is added later. | **Breaks `Review` streak parity** with `spec/format.md:517` (`answers[day]` comes strictly from standing `reviews` records, never external databases). |
| **`Answered today`** (`ui/ReviewCardsBox.kt:31-48`, `spec/format.md:503`) | **Intact** for native reviews; AnkiDroid section stands clearly apart (e.g. an `"AnkiDroid"` companion card or Settings/Captured-words export action). | **`Answered today` disappears** on Android, diverging from `spec/flows.md:235-245` and iPhone `OwnSpaceReviewPage`. |
| **Cross-device `entries.gofrado` & Dropbox Sync** (`spec/format.md:239-283`, `C-36`/`C-37`/`C-68`) | **100% compatible (`shape = 1`).** `cards` and `reviews` travel untouched to iPhone/iPad; `ankidroid-links` stays device-local (`travels = false`), while AnkiDroid syncs to desktop Anki & AnkiMobile via AnkiWeb. | **Asymmetric UX break:** cards created on Android and exported via `entries.gofrado` to iPhone would arrive on iPhone as `NEW` (`0` `reviews`) even after months of AnkiDroid study. |

- **Recommendation for Claude Sign-Off:** Lock **Option A (Additive One-Way Push Target)**. Keep Gofrado's native `Review` tab and `files/records/reviews` 100% intact and spec-identical to iOS. Surface AnkiDroid as an opt-in Android companion bridge (enabled via a device-local switch `switches/ankidroid` in Settings, exposing *"Send to AnkiDroid"* / *"Send cards to AnkiDroid"* plus an optional `"AnkiDroid"` status card with live due counts and *"Open in AnkiDroid"*).

### 4.2 Decision 2 — Busy-File Sequencing & Zero-Library vs. JitPack Dependency

1. **`AndroidManifest.xml` (`android` `app/src/main/AndroidManifest.xml:4-6`) — Mandatory L3 additions:**
   - Because Gofrado compiles against `compileSdk 37.1` / `targetSdk 37` (`app/build.gradle.kts:41-50`), Android 11+ (API 30+) package-visibility filtering hides `com.ichi2.anki` completely unless `<queries>` is declared:
     ```xml
     <uses-permission android:name="com.ichi2.anki.permission.READ_WRITE_DATABASE" />

     <queries>
         <package android:name="com.ichi2.anki" />
         <provider android:authorities="com.ichi2.anki.flashcards" />
     </queries>
     ```
2. **Gradle & Repository Impact (`app/build.gradle.kts:81-93`, `settings.gradle.kts:15-21`, `gradle/libs.versions.toml:1-22`):**
   - **Finding:** AnkiDroid's helper artifact (`com.github.ankidroid:Anki-Android:api-v1.1.0`) is published on **JitPack (`https://jitpack.io`)**, **not** `mavenCentral()`. Adding it requires opening `settings.gradle.kts:17-20` to trust JitPack for dependency resolution, adding a version catalog entry in `gradle/libs.versions.toml`, and adding `implementation(...)` in `app/build.gradle.kts` — touching three build files under `AGENTS.md`'s strict *"Add no library… the brief does not name"* rule.
   - **Zero-Dependency Alternative (Recommended):** `AddContentApi` and `FlashCardsContract` are a thin client contract over Android's standard `android.content.ContentResolver` against stable `content://com.ichi2.anki.flashcards` URIs (`models`, `decks`, `notes`, `notes_v2`). Writing an internal ~180-line `ankidroid/AnkiDroidContract.kt` + `AnkiDroidDoor.kt` behind a pure `AnkiDroidSeam` interface (matching Gofrado's zero-library `HttpURLConnection` doors in `spec/explain.md:37` and `openlibrary/HttpOpenLibraryDoor.kt`) keeps **zero external dependencies**, leaves `settings.gradle.kts`, `gradle/libs.versions.toml`, and `app/build.gradle.kts` **100% untouched**, and makes every cursor/URI interaction unit-testable on the JVM.
3. **Busy-File Hold (`android` `lead/state.md:12, 24`):**
   - `AndroidManifest.xml`, `MainActivity.kt`, `SettingsScreen.kt`, `CapturedWordsScreen.kt`, and Gradle files are currently held until Monday's `A-379`/`A-380` gate (`#23`) and Chen's Pixel try of the held AI/Mac chain (`A-85`–`A-90`, `A-231`–`A-237`) land. Pure formatting, HTML/CSS template projection, tag slugging, and `FakeAnkiDroidSeam` controller logic can be built off-busy-file, while manifest and screen wiring wait for the busy-file unlock.

### 4.3 Runtime Edge Cases & Mitigations

| Runtime Edge Case | Failure Mechanism on Android | Required Mitigation |
| :--- | :--- | :--- |
| **1. AnkiDroid not installed** | `packageManager.resolveContentProvider("com.ichi2.anki.flashcards", 0)` returns `null`. | Keep AnkiDroid switch off by default; if toggled or viewed in Settings without AnkiDroid installed, show plain secondary notice (`"AnkiDroid is not installed on this phone."`) and hide push buttons elsewhere. |
| **2. AnkiDroid installed *after* Gofrado** | Android's `PackageManager` may leave custom dangerous permission `com.ichi2.anki.permission.READ_WRITE_DATABASE` ungranted (or unpromptable on some builds if not requested dynamically), and AnkiDroid's internal *Settings → Advanced → Enable AnkiDroid API* switch may be off. | Re-check `ContextCompat.checkSelfPermission` on every action; trigger `ActivityResultContracts.RequestPermission` when ungranted; wrap **every** `ContentResolver` call in `try { … } catch (_: SecurityException)` and catch `null` cursors/URIs with a clear message guiding the user to allow access in AnkiDroid. |
| **3. Permission revoked mid-session or AnkiDroid DB busy syncing** | `ContentResolver` throws `SecurityException`, `IllegalStateException`, or returns `null` while AnkiDroid runs a full AnkiWeb sync or media check. | Never cache permission state across taps (mirroring `spec/open-library.md:12`); run all `ContentResolver` I/O on `Dispatchers.IO`; surface non-crashing refusal text and leave `ankidroid-links.json` untouched on partial failure so retry is safe. |
| **4. Note edited or deleted in AnkiDroid** | User deletes note in AnkiDroid (leaving stale `ankiNoteId` in `ankidroid-links.json`), or adds personal tags / edits glosses in AnkiDroid. | **Deleted:** If `noteUri` query returns `0` rows and tag/field search `GofradoCardId` finds nothing, evict the stale link and insert a fresh note *only* on explicit user push (never auto-resurrect in background). **Edited:** Merge existing AnkiDroid tags (`existingTags union gofradoTags`) on update so user tags (`marked`, `leech`, custom tags) are never wiped; `"Send new cards"` skips already-linked notes unless user explicitly taps `"Update in AnkiDroid"`. |

---

## 5. Recommended Phase 1 Spike (`A-400`)

Before building bulk deck sync, `C-44` deck mapping, or `Review`-tab badges, validate the IPC boundary end-to-end on Chen's **Pixel 10** with a single minimal vertical slice:

- **Proposed Piece ID & Level:** **`A-400`** (Level 3 — new cross-app `ContentProvider` permission boundary in `AndroidManifest.xml`; sequenced **after** Monday's `A-379`/`A-380` gate and AI busy-file unlock).
- **Recommended Scope (`A-400`):**
  1. `app/src/main/AndroidManifest.xml`: add `com.ichi2.anki.permission.READ_WRITE_DATABASE` and `<queries>` for `com.ichi2.anki` / `com.ichi2.anki.flashcards` (zero Gradle/JitPack changes if Decision 2 selects the internal `ContentResolver` contract).
  2. `ankidroid/AnkiDroidTemplate.kt` & `AnkiDroidMapper.kt` *(pure Kotlin, JVM-tested)*: `Gofrado v1` 11-field schema, HTML escaping, `ReviewCardFaceText.sentenceParts` `<b class="gf-word">` projection, hierarchical tag builder, and Light + Dark (`A-391-fix-1`) CSS.
  3. `ankidroid/AnkiDroidSeam.kt`, `ContentResolverAnkiDroidDoor.kt`, & `AnkiDroidLinkStore.kt`: runtime availability check, deck (`Gofrado`) & model (`Gofrado v1`) find-or-create, and idempotent single-card upsert keyed by `CardRecord.id`.
  4. Minimal UI hook (either a *"Send to AnkiDroid"* button beside `Card made` in `ui/CapturedWordsScreen.kt` when `switches/ankidroid` is on, or a single-card push action in Settings' AnkiDroid section) + runtime permission prompt.
- **Pixel 10 Validation Checklist (Exit Criteria Before Phase 2 Bulk Sync):**
  - [ ] **First-run permission & provisioning:** Tapping *"Send to AnkiDroid"* triggers Android's runtime permission sheet once, creates deck `Gofrado` and Note Type `Gofrado v1` silently, and inserts 1 fictional card.
  - [ ] **Idempotency:** Tapping *"Send to AnkiDroid"* a second time on the same card updates the existing note (`1` note in AnkiDroid Browser, `0` duplicates).
  - [ ] **Visual & Dark-Theme fidelity:** Opening the pushed card in AnkiDroid's Reviewer on Pixel 10 in both Light and Dark mode renders the serif headword, Chinese gloss, and `A-391-fix-1` warm sentence box (`#FFF8EE` light / `#282017` dark) cleanly without clipping or raw HTML entities.
  - [ ] **Deletion recovery:** Deleting the note inside AnkiDroid and tapping *"Send to AnkiDroid"* again detects the missing `ankiNoteId`, evicts the stale link, and recreates the note cleanly.
  - [ ] **Revocation / missing-app safety:** Revoking the permission in Android Settings (or disabling AnkiDroid's API toggle) surfaces plain refusal copy with zero crash.
