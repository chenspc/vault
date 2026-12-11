# Duo: vocabulary testing, the decisions to make (for your comments)
#gofrado/duo

*From the lead chat (Claude Fable 5.2), 23 November 2026. It draws on three reports of today and on your answer 7 in the questions note: "Duo: the modern frequency lists on your record" (S-03), "Duo: other forms for the vocabulary model" (S-04) and "Duo: how vocabulary size is measured, a survey" (S-05). Each point gives what was found, the options, and my view. Write under "Your answer" at any length. Nothing in the estimate or the model changes until you have answered: that stays under your rule of discussion first. The reports' numbers are theirs; where I checked one, the note at the top of that report says so.*

## 1. What the number can honestly claim today

- The centre hardly depends on the form of the model. Before any learning, the service's form gives 12,263 families known, and the form that fits your record best gives 12,094.
- The range is too narrow. The forms that fit well run from about 11,500 to 14,100, and that spread is not in the range the app shows. S-04's fair statement: about 12,000 to 13,000, with a range of roughly 10,000 to 15,500 until a test narrows it.
- The service's form predicts poorly book by book: with a book left out, it predicts 45% more captures than happened (4,385 against 3,014 over eight books).
- These are figures before learning. They are not the number the app shows, which adds what Anki and the tests say.

**My view:** widen the range the app shows now, so that it includes the spread between forms, and say so in its words. Leave the form of the model alone until the experiment in point 2 has been run.

**Your answer:**

## 2. An experiment that would settle the largest doubt

- The capture record cannot answer one question: a rare word that you met once and did not capture, was it known, or unknown and let pass? Two forms that fit almost equally well differ by about 1,080 families on this alone.
- The test S-04 proposes: 100 families from bands 10 to 16 that you met once in the fifteen books and never captured, each checked for meaning. The forms predict that you know 46 to 52% of them, or 65 to 73%. A hundred items measure the share to about ±10 points, enough to tell the two apart. Fifty more from bands 17 and up, and fifty from bands 10 to 16 met twice or more, would sharpen it.
- It is also the smallest version of your idea of a test made from books you have read.

**Options:**
- A. A piece for the builder: the app's test takes a list drawn this way, with a choice of meanings for every word (today only some words have one), over four or five sittings.
- B. First look at the answers already on file from your 40-word tests. Each sitting asks up to six such families, so there may be some evidence already. For that I need the service's data folder connected to this chat, as the builder chat has it. I would read only the file of test answers.

**My view:** B first, since it costs nothing, then A. The forms' predictions are written down in S-04's report, dated today, before the test: keep it that way, so that the result counts as a prediction tested.

**Your answer:**

## 3. The unit: family or lemma

- On your record the family wins clearly. For the same 20,056 lemmas you met, the band of the lemma's family predicts whether you captured it far better (AUC 0.80 to 0.81) than the lemma's own band (0.68). You rarely capture a derived form of a family you know.
- The survey pulls the other way. Only the lemma exists for all twelve languages. Counting families is known to over-estimate for learners, who do not know every derived form. Published figures for adult native speakers run from about 10,000 families to 42,000 lemmas, so a number means nothing without its unit.

**Options:** the family (English only); the lemma; or both, with one as the model's unit.

**My view:** both, each named wherever it is shown. For your English estimate the family stays the model's unit, because it fits you, with a count in lemmas beside it. For other languages, and for other users, the lemma is the unit: the assumption behind families holds for a reader at your level and not for a learner.

**Your answer:**

## 4. What knowing a word means: one number or two

- A yes/no test measures whether you recognise the written form. A choice of meanings, or a typed meaning, measures more, and is closer to what reading needs. The two can differ several-fold.
- Duo's test asks "do you know it?" of every word, and gives a choice of meanings for only some. A yes that is not checked counts for less when the sitting's checks go badly. The survey advises reporting recognition and meaning as two numbers, not one blend.

**My view:** the headline is words whose meaning you can show; recognition of the form is shown as a second, larger number.

**Your answer:**

## 5. Invented words in Duo's test

- A sitting has 4 invented words among 40 items. Published yes/no tests give a third or more of their items to them. With four, one false claim moves the correction by a quarter.
- They come from a fixed list of 40 in the service's code, which you will come to recognise.

**My view:** raise them to about a third of a sitting and draw them from a much larger pool. Invented words made by a model need review (published trials rejected a quarter to a third). A small piece for the builder.

**Your answer:**

## 6. Re-banding with the modern lists

- The modern data improves Nation's families a little when they stay families: AUC 0.721 to 0.736 on your record, and in the service's model the capture chance falls from 0.735 to 0.675.
- The service's own index of families is older than Nation's version 1.3.0, leaves out his list of compounds, and puts 13 families one band off.
- The modern list has defects of its own (common words dropped as names; *crabbed* filed under *crab*), now reported to the lists chat.

**Options:** re-band now; or wait for the lists' corrections and their form-to-lemma export.

**My view:** wait for the export and the corrections. Then one piece for the builder: bring the index up to version 1.3.0 and carry the modern band beside Nation's, so that both can be compared before the estimate switches.

**Update, 23 November 19:10: the corrections and the export have arrived (v1.1).** I checked them: the words dropped as names are back, *crabbed* and its kind are words of their own, and each language has a form-to-lemma file that agrees with its forms file row for row. S-03's scripts run again on v1.1 give the same result (family bands 0.80 and 0.81, lemma bands 0.68). So the waiting is over: if you agree with my view above, the builder's piece can be briefed.

**Update, 23 November 22:45: v1.2 is the current version.** It mends the two defects I found in v1.1: the family *null* has its headword again, and the Russian and German forms that were counted under the wrong word are under their own. The English data are otherwise the same, so the figures above stand unchanged. One thing to carry into the builder's brief: the lists chat says some columns have unclear licences (the prevalence and SUBTLEX figures among them) and must stay out of anything that could ship. The record is `frequency-lists/v1.2/NOTES-from-the-lead.md`.

**Your answer:**

## 7. Tests made from a book: the design

- What the survey found to be new in your idea: the book as a set of words certainly met; your own marking as a second, imperfect detector; and the test repeated across books and over time. It found close published work, and nothing the same.
- The threats it names: reading the book teaches some of its words, so the test measures knowledge after the book; a reader's books are not a fair sample of a band; a word understood in its sentence may not be known out of it; for an advanced reader most words are known, so items must come from a book's rare words; a user's claim to have read a book cannot be checked; names, dialect and invented words must be taken out.

**Options for a first version:**
- (a) For you: the test of words met and not captured (point 2).
- (b) For a reader with no record: a test drawn from a public-domain book, before reading (is this book within reach?) and after.

**My view:** build (a) as the experiment, and design (b) on paper once its result is in.

**Your answer:**

## 8. Research: one reader, or many

- A study of one reader over time uses what already exists: your captures, Anki's history and your tests. A validation study needs participants, consent, and an established test to compare with.

**My view:** begin with the single reader, written up as a method with its predictions stated in advance (point 2 is the first). A study with other users follows only if the app has them.

**Your answer:**

## 9. Which language after English

- The survey's view: English to prove the method, then French, where tests and lists exist; Chinese and Japanese only once the question of the unit (words, characters, scripts) is settled.

**Your answer:**

## Not in this note

Study plans, native pictures in place of web pages, and anything like a game come after the measure itself is settled. Say if you want any of them sooner.
