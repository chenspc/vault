# Gofrado `OcrPageCleanup` Pure-Logic Specification

**Status:** Draft for L3 review (rev 4 — adds Stage 2A intra-line gap splitting and Stage 2B asymmetric `PARTIAL_FACING_PAGE` selection)
**Scope:** Cross-platform deterministic text-cleanup, judging, and per-book calibration engine shared between Swift (`app`) and Kotlin (`android`).
**Zero-dependency guarantee:** No UI framework, no Vision/ML Kit imports, no network calls, and no system locale dependencies inside `OcrPageCleanup` or `BookLayoutCalibrator`. Platform adapters convert native OCR outputs into `OcrPageInput` and inject a deterministic `DictionaryOracle`.

---

## 1. Normalized Data Contracts

All bounding boxes use **top-left origin normalized coordinates** in `[0.0, 1.0]` (`x`, `y`, `width`, `height`), with `+x` pointing right and `+y` pointing down. Platform adapters (specifically Apple Vision's bottom-left origin) MUST flip `y = 1.0 - (originY + height)` before constructing `OcrPageInput`.

### Input Contract (`OcrPageInput`)

```json
{
  "image_width_px": 3024,
  "image_height_px": 4032,
  "tap_point": { "x": 0.24, "y": 0.42 },
  "book_context": {
    "title": "The Art of Memory",
    "author": "Frances A. Yates",
    "chapter_title": null
  },
  "layout_profile": null,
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

- `tap_point`: Optional normalized point. Activates page-side locking and tap-to-sentence extraction.
- `book_context`: Optional active-book metadata (`title`, `author`, `chapter_title`, each nullable). Defaults to `null`.
- `layout_profile`: Optional per-book `BookLayoutProfile` (defined in Section 3). Defaults to `null` (built-in global defaults).
- `angle_deg`: Line baseline slope in degrees in top-left `+y`-down coordinates (positive = clockwise downward to the right).
- `raw_text`: Optional string populated on Apple Vision when a second pass with `usesLanguageCorrection = false` runs on the tapped word crop; `null` otherwise.
- `confidence`: Optional float in `[0.0, 1.0]` (`null` if unavailable).
- `alternatives`: Ordered candidate strings from highest to lowest rank.

### Injected Oracle (`DictionaryOracle`)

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
  "is_full_page": true,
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
    "mode": "NONE",
    "risk_score": 0.0,
    "reasons": [],
    "crop_box": null
  }
}
```

- `active_region`: `"FULL"` | `"LEFT"` | `"RIGHT"` | `"CENTER"`.
- `dropped_lines[].reason`: `"OTHER_PAGE"` | `"PARTIAL_FACING_PAGE"` | `"EDGE_BLEED"` | `"SIDE_MARGIN"` | `"SPLIT_BASELINE_HEADER"` | `"SPLIT_BASELINE_FOOTER"` | `"PAGE_NUMBER"` | `"BOOK_METADATA_HEADER"` | `"BOOK_METADATA_FOOTER"` | `"RUNNING_HEADER"` | `"RUNNING_FOOTER"` | `"FOOTNOTE_EXCLUDED"`.
- `escalation.mode`: `"NONE"` | `"FAST_VLM_CROP"` | `"FAST_VLM_FULL_PAGE"` | `"FRONTIER_VLM"`.
- `escalation.reasons[]`: `"LOW_WORD_CONFIDENCE"` | `"LOW_SENTENCE_CONFIDENCE"` | `"CORRECTION_MISMATCH"` | `"CANDIDATE_DISAGREEMENT"` | `"SEVERE_SKEW"` | `"LOW_GLYPH_HEIGHT"` | `"NON_PROSE_DENSITY"` | `"OPTICAL_HARD_BOOK"` | `"INLINE_NOISE_SPLICE"` | `"HIGH_OOV_RATE"` | `"BOUNDARY_INCOHERENCE"` | `"MARGINAL_CONFIDENCE"` | `"HEADWORD_UNVERIFIED"`.

---

## 2. Deterministic Processing Stages (`OcrPageCleanup`)

Execute Stages 1A through 6 in strict order. Normalize every input word string to **Unicode NFC** and trim whitespace before Stage 1A. Drop empty lines (`words.isEmpty()`). Retain each line's original `box` alongside its virtual deskewed working box for Stage 6 cropping.

Resolve `EffectiveThresholds` from `layout_profile?.overrides` before Stage 2:
- `header_gap_ratio` = override ?? `1.8`
- `footer_gap_ratio` = override ?? `1.8`
- `footnote_height_ratio` = override ?? `0.82`
- `footnote_gap_ratio` = override ?? `1.4`
- `side_margin_zones` = override ?? `[]`
- `learned_margin_patterns` = override ?? `[]`

### Stage 1A: Baseline Metrics
1. If `lines.isEmpty()`, return empty `body_lines`, `is_full_page = false`, `selection = null`, and `escalation = { should_escalate: false, mode: "NONE", risk_score: 0.0, reasons: [], crop_box: null }`.
2. Compute `median_angle_deg` = median of `line.angle_deg` across all non-empty lines (average the two middle values for even counts).

### Stage 1B: Pre-Sort Coordinate Deskewing
1. **Deadband:** If `abs(median_angle_deg) < 2.0`, copy original boxes and `tap_point` directly into working coordinates.
2. **Pixel-space counter-clockwise rotation (when `abs(median_angle_deg) >= 2.0`):**
   - Let `W = Double(image_width_px)`, `H = Double(image_height_px)`, `cx = W / 2.0`, `cy = H / 2.0`, `alpha = median_angle_deg * PI / 180.0`.
   - Define `deskewPoint(nx, ny)`:
     - `px = nx * W - cx`, `py = ny * H - cy`
     - `rx = px * cos(alpha) + py * sin(alpha) + cx`
     - `ry = -px * sin(alpha) + py * cos(alpha) + cy`
     - Return `(rx / W, ry / H)`.
   - Transform each word center `(x + width / 2.0, y + height / 2.0)` to `(dx, dy)` and set working box `{ x: dx - width / 2.0, y: dy - height / 2.0, width, height }`.
   - Recompute each line's working `box` as the tight union of its deskewed word boxes.
   - If `tap_point != null`, transform `tap_point` into `working_tap`.
3. Compute `h_med` = median working `line.box.height` and `w_med` = median working `line.box.width`.
4. Stages 2–5 operate strictly on working (deskewed) coordinates and `working_tap`.

### Stage 2: Intra-Line Gap Splitting, Gutter Detection & Dominant-Column Lock

#### Stage 2A: Intra-Line Gap Splitting
Breaks OCR lines that erroneously glue facing-page words onto the main page across a spine gap before histogram projection.

1. Define `split_gap = max(3.5 * h_med, 0.05)`.
2. For each non-empty line, sort its words by working `box.x` ascending (tie-break by `id` ascending).
3. Scan consecutive word pairs `(w[k], w[k+1])`. Start a new segment whenever horizontal gap `w[k+1].box.x - (w[k].box.x + w[k].box.width) >= split_gap`.
4. If a line splits into `S >= 2` segments:
   - Assign deterministic IDs: `{line.id}_L` and `{line.id}_R` when `S == 2`; `{line.id}_S1` .. `{line.id}_S{S}` when `S >= 3`.
   - Recompute each segment's working `box` and original (undeskewed) `box` as the tight bounding union of its member words; inherit `angle_deg` and mean word `confidence`.
5. Recompute `w_med` = median working `line.box.width` across the post-split line list.

#### Stage 2B: Symmetric Spread vs. Asymmetric Partial Facing-Page Filter
1. Project every word in all post-split lines onto `bins[0..99]`:
   - `start = clamp(floor(w.box.x * 100), 0, 99)`
   - `end = clamp(floor((w.box.x + w.box.width) * 100), 0, 99)`
   - Increment `bins[i]` for `i` in `start..end`.
2. **Symmetric Two-Page Spread check (center band `35..65`):**
   - Find the longest contiguous empty run (`bins[i] == 0`) inside `35..65`.
   - If run width `>= 3` bins AND at least `25%` of total words have box center strictly left of `gutter_x` AND at least `25%` strictly right of `gutter_x`:
     - Set `gutter_x = (runStart + runEnd + 1) / 200.0`.
     - Split any remaining line spanning `gutter_x` into `{line.id}_L` and `{line.id}_R` by word center `x + width / 2.0`.
     - If `working_tap != null`, set `active_region = "LEFT"` if `working_tap.x < gutter_x` else `"RIGHT"`, dropping opposite-side lines as `OTHER_PAGE`.
     - Else set `active_region = "FULL"` and process `LEFT` then `RIGHT`.
     - Skip Step 3 and proceed to Step 4.
3. **Asymmetric Facing-Page Bleed check (when Step 2 did not fire):**
   - Find all maximal contiguous empty runs (`bins[i] == 0`) of width `>= 3` bins whose midpoint `v_x = (runStart + runEnd + 1) / 200.0` falls in `[0.10, 0.90]`.
   - If at least one such valley exists:
     - Split any line still straddling a valley `v_x` into `{line.id}_L` and `{line.id}_R` by word center.
     - Partition lines into horizontal clusters separated by those valley midpoints (by line working center `x + width / 2.0`).
     - Form `candidate_clusters` = clusters with `word_count >= 3` AND `cluster_width >= 0.05` (smaller slivers remain untouched for Stage 3 `EDGE_BLEED`).
     - If `candidate_clusters.size >= 2`:
       - Score each candidate cluster `C`:
         - `center_x = (C.minX + C.maxX) / 2.0`
         - `center_weight = max(0.25, 1.0 - abs(center_x - 0.50))`
         - `score(C) = Double(C.word_count) * C.cluster_width * center_weight`
       - Pick `dominant` = highest `score(C)` (tie-break: `abs(center_x - 0.50)` asc, then `C.minX` asc).
       - Mark any other candidate cluster `C` as `PARTIAL_FACING_PAGE` if ALL hold:
         - Outer flank contact: `(C.maxX <= dominant.minX && C.minX <= 0.06)` OR `(C.minX >= dominant.maxX && C.maxX >= 0.94)`.
         - Clearly partial: `C.word_count < 0.50 * dominant.word_count` OR `C.cluster_width < 0.50 * dominant.cluster_width`.
       - **Selection & drop rule (when at least one `PARTIAL_FACING_PAGE` exists):**
         - If `working_tap != null` and `working_tap` lands inside a `PARTIAL_FACING_PAGE` cluster `C_tap`, lock onto `C_tap` (`active_region = "LEFT"` if left of `dominant` else `"RIGHT"`, `gutter_x` = valley between `C_tap` and `dominant`) and drop all other clusters as `OTHER_PAGE`.
         - Else lock onto `dominant`, drop all lines in every `PARTIAL_FACING_PAGE` cluster (sorted by working `box.y`, `box.x`, `id`) with reason `"PARTIAL_FACING_PAGE"`, and set:
           - Left bleed only dropped → `active_region = "RIGHT"`, `gutter_x` = valley separating left bleed and `dominant`.
           - Right bleed only dropped → `active_region = "LEFT"`, `gutter_x` = valley separating `dominant` and right bleed.
           - Both left and right bleeds dropped → `active_region = "CENTER"`, `gutter_x = null`.
4. **Freeze `page_bounds` & full-page flag:**
   - Compute `minX`, `maxX`, `minY`, `maxY`, `pageHeight = maxY - minY`, `col_left` (median working `box.x`), `col_right` (median working `box.x + box.width`), and `col_width = max(col_right - col_left, 0.001)` across surviving lines in `active_region`. Never recompute `page_bounds` during Stage 3.
   - Set `is_full_page = (surviving_lines.size >= 12 && pageHeight >= 0.55)`.

### Stage 3: Edge Bleed, Learned Margins, Headers/Footers & Footnotes
Classify surviving lines in `active_region` in this exact precedence order (skip already-dropped lines):

1. **`EDGE_BLEED`:** Drop if `line.box.width < 0.25 * w_med` AND (`line.box.x <= 0.03` OR `line.box.x + line.box.width >= 0.97`) AND misaligned (`abs(line.box.x - col_left) > 0.06` on left edge OR `abs((line.box.x + line.box.width) - col_right) > 0.06` on right edge).
2. **`SIDE_MARGIN` (profile-driven, full-page only):** When `is_full_page == true` and `side_margin_zones` is non-empty, drop a line if its entire working X-span `[line.box.x, line.box.x + line.box.width]` falls inside any learned zone `[zone.x_min, zone.x_max]` AND `working_tap` does NOT land inside that line.
3. **`SPLIT_BASELINE_HEADER` / `SPLIT_BASELINE_FOOTER`:**
   - Form `top_group` (`yCenter <= page_bounds.minY + 1.5 * h_med`) and `bottom_group` (`yCenter >= page_bounds.maxY - 1.5 * h_med`), excluding lines in both when `pageHeight <= 3.0 * h_med`.
   - Sort words in each group by working `box.x` ascending. Drop all lines in the group if total word count is in `2..10`, at least one adjacent word gap `>= 0.25 * col_width`, and the rightmost word does not end with `,` or `;`.
4. **`PAGE_NUMBER`:** Drop if `yCenter` is in top `12%` or bottom `12%` of `page_bounds` AND full trimmed text matches `^(\d{1,4}|[ivxlcdmIVXLCDM]{1,7})$`.
5. **`BOOK_METADATA_HEADER` / `BOOK_METADATA_FOOTER`:** Active when `book_context != null` OR `learned_margin_patterns` is non-empty.
   - Inspect only lines in the frozen top-most band (`yCenter <= page_bounds.minY + 1.5 * h_med`) or bottom-most band (`yCenter >= page_bounds.maxY - 1.5 * h_med`).
   - **Learned exact/fuzzy pattern match:** Strip pure page numbers and normalize line text to uppercase alphanumeric + single spaces. Drop if normalized line matches any entry in `learned_margin_patterns` with `charSim >= 0.85` (defined in Section 5.2).
   - **Book-context token overlap (when `book_context != null`):** Skip if `> 12` words or ends with prose punctuation (`.`, `?`, `!`, `,`, `;`) unless matching `chapter_title` directly. Tokenize (lowercase, strip separators `— – - | / ·`, strip pure page numbers and stopwords `{"the", "a", "an", "of", "and", "in", "on", "to", "for", "by", "at", "from", "with"}`, keep length `>= 2`). Drop if `>= 1` significant token and `(tokens in ref_tokens) / total_tokens >= 0.75`, OR `<= 8` words matching `^(chapter|part|section|book)\s+(\d+|[ivxlcdm]+|one|two|three|four|five|six|seven|eight|nine|ten)\b`.
6. **`RUNNING_HEADER` / `RUNNING_FOOTER`:** Inspect lines in top `10%` (using `header_gap_ratio`) or bottom `10%` (using `footer_gap_ratio`) of `page_bounds`. Drop if vertical gap to nearest interior surviving line `>= gap_ratio * h_med` AND (ALL CAPS with `>= 2` letters OR `line.box.height < 0.85 * h_med` OR `line.box.width < 0.65 * w_med` without terminal sentence punctuation).
7. **`FOOTNOTE_ZONE` (soft filter):** Mark `is_footnote = true` if `line.box.y >= page_bounds.minY + 0.75 * pageHeight` AND `line.box.height < footnote_height_ratio * h_med` AND (vertical gap from lowest normal-height body line `>= footnote_gap_ratio * h_med` OR starts with numeric/asterisk marker like `1 ` or `* `). If `working_tap` lands inside an `is_footnote` line, switch active pool to footnote lines (`dropped_lines` excludes bypassed body); otherwise drop footnote lines as `FOOTNOTE_EXCLUDED`.

### Stage 4: Reading-Order Sort & Safe De-hyphenation
1. **Column-aware sort:** If `layout_profile?.overrides?.columns == 2` and `is_full_page == true`, split surviving lines across the internal body X-valley (`col_split_x`) and order all left-column lines (`box.y` asc, `box.x` asc, `id` asc) followed by all right-column lines; otherwise sort all surviving lines by `box.y` asc, `box.x` asc, `id` asc. Sort words within each line by `box.x` asc, `id` asc.
2. **Paragraph breaks:** Start a new paragraph between `L[i]` and `L[i+1]` if `(L[i+1].box.y - (L[i].box.y + L[i].box.height)) > 0.85 * h_med`, OR (`L[i+1].box.x - col_left > 1.2 * h_med` AND `L[i]` ended with `.`, `?`, `!`, `”`, `"`).
3. **Safe de-hyphenation (same paragraph):**
   - Soft hyphen (`\u00AD`): strip and join unconditionally.
   - Em-dash / En-dash (`—`, `–`, `--`): keep intact; never merge.
   - Single trailing ASCII `-` (`>= 2` alphabetic chars before `-`, next word starts with letter):
     1. Uppercase next letter (`mid-` + `Victorian`) → **KEEP hyphen**.
     2. Compound prefix (`self`, `well`, `co`, `ex`, `anti`, `non`, `pre`, `post`, `multi`, `half`, `all`, `cross`, `mid`, `re`, `sub`, `counter`, `over`, `under`) → **KEEP hyphen** UNLESS `oracle.containsWord(joined.lowercase()) && !oracle.containsWord(suffix.lowercase())`.
     3. Dictionary check: if `oracle.containsWord(joined.lowercase())` → **JOIN**; else if `oracle.containsWord(prefix.lowercase()) && oracle.containsWord(suffix.lowercase())` → **KEEP hyphen**; else if `!oracle.containsWord(prefix.lowercase())` → **JOIN** and set `needs_headword_verify = true`; else **KEEP hyphen**.
   - Retain all original `source_word_ids` (`[last.id, next.id]`).

### Stage 5: Tap-to-Sentence Extraction
1. Locate word containing `working_tap`, else nearest working box within `1.5 * h_med` Euclidean radius (else `selection = null`).
2. Expand backward/forward within enclosing paragraph to terminal `.`, `?`, `!` (ignoring trailing `"`, `”`, `’`, `)`, `]`), excluding non-terminal abbreviations `{"mr.", "mrs.", "ms.", "dr.", "prof.", "st.", "jr.", "sr.", "vs.", "etc.", "e.g.", "i.e.", "cf.", "fig.", "ch.", "p.", "pp.", "vol.", "no."}` and single initials `^[A-Z]\.$`.
3. Strip leading/trailing non-word punctuation from `target_word`, preserving internal hyphens and apostrophes.

---

## 3. `BookLayoutProfile` Override Schema

Derived local state stored outside canonical `files/records/` (e.g., `files/derived/layout-profiles/{book_id}.json`), excluded from `entries.gofrado` sync/exports, and safely deletable at any time.

```json
{
  "schema_version": 1,
  "book_id": "bk_archival_notes",
  "calibrated_full_pages": 2,
  "overrides": {
    "header_gap_ratio": 1.035,
    "footer_gap_ratio": null,
    "footnote_height_ratio": null,
    "footnote_gap_ratio": null,
    "body_x_band": [0.10, 0.90],
    "side_margin_zones": [],
    "columns": 1,
    "learned_margin_patterns": ["ARCHIVAL NOTES"]
  },
  "mean_local_cer": 0.014,
  "optical_hard": false,
  "recent_post_cal_escalations": [false],
  "observations": [
    {
      "is_full_page": true,
      "header_gap_ratio": 1.15,
      "footer_gap_ratio": null,
      "footnote_height_ratio": null,
      "footnote_gap_ratio": null,
      "body_x_band": [0.12, 0.88],
      "side_margin_zones": [],
      "columns": 1,
      "margin_strings": ["ARCHIVAL NOTES"],
      "page_cer": 0.014
    }
  ]
}
```

### Valid Override Bounds (Clamped on Write)
| Field | Default (`null`) | Clamp Range | Applied When |
|---|---|---|---|
| `header_gap_ratio` | `1.8` | `[0.85, 2.50]` | Always |
| `footer_gap_ratio` | `1.8` | `[0.85, 2.50]` | Always |
| `footnote_height_ratio` | `0.82` | `[0.65, 0.90]` | Always |
| `footnote_gap_ratio` | `1.4` | `[0.90, 2.20]` | Always |
| `body_x_band` | `null` | `[0.0, 1.0]` | `is_full_page == true` |
| `side_margin_zones` | `[]` (max 2) | `[0.0, 1.0]` | `is_full_page == true` |
| `columns` | `1` | `1` or `2` | `is_full_page == true` |
| `learned_margin_patterns` | `[]` (max 16) | len `>= 3` | Always (frozen top/bottom bands) |

---

## 4. Stage 6: Deterministic Local Judge Scoring & Routing

Evaluate against the selected sentence (or all surviving body lines when `tap_point == null`).

### 4.1 Hard Triggers (Immediate Escalation — Any 1 Sets `should_escalate = true`, `risk_score = 1.0`)
| Reason Code | Exact Condition | Category |
|---|---|---|
| `LOW_WORD_CONFIDENCE` | Tapped word `confidence != null && confidence < 0.78` | Optical |
| `LOW_SENTENCE_CONFIDENCE` | Mean non-null word confidence in selection `< 0.85` | Optical |
| `CORRECTION_MISMATCH` | Tapped word `raw_text != null` and normalized lowercase `raw_text != text` | Optical |
| `CANDIDATE_DISAGREEMENT` | Tapped word `alternatives.size >= 2`, normalized `alternatives[0] != alternatives[1]`, and `(confidence == null || confidence < 0.90)` | Optical |
| `SEVERE_SKEW` | Any line in selection has `abs(angle_deg) > 12.0` | Optical |
| `LOW_GLYPH_HEIGHT` | Median `working_box.height * image_height_px` across selection lines `< 14.0` | Optical |
| `OPTICAL_HARD_BOOK` | `layout_profile?.optical_hard == true` AND `(tapped_word.confidence == null || tapped_word.confidence < 0.92)` | Optical |
| `NON_PROSE_DENSITY` | `>= 8` surviving lines in region AND `>= 60%` of lines have `<= 2` words and width `< 0.28 * pageWidth` | Layout |
| `INLINE_NOISE_SPLICE` | Inside any single sentence: (a) `>= 2` consecutive ALL-CAPS tokens (each `>= 2` letters, excluding Roman numerals/abbreviations) flanked on BOTH left and right by lowercase-containing tokens, **OR** (b) a standalone 1–3 digit token (`^\d{1,3}$`) immediately adjacent to an ALL-CAPS token (`>= 2` letters) inside a mixed-case sentence | Layout |

### 4.2 Soft Risk Signals (Additive — Escalates When `min(1.0, sum) >= 0.50`)
Evaluate all four signals; add each firing signal's weight to `soft_score` and append its reason code ONLY if it contributes to an escalation (i.e., `soft_score >= 0.50` OR a hard trigger already fired):

1. **`HIGH_OOV_RATE`** (`+0.55` if `oov_count >= 2 && oov_rate > 0.18`; `+0.30` if `oov_count >= 2 && oov_rate > 0.12`):
   - Eligible tokens in selection: strip outer punctuation; skip pure digits (`^\d+$`), Roman numerals, built-in abbreviations, and non-sentence-initial capitalized proper nouns (`^[A-Z][a-z]+$`).
   - A hyphenated token is **in-vocabulary** if `oracle.containsWord(full.lowercase())` OR every non-empty hyphen part satisfies `oracle.containsWord(part.lowercase())`.
   - `oov_rate = Double(oov_count) / Double(max(eligible_count, 1))`.
2. **`BOUNDARY_INCOHERENCE`** (`+0.50`):
   - Active only when enclosing paragraph has `>= 4` surviving lines.
   - Fires if `>= 40%` of non-final lines in that paragraph have `working_box.width < 0.55 * col_width` AND do not end with terminal punctuation (`.`, `?`, `!`, `:`, `”`, `"`).
3. **`MARGINAL_CONFIDENCE`** (`+0.25`):
   - Mean non-null word confidence in selection lies in `[0.85, 0.90)`.
4. **`HEADWORD_UNVERIFIED`** (`+0.25`):
   - `selection?.needs_headword_verify == true` (cannot escalate alone since `0.25 < 0.50`; escalates only when paired with another signal).

Compute final `risk_score = if (hard_reasons.isNotEmpty()) 1.0 else min(1.0, soft_score)`.
`should_escalate = hard_reasons.isNotEmpty() || soft_score >= 0.50`.

### 4.3 Escalation Routing (`escalation.mode`) & Crop Box
1. If `!should_escalate` → `mode = "NONE"`, `crop_box = null`.
2. Else if any **Layout** reason fired (`INLINE_NOISE_SPLICE`, `BOUNDARY_INCOHERENCE`, `NON_PROSE_DENSITY`) AND `is_full_page == true` AND `(layout_profile == null || layout_profile.calibrated_full_pages < 3)`:
   - Set `mode = "FAST_VLM_FULL_PAGE"`, `crop_box = null` (sends full page once to repair prose AND calibrate the book profile).
3. Else:
   - Set `mode = "FAST_VLM_CROP"`, and compute `crop_box` as the union of **original (undeskewed)** `line.box` rectangles contributing to `selection` (or `active_region` if `selection == null`), padded vertically by `2.0 * h_med` and horizontally by `0.04`, clamped strictly to `[0.0, 1.0]`.
4. `FRONTIER_VLM` is never chosen automatically by Stage 6; callers escalate to `FRONTIER_VLM` only on explicit user action or when `FAST_VLM` returns `contains_figure == true`.

---

## 5. Cloud-to-Local Box Alignment & Profile Calibration (`BookLayoutCalibrator`)

Runs purely on-device after any `FAST_VLM_FULL_PAGE` (or full-page `FRONTIER_VLM`) response returns.

### 5.1 Cloud Extraction Contract (`CloudPageExtraction`)
The cloud VLM returns clean text buckets only—never coordinates or threshold guesses:

```json
{
  "body_paragraphs": ["Paragraph one...", "Paragraph two..."],
  "headers": ["ARCHIVAL NOTES"],
  "footers": ["142"],
  "footnotes": [],
  "side_margins": [],
  "contains_figure": false
}
```

### 5.2 Deterministic Text Similarity & Box Alignment
Operate on the Stage 1B deskewed lines inside `active_region` (ignoring lines already dropped as `OTHER_PAGE`, `PARTIAL_FACING_PAGE`, or `EDGE_BLEED`).

1. **Normalization (`normText`):** Unicode NFC → lowercase → replace non-alphanumeric chars (except internal `'` and `-`) with spaces → collapse whitespace → trim.
2. **Character similarity (`charSim(a, b)`):**
   - If `a.isEmpty() && b.isEmpty()` return `1.0`.
   - Return `1.0 - Double(levenshtein(a, b)) / Double(max(a.length, b.length))` (standard unit-cost edit distance on Unicode scalar values / code points).
3. **Body window matcher (`bestBodyMatch(lineText, bodyTokens)`):**
   - Tokenize `normText(body_paragraphs.joinToString(" "))` into `B[0..M-1]` and `normText(lineText)` into `L[0..k-1]` (`k >= 1`).
   - Slide every contiguous window `B[s..e]` of length `w` in `max(1, k - 1)..min(M, k + 2)` and compute `score = charSim(L.join(" "), B[s..e].join(" "))`.
   - Return `(bestScore, bestWindowStr)` (ties broken by earliest start index `s`, then length closest to `k`).
4. **Short-bucket matcher:** For each bucket `headers`, `footers`, `footnotes`, `side_margins`, take the maximum `charSim(normText(line), normText(entry))` across all entries in that bucket.
5. **Line classification (deterministic priority):**
   - Pick the highest-scoring bucket among `BODY`, `DROPPED_HEADER`, `DROPPED_FOOTER`, `FOOTNOTE`, `SIDE_MARGIN` (tie-break order: `BODY` > `DROPPED_HEADER` > `DROPPED_FOOTER` > `FOOTNOTE` > `SIDE_MARGIN`):
     - `BODY` if `bodyScore >= 0.78` (line CER = `1.0 - bodyScore`).
     - `DROPPED_HEADER` if `headerScore >= 0.72` and highest.
     - `DROPPED_FOOTER` if `footerScore >= 0.72` and highest.
     - `FOOTNOTE` if `footnoteScore >= 0.72` and highest.
     - `SIDE_MARGIN` if `sideMarginScore >= 0.72` and highest.
     - `BODY_GLYPH_ERROR` if no bucket hit threshold above AND `bodyScore >= 0.45` (contributes `1.0 - bodyScore` to CER and counts geometrically as body).
     - `UNMATCHED` otherwise (excluded from geometry measurements).

### 5.3 Single-Page Observation Extraction
Let `bodyLines` = all `BODY` + `BODY_GLYPH_ERROR` lines.
1. **Optical CER (`page_cer`):** If sum of `bestWindowStr.length` across `bodyLines >= 40`, set `page_cer = sum(levenshtein) / Double(sum(bestWindowStr.length))`; else `null`.
2. **Spatial geometry (only when `is_full_page == true` AND `bodyLines.size >= 6`):**
   - `h_body` = median working height of `bodyLines`.
   - `bodyMinY = min(b.box.y)`, `bodyMaxY = max(b.box.y + b.box.height)`.
   - `header_gap_ratio`: if any `DROPPED_HEADER` line satisfies `h.box.y + h.box.height <= bodyMinY`, set `(bodyMinY - max(h.box.y + h.box.height)) / h_body` (must be `>= 0.0`); else `null`.
   - `footer_gap_ratio`: if any `DROPPED_FOOTER` line satisfies `f.box.y >= bodyMaxY`, set `(min(f.box.y) - bodyMaxY) / h_body` (must be `>= 0.0`); else `null`.
   - `footnote_height_ratio` & `footnote_gap_ratio`: if `FOOTNOTE` lines exist strictly below `bodyMaxY`, set `median(fn.box.height) / h_body` and `(min(fn.box.y) - bodyMaxY) / h_body`.
   - `body_x_band`: `[nearestRankPercentile(bodyXs, 10), nearestRankPercentile(bodyRightXs, 90)]` where `nearestRankPercentile(sorted, p)` uses index `clamp(ceil(p / 100.0 * n) - 1, 0, n - 1)`.
   - `side_margin_zones`: cluster `SIDE_MARGIN` lines strictly left of `body_x_band[0]` into `LEFT` zone `[minX - 0.01, maxX + 0.01]` and strictly right of `body_x_band[1]` into `RIGHT` zone `[minX - 0.01, maxX + 0.01]` (clamped to `[0.0, 1.0]`).
   - `columns`: run the Stage 2 100-bin X-projection strictly on `bodyLines` words; `2` if a center valley `>= 3` bins wide splits `>= 25%` of body words on each side, else `1`.
   - `margin_strings`: for each `DROPPED_HEADER` / `DROPPED_FOOTER` line, strip pure page numbers, uppercase, collapse spaces, and keep strings of length `>= 3`.

### 5.4 Consensus Profile Update & Auto-Reset Rules
1. Append the new `CalibrationObservation` to `profile.observations` (retain at most the last `5`).
2. Set `profile.calibrated_full_pages = count(obs where obs.is_full_page == true)`.
3. **Commit spatial overrides ONLY once consensus (`>= 2` non-null values in `observations`) exists:**
   - `header_gap_ratio = clamp(median(nonNullHeaderGaps) * 0.90, 0.85, 2.50)`
   - `footer_gap_ratio = clamp(median(nonNullFooterGaps) * 0.90, 0.85, 2.50)`
   - `footnote_height_ratio = clamp(median(nonNullFnHeights) + 0.04, 0.65, 0.90)`
   - `footnote_gap_ratio = clamp(median(nonNullFnGaps) * 0.90, 0.90, 2.20)`
   - `body_x_band = [clamp(min(obs_x0) - 0.02, 0.0, 1.0), clamp(max(obs_x1) + 0.02, 0.0, 1.0)]`
   - `side_margin_zones`: keep a `LEFT` or `RIGHT` zone only if present in `>= 2` observations (taking outer union bounds).
   - `columns = 2` if `>= 2` of the last 3 full-page observations reported `columns == 2`; else `1`.
   - `learned_margin_patterns`: include any string appearing in `>= 2` observations (or `>= 1` if it shares `>= 1` significant token with `book_context`), capped at 16 most-recent entries.
   - `mean_local_cer`: mean of non-null `page_cer` across `observations`; `optical_hard = (count(nonNullCer) >= 2 && mean_local_cer > 0.08)`.
4. **Post-calibration regression auto-reset (`recordRunOutcome`):**
   - When `profile.calibrated_full_pages >= 2`, define `is_layout_or_oov_regression = escalation.should_escalate && reasons.any { it !in {"OPTICAL_HARD_BOOK", "LOW_GLYPH_HEIGHT", "SEVERE_SKEW"} }`.
   - Append `is_layout_or_oov_regression` to `recent_post_cal_escalations` (max length 5).
   - If the last **2 consecutive** entries are `true`, reset `overrides` to all defaults (`null` / `[]` / `1`), set `calibrated_full_pages = 0`, clear `observations = []`, and clear `recent_post_cal_escalations = []` so the book re-calibrates cleanly.

---

## 6. Cross-Platform Parity Rules (Swift vs. Kotlin)

1. **Floating-point determinism:** Use IEEE-754 `Double` (`Float64`) everywhere—including `sin`/`cos` deskewing, OOV ratios, Levenshtein `charSim`, and medians.
2. **Unicode code-point edit distance:** Compute Levenshtein distance over **Unicode scalar values** (`String.unicodeScalars` in Swift; `String.codePoints().toArray()` in Kotlin), NOT UTF-16 code units or grapheme clusters.
3. **Nearest-rank percentile & median:** For even-length medians average indices `(n/2 - 1)` and `n/2`; for percentiles use `clamp(ceil(p / 100.0 * n) - 1, 0, n - 1)`.
4. **Sort stability:** Always tie-break by `working_box.y`, then `working_box.x`, then `id` lexicographically.
5. **Backward-compatible fixture runner:** `TC-01`–`TC-12` assert core fields (`active_region`, `gutter_x`, `body_lines`, `dropped_lines`, `selection`, `escalation.should_escalate`, `escalation.reasons`, `escalation.crop_box`); `TC-13`–`TC-15` additionally assert `is_full_page`, `escalation.mode`, `escalation.risk_score`, and `BookLayoutCalibrator` outputs.

---

## 7. Fifteen Unit Test Cases (`TC-01` through `TC-15`)

| ID | Scenario | Key Fixture Setup | Expected Behavior & Assertions |
|---|---|---|---|
| **TC-01** | Open 2-page spread with spine gutter | Spanning line `L3`; tap on left. | Gutter at `0.50`; `L3_L`/`L3_R` split; right dropped as `OTHER_PAGE`. |
| **TC-02** | Edge-clipped facing-page bleed | Two 2-char edge fragments + indented line. | Fragments dropped as `EDGE_BLEED`; indented paragraph kept. |
| **TC-03** | Running header, Roman numeral footer & inline year | `"THE ART OF MEMORY"`, `"xiv"`, `"In 1984..."`. | Header/footer dropped; `"1984"` kept without triggering `INLINE_NOISE_SPLICE`. |
| **TC-04a/b** | Footnote isolation vs. direct footnote tap | Smaller bottom footnote (`h = 0.014`). | `04a` excludes footnotes; `04b` selects footnote pool. |
| **TC-05** | Wrapped dictionary word de-hyphenation | `"compre-"` + `"hension,"`. | Joined `"comprehension"`, `needs_headword_verify = false`. |
| **TC-06** | True compounds & capitalized suffix preserved | `"well-known"`, `"long-term"`, `"mid-Victorian"`, `"re-ceive"`. | First three keep hyphens; `"receive"` joins. |
| **TC-07** | Rare vocabulary split absent from dictionary | `"perspi-"` + `"cacious"` (`oov_count = 1`). | Joins with `needs_headword_verify = true`; `risk_score = 0.25`, `should_escalate = false`. |
| **TC-08** | Soft hyphen, em-dash & abbreviations | `"co\u00ADoperate"`, `"hesitated—"`, `"Dr. Smith read e.g. two books."`. | Soft hyphen stripped; em-dash preserved; abbreviations do not split sentence. |
| **TC-09** | Apple Vision language-correction mismatch | `text = "insufficient"`, `raw_text = "insouciant"`. | `should_escalate = true`, `mode = "FAST_VLM_CROP"`, `["CORRECTION_MISMATCH"]`. |
| **TC-10** | Smart-glasses low glyph height & skew clamp | `11.3 px` height, `angle_deg = 15.5`, near top edge. | `should_escalate = true`, `mode = "FAST_VLM_CROP"`, raw `crop_box.y = 0.0`. |
| **TC-11** | Tilted capture (`+8.0°`) split-baseline header | `H1a` (`"142"`) + `H1b` (`"Chapter Four"`) tilted below `L1`. | Stage 1B deskews `-8.0°`; both dropped as `SPLIT_BASELINE_HEADER`. |
| **TC-12** | Tight crop active-book metadata header | Uniform spacing `"The Art of Memory — Yates"` above `L1`. | `H1` dropped (`BOOK_METADATA_HEADER`); `L1` preserved via frozen `page_bounds`. |
| **TC-13a/b** | Local Judge inline splice & OOV threshold | `13a`: uncalibrated full page with spliced `"thought 142 MEMORY continued"`; `13b`: 10-word sentence with 3 garbled OOV tokens (`oov_rate = 0.30`). | `13a`: `INLINE_NOISE_SPLICE`, `mode = "FAST_VLM_FULL_PAGE"`, `crop_box = null`; `13b`: `HIGH_OOV_RATE`, `risk_score = 0.55`, `mode = "FAST_VLM_CROP"`. |
| **TC-14** | 2-page cloud-to-local alignment & consensus calibration | Full-page book with tight header `"ARCHIVAL NOTES"` at `1.15 * h_med` gap (missed by `1.8` default). Feed Page 1 + Page 2 cloud extractions into `BookLayoutCalibrator`, then run Page 3 locally. | After Page 1: `overrides.header_gap_ratio = null` (consensus guard). After Page 2: `header_gap_ratio = 1.035`, `learned_margin_patterns = ["ARCHIVAL NOTES"]`. Page 3 drops header locally with `should_escalate = false`, `mode = "NONE"`. |
| **TC-15** | Close portrait capture with asymmetric facing-page bleed | Dominant right page (`x: 0.265..0.925`, 20 words) plus wide left-page bleed (`x: 0.005..0.185`, 8 words) with two spanning lines (`L2`, `L4`) glued across `0.080` spine gap. | Stage 2A splits `L2`→`L2_L`/`L2_R` and `L4`→`L4_L`/`L4_R`; Stage 2B detects valley at `0.225`, locks `active_region = "RIGHT"`, drops `B1`, `L2_L`, `B3`, `L4_L` as `PARTIAL_FACING_PAGE`; right-page sentence extracts cleanly with `should_escalate = false`. |

---

## 8. Recommended Planted-Fault Verification Checks (L1 Peer Check)

Verify the Swift and Kotlin test suites catch at least these 9 planted faults:
1. Remove `L3` gutter line splitting → **TC-01** must fail.
2. Remove the `oracle.containsWord(suffix)` guard on the compound-prefix rule → **TC-06** must fail.
3. Strip `e.g.` or `Dr.` from the abbreviation exclusion set → **TC-08** must fail.
4. Remove `[0.0, 1.0]` clamping on `crop_box` padding → **TC-10** must fail.
5. Flip the deskew rotation sign (`+alpha` instead of `-alpha`) → **TC-11** must fail.
6. Recompute `page_bounds` after dropping `H1` in Stage 3 → **TC-12** must fail.
7. Remove the `oov_count >= 2` guard on `HIGH_OOV_RATE` → **TC-07** must fail (false escalation on a single rare vocabulary word).
8. Lower the consensus threshold in `BookLayoutCalibrator` from `>= 2` full pages to `>= 1` → **TC-14** Page 1 assertion must fail.
9. Disable Stage 2A intra-line gap splitting or restrict Stage 2B valleys strictly to bins `35..65` → **TC-15** must fail.
