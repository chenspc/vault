# Duo: the modern frequency lists on your record (23 November 2026)
#gofrado/duo

> Written on 23 November 2026 by a Claude Opus 5.5 subagent (S-03) for the lead chat (Claude Fable 5.2). Read only: a scratch copy of the knowledge base, the book texts, and the frequency lists of 22 November made by another chat. Nothing in the service was changed. The lead checked the defects it names in the modern list: gore, finch, warren and admiralty are absent from the lemma list and from the forms file, and crabbed and decked carry the bands of crab and deck. The lead did not check the other numbers (the AUCs, the model fits, coverage, the phrase counts). The subagent read the lists' handover in full, and only the first tab of their write-up. The file, with scripts and results, is in `_claude/exploration/duo-reports/2026-11-23-frequency-lists-on-the-record/`.

## The modern frequency lists against BNC/COCA, on Chen's record

S-03, 23 November 2026. Read only: the v1 lists, the 22 November KB snapshot, the 15 book texts as far as read (`read_books` shares), the service's code. Scripts in `scripts/`, numbers in `results/`.

## Short answer

- [x] **As a scale of difficulty for Chen, family bands beat lemma bands by a wide margin.** On the same 20,056 lemmas met in his books, the band of the lemma's *family* predicts whether he captured it with AUC 0.80 (Nation) or 0.81 (modern family band); the lemma's *own* band manages 0.68. Within a lemma band, family headwords are captured four to twelve times as often as derived members (lemma bands 16–20: 52% against 12%).
- [x] **The modern data improves Nation's families, kept as families.** Re-banding the same 13,226 families with the six registers raises AUC from 0.721 to 0.736 and the log-likelihood by about 120 (service's model: by 160, with c falling from 0.735 to 0.675).
- [x] **Recommendation:** keep the word family as the unit of the size estimate; adopt the modern *family* bands for it; use the lemma list for per-word badges, coverage of text, modern words and the phrase layer, not for the estimate.
- [x] Phrases: 570 of 6,076 captures are multi-word; 197 (35%) are in `english_phrases.tsv`, median `word_equiv_band` 29.

## 1. What is in the lists

| | |
|---|---|
| Units | English: 48,145 **lemmas** (headword + inflections; derived words and dictionary adjectives such as *tired* separate). Also Nation's 25,000 **families** re-banded, and form-to-band files (87,723 lemma forms; 77,176 family forms) |
| Frequency | Mean per million over six equally weighted registers × Juilland's D; bands of 1,000 by rank. UK TV speech (2010–12), film/TV subtitles, British books and fiction (Google Books 2000–19), news (2017–19), Wikipedia (2023). British headwords |
| Extras | Per-register frequencies, D, UK-speech rank, UK/US prevalence, BNC/COCA band and family |
| Phrases | 43,773 Wiktionary multiword headwords counted in subtitles, news, Wikipedia (+ Google Books for the most frequent); `word_equiv_band` places each on the word scale; flags `idiomatic`, `hidden_idiom`, `low_association`; top 1,600 hand-reviewed |
| Other languages | French (41,573 lemmas) and ten more, four registers each |
| Licences | Ranks and bands are the build's own statistics. Nation's families CC BY-SA 4.0; Wiktionary glosses CC BY-SA/GFDL; Google Books CC BY 3.0; SUBTLEX, prevalence, BCCWJ, HSK, JLPT columns "check or drop"; `wordfreq_zipf` drop. The handover says it is not legal advice |
| Caveats named | Ambiguous forms split by tag statistics (*found* ≈ 90% *find*); Google Books lifts technical words; spoken words sit lower than in Nation's speech-built first 2,000; no learner design; ranks past ~20,000 approximate; data end 2019; artefacts (*ion*, *mortem*); forms files have **no lemma column** |
| Asked of the app | The band as unit of difficulty; form-to-band files as lookup layer; per-language matching rules; coverage at the learner's level and bands reaching 95%/98%; collected words sorted by band; hidden-idiom flags; licences decided column by column; ask soon for the form-to-lemma and app-ready exports, while the build workspace exists |

Sources: `README.md`, the lists chat's note, the handover (in full) and the write-up's first tab, both read through the Claude Docs connector (the artifact tool refused them as Docs). The write-up's other three tabs were not read.

## 2. English, list against list

Re-banded families (`english_bnccoca_families_rebanded.tsv`): Spearman 0.944 between the two bands. 28% of families keep their band, 62% move at most one.

| Nation bands | Same band | Within one | Moved ≥3 | Mean shift (+ = deeper) |
|---|---|---|---|---|
| 1–2 | 62% | 94% | 1.3% | +0.25 |
| 3–5 | 48% | 92% | 1.7% | +0.04 |
| 6–10 | 30% | 73% | 10% | +0.34 |
| 11–15 | 19% | 52% | 26% | +0.52 |
| 16–20 | 14% | 41% | 38% | +0.14 |
| 21–25 | 22% | 53% | 28% | −1.13 |

- [x] **Down** (harder): Nation's speech-first placements: *thirst, naughty* 1→5; *pardon, neat, ashamed, thirteen, lazy, rubbish* 1→4; *fortnight, microwave* 2→6; *catholic* 3→8; *ozone, nought* 4→9.
- [x] **Up** (easier): *blog* 14→4, *tweet* 14→5, *behold* 13→5, *scrutinise* 14→6, *neutron* 17→8, *hoodie* 18→9; and artefacts: *ion* 23→5, *floruit* 25→7, *hao, haar* 23→10.

Modern lemmas in no BNC/COCA list 1–25:

| Top | Total | Transparent compounds (Nation 33) | Marginal (32) | Abbrev. (34) | Foreign (35) | Lists 26–30 | In no list |
|---|---|---|---|---|---|---|---|
| 5,000 | 84 | 60 | 21 | 0 | 1 | 0 | 1 (+1 proper-noun list: *app*) |
| 10,000 | 404 | 327 | 47 | 15 | 4 | 0 | 10 (+1) |
| 20,000 | 1,498 | 1,174 | 83 | 44 | 40 | 22 | 134 (+1) |

They are compounds (*weekend, online, website*), interjections (*oh, wow*), abbreviations, and, in no list, mostly recent nouns (*cyber, transgender, makeover, eurozone*). Names of lists 26–35 inferred from contents.

The unit difference is larger than the data difference: the 9,804 lemmas of Nation's first 3,000 families spread to lemma bands 1–3 (2,855), 4–10 (2,333), 11–20 (1,908) and 21+ (2,708).

## 3. On Chen's record

Method: the service's tokeniser, as far as read; families by `Families.family`; lemmas by the modern forms file (lemma from the headword itself, `main_forms` or `stems()`); captured = non-deleted single-word KB lemmas, ever captured. Met: 13,308 families, 22,475 lemmas (228 band-only forms left out of the fits).

### Capture share by band (captured / met, n met)

| Band | Nation (families) | Modern band, same families | Modern lemma list |
|---|---|---|---|
| 1 | 0.09 (1,000) | 0.09 (1,000) | 0.06 (1,000) |
| 2 | 0.09 (1,000) | 0.08 (1,000) | 0.06 (1,000) |
| 3 | 0.06 (1,000) | 0.08 (998) | 0.04 (996) |
| 4 | 0.10 (995) | 0.09 (989) | 0.04 (993) |
| 5 | 0.14 (978) | 0.14 (984) | 0.06 (985) |
| 6 | 0.23 (962) | 0.20 (959) | 0.06 (973) |
| 7 | 0.30 (950) | 0.26 (928) | 0.09 (959) |
| 8 | 0.33 (901) | 0.34 (894) | 0.12 (926) |
| 9 | 0.42 (857) | 0.38 (845) | 0.15 (926) |
| 10 | 0.47 (781) | 0.46 (765) | 0.16 (875) |
| 11 | 0.50 (701) | 0.54 (723) | 0.21 (873) |
| 12 | 0.54 (613) | 0.50 (594) | 0.21 (840) |
| 13–14 | 0.51 (935) | 0.55 (912) | 0.25 (1,544) |
| 15–16 | 0.47 (614) | 0.54 (648) | 0.29 (1,402) |
| 17–18 | 0.43 (416) | 0.52 (409) | 0.29 (1,203) |
| 19–20 | 0.46 (271) | 0.43 (274) | 0.33 (1,070) |
| 21–25 | 0.34 (334) | 0.36 (304) | 0.29 (2,109) |
| 26–30 | | | 0.26 (1,423) |
| 31–49 | | | 0.18 (2,150) |

The family scales rise steeply to about band 11 and hold near 0.5 (the modern one longer, to band 18); the lemma scale rises slowly to 0.3 by band 20 and falls after it. The deep-band fall reflects what he meets there: partly technical words a scientist knows (*neutron*: Nation 17).

### One number per banding (logistic regression of capture; AUC)

| Banding | Items | Captured | AUC (band) | McFadden R² band | R² log frequency |
|---|---|---|---|---|---|
| Nation band, families | 13,308 | 3,875 | 0.718 | 0.076 | 0.093 (log rank) |
| Nation band, same items as below | 13,226 | 3,866 | 0.721 | 0.079 | 0.095 (log rank) |
| Modern band, same families | 13,226 | 3,866 | 0.736 | 0.093 | 0.099 |
| Modern lemma band | 22,247 | 4,035 | 0.652 | 0.024 | 0.038 |

On identical items (20,056 met lemmas whose family is on both family scales; captured = that lemma captured):

| Predictor | AUC | McFadden R² |
|---|---|---|
| Nation band of the lemma's family | 0.800 | 0.153 |
| Modern band of the lemma's family | 0.809 | 0.175 |
| Modern lemma band | 0.677 | 0.036 |
| Lemma log frequency | 0.677 | 0.052 |
| UK prevalence (19,082 with a value) | 0.753 | 0.081 |

| Lemma band | Family headword: captured/met | Other member (mostly derived): captured/met |
|---|---|---|
| 1–5 | 0.06 (248/3,837) | 0.01 (10/1,052) |
| 6–10 | 0.18 (512/2,869) | 0.02 (23/1,518) |
| 11–15 | 0.38 (846/2,216) | 0.06 (93/1,452) |
| 16–20 | 0.52 (745/1,420) | 0.12 (148/1,251) |
| 21–30 | 0.53 (946/1,772) | 0.11 (299/2,669) |

Checks: crediting a lemma when a captured *surface* maps to it (the KB files about 4% of surfaces under a base) moves every AUC by under 0.02, same order. Adding log tokens met adds nothing. Single registers on the families: Wikipedia 0.742, news 0.737, all six 0.736, UK books 0.727, UK TV 0.723, film 0.720, Nation 0.721, **fiction 0.662**: words common in fiction are the ones he captures, those common in encyclopaedic text he knows.

### Coverage (% of running words within the first k bands; N = Nation, R = modern family band, L = lemma)

| Book | On neither list | k=10: N/R/L | Bands to 95%*: N/R/L | to 98%* |
|---|---|---|---|---|
| Handmaid's Tale | 1.9% | 96.9/96.9/95.8 | 4/4/5 | 8/8/12 |
| Being Mortal | 2.1% | 96.9/96.9/95.8 | 4/4/5 | 7/7/11 |
| Brave New World | 3.3% | 95.2/95.1/92.7 | 5/5/9 | 9/10/19 |
| Do No Harm | 1.4% | 97.2/97.4/96.3 | 4/4/6 | 8/8/12 |
| Dreyer's English | 5.5% | 92.0/92.0/89.1 | 7/7/12 | 12/12/23 |
| Flashlight | 3.9% | 94.7/94.6/93.3 | 5/4/7 | 9/9/14 |
| Flesh | 3.3% | 96.0/96.1/95.6 | 2/3/3 | 5/5/7 |
| Orient Express | 4.7% | 94.2/94.3/92.6 | 4/4/6 | 8/7/14 |
| Negotiating w. the Dead | 3.6% | 95.2/95.1/93.5 | 4/4/7 | 8/8/14 |
| Orbital | 2.7% | 95.5/95.6/93.6 | 5/5/8 | 10/10/16 |
| Emperor of All Maladies | 7.6% | 90.0/90.0/86.3 | 7/7/13 | 12/13/27 |
| Atomic Bomb | 10.2% | 88.0/88.2/86.2 | 5/6/9 | 10/10/19 |
| Tinker Tailor | 5.6% | 93.1/93.1/91.7 | 4/4/6 | 8/8/14 |
| Nineteen Eighty-Four | 3.3% | 95.5/95.5/93.6 | 4/4/7 | 8/8/15 |
| Tyranny of Merit | 4.5% | 94.1/94.0/92.0 | 4/5/8 | 8/9/20 |

\* Denominator without tokens on neither list (names, hyphenated coinages); a hyphenated token not listed whole counts at its hardest part. The two family scales give the same coverage (within 0.5 points except at k ≤ 2); the lemma scale needs about twice the band number. The 95%/98% thresholds the handover quotes (Laufer and Ravenhorst-Kalovski 2010) are in families.

### Captured words that move

Of 4,192 captured families, 1,720 sit deeper on the modern family bands, 1,265 shallower (mean +0.18, against −0.06 for all families). On the lemma list 3,985 of 4,272 captured words get a higher band number than Nation's, 81 a lower one; the scales differ, so this overstates the shift. Only captures whose own spelling is a headword or listed form are used.

Easy in BNC/COCA, hard as lemmas (Nation band → lemma band): *stomacher* 2→43, *sermonize* 5→42, *transmittal* 3→40, *contrariwise* 4→39, *filtrate* 3→39, *bracer* 5→38, *precipitately* 5→38, *unobjectionable* 3→38, *versification* 4→34, *promptness* 3→33, *roughage* 1→33, *waxen* 4→33, *advisedly* 2→31, *odorous* 4→31, *proprietress* 5→31, *shivery* 2→31, *insupportable* 1→29, *wakeful* 1→29, *airily* 1→27, *coverlet* 1→27. All are rare members of common families: the case lemmas get right.

Harder in BNC/COCA than as lemmas: *devilled* 16→3, *crabbed* 14→5, *chapped* 12→5, *decked* 10→3, *stunted* 9→5, *butch* 13→10, *pant* 6→3, *tor* 15→12, *wicket* 9→6, *alto* 12→10, *coop* 9→7, *ere* 11→9, *gale* 8→6, *guinea* 7→5, *mace* 12→10, *magpie* 12→10, *pod* 7→5, *prefecture* 14→12, *tattoo* 6→4, *clad* 7→6. The first five are the lemma list's merges (*crabbed* filed under *crab*, *decked* under *deck*), giving an unknown sense a common base's band; the rest are genuine shifts.

### Captures missing from each list

Of 5,506 single-word captures: 949 are not on Nation's list as the service reads it, 880 not on the modern lemma list (13 more have a band but no lemma), 735 on neither (including 243 hyphenated and 104 capitalised).

- [x] Nation only missing (214): 73 are in Nation's transparent-compound list, which the service's index leaves out (*busybody, onlooker, riptide, storefront*); 45 in lists 26–30; 69 in no BNC/COCA list (*unspool, sappy*); about 25 are in lists 1–25 of v1.3.0 but not in the service's older index.
- [x] Modern only missing (145): ordinary words dropped as names or titles (*gore, finch, warren, aspen, fiat, admiralty, brigadier, infirmary, archduke, panzer*), *eon* (US spelling not merged), foreign words (*lebensraum, habitué*). The name filter is the lemma list's clearest defect on this record.

## 4. Lemma or family as the unit of the estimate

What would change in the service with the lemma list:

- [ ] `families.py`: a new index (48,145 entries, 48 bands), which needs the form-to-lemma export the lists chat has not yet made.
- [ ] `vocabmodel.GROUPS` is written for 25 bands; with 48, `group_of` pools 17–48. On this record the model then gives c = 0.81 and a flat κ (0.98 → 0.66), against c = 0.735 and κ falling from 1.0 to about 0.34 with families.
- [ ] `vocabsize`: lemmas known out of 48,145, about 26,000 never met (11,700 families now), so ρ weighs even more on the range.
- [ ] `vocabtest`: items drawn by lemma band would test *unhappiness*-type derivatives that the family already explains.
- [ ] Terrain (`words_api`) and the Language project's Learned Terrain assume 25 × 1,000 family cells; the BRAVE anchors (28,276 families) and every published norm (e.g. 95%/98% coverage) are in families.
- [ ] Reading suggestions use `kb/bnc_coca_forms.tsv` with `DUO_GUESS_BAND` 8; lemma bands would need it recalibrated (`tools/replay_guess.py`).

Recommendation: **keep the family as the unit of the estimate, re-band the families with the modern data, and use lemma bands per word.** Reasons: (1) on the same items, family bands order Chen's difficulty far better than lemma bands; (2) derived members are captured at a quarter of their headwords' rate or less in the same lemma band, i.e. known through the family, which a lemma count would treat as separate unknowns; (3) the modern family bands keep the family's strength and add the modern data's (AUC +0.015; *neutron, blog* placed sensibly); (4) the model, the test, the Terrain and the anchors stay on one scale. The lemma list is better where the question is about one word: badges (*unhappiness* is not a 1k word), coverage of a page, words Nation leaves unbanded, phrase bands. Two small points in the current service: `Families.band` uses place ÷ 1,000 on a 25,002-family index, so 13 families sit one band off their label, two of them in a 26th band; and that index is older than v1.3.0 (238 headwords absent from the re-banded file), so re-banding it needs a form-based match (my scripts did this: 87 families by forms, 151 unmatched).

## 5. Phrases

570 of 6,076 non-deleted KB lemmas are multi-word (373 two words, 126 three, 71 four or more). 197 are in `english_phrases.tsv` (167 as a headword, 5 after slot normalisation such as *his* → *one's*, 25 through the surface-form file); 373 are not. Matched items: 74 noun compounds, 25 phrasal verbs, 23 adverbial/prepositional, 16 verb idioms, 15 adjective phrases, 9 verb + preposition; 47 idiomatic, 16 hidden idioms, 9 flagged low-association.

`word_equiv_band`: median 29 (quartiles 23–36); 2 in bands 1–5 (*put in*), 4 in 6–10 (*set about*), 8 in 11–15 (*let on, top flight*), 25 in 16–20 (*spitting image, bide one's time*), 74 in 21–30, 84 beyond 30. His phrase captures sit as deep as his rarest words. Unmatched: names and terms (*Kaposi's sarcoma, Ziploc bag*), free combinations he noted (*listing steeply to port*), Latin and French absent from the list (*reductio ad absurdum, éminence grise*), and a few a better matcher would find (*with no holds barred*, *resign oneself to*). *Do away with* is in the exclusions as "function words only": an exclusion error.

## 6. What to test next, and what the lists cannot tell

- [ ] A direct test of the unit: a sitting of the service's test drawn where family and lemma bands disagree most (derived members in Nation 1–5 and lemma 20+), with meaning checks.
- [ ] A personal register weighting: fit weights of the six registers to his captures (Wikipedia and news predict, fiction does not); hold out books to check it generalises.
- [ ] Re-run the service's model with modern family bands and compare the estimate and its range (only the fit was run here).
- [ ] Lemma-sequence phrase matching; a check of *crabbed*-type merges and the name filter.
- [ ] For a research standard: validate against known/unknown judgements, not captures, with intervals.

The lists cannot tell which sense he knows (most band 1–5 captures are new senses), whether a met, uncaptured word was known or passed over, how his first language and scientific training shape difficulty, or what to teach first. They describe native-speaker text to 2019.

## What was and was not done

Done within the rules: read only; scripts and results here, scratch in `work/S-03/`; no network, vocabulary, Anki or Bear tools, no git; nothing changed in either repo. Not done: the three unread write-up tabs; the full estimate under modern bands; app pages read in Duo (as the earlier report). Unsure: my form-to-lemma reconstruction (a stand-in for the missing export; ties such as *found* go to the form's own headword); "captured" is not "unknown", and 4% of KB surfaces are filed under a base; word counts differ from the earlier report by under 0.1% per book (recount of the same shares); list names for BNC/COCA 26–35 inferred from contents.
