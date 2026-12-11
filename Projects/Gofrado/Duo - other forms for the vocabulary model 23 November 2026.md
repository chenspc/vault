# Duo: other forms for the vocabulary model (23 November 2026)
#gofrado/duo

> Written on 23 November 2026 by a Claude Opus 5.5 subagent (S-04) for the lead chat (Claude Fable 5.2). Read only: the data of the capture-rate report, and the service's `vocabmodel.py`. Nothing in the service or in the estimate was changed. Its figures are the estimate before learning: Anki, the test's answers and pages read in the app are not in them, so they are not the number the app shows. The lead checked that the held-out table adds up (3,014 captured, 4,385 predicted by the service's form) and that its counts for each book are consistent with the capture-rate report. The lead did not rerun the fits or check the intervals. The file, with scripts and results, is in `_claude/exploration/duo-reports/2026-11-23-vocabulary-model-forms/`.

## Other forms for the vocabulary model, tried against the record (S-04)

23 November 2026. Subagent S-04 for the lead chat. Read only: S-01's data (made with the service's own loaders from the 22 November copy of the knowledge base and the book texts), and the service's `vocabmodel.py`. Nothing in the service changed. Scripts in `scripts/`, numbers in `results/`.

**Questions for the lead (top, as the rules ask)**

- [ ] Should the estimate treat bands 1–5 apart? It matters more than any form below: one shared nu across all bands lowers the per-book forms by about 1,800 families (section 4).
- [ ] May a later piece read the service's test answers (`state/vocab-test.json`)? The test already asks about families met once and never captured, which is exactly what would settle the question (section 6). I did not read it: my brief did not name it.

## 1. What was measured, and how

- [x] **Data.** The 15 books with a text. For each word family met in them: which books it was met in, whether it was captured in each, how often it occurs in the part read. Also whether it was captured in a source with no text here (Copperfield, Bleak House, the 2026 books, news). With that last flag, "captured in some book or elsewhere" matches the service's "ever captured" exactly (3,875 met families). 320 families were captured but never met in a text.
- [x] **Main fits on bands 6 and up** (8,335 met families). Bands 1–5 (5,000 families) are handled apart, as the brief's form E suggests: almost every capture there is a sense capture. Their count is taken from form A fitted on all bands: 4,929, with almost no room either way (4,920–4,939 as rho moves). The service form gives 4,823 for them.
- [x] **Headline.** "Known before any learning" (K0): met families by each form's posterior; never-met families by kappa × rho with rho = 0.70, the centre of the service's 0.30–1.10. Anki and the test are not used, so this is not the app's number. Learned families add to every form almost equally, because captured families have a low posterior in all of them.
- [x] **Interval.** I profiled the likelihood along nu (the chance a known family is captured anyway), the direction in which "known" and "unknown, not captured" trade off. I took the 95% range of K0 where logL is within 1.92 of its best, and combined it with rho's range in quadrature, as the service does. Other directions were not profiled.
- [x] **Fitting.** EM with weighted logistic steps, in numpy. numpy is not in `venv-duo`, so the fits ran with the sandbox's system `python3` (3.10.12, numpy 2.2.6). They import only `vocabmodel.py`, which needs nothing outside the standard library. The service's own `vocabmodel.fit` on the same 15 books gives c = 0.736 [0.716, 0.766], the same as S-01 found.
- [x] **Likelihoods.** Every per-book form is fitted on the same data, bands 6+, so their logL, AIC and BIC can be compared. BIC takes n = 8,335 families. The service's form is fitted on "ever captured" data, so its likelihood cannot be compared with theirs. It is compared by held-out prediction instead.

## 2. The forms

All have kappa for each of the service's 17 groups of bands (11 in bands 6+). All have one nu, and a nuisance channel for captures elsewhere (chance by band group for unknowns, nu_o for known families).

| Code | Form | Why chosen |
|---|---|---|
| S0 | The service: one c, one nu, "ever captured" | Reference |
| P0 | One shared c, on per-book data | The service's form on S-01's data |
| A | A capture chance for each book | S-01's form; brief A |
| B | Logit c = book + log(occurrences in book) + band group | Brief B |
| C′ | Two classes of unknown family ("salient" and "faint": the same book effects, a shift in logit), with the salient share by band group | Brief C. A single shared share (C) fitted worse on all bands (ΔlogL 82) |
| D | A with learning: after the first dated capture of a family, later meetings are captured with a chance r, not counted as misses | Brief D |
| E | nu by band group (6–9, 10–16, 17+), added to the others | Brief E. Its other half, bands 1–5 apart, is used for every form |
| B+C′, B+C′+E, D+B, D+C | Combinations | To see whether the effects add up |

## 3. Table of the forms (bands 6+, same data)

K6 = families known in bands 6–26 (20,002 families on the list). Total = K6 + 4,929 for bands 1–5. Range: profile on nu combined with rho; "rho only" where no profile was run. Held-out = mean log score per family over 8 left-out books (higher is better). Pattern X² = misfit of the number of books a family was captured in, by number of books met (smaller is better).

| Form | k | logL | AIC | BIC | ΔBIC | K6 (nu-profile 95%) | Total, 95% range | Held-out | Pattern X² |
|---|---|---|---|---|---|---|---|---|---|
| S0 service | 19 | (−7,216.7, other data) | – | – | – | 7,440 | **12,263** [10,494–14,024] | −0.530 | – |
| P0 | 18 | −11,639.4 | 23,315 | 23,441 | +417 | 7,599 | 12,529 [10,877–14,181] rho only | −0.437 | 73 |
| A | 32 | −11,448.1 | 22,960 | 23,185 | +161 | 7,183 (6,956–7,412) | 12,112 [10,593–13,632] | −0.437 | 81 |
| A+E | 36 | −11,441.0 | 22,954 | 23,207 | +183 | 7,144 | 12,073 [10,585–13,560] rho only | – | – |
| B | 35 | −11,378.7 | 22,827 | 23,073 | +49 | 8,370 (8,179–8,558) | 13,299 [11,174–15,424] | −0.434 | 46 |
| B+E | 39 | −11,360.2 | 22,798 | 23,073 | +48 | 9,210 (8,926–9,496) | 14,139 [11,724–16,555] | −0.433 | 37 |
| C′ | 39 | −11,357.9 | 22,794 | 23,068 | +44 | 6,562 (6,249–6,845) | 11,491 [9,911–13,066] | −0.432 | 27 |
| C′+E | 43 | −11,354.0 | 22,794 | 23,096 | +72 | 7,758 | 12,687 [10,680–14,695] rho only | – | – |
| **B+C′** | 42 | −11,322.6 | 22,729 | **23,024** | 0 | 7,164 (6,824–7,472) | **12,094** [10,219–13,962] | **−0.432** | **27** |
| B+C′+E | 46 | −11,315.7 | **22,723** | 23,047 | +22 | 8,245 (7,713–8,724) | 13,174 [10,902–15,434] | −0.432 | 28 |
| D | 33 | −11,480.0 | 23,026 | 23,258 | +234 | 8,391 (8,188–8,594) | 13,321 [11,348–15,293] | −0.435 | 85 |
| D+B | 36 | −11,466.9 | 23,006 | 23,259 | +235 | 8,606 | 13,535 rho only | – | – |
| D+C | 38 | −11,462.9 | 23,002 | 23,269 | +245 | 7,754 | 12,683 rho only | – | – |

**By group of bands (K0, rho 0.70):**

| Form | 1–2 | 3–5 | 6–9 | 10–16 | 17–26 |
|---|---|---|---|---|---|
| S0 service | 1,980 | 2,844 | 2,619 | 2,282 | 2,538 |
| A | (1,998) | (2,931) | 2,987 | 2,116 | 2,080 |
| B | | | 2,756 | 2,350 | 3,264 |
| B+E | | | 2,744 | 2,867 | 3,600 |
| C′ | | | 2,518 | 1,645 | 2,398 |
| B+C′ | | | 2,392 | 1,852 | 2,920 |
| B+C′+E | | | 2,407 | 2,413 | 3,424 |
| D | | | 3,019 | 2,544 | 2,828 |

(Bands 1–5 are the same for every per-book form.)

**Fitted values worth knowing**

- One shared c is 0.557 on bands 6+, and nu is 0.040. Bands 6+ alone give nu about five times the service's all-band 0.0078.
- A: c by book runs from 0.27 to 0.77.
- B: the capture chance of an unknown family rises with rarity. For one occurrence in an average book, c is 0.37 in bands 6–9, 0.56 in 10–16 and 0.72 in 17+. It also rises with occurrences: +0.35 on the logit per unit of log count, so each doubling adds 0.24. S-01's raw rates hid this, because they mix known and unknown families.
- B+C′: the "salient" unknowns are 27% of the unknowns in bands 6–9, 42% in 10–16 and 43% in 17+. For one occurrence, salient c is 0.62 / 0.77 / 0.88 and faint c is 0.18 / 0.30 / 0.49. nu is 0.016. The same optimum is reached from three starting points.
- D: before a family's first capture, c averages 0.65 per book; after it, the chance r is 0.49. A capture does not stop later captures.

## 4. Calibration

- [x] **By band group** (captures in text books, simulated 40 times from each fitted form, with captures elsewhere held as observed). Observed: 1,675 / 2,355 / 440 for 6–9 / 10–16 / 17+. Every form over-predicts bands 6–9, by 30 (B) to 130 (A), and is within 110 of the record in 10–16 and 17+.
- [x] **By book** (sum of z² over 15 books): P0 555, D 91, A 25, B 22, B+E 22, B+C′ 20, C′ 12. Only P0 (no book effect) and D (learning) miss badly.
- [x] **Pattern.** Among families met in 6 or more books, the record has 415 / 105 / 57 / 65 captured in 0 / 1 / 2 / 3+ books. B+C′ predicts 418 / 89 / 45 / 90, and A predicts 405 / 113 / 30 / 94. Every form predicts too many families captured again and again. The two-class forms come nearest (X² 27, against 73–85 for P0, A and D).
- [x] **All bands at once.** Fits on all 25 bands with one nu misbehave. Forms B and B+C′ then say only 1,593–1,797 of the 2,000 families in bands 1–2 are known: sense captures of words like *be* are read as unknown words with a tiny capture chance. Form A on all bands gives 10,334, against 12,112 with bands 1–5 apart. That is the reason for fitting bands 6+ apart.

## 5. Held-out check (8 books, bands 6+)

Each book was left out as if unread, the form refitted, and the captures in that book predicted from everything else. The book's own chance was unknown, so the mean of the other books' was used.

| Left out | Met | Captured | S0 predicts | A | B+C′ |
|---|---|---|---|---|---|
| Orbital | 1,045 | 312 | 301 | 198 | 189 |
| Tinker Tailor | 1,625 | 513 | 528 | 340 | 328 |
| Tyranny of Merit | 767 | 78 | 234 | 153 | 150 |
| Atomic Bomb | 3,037 | 601 | 962 | 656 | 658 |
| Dreyer's English | 1,527 | 226 | 540 | 363 | 362 |
| Emperor of All Maladies | 2,886 | 707 | 944 | 639 | 657 |
| Flashlight | 2,115 | 501 | 703 | 451 | 445 |
| Orient Express | 537 | 76 | 173 | 112 | 110 |
| **Total** | 13,539 | 3,014 | 4,385 | 2,912 | 2,900 |

- The service's form over-predicts captures by 45% (4,385 against 3,014). Its mean log score is −0.530, against −0.432 to −0.437 for every per-book form, and it beats form A on only 1 of 8 books.
- Among the per-book forms the differences are small. B+C′ and C′ beat A on 7 of 8 books, B and B+E on 5, D on 3. Book-to-book differences dominate: Orbital and Tinker Tailor are under-predicted, and Tyranny of Merit and Dreyer's English over-predicted, by every form.

**Form D and the reading order** (bands 6+):

| Order | logL | r | mean c | K6 |
|---|---|---|---|---|
| S-01's order | −11,480.0 | 0.49 | 0.65 | 8,391 |
| Flesh before Flashlight | −11,481.0 | 0.49 | 0.65 | 8,415 |
| The weakly dated four (1984, BNW, Tyranny, Atomic Bomb) after Being Mortal | −11,473.8 | 0.49 | 0.62 | 8,178 |
| Weak-date books shuffled (4 draws) | −11,505 to −11,474 | 0.48–0.50 | 0.61–0.65 | 8,110–8,419 |
| KB processing order | −11,527.6 | 0.55 | 0.56 | 7,611 |
| Reversed (extreme check) | −11,503.2 | 0.59 | 0.43 | 5,440 |

Within the plausible orders, D's K6 moves by up to 300. With the KB processing order it falls by 780. D fits worse than A under every order, so the order question does not change the recommendation.

## 6. Answers

**1. Which fits best.** B+C′: a capture chance that depends on the book, on how often the word occurs and on band, with two kinds of unknown word, "salient" and "faint". It has the lowest BIC, the best held-out score (tied with C′) and the best pattern fit (tied). B+C′+E has a slightly lower AIC, and the two are not separable on this data.

**2. Recommendation.** B+C′, fitted on bands 6+ with bands 1–5 apart. Why:

- Every per-book form beats the service's on held-out books.
- Learning (D) explains nothing: re-captures after a first capture are common.
- Words really differ: some unknown words are noticed almost whenever met, others rarely.
- The capture chance rises with rarity and with repetition.

Its headline, before learning: **12,094 [10,219–13,962]**. The service form gives 12,263 [10,494–14,024].

**3. How much the headline depends on the form.** This is the main point for Chen.

- **The centre hardly moves.** The best-supported forms (within 50 BIC of the best) give totals from 11,491 (C′) to 14,139 (B+E), around the service's 12,263. Switching to per-book data does not push the number one way.
- **The width is understated.** The spread from the form alone is about ±1,300. That is as large as rho's (±1,750) and five times the c-range that the service counts (±250).
- **Most of it is one unidentifiable choice.** Is a rare word met once and not captured known, or unknown and let pass? B+C′ and B+C′+E differ by 1,080 families for 7 units of logL. Within one form, moving nu along its profile moves K6 by ±200–500. The capture record cannot separate "known, sometimes captured anyway" from "unknown, faint".
- **The handling of bands 1–5 moves it by 1,800.** One shared nu across all bands gives 10,300–10,600 in forms A and P0.
- **The headline is not 12,263 ± 1,800.** A fair statement is "about 12,000–13,000, with a 95% range of roughly 10,000–15,500 until a test narrows it".

**4. Further evidence that would settle it.** The forms disagree most on families met once in the books and never captured anywhere. Predicted share known:

| Families (count) | S0 | A | B | B+E | C′ | B+C′ | B+C′+E | D |
|---|---|---|---|---|---|---|---|---|
| Bands 6–9, met once (509) | .87 | .88 | .81 | .80 | .74 | .70 | .71 | .91 |
| Bands 10–16, met once (1,083) | .69 | .56 | .64 | .73 | .46 | .52 | .65 | .70 |
| Bands 17–26, met once (543) | .70 | .48 | .78 | .83 | .58 | .71 | .79 | .66 |
| Bands 10–16, met 2+ times (751) | .93 | .81 | .87 | .92 | .66 | .73 | .83 | .91 |

A meaning-checked test would separate the "faint unknown" forms (about 0.5) from the "known, captured anyway" forms (0.65–0.73):

- [ ] 100 families drawn from bands 10–16 met once and never captured gives the share ±0.10.
- [ ] Add 50 from bands 17+ met once.
- [ ] Add 50 from bands 10–16 met 2+ times.

The service's test asks at most six such families a sitting, so the evidence would take about 17 sittings that way. The test answers already on file may hold some (question 2 above). S-01's "missed" band 6+ words cannot settle it: they were captured later and are now learned.

## 7. Limits, and what was and was not done

- [x] Done within the rules: read only on the scratch data; no vocabulary, Anki or Bear tools; no network; written only to `work/S-04/` and this folder. One early trial script was moved to `_to_delete/` (deletes are blocked).
- [x] The data are S-01's `data.json`, copied from `work/trial/` and not regenerated. The service's loaders were not re-run.
- [ ] Not done: pages read in the app (the service counts them as met); Anki's learned families; the test's answers. K0 is therefore not the app's displayed number.
- The channel for captures elsewhere is modelled as independent of the books, with a chance by band group. In D its timing uses only dated sources. Undated news captures do not affect D's order.
- Intervals: the nu profile uses 11 grid points with linear interpolation. The class shares, the class shift and kappa were not profiled, so the parameter part is probably too narrow. Forms marked "rho only" have no parameter part.
- Calibration is by simulation from the fitted forms (40 draws), not conditional on the other books. The held-out check covers 8 of 15 books and bands 6+ only.
- The S0 held-out predictions use the service's own fitting routine (`vocabmodel._climb`) refitted without the book, on all bands, as the service fits. They then predict bands 6+.
- All forms still predict too many families captured in 3+ books, so none is fully right. The direction of the misfit suggests more variation between words than two classes allow.
- I am unsure whether a known family's chance of being captured anyway really differs by band (form E). The data are nearly flat on it, and it is the largest single source of the spread.
