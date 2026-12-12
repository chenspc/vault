# Hardware-Agnostic Smart-Glasses Capture Inbox (Proposal)

**Status:** Draft for L3 review (post-Monday merge)
**Target Platforms:** iOS / iPadOS (`app`) and Android (`android`)
**Hardware Scope:** Ray-Ban Meta (Gen 3+), Warby Parker / Gentle Monster Android XR, Mentra Live, and standard phone camera batches
**Goal:** Enable hands-free paper-book capture today with zero vendor SDK lock-in, zero broad-gallery permissions, and zero binary bloat in Gofrado's canonical JSON record store.

---

## 1. Product Thesis & Core Architecture

Direct glasses SDKs carry short-term platform friction (Meta DAT standalone `Camera.photo` publishing remains gated in Beta; Android XR Jetpack Projected has no third-party iOS host SDK; Mentra Live has a small consumer footprint). Treating smart-glasses photos as an **ephemeral local Staging Inbox** solves this cleanly across every current and future frame:

1. **Hands-free capture:** Press the glasses' shutter button while reading (resting a fingertip beneath the target word or passage solves ultra-wide 2-page framing without voice commands).
2. **Native gallery sync:** The glasses' companion app transfers full-resolution 12 MP (`3024 × 4032`) JPEGs to the phone gallery in the background.
3. **Batch ingest into `StagingInbox`:** Photos enter Gofrado via the OS Share Sheet, an in-app multi-select Photo Picker, or an opt-in scoped folder/Shortcut trigger. Gofrado computes a `SHA-256` hash to deduplicate, strips GPS EXIF, and stores working copies locally under an excluded cache directory.
4. **Session triage:** Shots taken within a 45-minute window cluster into a single reading session so the user assigns the active book once per chapter, then runs existing OCR, `Explain`, and `Card` creation.
5. **Commit JSON & purge binaries:** Confirmed cards write standard canonical UTF-8 JSON records under `files/records/`. Raw JPEGs purge automatically upon triage or after a 7-day TTL.

**Future SDK seam:** Every ingestion path writes into the same `StagingInbox` contract (`localFilePath`, `sha256`, `capturedAtEpochMs`, `deviceHint`, `status`). When `Meta DAT` standalone photo publishing opens or `Jetpack XR CameraX` is warranted later, a live SDK adapter drops its JPEG straight into `StagingInbox` without modifying preprocessing, triage UI, or record storage.

---

## 2. Concrete iOS Implementation (`app`)

### Tier 1 — MVP (Zero Gallery Permissions)
- **Share Extension (`GofradoShareExtension`):**
  - Declare `NSExtensionActivationSupportsImageWithMaxCount` set to `30` in the extension `Info.plist`.
  - Copy incoming `UTType.image` items via `NSItemProvider` into a shared App Group directory (`group.com.gofradoapp.shared/staging/glasses-inbox/`).
  - Read `kCGImagePropertyExifDateTimeOriginal`, `kCGImagePropertyTIFFMake`, and `kCGImagePropertyTIFFModel` via `ImageIO` (`CGImageSourceCopyPropertiesAtIndex`), write a lightweight sidecar manifest entry, strip `kCGImagePropertyGPSDictionary` when writing working copies, and post a Darwin notification / open deep link (`gofrado://glasses-inbox`) if triggered immediately.
- **In-App Multi-Select Picker:**
  - Use `PHPickerViewController` (`selectionLimit = 0`, `filter = .images`) so users can select a batch directly from their glasses album without granting `PHPhotoLibrary` read access.

### Tier 2 — Optional One-Tap Auto-Import (Post-MVP)
- Expose an `AppIntent` (`ImportGlassesPhotosIntent`) accepting `[IntentFile]` so users can run a prebuilt Apple Shortcut (*Find Photos where Album is "Meta AI" and Date Taken is in the last 24 hours → Pass to Gofrado*).
- Avoid requesting full `PHPhotoLibrary` access unless a dedicated opt-in album watcher is later justified.

---

## 3. Concrete Android Implementation (`android`)

### Tier 1 — MVP (Google Play Compliant, Zero `READ_MEDIA_IMAGES`)
- **Share Sheet Target (`ImportInboxActivity`):**
  - Register `android.intent.action.SEND` and `android.intent.action.SEND_MULTIPLE` for `mimeType="image/*"` on a lightweight, isolated entry activity (avoid bloating `MainActivity.kt`).
  - Immediately copy each `content://` URI stream into `context.cacheDir/glasses-inbox/` using `ContentResolver.openInputStream`, because temporary intent URI grants expire once the receiving activity finishes.
  - Extract `TAG_DATETIME_ORIGINAL`, `TAG_MAKE`, and `TAG_MODEL` using `androidx.exifinterface:exifinterface`, strip all GPS tags (`TAG_GPS_*`), compute `SHA-256`, and enqueue new entries into the local dedup ledger.
- **In-App Multi-Select Picker:**
  - Use `ActivityResultContracts.PickMultipleVisualMedia(maxItems = 30)` (Android Photo Picker). Requires zero storage permissions and satisfies Google Play's restricted photo-access policy.

### Tier 2 — Optional Scoped Folder Watch (Post-MVP)
- Use Storage Access Framework (`ActivityResultContracts.OpenDocumentTree`) so the user grants persistent read access (`takePersistableUriPermission`) to **one** chosen folder (such as `DCIM/Meta AI`).
- Scan only that tree on app foreground, skipping hashes already recorded in `staging/glasses-dedup.json`.

---

## 4. Shared Local Data Contracts

### Ephemeral Staging Directory (Excluded from Sync & Export)
- **Location:** App Group `Caches` on iOS (`NSURLIsExcludedFromBackupKey = true`); `cacheDir/glasses-inbox/` on Android.
- **Hard guarantee:** Never stored inside `files/records/` and never bundled into `entries.gofrado` exports.
- **Cleanup policy:** Delete individual JPEG immediately upon `processed` or `dismissed`, plus run a startup sweep removing any staging file older than 7 days.

### Deduplication & Session Ledger (`staging/glasses-dedup.json`)
- Ring buffer capped at the most recent 500 entries so re-sharing an overlapping batch is idempotent.
- Fields per entry:
  - `sha256` (hex string, primary key)
  - `captured_at` (ISO-8601 UTC from EXIF `DateTimeOriginal`, falling back to file mtime)
  - `device_hint` (optional normalized string from loose EXIF `Make`/`Model` rules—never used to reject an import if absent)
  - `local_filename` (nullable once purged)
  - `status` (`pending` | `processed` | `dismissed`)
- **Session clustering:** Sort `pending` items by `captured_at` and start a new Reading Session group whenever consecutive timestamps differ by more than 45 minutes.

### Provenance Metadata on Canonical Records (Optional Extension)
- When a `Capture` / `Card` record is created from the inbox, attach optional provenance fields (`import_source: "glasses_inbox"`, `device_hint`) only if approved under the cross-platform record schema. Keep unknown fields forward-compatible across iOS, Mac, and Android.

---

## 5. L3 Boundaries & Decisions for Monday Sign-Off

The following decisions require explicit Claude Lead L3 sign-off before any implementation branch opens:

1. **Busy-file & target registration impact:**
   - **iOS:** Adding a Share Extension target and App Group entitlement touches `.xcodeproj` and entitlements (strictly L3 / held until post-Monday).
   - **Android:** Adding `ImportInboxActivity` intent filters touches `AndroidManifest.xml`, adding `exifinterface` touches `app/build.gradle.kts`, and surfacing the Inbox badge touches `AppTabs.kt` / `TabHosts.kt`.
2. **Record schema parity:** Confirm whether `CaptureRecord` / `CardRecord` should carry an optional `import_source` field or remain unchanged (storing glasses provenance only in staging telemetry).
3. **OCR preprocessing ownership:** Decide whether deskew and fingertip/paragraph auto-cropping run on-device (Apple Vision / Android ML Kit) before calling the explanation model, or whether cropped regions pass directly to existing multimodal `Explain`.
4. **Optical feasibility gate (Pre-L3 validation):** Run a 15-minute empirical check with a 0.5x ultra-wide phone camera at ~35 cm reading distance using the fingertip-marker method on dense paperback print before investing in Share Extension or triage UI work.

---

## 6. Proposed Build Split (After L3 Sign-Off)

- **L3 Foundation (Claude-reviewed):**
  - App Group + Share Extension skeleton (`app`), `AndroidManifest.xml` + `exifinterface` dependency (`android`), and `StagingInbox` file/dedup contract tests on both platforms.
- **L1 / L2 Parallel Pieces (Antigravity / worktree lanes):**
  - Pure-logic session clusterer (45-minute windowing + `SHA-256` ring buffer + EXIF parser unit tests with planted-fault verification).
  - Compose (`DESIGN.md`-compliant) and SwiftUI **Glasses Inbox** triage list and session-header book picker components, verified in Light and Dark Theme.
  - Tier 2 Apple Shortcut `AppIntent` and Android SAF single-folder scanner.
