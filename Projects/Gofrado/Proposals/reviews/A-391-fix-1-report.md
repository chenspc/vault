---
piece: A-391-fix-1
repo: android
branch: origin/piece/A-391-fix-1
commit: 6639eabe3a6229a74d2c63ccd562fe60df0a92cc
base: 426b412f2eb9161f12b5a6bce7b5cd09a6301d2e
code_base: cb2230b
level: 2
builder: antigravity
reviewed_by_trailer: "Reviewed-by: none"
status: pushed-unmerged
date: 2026-12-12
tags:
  - gofrado/proposals
  - build-report
  - android
  - p-01
---

# Builder Report: `android` `piece/A-391-fix-1` (`6639eabe`) — Dark Theme Review Sentence Box Palette

## Summary & Root Cause

On merged `android` `main` (`cb2230b`, PR `#258` `A-391`), `ReviewCardAnswerFace` in `ui/ReviewCardFaces.kt` used a fixed light warm-cream background (`0xFFFFF8EEL`) for the lit sentence box while drawing the italic sentence body with `MaterialTheme.colorScheme.onSurface`. In Android Dark Theme (`onSurface` `#E6E0E9`), that produced near-white italic text on glaring light cream (**`1.23:1`** contrast), and `remember(sentenceRuns)` cached the highlighted word span without keying on theme changes.

`piece/A-391-fix-1` (`6639eabe3a6229a74d2c63ccd562fe60df0a92cc`, pushed to `origin/piece/A-391-fix-1`, `main` untouched) extracts a pure `reviewSentenceBoxPalette(isDark: Boolean)` helper driven by `MaterialTheme.colorScheme.surface.luminance() < 0.5f`, preserving `A-391`'s exact Light Theme palette while switching Dark Theme to a subdued warm dark umber ground (`0xFF282017L`) with high-contrast warm off-white body text (`0xFFF2ECE4L`, **`13.67:1`**) and warm amber/sand upright bold highlighted words (`0xFFE8A85EL`, **`7.79:1`**).

---

## 1. Branch, Scope & Guardrails

- **Branch & Commit:** `origin/piece/A-391-fix-1` at **`6639eabe3a6229a74d2c63ccd562fe60df0a92cc`** (forked from `origin/main` `426b412f`, code tip `cb2230b`).
- **Files touched (`2 files changed, +164 / -21`):**
  1. `app/src/main/java/com/gofradoapp/gofrado/ui/ReviewCardFaces.kt` (`+63 / -21`)
  2. `app/src/test/java/com/gofradoapp/gofrado/ui/ReviewCardAnswerDisplayRulesTest.kt` (`+101 / -0`)
- **Busy & restricted files touched:** **`0`** (`MainActivity.kt`, `AppTabs.kt`, `SettingsScreen.kt`, `GofradoApp.kt`, `TabHosts.kt`, `CapturedWordsScreen.kt`, `AndroidManifest.xml`, and Gradle files untouched; `~/Code/gofrado-transition/android` clean on `main` at `pre-agy-2026-12-11` `083762d`).

---

## 2. Exact Light vs. Dark Color Palette & WCAG 2.1 Contrast Table

Theme detection uses `ReviewCardAnswerDisplayRules.isDarkSurface(MaterialTheme.colorScheme.surface.luminance())` (`< 0.5f`) so system Dark Theme on device and `MaterialTheme(colorScheme = darkColorScheme())` in Compose tests always select matching ground and text colors, and `remember(sentenceRuns, sentencePalette)` rebuilds the highlighted `AnnotatedString` cleanly across live theme toggles.

| Role | Light Theme (`isDark = false`) | Light Rel. Luminance | Light Contrast vs. Lit Ground | Dark Theme (`isDark = true`) | Dark Rel. Luminance | Dark Contrast vs. Lit Ground (`0xFF282017`) | Dark Contrast vs. Unlit Ground (`0xFF29262E`) |
| :--- | :--- | :---: | :---: | :--- | :---: | :---: | :---: |
| **Lit sentence ground** | `0xFFFFF8EEL` (`#FFF8EE`, unchanged) | `0.9457` | — | `0xFF282017L` (`#282017`, warm umber) | **`0.0155`** (`< 0.20`) | — | — |
| **Lit leading `4.dp` bar** | `0xFFC68A3CL` (`#C68A3C`, unchanged) | `0.3051` | `2.80:1` | `0xFFE09F48L` (`#E09F48`, warm amber) | `0.4111` | **`7.04:1`** (`>= 3.0:1`) | — |
| **Italic sentence body** | `0xFF1D1B20L` (`#1D1B20`, M3 ink) | `0.0115` | **`16.19:1`** (AAA) | `0xFFF2ECE4L` (`#F2ECE4`, warm off-white) | `0.8447` | **`13.67:1`** (AAA) | **`12.68:1`** (AAA) |
| **Upright bold word** | `0xFF7A4B1EL` (`#7A4B1E`, unchanged) | `0.0926` | **`6.98:1`** (AA) | `0xFFE8A85EL` (`#E8A85E`, warm amber/sand) | `0.4597` | **`7.79:1`** (AAA) | **`7.22:1`** (AAA) |

### Neighboring Answer-Face Elements Verified in Dark Theme (`darkColorScheme()`)
- **Lit meaning row** (`primaryContainer.copy(alpha = 0.25f)` over `#141218` → `#231B35`, luminance `0.0140`): meaning text (`#E6E0E9`) = **`12.66:1`**, Chinese `zh` (`0.85f` alpha) = **`9.45:1`**, sense number `"1"` & leading `4.dp` bar (`#D0BCFF`) = **`9.63:1`**.
- **`BackAgainCapsule`** (`onSurfaceVariant` `#CAC4D0` over `#141218`): **`10.91:1`**.
- **`SentenceBelowPill`** (`onSecondaryContainer` `#E8DEF8` text & `LocalContentColor`-tinted arrow over `secondaryContainer` `#4A4458`): **`7.19:1`**.

---

## 3. Automated JVM Tests & Planted-Fault Verification

Executed in a self-cleaning `/tmp` clone on the Linux Android host (OpenJDK `17.0.21.1`, Gradle `9.9.3`; `/tmp/android-A-391-fix-1` removed on exit, runner rooms and `android-try` untouched):

- **Full JVM test suite (`./gradlew --no-daemon --rerun-tasks test`):**
  - **`1,770 ran, 0 failed, 0 errored, 0 skipped` across `255` test suites** (`BUILD SUCCESSFUL in 54s`, up from `1,767` at `cb2230b` via `+3` new tests in `ReviewCardAnswerDisplayRulesTest`).

| # | Planted Fault in `ReviewCardFaces.kt` | Caught? | Failing Test(s) |
| :--- | :--- | :---: | :--- |
| **`F1`** | Force Dark Theme `litGroundArgb` to reuse `LIT_SENTENCE_WARM_GROUND_ARGB` (`0xFFFFF8EEL`) | **Yes** (`rc=1`) | `ReviewCardAnswerDisplayRulesTest > reviewSentenceBoxPaletteUsesDarkGroundAndMeetsWcagAaInDarkTheme FAILED` |
| **`F2`** | Force Dark Theme `highlightedWordArgb` to reuse dark brown `SENTENCE_WORD_BROWN_ARGB` (`0xFF7A4B1EL`, `2.18:1`) | **Yes** (`rc=1`) | `reviewSentenceBoxPaletteUsesDarkGroundAndMeetsWcagAaInDarkTheme FAILED` & `isDarkSurfaceAndAnnotatedSentenceFollowLightAndDarkPalettes FAILED` |
| **`F3`** | Hardcode `Color(SENTENCE_WORD_BROWN_ARGB)` inside `annotatedSentence` instead of `Color(palette.highlightedWordArgb)` | **Yes** (`rc=1`) | `ReviewCardAnswerDisplayRulesTest > isDarkSurfaceAndAnnotatedSentenceFollowLightAndDarkPalettes FAILED` |

---

## 4. Pixel 10 Try Commands (Optional Before PR Merge)

```bash
cd /home/gofrado/Code/android-try
git fetch origin piece/A-391-fix-1
git checkout --detach origin/piece/A-391-fix-1
./gradlew --no-daemon installDebug
```
