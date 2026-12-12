# Gofrado `OcrPageCleanup` Pure-Logic Specification

**Status:** Draft for L3 review (post-Monday merge)
**Scope:** Cross-platform deterministic text-cleanup engine shared conceptually between Swift (`app`) and Kotlin (`android`).
**Zero-dependency guarantee:** No UI framework, no Vision/ML Kit imports, no network calls, and no system locale dependencies inside `OcrPageCleanup`. Platform adapters convert native OCR outputs into `OcrPageInput` and inject a deterministic `DictionaryOracle` implementation.

---

## 1. Normalized Data Contracts

All bounding boxes use **top-left origin normalized coordinates** in `[0.0, 1.0]` (`x`, `y`, `width`, `height`), rounded to 4 decimal places in shared fixtures. Platform adapters (specifically Apple Vision's bottom-left origin) MUST flip `y = 1.0 - (originY + height)` before constructing `OcrPageInput`.

### Input Contract (`OcrPageInput`)

```json
{
  "image_width_px": 3024,
  "image_height_px": 4032,
  "tap_point": { "x": 0.24, "y": 0.42 },
  "lines": [
    {
      "id": "L1",
      "box": { "x": 0.08, "y": 0.40, "width": 0.38, "height": 0.018 },
      "angle_deg": 1.2,
      "confidence": 0.94,
      "words": [
        {
          "id": "L1W1",
          "text": "compre-",
          "raw_text": null,
          "box": { "x": 0.39, "y": 0.40, "width": 0.07, "height": 0.018 },
          "confidence": 0.91,
          "alternatives": ["compre-"]
        }
      ]
    }
  ]
}
```

- `tap_point`: Optional normalized point. When present, activates page-side locking and tap-to-sentence extraction.
- `raw_text`: Optional string populated on Apple Vision when a second pass with `usesLanguageCorrection = false` runs on the tapped word crop; `null` otherwise.
- `confidence`: Optional float in `[0.0, 1.0]` (`null` if unavailable from platform).
- `alternatives`: Ordered candidate strings from highest to lowest rank (empty list if single candidate).

### Injected Oracle (`DictionaryOracle`)

Both Swift (`UITextChecker` wrapper) and Kotlin (bundled lexicon/trie wrapper) implement a 1-method pure interface mocked identically in unit tests:

```text
interface DictionaryOracle {
  fun containsWord(lowercaseAsciiOrUnicodeWord: String): Boolean
}
```

### Output Contract (`OcrCleanupResult`)

```json
{
  "active_region": "LEFT",
  "gutter_x": 0.50,
  "body_lines": ["..."],
  "dropped_lines": [
    { "line_id": "L0", "reason": "RUNNING_HEADER" }
  ],
  "selection": {
    "target_word": "comprehension",
    "sentence": "Her comprehension of the treatise grew rapidly.",
    "source_word_ids": ["L1W1", "L2W1"],
    "needs_headword_verify": false
  },
  "escalation": {
    "should_escalate": false,
    "reasons": [],
    "crop_box": null
  }
}
```

- `active_region`: `"FULL"` | `"LEFT"` | `"RIGHT"`.
- `dropped_lines[].reason`: `"OTHER_PAGE"` | `"EDGE_BLEED"` | `"RUNNING_HEADER"` | `"RUNNING_FOOTER"` | `"PAGE_NUMBER"` | `"FOOTNOTE_EXCLUDED"`.
- `escalation.reasons[]`: `"LOW_WORD_CONFIDENCE"` | `"LOW_SENTENCE_CONFIDENCE"` | `"CORRECTION_MISMATCH"` | `"CANDIDATE_DISAGREEMENT"` | `"SEVERE_SKEW"` | `"LOW_GLYPH_HEIGHT"` | `"NON_PROSE_DENSITY"`.

---

## 2. Deterministic Processing Stages

Execute Stages 1 through 6 in strict order. Normalize every input word string to **Unicode NFC** and trim leading/trailing whitespace before Stage 1. Drop empty lines (`words.isEmpty()`).

### Stage 1: Baseline Metrics
1. Compute `h_med` = median of `line.box.height` across all non-empty lines (for even counts, average the two middle values).
2. Compute `w_med` = median of `line.box.width` across all non-empty lines.
3. If `lines.isEmpty()`, return empty `body_lines`, `selection = null`, and `should_escalate = false`.

### Stage 2: Spine Gutter Splitter (Two-Page Spread Detection)
1. Create an integer array `bins[0..99]` initialized to `0`.
2. For each word `w` in all lines:
   - `start = clamp(floor(w.box.x * 100), 0, 99)`
   - `end = clamp(floor((w.box.x + w.box.width) * 100), 0, 99)`
   - Increment `bins[i]` for every `i` from `start` through `end`.
3. Inspect the center band `i` in `35..65` for the longest contiguous run of empty bins (`bins[i] == 0`).
4. A valid **spine gutter** exists if ALL three conditions hold:
   - The longest empty run width is at least `3` bins (`>= 0.03` normalized width).
   - At least `25%` of total word count has box center strictly left of the run midpoint (`gutter_x`).
   - At least `25%` of total word count has box center strictly right of `gutter_x`.
5. If a gutter exists:
   - Set `gutter_x = (runStart + runEnd + 1) / 200.0`.
   - Split any line that erroneously spans across `gutter_x` into left-of-gutter and right-of-gutter sub-lines (splitting words by word-box center `x + width / 2`).
   - If `tap_point` is present, set `active_region = "LEFT"` if `tap_point.x < gutter_x` else `"RIGHT"`. Mark lines on the opposite side as `dropped_lines` (`reason = "OTHER_PAGE"`).
   - If `tap_point` is `null`, set `active_region = "FULL"` and process `LEFT` then `RIGHT` in order.
6. Compute `page_bounds` (`minX`, `maxX`, `minY`, `maxY`) of the surviving lines in `active_region`, plus `col_left` (median `box.x` of surviving lines) and `col_right` (median `box.x + box.width`).

### Stage 3: Edge Bleed, Header/Footer & Footnote Classification
Classify each surviving line in `active_region` in this exact precedence order:

1. **`EDGE_BLEED`:** Drop if ALL hold:
   - `line.box.width < 0.25 * w_med`
   - Line touches extreme frame edge (`line.box.x <= 0.03` OR `line.box.x + line.box.width >= 0.97`)
   - Line is horizontally misaligned with the main column (`abs(line.box.x - col_left) > 0.06` when on left edge, OR `abs((line.box.x + line.box.width) - col_right) > 0.06` when on right edge).
2. **`PAGE_NUMBER`:** Drop if line center Y is in top `12%` (`yCenter < page_bounds.minY + 0.12 * pageHeight`) OR bottom `12%` (`yCenter > page_bounds.maxY - 0.12 * pageHeight`) AND full trimmed text matches `^(\d{1,4}|[ivxlcdmIVXLCDM]{1,7})$` (digits or Roman numerals only). 3. **`RUNNING_HEADER` / `RUNNING_FOOTER`:** Inspect lines in the top `10\%` or bottom `10\%` of `page_bounds`. Drop if vertical gap to the nearest interior neighbor line is `>= 1.8 * h_med` AND (line is ALL CAPS with at least 2 letters OR `line.box.height < 0.85 * h_med` OR line contains a single short phrase under `0.65 * w_med` without terminal sentence punctuation). 4. **`FOOTNOTE_ZONE` tagging (soft filter):** Mark a line as `is_footnote = true` if ALL hold: - `line.box.y >= page_bounds.minY + 0.75 * pageHeight` - `line.box.height < 0.82 * h_med` - Separated from the lowest normal-height body line above it by a vertical gap `>= 1.4 * h_med` (or starts with a superscript/numeric marker like `1 ` or `* `). - **Rule:** If `tap_point` lands inside a `is_footnote` line, keep footnote lines as the active pool and exclude main body; otherwise exclude footnote lines (`reason = "FOOTNOTE_EXCLUDED"`).  ### Stage 4: Reading-Order Sort & Safe De-hyphenation 1. **Sort lines:** Order surviving lines by `box.y` ascending (tie-break by `box.x` ascending). Within each line, sort words by `box.x` ascending (tie-break by `id` ascending). 2. **Paragraph break detection:** Start a new paragraph between consecutive lines `L[i]` and `L[i+1]` if: - Vertical baseline gap `(L[i+1].box.y - (L[i].box.y + L[i].box.height)) > 0.85 * h_med`, OR - First-line indentation: `L[i+1].box.x - col_left > 1.2 * h_med` AND `L[i]` ended with sentence-ending punctuation (`.`, `?`, `!`, `”`, `"`). 3. **Safe line-break de-hyphenation:** Check consecutive lines `L[i]` and `L[i+1]` within the **same paragraph**. Let `last = L[i].words.last()` and `next = L[i+1].words.first()`. - **Soft hyphen (`\u00AD`):** If `last.text` ends with `\u00AD`, strip `\u00AD` and join `last + next` unconditionally. - **Em-dash / En-dash (`—`, `–`, `--`):** Never de-hyphenate. Keep intact as written (no merge, no stripped dash). - **ASCII hyphen (`-`):** Only evaluate when `last.text` ends with a single `-`, has at least 2 alphabetic characters before `-`, and `next.text` starts with a letter. Let `prefix` = alphabetic stem before `-`, `suffix` = leading alphabetic run of `next.text` (preserving any trailing punctuation on `next.text`), and `joined = prefix + suffix`. 1. **Uppercase suffix rule:** If `next.text` starts with an uppercase letter (e.g., `mid-` + `Victorian`), **KEEP hyphen** (`prefix + "-" + next.text`). 2. **Compound prefix list:** If `prefix.lowercase()` is in `{"self", "well", "co", "ex", "anti", "non", "pre", "post", "multi", "half", "all", "cross", "mid", "re", "sub", "counter", "over", "under"}`, **KEEP hyphen** UNLESS `oracle.containsWord(joined.lowercase())` is `true` AND `oracle.containsWord(suffix.lowercase())` is `false` (handles `re-` + `ceive` → `receive` while keeping `re-` + `enter` → `re-enter` and `self-` + `aware` → `self-aware`). 3. **Dictionary join check:** - If `oracle.containsWord(joined.lowercase())` is `true` → **REMOVE hyphen and join** (`joined` + trailing punctuation). - Else if `oracle.containsWord(prefix.lowercase())` is `true` AND `oracle.containsWord(suffix.lowercase())` is `true` → **KEEP hyphen** (true compound like `long-term` or `paper-book`). - Else if `oracle.containsWord(prefix.lowercase())` is `false` → **REMOVE hyphen and join** (rare/literary word split across lines like `perspi-` + `cacious` → `perspicacious`) AND mark the merged token with `needs_headword_verify = true`. - Else → **KEEP hyphen** (conservative fallback). - Preserve provenance: every merged token retains both original `source_word_ids` (`[last.id, next.id]`) so tapping either half selects the joined word.  ### Stage 5: Tap-to-Sentence Extraction 1. Locate the nearest word in the surviving pool to `tap_point`: - Prefer any word whose box contains `tap_point`. - Otherwise pick the word minimizing Euclidean distance from `tap_point` to the word box, up to max radius `1.5 * h_med`. If none within radius, return `selection = null`. 2. **Sentence boundaries within the enclosing paragraph:** - Scan backward from the tapped token index until the start of the paragraph or immediately after a terminal boundary token. - Scan forward until the end of the paragraph or through a terminal boundary token. - A token ends a sentence if its text (ignoring trailing closing quotes/brackets `"`, `”`, `’`, `)`, `]`) ends with `.`, `?`, or `!`, **EXCEPT** when the lowercase token matches the built-in non-terminal abbreviation set: `{"mr.", "mrs.", "ms.", "dr.", "prof.", "st.", "jr.", "sr.", "vs.", "etc.", "e.g.", "i.e.", "cf.", "fig.", "ch.", "p.", "pp.", "vol.", "no."}` or a single capital letter initial (`^[A-Z]\.$`).
3. Normalize `target_word` by stripping leading/trailing non-word punctuation while preserving internal hyphens and apostrophes (`don't`, `well-known`).

### Stage 6: VLM Escalation Gate & Tight Crop Box
Evaluate the following rules against the selected sentence (or all body lines if `tap_point == null`):

| Condition | Threshold | Reason Code |
|---|---|---|
| Tapped word confidence | `confidence != null && confidence < 0.78` | `LOW_WORD_CONFIDENCE` |
| Mean sentence confidence | Mean of non-null word confidences in sentence `< 0.85` | `LOW_SENTENCE_CONFIDENCE` |
| Apple Vision raw vs. corrected mismatch | `raw_text != null` and normalized lowercase `raw_text != text` | `CORRECTION_MISMATCH` |
| Candidate disagreement | `alternatives.size >= 2` and normalized `alternatives[0] != alternatives[1]` and `(confidence == null || confidence < 0.90)` | `CANDIDATE_DISAGREEMENT` |
| Severe skew / spine warp | Any line in selection has `abs(angle_deg) > 12.0` | `SEVERE_SKEW` |
| Low glyph resolution | Median pixel height (`box.height * image_height_px`) of lines in selection `< 14.0` | `LOW_GLYPH_HEIGHT` |
| Non-prose structure (tables/diagrams) | At least `8` surviving lines in region AND `>= 60%` of lines have `<= 2` words and width `< 0.28 * pageWidth` | `NON_PROSE_DENSITY` |

- `should_escalate = reasons.isNotEmpty()`.
- If `should_escalate == true`, compute `crop_box` as the union bounding box of all lines contributing to `selection` (or `active_region` if no selection), padded vertically by `2.0 * h_med` and horizontally by `0.04`, clamped strictly to `[0.0, 1.0]`.

---

## 3. Cross-Platform Parity Rules (Swift vs. Kotlin)

1. **Floating-point determinism:** Use IEEE-754 `Double` (`Float64`) for all internal math; compare coordinates with epsilon `1e-6` only where necessary, and never use `Float` (`Float32`) in bin or median calculations.
2. **Sort stability:** Every comparator MUST include a deterministic tie-breaker (`box.y`, then `box.x`, then `id` lexicographically) so identical fixtures never permute across platforms.
3. **Whitespace & quotes:** Collapse multiple internal spaces to a single ASCII space (`" "`). Preserve typographic quotes (`“`, `”`, `’`) inside `sentence`, strip them from `target_word` edges.
4. **Shared fixture format:** Store all 10 unit test cases as JSON files under `team/spec/fixtures/ocr-cleanup/tc01..tc10.json` containing `{ "dictionary": [...], "input": {...}, "expected": {...} }`. Both XCTest (`app`) and JUnit (`android`) load the same files directly.

---

## 4. Ten Tricky Book-Page Unit Test Cases

| ID | Scenario | Key Fixture Setup | Expected Behavior & Assertions |
|---|---|---|---|
| **TC-01** | **Open 2-page spread with spine gutter** | Left page words in `x: 0.06..0.44`, right page words in `x: 0.56..0.94` sharing identical `y` coordinates; one OCR line erroneously spans both sides (`L3`); `tap_point` on left page. | Gutter detected around `x = 0.50`; `L3` split cleanly; `active_region = "LEFT"`; all right-page lines dropped as `OTHER_PAGE`; sentence never stitches across spine. |
| **TC-02** | **Edge-clipped facing-page bleed** | Single page in `x: 0.14..0.88`, plus two 2-char clipped fragments (`"th"`, `"er"`) at `x: 0.00..0.025` near the left edge and one normal paragraph indent at `x: 0.18`. | Both edge fragments dropped as `EDGE_BLEED`; normal indented line at `x: 0.18` preserved in `body_lines`. |
| **TC-03** | **Running header, Roman numeral footer & inline year** | Top line `"THE ART OF MEMORY"` (`y = 0.04`, gap `2.4 * h_med`), bottom line `"xiv"` (`y = 0.94`), and body line `"In 1984 the author revised his thesis."` at `y = 0.50`. | Header dropped (`RUNNING_HEADER`), `"xiv"` dropped (`PAGE_NUMBER`), body sentence containing `"1984"` fully preserved. |
| **TC-04** | **Footnote isolation vs. direct footnote tap** | Body lines `y: 0.20..0.72` (`h = 0.020`), gap `2.0 * h_med`, two footnote lines at `y: 0.84..0.88` (`h = 0.014`). Run twice: (a) tap in body, (b) tap inside footnote. | (a) Footnote dropped (`FOOTNOTE_EXCLUDED`), body sentence clean; (b) Footnote kept as active pool, target word and footnote sentence extracted cleanly. |
| **TC-05** | **Wrapped dictionary word de-hyphenation** | Line 1 ends with `"compre-"` (`L1W5`), Line 2 starts with `"hension,"` (`L2W1`); oracle contains `"comprehension"` only. Tap lands on `"hension,"`. | Joined to `"comprehension,"`; `target_word = "comprehension"`; `source_word_ids = ["L1W5", "L2W1"]`; `needs_headword_verify = false`. |
| **TC-06** | **True compounds & capitalized suffix preserved** | Three line wraps: `"well-"` + `"known"`, `"long-"` + `"term"`, `"mid-"` + `"Victorian"`; plus `"re-"` + `"ceive"` (oracle has `"receive"`, not `"ceive"`). | Keeps hyphens in `"well-known"`, `"long-term"`, `"mid-Victorian"`; removes hyphen in `"receive"`. |
| **TC-07** | **Rare vocabulary split absent from dictionary** | Line 1 ends with `"perspi-"`, Line 2 starts with `"cacious"`; oracle contains neither `"perspi"`, `"cacious"`, nor `"perspicacious"`. | Removes hyphen and joins to `"perspicacious"`; sets `needs_headword_verify = true` so `Explain` verifies spelling against context. |
| **TC-08** | **Soft hyphen, em-dash & abbreviations** | Paragraph contains `"co\u00AD"` + `"operate"`, `"hesitated—"` + `"then"`, and `"Dr. Smith read e.g. two books. He smiled."`; tap on `"books"`. | Soft hyphen strips to `"cooperate"`; em-dash remains `"hesitated—then"` (not stripped); sentence spans from `"Dr."` through `"books."` without splitting on `"Dr."` or `"e.g."`, stopping before `"He smiled."`. |
| **TC-09** | **Apple Vision language-correction mismatch** | Clean flat page (`angle_deg = 0.5`, height `28 px`), tapped word has `text = "insufficient"`, `raw_text = "insouciant"`, `confidence = 0.92`. | `should_escalate = true`, `reasons = ["CORRECTION_MISMATCH"]`, and tight `crop_box` returned around the enclosing sentence (+2 lines vertical padding). |
| **TC-10** | **Smart-glasses low glyph height & curved spine warp** | `image_height_px = 4032`, line `box.height = 0.0028` (`11.3 px` tall), `angle_deg = 15.5`, tapped near top edge (`y = 0.02`). | `should_escalate = true`, `reasons = ["SEVERE_SKEW", "LOW_GLYPH_HEIGHT"]`; `crop_box.y` clamps cleanly to `0.0` without going negative. |

---

## 5. Recommended Planted-Fault Verification Checks (L1 Peer Check)

When implementing `OcrPageCleanup` in Swift or Kotlin, verify the test suite catches at least these 4 planted faults:
1. Flip the gutter midpoint check (`<=` to `>=` or remove `L3` line splitting) → **TC-01** must fail.
2. Remove the `oracle.containsWord(suffix)` guard on the compound-prefix rule → **TC-06** (`re-ceive` vs. `well-known`) must fail.
3. Strip `e.g.` or `Dr.` from the abbreviation exclusion set → **TC-08** must fail.
4. Remove `[0.0, 1.0]` clamping on `crop_box` padding → **TC-10** must fail.
