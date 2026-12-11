# Duo: how vocabulary size is measured, a survey (23 November 2026)
#gofrado/duo

> Written on 23 November 2026 by a Claude Opus 5.5 subagent (S-05) for the lead chat (Claude Fable 5.2), from papers found on the web, most of them read only as abstracts or publishers' pages. It gives facts and options, not a design. The lead checked one thing: that Duo's own test does use 4 invented words a sitting (`vocabtest.py`). The lead did not check the sources. The report itself marks 16 statements as from memory and unverified. The file is `_claude/exploration/duo-reports/2026-11-23-vocabulary-testing-survey/survey.md`.

## How vocabulary size is measured: a survey for the design of Duo's vocabulary testing

S-05, for the lead chat, 23 November 2026. Facts and options, not a design. Each claim carries its source in brackets, keyed to the reference list at the end. "(from memory, unverified)" marks what I state without having found a source in this session. Where I give my own view, it says "my view".

## Questions for the lead, before anything is built

- [ ] **Which construct is Duo's number meant to stand for?** "Families whose written form he recognises" (what Duo's yes/no items measure), or "families whose meaning he can recall" (what most published thresholds for reading assume)? The two can differ several-fold (section 2), and the choice decides the item format.
- [ ] **Is the research ambition a study of one reader (Chen), or of many app users?** An n-of-1 longitudinal study and a validation study need different designs, consents and venues (section 8).
- [ ] **Duo's yes/no correction rests on 4 invented words a sitting, from a fixed list of 40 that sits in the service's source code** (`vocabtest.py`, `INVENTED`). Published yes/no tests use a third or more of their items as pseudowords (section 1). Is this known and accepted, or should it be revisited first?

## Summary

1. **There is no single "vocabulary size".** Published adult native-speaker figures run from about 10,000 word families to 42,000 lemmas to 75,000 words, depending on the unit, the list the sample is drawn from and the task (section 2). Any number Duo shows is meaningful only with its unit, its list and its task stated.
2. **The two families of instrument measure different things.** Meaning-recognition tests (Nation's VST, the updated VLT) count families on BNC/COCA bands and are known to over-estimate through guessing and the family assumption; yes/no tests with pseudowords (Meara; LexTALE; the Ghent tests) are fast and sample many words but measure form recognition only. Duo already mixes both, which is a sound choice if the two are modelled separately.
3. **The statistics Duo needs exist.** Item response theory with word difficulty taken from prevalence norms, and adaptive selection, are published for vocabulary. Duo's reading model (an unknown word is captured with probability about 0.73) is, in my view, an imperfect-detection model of the kind ecologists use for occupancy (from memory, unverified); I found no use of such a model for receptive vocabulary.
4. **A test conditioned on a book the reader has read is close to, but not the same as, three published lines of work**: pre- and post-tests of words from graded readers in incidental-learning studies, prediction of look-ups from e-reader logs, and learner-specific word difficulty. What would be new is to use the book as a sampling frame whose every word was met, with the reader's own marking as a second, imperfect detector, repeated across books and time for one reader. The main threats are that words met in a book are not a fair sample of a band, that reading itself teaches some of them, and that the reader marks unknown words only partly.
5. **Language models help but do not decide.** Studies from 2024 to 2026 find them fair at grading word difficulty zero-shot (Spearman about 0.5), strong when fine-tuned on human norms (r about 0.9), and unreliable as item writers without review (a quarter to a third of items or distractors rejected).

## 1. The established instruments

### Nation's Vocabulary Size Test (VST)

- **Unit and sampling.** Word families from the BNC lists; the 14,000 version has 140 items, 10 from each 1,000-family band; the 20,000 versions A and B have 100 items, 5 a band (Nation, VST specifications).
- **Format and scoring.** Four-option multiple choice, the word in a short non-defining sentence; raw score × 100 (14k) or × 200 (20k); no correction for guessing, and no "I don't know" option, so the specifications themselves call the result "slightly generous" (Nation, VST specifications).
- **Reliability.** Rasch reliability about .96 and largely unidimensional (Beglar 2010, as reported in the VST specifications; I did not reach the paper itself).
- **Typical results.** Non-native undergraduates coping at an English-medium university about 5,000–6,000 families; non-native PhD students about 9,000; for native speakers the rule of thumb is (age − 2 or 3) × 1,000 (Nation, VST specifications).
- **Known biases.** Guessing and test strategies under meaning recognition inflate scores; the family assumption credits all members of a family from one; a small random sample from each band limits precision (Stoeckel, McLean & Nation 2021). A reply argues the limits are overstated (Webb 2021) and was answered in turn (Stewart et al. 2021); I could read only the abstracts and titles of these two. Gyllstad, Vilkaitė & Schmitt (2015) and Gyllstad, McLean & Stewart (2021) study guessing and the number of items a band needs; I found their records but not their numbers.

### The Vocabulary Levels Test and its update

- The updated VLT (Webb, Sasao & Ballance 2017) has two equivalent forms of 150 items: 30 a level for the 1,000 to 5,000 levels of Nation's BNC/COCA families, in clusters of three definitions matched to six words.
- It is not a size test but a mastery test by level: the proposed cut-offs are 29/30 for the first three levels and 24/30 for the 4,000 and 5,000 levels.
- Rasch person and item reliability .96; validated with 1,463 test takers in development and 250 in the equivalence study, under Messick's framework; correlation with a meaning-recall test r = .649 (n = 31) (Webb, Sasao & Ballance 2017).
- For a reader of Chen's level it would sit at ceiling: it stops at 5,000.

### Yes/no tests with pseudowords (Meara)

- **Origin.** Meara & Buxton (1987) gave learners 60 real French words and 40 invented ones; the hit rate was adjusted for false alarms with a signal-detection formula from Anderson & Freebody (1983). The yes/no score correlated r = .703 with a multiple-choice test (n = 100) and separated exam grades better than the multiple-choice test did.
- **Why it matters.** The format samples far more words in a given time than multiple choice (Meara & Buxton 1987).
- **Correction formulas.** Several exist (the simple hits minus false alarms, Meara's Δm, the "ISDT" of Huibregtse, Admiraal & Meara 2002). Lemhöfer & Broersma (2012) compared three and found the plain average of per cent correct on words and on nonwords correlated best with their criteria. The Ghent tests use hits minus false alarms (Brysbaert et al. 2016); Lextale-Esp uses words claimed minus twice the nonwords claimed (Izura, Cuetos & Brysbaert 2014).
- **Known bias.** Pseudowords that look like words of the learner's first language are harder to reject (Meara & Buxton 1987). The format measures recognition of form, not meaning (Brysbaert et al. 2016).

### LexTALE and its versions

- 60 items (40 words, 20 nonwords), about five minutes; scored as the average of per cent correct on each; correlated with translation scores better than self-ratings did; validated with 72 Dutch and 87 Korean adults (Korean TOEIC of at least 750) (Lemhöfer & Broersma 2012).
- Its purpose is a quick proficiency proxy for experiments, not a size estimate in words (Lemhöfer & Broersma 2012).
- Versions exist for Dutch and German (Lemhöfer & Broersma 2012, as reported by Izura et al. 2014), French (LEXTALE_FR, 56 words and 28 nonwords; Brysbaert 2013), Spanish (Lextale-Esp, 60 words and 30 nonwords, α = .96; Izura, Cuetos & Brysbaert 2014) and Mandarin (LEXTALE_CH, character-based; Chan & Chang 2018).
- For advanced second-language users, LexTALE predicted comprehension better than tests built for native speakers (Vermeiren & Brysbaert 2024).

### The Ghent word-prevalence work

- **Method.** Massive online yes/no tests: Dutch, nearly 300,000 participants, about 70 words each from 53,000 (Keuleers et al. 2015); English, 221,268 people and 265,346 sessions, each seeing 67 words and 33 Wuggy-generated nonwords, scored as hits minus false alarms (Brysbaert et al. 2016; Brysbaert et al. 2019).
- **Products.** Prevalence (the share of people who know a word, probit-transformed) for 61,858 English lemmas, about 388 raters a word; UK and US prevalence correlate r = .93; prevalence correlates only r = .487 with frequency, so it is a separate measure of difficulty (Brysbaert et al. 2019). Chen's English list already carries these norms as `known_uk_pct` and `known_us_pct` (frequency-lists README).
- **Native results.** The median 20-year-old American knows about 42,000 lemmas (5th–95th percentile 27,100–51,700), or 11,100 base words; the 60-year-old median is 48,200 lemmas (Brysbaert et al. 2016).
- **Second-language results.** The non-native ranking of 61,000 words correlates r = .85 with the native one; non-natives do relatively well on academic words with cognates, worse on words of childhood and family; the authors propose 20 levels of 1,000 families in second-language order (Brysbaert, Keuleers & Mandera 2020).

### Computer-adaptive tests

- **Rasch/IRT estimation.** Gibson & Stewart (2014) propose estimating size by IRT from a non-random set of words suited to the learner, which keeps the test short and reliable.
- **Duolingo English Test.** Yes/no items with pseudowords generated by a character-level neural language model; item difficulty predicted without piloting from 6,823 CEFR-labelled words (r = .56 under cross-validation); adaptive under a Rasch-type model, stopping after 25 items; internal consistency .96, test–retest .80, correlations above .7 with TOEFL and IELTS (Settles, LaFlair & Hagiwara 2020). This is a proficiency test, not a size test, but it is the most developed public account of machine-made yes/no items.
- **Polish Vocabulary Size Test.** 30 adaptive, Rasch-calibrated items (words, multiple choice and pseudowords), about two minutes; ability converted to words with a logistic curve capped at 140,000; natives averaged 75,125 words, non-natives 7,165 (Fokin, Płużyczka & Golovin 2025): the ceiling and list drive the number.

## 2. The problem of definition

### What counts as a word

- **Family**: a base and its inflections and derivations (*effort, effortless, effortlessly*); the unit of Nation's lists and tests (Nation, VST specifications).
- **Lemma**: a base form with its inflections only (*display, displays, displayed*) (Brysbaert et al. 2016).
- **Flemma**: a lemma that ignores part of speech (one unit for *walk* as noun and verb). McLean (2018) argues from Japanese learners' knowledge of family members that the flemma suits learners better than the family; the debate continued in a 2021 set of commentaries (Laufer 2021; Gablasova & Brezina 2021; Webb 2021 "Word families and lemmas, not a real dilemma", title as cited by Laufer 2021). I could read only titles and abstracts of these.
- **Multiword units**: Brysbaert et al. (2016) estimate about 4,200 non-transparent multiword expressions for a 20-year-old, outside their lemma count.

### What counts as knowing

- Form recognition (yes/no), meaning recognition (VST, VLT), meaning recall (translation), form recall (production). Recognition yields higher counts than tasks that ask for a synonym or explanation, and receptive knowledge is roughly double productive (Brysbaert et al. 2016). All formats carry considerable error, and multiple choice over-estimates systematically (Kremmel 2017; Kremmel & Schmitt 2016).
- Learning from reading shows the same ladder: after reading a novel, meaning recognition was gained for 43% of target words, meaning recall for 14% (Pellicer-Sánchez & Schmitt 2010).

### Why estimates differ several-fold

Brysbaert et al. (2016, Table 3) collect native-speaker estimates from 9,800 to 215,000 and trace the spread to four causes: the definition (dictionary entries with names and compounds give 215,000; base words give 17,200 in Goulden, Nation & Read 1990), the task (a stricter task gave 9,800 in Milton & Treffers-Daller 2013), the starting list (German counts are larger partly because compounds are written as one word), and the population. The Cronfa record for the British study gives about 10,000 families for university entrants (Milton 2013; the record names Milton alone, Brysbaert et al. cite Milton & Treffers-Daller). A German lemma count, with each compound a lemma, gives about 73,000 for young adults (Segbers & Schroeder 2016).

### Which unit suits many languages

- Families need hand-made morphological lists; Chen's lists have them only for English, while all twelve have lemmas (frequency-lists README), as does the Ghent work.
- In German, compounds make lemma counts large (Segbers & Schroeder 2016); in Chinese and Japanese, the "word" itself needs a segmentation convention (section 6).
- My view: the lemma (or flemma) as the counting unit, with families kept as an English-only view for comparison with Nation's tests and Duo's present number, is the only choice that will carry to twelve languages. The number then differs from the current family figure and must be labelled.

## 3. Statistical methods

### Sampling from frequency bands and extrapolating

Test a fixed number of words a band and multiply (VST: 10 a band, × 100). Precision is limited by the few items a band (Stoeckel, McLean & Nation 2021); Gyllstad, McLean & Stewart (2021) argue for computing confidence intervals to set the number of items a band (I did not reach their figures). Duo already reports a range.

### Item response theory

- Rasch or 2-parameter models put readers and words on one scale; vocabulary size is then the expected number of words known over the whole list, the sum of each word's probability of being known at the reader's ability (Gibson & Stewart 2014; my wording of the sum).
- Segbers & Schroeder (2016) show a neat variant: they let "virtual lexicons" of known size, drawn from a corpus, take the test, fit the relation between score and size (cubic, R² = .99), and read off a real child's size.
- Word difficulty need not be piloted from scratch: prevalence (Brysbaert et al. 2019), frequency and model-predicted difficulty (Settles et al. 2020) can serve as priors.

### Adaptive and Bayesian testing

- Choosing the next word from the current ability estimate (Settles et al. 2020; Fokin et al. 2025). Choosing which words to test so as to predict the rest of a learner's vocabulary has been framed as graph-based active learning (Ehara et al. 2014; I read only the record).
- "Bayesian vocabulary tests" in the literature so far means something narrower: classifying productive word sets as native or advanced learner (Meara & Miralpeix 2021). I found no published Bayesian adaptive size test with a full posterior over size; Duo's ranged estimate is closer to that than anything I found.

### Signal detection for yes/no tests

Hits are corrected by false alarms on pseudowords (Meara & Buxton 1987; Huibregtse, Admiraal & Meara 2002). The correction is only as good as the false-alarm estimate: with 20 nonwords in LexTALE, 33 of 100 items in the Ghent test and 40 of 100 in Meara & Buxton, each false alarm moves the rate by 5%, 3% and 2.5%. In Duo's sitting of 40 with 4 invented words, one false alarm moves it by 25%, and the 40 invented words are a fixed set that a reader who sits the test often, or reads the code, will learn (from `vocabtest.py`). Settles et al. (2020) generate pseudowords by a neural model, so the pool is effectively endless.

### Capture–recapture and species richness

- Efron & Thisted (1976) estimated from the frequencies of Shakespeare's 31,534 word types that he knew at least about 35,000 more words than he used. This is the size of a writer's productive vocabulary, not a reader's receptive one.
- Meara & Olmos Alcoy (2010) proposed capture–recapture, from ecology, for learners' productive vocabulary, as a preliminary test.
- Hidaka (2016) proposes an estimator of the latent number of word types in children's growing corpora.
- I found no application to receptive vocabulary from reading. In my view the closest ecological analogue to Duo's reading model is the occupancy model with imperfect detection (each family a "site", each book that contains it a "visit", the capture a detection with probability below one) (from memory, unverified: MacKenzie and colleagues, early 2000s). Duo's fitted capture probability of 0.73 for an unknown family (service README) is such a detection probability.

### Evidence from reading behaviour

- **Look-ups.** The DLU dataset records which content words learners clicked to look up while reading news on Read&Improve (260,000 tokens, about 8,800 look-ups). A feature ensemble predicted look-ups with AUC 79.2%; frequency alone 72.5%; the best prompted LLM only 57.5% (Strohmaier et al. 2025).
- **Readers marking unknown words.** In a small study, five Thai learners underlined unknown words on a graded-reader page; of the words they left unmarked, 80–90% (mean about 85%) could be translated, so all overrated their knowledge (Wan-a-rom 2010). Duo's own record gives the other side of the error: about 27% of unknown families are never captured (service README). I found no large study of the reliability of marking.
- **Commercial practice.** LingQ counts the words a reader marks known (LingQ support page); I found no validation.
- **Anki logs.** A 2026 paper predicts each learner's "learning burden" (reviews needed to reach 14-day FSRS stability) from Anki logs; the word itself explained at most about 15% of the variance, frequency about 1% (Diachenko & McCrae 2026). This bears on using Duo's Anki history as evidence of difficulty: it is mostly about the learner and the timing, not the word.

### Rates of incidental learning from reading

- About 15% of unknown words met in normal reading are learnt, in a meta-analysis of 20 experiments with first-language readers (Swanborn & de Glopper 1999).
- In a graded reader, meaning of 4.6 of 25 target words was recalled straight after reading and 0.9 three months later; no word met fewer than eight times kept its meaning (Waring & Takaki 2003).
- In an authentic novel, learning rose sharply at ten or more encounters: meaning recall 7% for 1–8 encounters, 55% for 10 or more (Pellicer-Sánchez & Schmitt 2010).
- Learners who knew more learnt more from extensive reading (Webb & Chang 2015).
- The correlation of number of encounters with learning in a meta-analysis is moderate (Uchihara, Webb & Yanagisawa 2019; r = .34 from memory, unverified).

## 4. Coverage

- At 98% of running words known, most learners comprehended a fiction text adequately; at 95% few did; at 80% none (Hu & Nation 2000, as summarised by Nation 2006).
- Reaching 98% needs about 8,000–9,000 families plus proper nouns for novels and newspapers, 6,000–7,000 for speech; 95% needs about 4,000 for novels and newspapers and 3,000 for speech (Nation 2006).
- Laufer & Ravenhorst-Kalovski (2010) give an optimal threshold of about 8,000 families (98%) and a minimal one of 4,000–5,000 (95%), and found small vocabulary gains helped comprehension even where coverage barely changed.
- A replication of Hu & Nation with 104 Sri Lankan adults could not fully reproduce the original (Kremmel, Indrarathne, Kormos & Suzuki 2023). The thresholds are guides, not laws.
- For Duo: coverage of a given book can be computed directly from the book's text and the reader's estimated known set, which is a more useful number for a reader than a size.

## 5. A test conditioned on a book the reader has read

### The idea

Take a public-domain book the user says they have read; draw test words from it; use the fact that the reader met each word (a known number of times, in known sentences) and, where available, whether they marked it as unknown.

### Closest published work

- **Pre- and post-tests of words drawn from the texts learners read**, in studies of incidental learning: graded readers (Waring & Takaki 2003; Webb & Chang 2015, 100 target words a term tested three times over 37 weeks) and a whole novel (Pellicer-Sánchez & Schmitt 2010). These measure learning of chosen target words, not size.
- **Readers' marking compared with a test on the same text** (Wan-a-rom 2010), on one page with five learners.
- **Look-up prediction from reading logs** (Strohmaier et al. 2025) and **learner-specific word difficulty**, a Rasch extension in which a reader may know words of his interests regardless of their general difficulty (Ehara et al. 2018).

### What would be new

- The book as a **sampling frame of words certainly met**, with frequency in the book and in the language both known, so that "met but not known" can be told apart from "never met".
- The reader's own capture as a **second, imperfect detector**, whose sensitivity is estimated per reader by testing a sample of words they met and did not capture (Duo already does this with six such words a sitting).
- **Repetition across books and over time** in one reader, giving a growth curve with known exposure: in effect a naturalistic, long-term version of the incidental-learning studies above.
- Possibly **one model across languages**, using lemma lists for each.

### Threats to validity

- [ ] **Learning during reading confounds prior knowledge.** A word known at test may have been learnt from the book (section 3 rates). The test then measures knowledge after the book, which is what a growth curve wants but not what "known before" means.
- [ ] **The frame is not a fair sample of a band.** Books are the reader's choice, and their rare words cluster by topic; Duo's README already says so of its met families.
- [ ] **Context support.** A word understood in its sentence may not be known out of it; a decontextualised item and a reading item test different things.
- [ ] **The claim to have read the book** cannot be checked for other users.
- [ ] **Testing effects.** Each test exposes words and teaches the test; a reader who also designs the test knows its pseudowords.
- [ ] **Ceiling.** For an advanced reader most words in most books are known, so items must be drawn from the book's rare words, where the frame is thinnest.
- [ ] **Imperfect marking in both directions**: unknown words left unmarked (about 27% in Duo) and known words marked for other reasons (a new sense, a half-known word).
- [ ] **Proper nouns, invented words and dialect** in fiction must be removed from the frame.

## 6. Other languages

| Language | What exists | Particular problems |
|---|---|---|
| French | LEXTALE_FR (Brysbaert 2013); Meara & Buxton's original yes/no test was in French (1987); a context-aligned 2,000-word test for school learners in England (Dudley, Marsden & Bovolenta 2024, record only) | Elision and clitics need lemmatising (Chen's list groups *la/les/l'* under *le*, README) |
| Spanish | Lextale-Esp, 90 items, α = .96, correlation with self-rated proficiency .73 for second-language speakers (Izura, Cuetos & Brysbaert 2014) | Rich verb inflection: lemma unit essential |
| German | LexTALE German version, not normed (as reported by Izura et al. 2014); a VLT-style receptive VST of 150 items on the Routledge frequency dictionary, α = .96 (Caglia & Tschirner 2025); corpus-and-IRT size estimates for children to adults (Segbers & Schroeder 2016) | Compounds written as one word: about 60% of the 8,000 commonest words are formed by word formation (Caglia & Tschirner 2025, citing Tschirner 2019); counting compounds as lemmas inflates size |
| Chinese | LEXTALE_CH, character-based (Chan & Chang 2018); LexCH, 96 words and 48 nonwords, word-based, KR-20 .93, native teenagers only (Qi, Teng & Fu 2024); MELD-SCH lexical-decision megastudy of 12,578 words and matched pseudowords (Tsang et al. 2018) | Characters versus words: LexCH's authors argue character tests do not map onto word knowledge; most words are two-character compounds (10,022 of MELD-SCH's 12,578); no spaces, so the unit depends on segmentation |
| Japanese | Vocabulary Size Test for Reading Japanese (VSTRJ-50K); Japanese university students know about 40,000 words (Sato, KAKEN report); learners of Chinese background estimated at 30,000+, others under 20,000 (Matsushita et al. 2021); LexJP, preprint (Suzukida & Saito 2024); JALEX lexical-decision database, 5,736 words (Ota & Mochizuki 2025) | Three scripts and no spaces: word units need a convention (NINJAL's short and long unit words, BCCWJ); kanji make words of Chinese origin much harder for non-Chinese/Korean readers and easier for Chinese ones (Ide et al. 2023), so item difficulty depends on the first language, which also broke unidimensionality in VSTRJ (Matsushita et al. 2021) |

For Chen specifically (my view): Chinese is his first language, so a Chinese test is a native-speaker measurement with ceiling problems; Japanese difficulty for him will be far from published averages because of kanji transfer; French is the language where his reading and test evidence would be most like English.

## 7. Large language models (2023–2026)

- **Grading word difficulty.** Zero-shot, six models across five languages showed "moderate but stable" agreement with CEFR word lists; GPT-4o was best (Spearman ρ 0.48 for English); generating graded lists was weak, with non-words, inflected forms and words of other languages (Alfter 2024).
- **With norms to learn from.** GPT-4o's zero-shot age-of-acquisition estimates correlated r = .82 with human norms; a model fine-tuned on 2,000 human ratings reached r = .92 (Green et al. 2025).
- **Difficulty for a given first language.** In the BEA 2026 shared task (productive difficulty for Chinese, German and Spanish learners, from British Council data), fine-tuned LLM ensembles did best; production frequency was the most consistent feature (Nohejl et al. 2026, a participant's paper).
- **Word use in context.** LLMs chose the right English Vocabulary Profile sense 78–84% of the time and helped most on ambiguous words; a part-of-speech baseline did as well on unambiguous ones (Bannò, Knill & Gales 2025).
- **Items and distractors.** GPT-3.5 cloze items: 75% of stems and 67% of distractors acceptable; the commonest fault, distractors that were also right answers (Wang et al. 2024). ChatGPT distractors for 142 advanced learners gave low reliability, and re-prompting did not fix them (Malec 2024). An iterative method with self-review still left 8 of 90 distractors judged possibly correct by students (ISSR, PMLR vol. 304; author list not verified).
- **Look-ups.** Prompted LLMs predicted which words a reader would look up worse than word frequency did (Strohmaier et al. 2025).

In short: useful for difficulty priors (after calibration), sense choice and drafting items; every generated item needs a check.

## 8. What a study of research standard would need

- [ ] **A stated purpose, test-taker population and construct, and an explicit interpretation of scores**; validation evidence released with the test, and a user's manual (Schmitt, Nation & Kremmel 2020).
- [ ] **Validation under a recognised framework**, as Webb, Sasao & Ballance (2017) did under Messick's aspects: content, substantive, structural, generalisability and external.
- [ ] **Validation against established tests**: for English, the VST and a meaning-recall test; LexTALE as a quick anchor; for prevalence-based estimates, the Ghent norms.
- [ ] **Reliability**: internal (Rasch or KR-20), test–retest over a short interval, and equivalence of forms.
- [ ] **Participants**: an n-of-1 longitudinal case study is publishable as such; a validation study needs dozens to hundreds (Webb et al. 2017 used 250 for equivalence).
- [ ] **Consent and data protection** for data from an app's users: informed consent for research use, separate from use of the app, and ethical approval through an institution (from memory, unverified: UK GDPR and university ethics practice). Chen as both researcher and participant must be declared.
- [ ] **Venues** (all in the references): *Language Testing*, *Language Assessment Quarterly*, *Studies in Second Language Acquisition*, *Reading in a Foreign Language*; *Behavior Research Methods* for instruments and norms; the BEA and NLP4CALL workshops for computational work.

## 9. The decisions to make first

Options and trade-offs; preferences marked "my view".

1. **Unit.** Family (comparable with Nation and Duo today, English only) / lemma or flemma (every language, comparable with Ghent; larger numbers) / both, with one as the model's unit. My view: lemma as the unit, family as an English display.
2. **Construct.** Form recognition (fast, many items, overstates use) / meaning recognition (VST-like; guessing) / meaning recall (closest to reading, slow to mark unless a model marks it). My view: report form recognition and meaning-checked knowledge as two numbers, not one blend.
3. **Item format.** Yes/no with pseudowords, a proper share of them and a pool that does not run out / multiple choice from the dictionary / typed recall checked by a model. Trade-off: speed against depth; the more items need a model to mark, the more the marking itself needs validating.
4. **Sampling and adaptivity.** Fixed bands (simple, comparable, imprecise in rare bands) / adaptive by IRT with prevalence and frequency as difficulty priors (short, precise; harder to explain) / book-framed sampling (personal, but biased frames). My view: adaptive over the whole list, with book-framed items as a separate stream that calibrates the reading model.
5. **How reading and test evidence combine.** Separate numbers / one joint model in which test answers, captures and Anki states are all observations of the same latent knowledge (what Duo partly does) / test only. Trade-off: the joint model uses everything but its assumptions (capture probability, `rho`) carry into the number.
6. **Which languages first.** English (instruments, norms and Chen's history all exist) / French (yes/no tests and lists exist; Chen reads it) / Chinese and Japanese (unit and script questions are open research). My view: English to validate the method, then French; Chinese and Japanese only after the unit question is settled.

## What was and was not done

- Read the rules and brief; read the vocabulary sections of the service's README and the invented-word and scoring code of `vocabtest.py`, and the head of the frequency-lists README. Nothing was run, nothing written but this report and scratch files in `$HOME/work/S-05/`; no Bear, Anki or vocabulary tool used; no git.
- WebSearch and WebFetch only. Most papers were read as abstracts or publisher pages; about fifteen were read in full text, through the fetch tool's summaries (so exact wording was not checked).
- Not reached: Huibregtse et al. 2002 and Mochida & Harrington 2006 (site errors), the figures of Gyllstad et al. 2015 and 2021, Uchihara et al. 2019 (figure from memory), the 2021 unit debate in full, occupancy models (from memory).
- Unsure: volume and page details marked "unverified" below; the ISSR authors; whether Milton 2013 is Milton alone or with Treffers-Daller.
## References

Volume and page details marked "(unverified)" are from memory or inferred from a DOI; everything else was seen on the page given.

- Alfter, D. (2024). Out-of-the-box graded vocabulary lists with generative language models: Fact or fiction? *Proc. 13th Workshop on NLP for Computer Assisted Language Learning (NLP4CALL 2024)*, 1–19. https://aclanthology.org/2024.nlp4call-1.1.pdf
- Bannò, S., Knill, K. M., & Gales, M. J. F. (2025). Exploiting the English Vocabulary Profile for L2 word-level vocabulary assessment with LLMs. arXiv:2506.02758 (venue not verified). https://arxiv.org/abs/2506.02758
- Beglar, D. (2010). A Rasch-based validation of the Vocabulary Size Test. *Language Testing* 27(1), 101–118 (unverified; reported via Nation, VST specifications).
- Brysbaert, M. (2013). LEXTALE_FR: A fast, free, and efficient test to measure language proficiency in French. *Psychologica Belgica* 53(1), 23–37 (title and pages unverified). https://doi.org/10.5334/pb-53-1-23
- Brysbaert, M., Keuleers, E., & Mandera, P. (2020). Which words do English non-native speakers know? New supernational levels based on yes/no decision. *Second Language Research*. https://doi.org/10.1177/0267658320934526
- Brysbaert, M., Mandera, P., McCormick, S. F., & Keuleers, E. (2019). Word prevalence norms for 62,000 English lemmas. *Behavior Research Methods* 51, 467–479. https://doi.org/10.3758/s13428-018-1077-9
- Brysbaert, M., Stevens, M., Mandera, P., & Keuleers, E. (2016). How many words do we know? Practical estimates of vocabulary size dependent on word definition, the degree of language input and the participant's age. *Frontiers in Psychology* 7, 1116. https://doi.org/10.3389/fpsyg.2016.01116
- Caglia, D., & Tschirner, E. (2025). Assessing the German vocabulary size of elementary school students in Graubünden, Switzerland. *Swiss Journal of Educational Research* 47(2), 188–201. https://doi.org/10.24452/sjer.47.2.9
- Chan, I. L., & Chang, C. B. (2018). LEXTALE_CH: A quick, character-based proficiency test for Mandarin Chinese. *Proc. 42nd Boston University Conference on Language Development*, 114–130. https://open.bu.edu/items/7db7ad55-05bb-48c2-aedf-7b132854dfe9
- Diachenko, M., & McCrae, J. P. (2026). Predicting personalized vocabulary learning burden from intralexical and interlexical factors. *Proc. NLP4CALL 2026*, 140–159. https://aclanthology.org/2026.nlp4call-1.12.pdf
- Dudley, Marsden & Bovolenta (2024). A context-aligned Two Thousand Test: toward estimating high-frequency French vocabulary knowledge (record only). https://eprints.whiterose.ac.uk/211470/
- Efron, B., & Thisted, R. (1976). Estimating the number of unseen species: How many words did Shakespeare know? *Biometrika* 63(3), 435–447.
- Ehara, Y., Miyao, Y., Oiwa, H., Sato, I., & Nakagawa, H. (2014). Formalizing word sampling for vocabulary prediction as graph-based active learning. *Proc. EMNLP 2014*, 1374–1384. https://doi.org/10.3115/v1/D14-1143
- Ehara, Y., Sato, I., Oiwa, H., & Nakagawa, H. (2018). Mining words in the minds of second language learners for learner-specific word difficulty. *Journal of Information Processing* 26, 267–275. https://doi.org/10.2197/ipsjjip.26.267
- Fokin, D., Płużyczka, M., & Golovin, G. (2025). The Polish vocabulary size test: A novel adaptive test for receptive vocabulary assessment. *Behavior Research Methods* 57, 254. https://doi.org/10.3758/s13428-025-02775-3
- Gablasova, D., & Brezina, V. (2021). Words that matter in L2 research and pedagogy: A corpus-linguistics perspective. *Studies in Second Language Acquisition* 43(5), 958–961. https://doi.org/10.1017/S027226312100070X
- Gibson, A., & Stewart, J. (2014). Estimating learners' vocabulary size under item response theory. *Vocabulary Learning and Instruction* 3(2). https://doi.org/10.7820/vli.v03.2.gibson.stewart
- Goulden, R., Nation, P., & Read, J. (1990). How large can a receptive vocabulary be? *Applied Linguistics* 11(4), 341–363 (volume and pages unverified; figure via Brysbaert et al. 2016).
- Green, C., Kong, A. P.-H., Brysbaert, M., & Keogh, K. (2025). Crowdsourced and AI-generated age-of-acquisition (AoA) norms for vocabulary in print. *Behavior Research Methods* 57(11), 304. https://doi.org/10.3758/s13428-025-02843-8
- Gyllstad, H., McLean, S., & Stewart, J. (2021). Using confidence intervals to determine adequate item sample sizes for vocabulary tests: An essential but overlooked practice. *Language Testing* (volume unverified). https://doi.org/10.1177/0265532220979562
- Gyllstad, H., Vilkaitė, L., & Schmitt, N. (2015). Assessing vocabulary size through multiple-choice formats: Issues with guessing and sampling rates. *ITL – International Journal of Applied Linguistics* 166(2), 278–306. https://doi.org/10.1075/itl.166.2.04gyl
- Hidaka, S. (2016). Estimating the latent number of types in growing corpora with reduced cost–accuracy trade-off. *Journal of Child Language* 43(1), 107–134. https://doi.org/10.1017/S0305000915000094
- Hu, M., & Nation, I. S. P. (2000). Unknown vocabulary density and reading comprehension. *Reading in a Foreign Language* 13(1), 403–430 (volume and pages unverified). https://scholarspace.manoa.hawaii.edu/items/dfe724c0-c66f-4afe-9164-d6c6a59585d4/full
- Huibregtse, I., Admiraal, W., & Meara, P. (2002). Scores on a yes–no vocabulary test: Correction for guessing and response style. *Language Testing* 19(3), 227–245 (from memory, unverified; cited by Lemhöfer & Broersma 2012).
- Ide, Y., Mita, M., Nohejl, A., Ouchi, H., & Watanabe, T. (2023). Japanese lexical complexity for non-native readers: A new dataset. arXiv:2306.17399 (venue not verified). https://arxiv.org/pdf/2306.17399
- Izura, C., Cuetos, F., & Brysbaert, M. (2014). Lextale-Esp: A test to rapidly and efficiently assess the Spanish vocabulary size. *Psicológica* 35, 49–66. https://www.uv.es/revispsi/articulos1.14/3IZURA.pdf
- Keuleers, E., Stevens, M., Mandera, P., & Brysbaert, M. (2015). Word knowledge in the crowd: Measuring vocabulary size and word prevalence in a massive online experiment. *Quarterly Journal of Experimental Psychology* 68(8), 1665–1692. https://doi.org/10.1080/17470218.2015.1022560
- Kremmel, B. (2017). *Development and initial validation of a diagnostic computer-adaptive profiler of vocabulary knowledge*. PhD thesis, University of Nottingham. https://core.ac.uk/download/159766533.pdf
- Kremmel, B., & Schmitt, N. (2016). Interpreting vocabulary test scores: What do various item formats tell us about learners' ability to employ words? *Language Assessment Quarterly* (volume unverified; cited in Kremmel 2017).
- Kremmel, B., Indrarathne, B., Kormos, J., & Suzuki, S. (2023). Unknown vocabulary density and reading comprehension: Replicating Hu and Nation (2000). *Language Learning*. https://eprints.lancs.ac.uk/id/eprint/210922
- Laufer, B. (2021). Lemmas, flemmas, word families, and common sense. *Studies in Second Language Acquisition* 43(5), 965–968. https://doi.org/10.1017/S0272263121000656
- Laufer, B., & Ravenhorst-Kalovski, G. C. (2010). Lexical threshold revisited: Lexical text coverage, learners' vocabulary size and reading comprehension. *Reading in a Foreign Language* 22(1), 15–30. https://nflrc.hawaii.edu/rfl/item/206
- Lemhöfer, K., & Broersma, M. (2012). Introducing LexTALE: A quick and valid Lexical Test for Advanced Learners of English. *Behavior Research Methods* 44(2), 325–343. https://doi.org/10.3758/s13428-011-0146-0
- LingQ. Understanding LingQ statistics (support page). https://lingq-support.groovehq.com/help/understanding-lingq-statistics
- Malec, W. (2024). Investigating the quality of AI-generated distractors for a multiple-choice vocabulary test. *Proc. 16th CSEDU, vol. 1*, 836–843. https://doi.org/10.5220/0012762400003693
- Matsushita, T., Sato, N., Sasao, Y., Tajima, M., & Hashimoto, M. (2021). Vocabulary size and kanji knowledge of Japanese as a second language. *Journal of Japanese Language Teaching* 178, 139–153. https://doi.org/10.20721/nihongokyoiku.178.0_139
- McLean, S. (2018). Evidence for the adoption of the flemma as an appropriate word counting unit. *Applied Linguistics* 39(6), 823–845.
- Meara, P., & Buxton, B. (1987). An alternative to multiple choice vocabulary tests. *Language Testing* 4(2), 142–154. https://doi.org/10.1177/026553228700400202
- Meara, P., & Miralpeix, I. (2021). Bayesian vocabulary tests. *VIAL: Vigo International Journal of Applied Linguistics* 18, 177–204. https://diposit.ub.edu/items/1dea2ada-020e-4fec-9de9-ba2e40b94af0/full
- Meara, P., & Olmos Alcoy, J. C. (2010). Words as species: An alternative approach to estimating productive vocabulary size. *Reading in a Foreign Language* 22(1), 222–236. https://nflrc.hawaii.edu/rfl/item-detail/217
- Milton, J. (2013) [cited by Brysbaert et al. 2016 as Milton & Treffers-Daller 2013]. Vocabulary size revisited: The link between vocabulary size and academic achievement. *Applied Linguistics Review* 4(1) (issue unclear in the record), 151–172. https://cronfa.swansea.ac.uk/Record/cronfa13625
- Nation, I. S. P. (2006). How large a vocabulary is needed for reading and listening? *Canadian Modern Language Review* 63(1), 59–82. https://www.wgtn.ac.nz/__data/assets/pdf_file/0018/1626120/2006-How-large-a-vocab.pdf
- Nation, I. S. P. Vocabulary Size Test: information and specifications (Victoria University of Wellington). https://www.wgtn.ac.nz/lals/resources/paul-nations-resources/vocabulary-tests/the-vocabulary-size-test/Vocabulary-Size-Test-information-and-specifications.pdf
- Nation, I. S. P., & Beglar, D. (2007). A vocabulary size test. *The Language Teacher* 31(7), 9–13 (volume and pages unverified). https://openaccess.wgtn.ac.nz/articles/journal_contribution/A_vocabulary_size_test/12552197
- NINJAL. BCCWJ: morphological information (short and long unit words). https://clrd.ninjal.ac.jp/bccwj/en/morphology.html
- Nohejl, A., Wu, X., Ide, Y., Riera Machin, M. A., Chang, Y.-N., & Yanaka, H. (2026). Sakura at BEA 2026 Shared Task 1: What makes vocabulary difficult? arXiv:2605.14257. https://arxiv.org/pdf/2605.14257
- Ota, N., & Mochizuki, M. (2025). JALEX: Japanese version of lexical decision database. *Frontiers in Language Sciences* 3, 1506509. https://doi.org/10.3389/flang.2024.1506509
- Pellicer-Sánchez, A., & Schmitt, N. (2010). Incidental vocabulary acquisition from an authentic novel: Do *Things Fall Apart*? *Reading in a Foreign Language* 22(1), 31–55. https://core.ac.uk/download/323109991.pdf
- Qi, S., Teng, M. F., & Fu, A. (2024). LexCH: A quick and reliable receptive vocabulary size test for Chinese learners. *Applied Linguistics Review* 15(2), 643–670. https://doi.org/10.1515/applirev-2022-0006
- Sato, N. (2015–2018). Development of Japanese vocabulary tests for globalization. KAKEN 15K02631, final report. https://kaken.nii.ac.jp/report/KAKENHI-PROJECT-15K02631/15K02631seika
- Schmitt, N., Nation, P., & Kremmel, B. (2020). Moving the field of vocabulary assessment forward: The need for more rigorous test development and validation. *Language Teaching* 53(1), 109–120. https://doi.org/10.1017/S0261444819000326
- Segbers, J., & Schroeder, S. (2016, online). How many words do children know? A corpus-based estimation of children's total vocabulary size. *Language Testing*. https://doi.org/10.1177/0265532216641152
- Settles, B., LaFlair, G. T., & Hagiwara, M. (2020). Machine learning–driven language assessment. *Transactions of the ACL* 8, 247–263. https://doi.org/10.1162/tacl_a_00310
- Stewart, J., Stoeckel, T., McLean, S., Nation, P., & Pinchbeck, G. G. (2021). What the research shows about written receptive vocabulary testing: A reply to Webb. *Studies in Second Language Acquisition* 43(2), 462–471. https://doi.org/10.1017/S0272263121000437
- Stoeckel, T., McLean, S., & Nation, P. (2021). Limitations of size and levels tests of written receptive vocabulary knowledge. *Studies in Second Language Acquisition* 43(1), 181–203. https://doi.org/10.1017/S027226312000025X
- Strohmaier, D., Tyen, G., Gu, H., Nicholls, D., Yuan, Z., & Buttery, P. (2025). DLU: Dictionary look-up data and prediction. *Proc. CoNLL 2025*, 481–501. https://preview.aclanthology.org/acl25-workshop-ingestion/2025.conll-1.32.pdf
- Suzukida, Y., & Saito, K. (2024). LexJP: A test to efficiently assess vocabulary knowledge of Japanese. Preprint, SSRN. https://doi.org/10.2139/ssrn.5065871
- Swanborn, M. S. L., & de Glopper, K. (1999). Incidental word learning while reading: A meta-analysis. *Review of Educational Research* 69(3), 261–. https://doi.org/10.3102/00346543069003261
- Tsang, Y.-K., Huang, J., Lui, M., Xue, M., Chan, Y.-W. F., Wang, S., & Chen, H.-C. (2018). MELD-SCH: A megastudy of lexical decision in simplified Chinese. *Behavior Research Methods* 50, 1763–1777. https://doi.org/10.3758/s13428-017-0944-0
- Uchihara, T., Webb, S., & Yanagisawa, A. (2019). The effects of repetition on incidental vocabulary learning: A meta-analysis of correlational studies. *Language Learning*. https://doi.org/10.1111/lang.12343 (figure r = .34 from memory, unverified)
- Vermeiren, H., & Brysbaert, M. (2024). How useful are native language tests for research with advanced second language users? *Bilingualism: Language and Cognition* 27(1), 204–213. https://doi.org/10.1017/S1366728923000421
- Wan-a-rom, U. (2010). Self-assessment of word knowledge with graded readers: A preliminary study. *Reading in a Foreign Language* 22(2), 323–338. https://core.ac.uk/download/323110009.pdf
- Wang, Q., Rose, R., Orita, N., & Sugawara, A. (2024). Automated generation of multiple-choice cloze questions for assessing English vocabulary using GPT-turbo 3.5. arXiv:2403.02078. https://arxiv.org/html/2403.02078v1
- Waring, R., & Takaki, M. (2003). At what rate do learners learn and retain new vocabulary from reading a graded reader? *Reading in a Foreign Language* 15(2), 130–163. https://www.wgtn.ac.nz/__data/assets/pdf_file/0008/1626146/Waring-Takaki-2003.pdf
- Webb, S. (2021). A different perspective on the limitations of size and levels tests of written receptive vocabulary knowledge. *Studies in Second Language Acquisition* 43(2), 454–461. https://doi.org/10.1017/S0272263121000449
- Webb, S., & Chang, A. C.-S. (2015). How does prior word knowledge affect vocabulary learning progress in an extensive reading program? *Studies in Second Language Acquisition* 37(4), 651–675. https://doi.org/10.1017/S0272263114000606
- Webb, S., Sasao, Y., & Ballance, O. (2017). The updated Vocabulary Levels Test: Developing and validating two new forms of the VLT. *ITL – International Journal of Applied Linguistics* 168(1), 33–69. https://doi.org/10.1075/itl.168.1.02web
- ISSR: Iterative selection with self-review for vocabulary test distractor generation (2025). *PMLR* 304 (authors not verified). https://proceedings.mlr.press/v304/liu25a.html
- Duo sources read: `duo-service/README.md` (sections "The vocabulary estimate" and "The test"), `duo-service/src/duo_service/vocabtest.py`, `frequency-lists/v1/README.md`.
