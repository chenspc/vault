# Duo: capture rate by book (23 November 2026)
#gofrado/duo

Written on 23 November 2026 by a Claude Opus 5.5 subagent working for the lead chat (Claude Fable 5.2), as the trial of that way of working. Read-only: a scratch copy of the knowledge base, and the book texts. The lead checked the counts of families captured in six books (all match), that 7,113 of the 8,546 occurrences carry the one timestamp of the May import, and the diagnostic script. The lead did not check the reading order taken from the Apple Books databases, or the model fits. Nothing in the vocabulary estimate has been changed. The scripts are in `_claude/exploration/duo-reports/2026-11-23-capture-rate-by-book/`.

## Capture rate by book: does it differ, and were older books captured less thoroughly?

Analysis of 23 Nov 2026, read-only, on a copy of `vocabulary.kb.sqlite` (snapshot of 22 Nov 09:22). Scripts in `scripts/`, intermediate data in `data.json`, `diag_*.json`, `common_reveal.json`, `fit_both.json`.

## Short answer

- Yes, the books differ, clearly (per-book model: likelihood-ratio 416 on 14 df; model-free 10k+ band rates: chi-square 39.9 on 11 df).
- "Older books were captured less thoroughly" is **not** supported. The two oldest books (Orbital, Tinker Tailor, Dec 2024) are the *most* thoroughly captured on every measure that controls for position. The least thorough are non-fiction: *The Tyranny of Merit*, *Dreyer's English*, and to a lesser degree *Being Mortal*, *Negotiating with the Dead*, *Flesh*; and also the most recent book, *Murder on the Orient Express*.
- The raw diagnostic asked for (step 3) rises steadily with reading order, but that is the position artefact: early books have many later books to reveal their misses. With a common reveal set the trend disappears.
- Most "misses" are common words (bands 1–5) that he certainly knew and captured later in another sense. The real-looking oversights are band 6+ words, mostly met once in the book.

## 1. Books, how far read, and reading order

Fifteen books have both a text in `books/extracted` and captures; matched and measured with the service's own `read_books`, `captured_sentences`, `captured_words` and `Families` (BookStore cache written to `work/trial/cache`). "Captured in book b" = families of the non-deleted lemmas of occurrences with that `book_title` (the estimate itself only uses "ever captured").

**What the KB records about order.** Almost nothing direct: every occurrence before 5 May 2026 has `captured_at` = 2026-05-04 18:46:43 (the backfill from `vocabulary_master.tsv`). The backfill's occurrence-id order is grouped by book (Flashlight, Flesh, Atomic Bomb, 1984, BNW, ... Emperor), but that is the order the books were *processed into Anki* (Flashlight was the first book put through the pipeline, per `chat-history-export.md`), not the reading order: it contradicts the dated evidence below (e.g. Orbital is 12th in it, read Dec 2024). `book_progress` has only 4 rows (Swann's Way, Bleak House, Oliver Twist May 2026; Orient Express Oct 2026). Post-May-2026 `captured_at` dates are real.

**What I used instead.** Copies (in `work/trial/aux`) of the Apple Books databases in the language folder: annotation (highlight) dates per book from `AEAnnotation…sqlite`, and finished dates from `BKLibrary…sqlite`; plus Started/Finished fields in `Orbital.md` and `Tinker_Tailor_Soldier_Spy.md`.

| # | Book (text?) | Date used | Evidence | Confidence |
|---|---|---|---|---|
| 1 | Orbital (T) | 2024-12-08 | 437 highlights 8–10 Dec 2024; .md dates | high |
| 2 | Tinker Tailor (T) | 2024-12-13 | 983 highlights 13–31 Dec 2024; .md dates | high |
| 3 | Two Cultures | 2025-01-15 | marked finished | medium |
| 4 | Tyranny of Merit (T) | 2025-01-21 | marked finished, no highlights | medium |
| 5 | Atomic Bomb (T) | 2025-03-17 | marked finished, no highlights | medium |
| 6 | David Copperfield | 2025-03-18 | 622 highlights 18 Mar–26 Apr 2025 | high |
| 7 | Bleak House | 2025-04-03 | last opened, 24% read; KB processed Apr–May 2026 | low |
| 8 | Negotiating with the Dead (T) | 2025-05-06 | 450 highlights 6–22 May 2025 (= On Writers and Writing) | high |
| 9 | Nineteen Eighty-Four (T) | 2025-05-26 | marked finished on the day it was added | low |
| 10 | Dreyer's English (T) | 2025-05-26 | marked finished, progress 99.6% | medium |
| 11 | Brave New World (T) | 2025-06-01 | marked finished on the day it was added | low |
| 12 | Handmaid's Tale (T) | 2025-06-01 | 486 highlights 1–6 Jun 2025 | high |
| 13 | Emperor of All Maladies (T) | 2025-06-12 | 1,538 highlights, 10th–90th pct 12–29 Jun 2025 | high |
| 14 | Do No Harm (T) | 2025-06-30 | 305 highlights 30 Jun–4 Jul 2025 | high |
| 15 | Being Mortal (T) | 2025-07-04 | 218 highlights 4 Jul–6 Aug 2025 | high |
| 16 | Flashlight (T) | ~2025-09 | 2025 novel, not in Apple Books; guess | low |
| 17 | Flesh (T) | ~2025-11 | 2025 novel; guess; order vs Flashlight unknown | low |
| 18–23 | Swann's Way, Oliver Twist, Midnight's Children, Orient Express (T), Dune, I, Robot | Apr 2026–Nov 2026 | KB `captured_at` / book_progress | medium–high |

Undated capture sources (News, NYT, Economist, WaPo, New Yorker, UNRESOLVED; ~110 occurrences) are left out of the order; 34 families captured only there are excluded from denominators.

## 2–3. Per-book counts and the model-free miss diagnostic (reading order)

Denominator = families met in b (part read) whose first capture (by the order above) is in b or a later source. Rate = share captured in b. Misses = the rest (met in b, not captured, captured later).

| # | Book | Words read (share) | Families met | Captured in b | (of which met in text) | Den | Captured | Misses | Rate | Later text books | Later sources |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Orbital | 43,126 (1.00) | 3,691 | 358 | 344 | 720 | 344 | 376 | 0.478 | 14 | 22 |
| 2 | Tinker Tailor | 118,640 (1.00) | 5,304 | 632 | 613 | 1,015 | 575 | 440 | 0.567 | 13 | 21 |
| 4 | Tyranny of Merit | 78,121 (0.80) | 3,513 | 86 | 82 | 362 | 76 | 286 | 0.210 | 12 | 19 |
| 5 | Atomic Bomb | 333,305 (0.89) | 7,408 | 701 | 660 | 1,115 | 552 | 563 | 0.495 | 11 | 18 |
| 8 | Negotiating w. the Dead | 54,675 (0.89) | 4,028 | 206 | 197 | 298 | 133 | 165 | 0.446 | 10 | 15 |
| 9 | Nineteen Eighty-Four | 105,031 (1.00) | 4,388 | 322 | 298 | 328 | 162 | 166 | 0.494 | 9 | 14 |
| 10 | Dreyer's English | 66,431 (0.96) | 4,593 | 271 | 243 | 345 | 170 | 175 | 0.493 | 8 | 13 |
| 11 | Brave New World | 65,266 (0.95) | 4,188 | 377 | 293 | 306 | 172 | 134 | 0.562 | 7 | 12 |
| 12 | Handmaid's Tale | 95,890 (1.00) | 4,718 | 381 | 370 | 301 | 183 | 118 | 0.608 | 6 | 11 |
| 13 | Emperor of All Maladies | 204,490 (1.00) | 6,966 | 762 | 752 | 541 | 421 | 120 | 0.778 | 5 | 10 |
| 14 | Do No Harm | 86,034 (1.00) | 3,725 | 202 | 191 | 163 | 113 | 50 | 0.693 | 4 | 9 |
| 15 | Being Mortal | 80,340 (0.93) | 4,004 | 158 | 155 | 119 | 73 | 46 | 0.613 | 3 | 8 |
| 16 | Flashlight | 162,072 (0.99) | 6,049 | 547 | 537 | 258 | 216 | 42 | 0.837 | 2 | 7 |
| 17 | Flesh | 78,707 (0.97) | 2,946 | 86 | 82 | 42 | 27 | 15 | 0.643 | 1 | 6 |
| 21 | Orient Express | 58,275 (0.96) | 2,742 | 93 | 91 | 47 | 46 | 1 | 0.979 | 0 | 2 |

Pooled 3,263 / 5,960 = 0.547. Captured families not found in the read text (e.g. BNW 84) come from mapping differences (phrases, variant forms) and are not in the rates.

**Position bias.** The last books have few or no later sources to reveal their misses (Orient Express: none after it among text books), so their rates are biased upwards; the first books have the most. The rise from 0.48 to 0.98 tracks position, not thoroughness. Re-running in the KB processing order (sensitivity, `diag_processing.json`) gives the same rising shape with a different set of books at the bottom (Flashlight 0.41, Flesh 0.19 when put first), confirming it is mostly positional.

**Fairer version: a common reveal set.** For every book read before it, take S = families captured from Flashlight onward (S1, 941 families) or in 2026 sources only (S2, 359). Rate = share of families met in b and captured in S that were also captured in b. Same "revealer" for every book.

| Book | S1 hit/den | rate | bands 10k+ hit/den | S2 rate (hit/den) |
|---|---|---|---|---|
| Orbital | 68/133 | 0.51 | 33/37 = 0.89 | 0.43 (20/47) |
| Tinker Tailor | 111/233 | 0.48 | 44/69 = 0.64 | 0.43 (40/94) |
| Tyranny of Merit | 14/103 | 0.14 | 6/18 = 0.33 | 0.17 (8/47) |
| Atomic Bomb | 113/301 | 0.38 | 51/82 = 0.62 | 0.37 (49/133) |
| Negotiating w. the Dead | 39/131 | 0.30 | 21/31 = 0.68 | 0.26 (17/66) |
| Nineteen Eighty-Four | 57/173 | 0.33 | 27/44 = 0.61 | 0.27 (22/83) |
| Dreyer's English | 32/166 | 0.19 | 19/56 = 0.34 | 0.26 (20/78) |
| Brave New World | 52/174 | 0.30 | 31/54 = 0.57 | 0.20 (18/88) |
| Handmaid's Tale | 92/213 | 0.43 | 48/68 = 0.71 | 0.42 (37/88) |
| Emperor of All Maladies | 105/284 | 0.37 | 59/99 = 0.60 | 0.26 (29/111) |
| Do No Harm | 37/113 | 0.33 | 20/30 = 0.67 | 0.22 (10/46) |
| Being Mortal | 35/125 | 0.28 | 18/28 = 0.64 | 0.11 (5/47) |
| Flashlight | – | – | – | 0.33 (34/102) |
| Flesh | – | – | – | 0.11 (4/35) |

Bands 10k+ (S1, ninth thousand upward): pooled 377/616 = 0.61, chi-square for equal rates 39.9 on 11 df. No downward trend in age: the two oldest books are at the top.

## 4. What the misses are

All books pooled, step-3 diagnostic, hit/miss by band: bands 1–2: 136/772 (rate 0.15); 3–5: 202/678 (0.23); 6–9: 957/836 (0.53); 10+: 1,968/411 (0.83).

So more than half the misses (1,450 of 2,697) are families in the first 5,000: words like *be, you, well, feel, good, become, part, old, orbit, moon*, met dozens to thousands of times. He captured them later in a phrase or unfamiliar sense (e.g. "be" captured in The Handmaid's Tale). These are not oversights; they are the "known but captured anyway" (nu) behaviour, and they inflate every book's miss count, most for books with many later sources.

The band 6+ misses look like genuine oversights of rarer words, nearly all met once or twice in passing. Number of occurrences in the book barely matters (bands 6+, S1, early books: met once 0.46, 2–3 times 0.50, 4+ times 0.42).

**Atomic Bomb** (563 misses: 100 / 132 / 213 / 118 in bands 1–2 / 3–5 / 6–9 / 10+; 215 met once). Common: be ×10,369, meet ×384, well ×275, study ×254, become ×230, part ×228. Rarer: crinkle ×1 (later 1984), dismal ×1 (Oliver Twist), nourish ×1 (BNW), congenital ×1 (Do No Harm), pounce ×2 (Bleak House), impel ×1 (Flashlight), extricate ×2 (Dreyer), unabashed ×1 (Flashlight), preternatural ×1 (Emperor), gentility ×1 (Copperfield), brazier ×1 (Copperfield), smut ×4 (Bleak House), pillbox ×2 (Handmaid), blanch ×2 (Emperor), opine ×1 (Emperor).

**Tinker Tailor** (440: 123 / 124 / 131 / 62; 200 met once). Common: be ×4,060, you ×1,475, old ×184, well ×157, good ×128, feel ×102. Rarer: coy ×1 (Dreyer), implore ×1 (Copperfield), fraught ×1 (Atomic Bomb), mare ×1 (1984), racket ×2 (1984), ostentatious ×1 (Handmaid), abject ×2 (Copperfield), duffel ×1 (Flashlight), tartar ×1, subterfuge ×1, ingratiate ×1, émigré ×4, bayonet ×1 (Atomic Bomb), apologia ×3 (Dreyer), upstart ×1 (Swann's Way).

**Orbital** (376: 138 / 114 / 92 / 32; 163 met once). Common: be ×1,393, you ×557, so ×153, orbit ×132, moon ×97, feel ×77. Rarer: wrench ×1, confound ×1, eschew ×1, hoist ×1, constrict ×2, gape ×2, morsel ×1, splutter ×1, caw ×1, cloisonné ×1, sidelong ×1, blanch ×2, gaga ×1, lope ×2, indivisible ×1.

**Tyranny of Merit** (lowest rate; 286: 90 / 66 / 92 / 38): serf, admonish, redeem, sift, akin ×5, shackle, ensconce, expiate, minuscule, parlous, chasten, recompense, guile, roil, inculcate. Only 86 families captured from 78k words read, against 344 from Orbital's 43k: this book was captured lightly.

**Dreyer's English** (175: 46 / 31 / 54 / 44): burr, dabble, extant ×3, hem, append ×5, croon, gamut, befuddle, tortuous ×3, indomitable, arcane, avarice, tawdry, verbatim, denizen. A style guide quotes many words as examples, which may explain lighter capture.

Judgement: the band 1–5 misses are sense captures, not oversights. The band 6+ misses (words like *eschew, subterfuge, parlous, preternatural*) look like real passes: words he probably half-knew or let go at the time, then captured on a later meeting. Whether he "didn't know" them at the first meeting cannot be told from the record.

## 5. Model with a capture chance per book

`scripts/step5_perbook_fit.py`: per-group kappa (`vocabmodel.GROUPS`), one nu, and c_b per text book, fitted by EM. Unlike the service's model (which sees only "ever captured"), this uses *which* text book each family was captured in: for an unknown family, each book that has it is a capture with chance c_b. Only the 15 text books are used; captures in other sources are ignored.

Check: the service's own `vocabmodel.fit` on these 15 books gives c = 0.736 [0.716, 0.766], nu = 0.0078, reproducing the README's 0.73.

Same per-book data with one shared c: **c = 0.464**, nu = 0.0083, logL −11,655.7. Per-book c: logL −11,447.7 (LR 416.0 on 14 df). Approximate 95% half-widths from c(1−c)/n_eff.

| Book | c_b | ± |
|---|---|---|
| Tinker Tailor | 0.658 | 0.033 |
| Orbital | 0.639 | 0.043 |
| Handmaid's Tale | 0.519 | 0.038 |
| Nineteen Eighty-Four | 0.513 | 0.043 |
| Do No Harm | 0.499 | 0.052 |
| Flashlight | 0.497 | 0.031 |
| Brave New World | 0.496 | 0.042 |
| Emperor of All Maladies | 0.490 | 0.026 |
| Atomic Bomb | 0.412 | 0.025 |
| Negotiating w. the Dead | 0.383 | 0.044 |
| Flesh | 0.361 | 0.067 |
| Being Mortal | 0.358 | 0.046 |
| Orient Express | 0.292 | 0.058 |
| Dreyer's English | 0.279 | 0.031 |
| Tyranny of Merit | 0.221 | 0.044 |

Two things follow. (1) The per-book chances differ well beyond their uncertainty, the oldest books highest. (2) With per-book data even the shared chance is 0.46, far below 0.73: an unknown family met in several books is usually captured in some and not others. So "one chance per book, independent across books" fits poorly; the 0.73 comes from looking only at "ever captured", which is pushed up when some unknown words are captured whenever met and others never. This is a model-form issue, not only a per-book one, and is worth a separate look before changing the estimate.

## Limits

- Reading order rests on Apple Books data, not the KB; 1984, BNW, Tyranny, Atomic Bomb, Two Cultures dates are "marked finished" flags only; Flashlight/Flesh dates are guesses (after Being Mortal, order between them unknown); Bleak House date is weak. The common-reveal-set result does not depend on the order of books before Flashlight.
- Families are mapped from lemmas by `Families.family`; phrases are dropped; a lemma like "be" captured for a phrase counts as capturing the family "be", as it does in the estimate.
- Small boundary differences between `read_books`' met sets and my recount (≤2 families in four books, from the rounded share); the service's sets were used for "met".
- "Missed" means met and not captured, then captured later: it cannot tell a real oversight from a later new sense, except through frequency band.
- Pages read in the Duo app (which the service also counts as "met") were not read; the service's state folder was not touched.
- The step-5 intervals are Wald approximations; no profile likelihood was run.
