# Gofrado: release 0.50.0, your steps (4 December 2026)
#gofrado/releases

From the lead (Claude Fable 5.2), 4 December 2026, 00:28. The lead's chat: https://claude.ai/code/session_01AyWSDbMdy611Yg3YsR3utc

**Merged by you at 13:28 on 4 December, and read by me (under step 2). Must try and Try later are below.** Run 19 stays open until 22:00 (your word of 01:15) and builds the start of 0.51.0 meanwhile.

> [!NOTE] Claude
> **The lead, 4 December, 13:11: 0.50.0 is ready.** N-38 passed. The move ran end to end on a real database in the simulator at the release's state: twice whole in the builder's room, and once through the move and both exports in the reviewer's. The run of steps now reads the folder itself, so a move that fails or is skipped stops it; both were planted and caught. The old stop was the test tool's, not the app's: the export had been made, and its line stood below the screen's edge where the tool does not look. One thing is not as the brief asked: no room had two whole runs in a row, because the test tool in one room ends another room's run when it tidies up (the reviewer found the line; I read it). That has a piece of its own now, B-140.
> **The lead, 4 December, 11:37: a correction to my line of 11:30 below.** The move was shown at N-19 after all. The run of steps itself could not fail, as I wrote. But the builder and the reviewer each read the run's folder afterwards and found the database file and one set-aside folder with the seven files after three launches, and a picture shows no failure line where it would stand. My review of N-19 named the weaker reason, and I have corrected it. **N-38 is still needed:** that proof belongs to N-19's own state, and N-37 has since changed the move's order. I also read the move's opening code whole at the release's tip myself: the files are set aside only after the database and its mark are read back.
> **The lead, 4 December, 11:30: 0.50.0 waits for one more small piece, N-38, and I now expect it ready at about 13:15.** The release moves what "On this iPhone" keeps into the database at the first opening. The workshop's proof of that move does not stand as I said it did. N-37's check found two things. (1) The move's own run of steps in the simulator has stopped before the move since N-18 made Settings longer. The guess, not yet proven: "Export everything" ends half under the screen's edge and the tap does not take. (2) When that run did pass, at N-19, two of its lines could not fail (I read the step tool's code: they look at buttons, and what they name is text). So its passing alone did not show that the move had happened and had not fallen back to the files. My review of N-19 counted it as the proof. Whether anything else showed the move then, a helper is reading now. N-38 mends the run, makes it prove the move by the database file and the set-aside folder, and runs it at the release's tip. **If its builder finds the cause in the app and not in the steps, nothing is released until that is mended.** Nothing is merged, so nothing of yours has been moved.

> [!NOTE] Claude
> **The lead, 4 December, 05:08. The reviewer has fallen behind, and I was wrong about it last night.** A check of tonight's pieces takes 47 to 51 minutes, not the 26 to 37 of the last runs that I counted with. Three built pieces now wait for a check, and about twenty checks are still to come: about seventeen hours of one reviewer, which is to about 22:00 if nothing needs a fix. **0.50.0 will close at about 12:00 to 13:00, not 10:00 to 11:00.** (Counted again at 07:06: about 10:40 to 11:00 after all, if nothing needs a fix, because the checks of your Mac's pieces take only a quarter of an hour. The tail after it still runs to about 19:00 with one reviewer.) A second reviewer would now pay. Its change is ready and its steps are in [[Gofrado - a second reviewers room and five sessions at once your steps 4 December 2026|Gofrado: a second reviewer's room, and five sessions at once; your steps (4 December 2026)]]. It needs the runner stopped once, which I would do by letting the sessions under way end by themselves (up to about an hour). Say the word when you are up and I begin. This note fills as pieces pass. Every note: [[Gofrado - all the notes|Gofrado: all the notes]]. The plan behind most of it: [[Gofrado - cards on the phone the plan 3 December 2026|Gofrado: cards on the phone, the plan (3 December 2026)]].

## In short

- **Cards on this iPhone.** In "On this iPhone", a word Claude has explained gets "Make a card". The card is made from the meaning already saved: nothing new is sent to Claude
- **Each card has its own schedule,** worked out from your answers as Anki does with its default settings (9 in 10 remembered, 30 new cards a day). The cards' day begins at 18:00, as in your Anki, and you can change the hour
- **You review them on the page you know** from reviewing on your Mac's cards. Each answer is saved on the phone. The export gains `cards.csv` and `reviews.csv`
- **A fourth streak, Review,** counts the days you answer a card, by the cards' day. Reading, words and exercise still turn at 06:00
- **What "On this iPhone" keeps now lives in a small database on the phone.** The first time it opens after the update, it moves your things into the database, reads them back, and only then sets the old files aside. Nothing is erased
- **On your Mac:** it can now take a word captured on the phone while it was out of reach (Tailscale off on the phone), and count it on the day you captured it (your answer 131). Nothing on the phone sends such words yet: that half is held for a mend and comes in 0.51.0
- **The dictionary trial's tool, first part,** on your Mac. No Claude, no key, nothing written to your word bank or Anki
- **What it does not do:** nothing of the phone's cards goes to Anki, your word bank or your Mac. Anki stays the scheduler of your real deck. Reviewing in "On my Mac" is meant to be exactly as before

## Your steps

### 0. Before you update the phone

- [x] **"On this iPhone (try-out)":** Settings, "Export everything", then Share and save the folder to Files. It is the "before" for the first Must try, and a copy of your things outside the app

### 1. Your Mac: merge, test, deploy

- [x] Merge (one fast-forward of 16 commits, to `piece/V-08`):
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git fetch origin && git merge --ff-only origin/piece/V-08 && git push origin main
  ```
- [x] Test:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && pip install -e ".[dev]" && pytest
  ```
  Expect 2,737 tests in all and none failed. The workshop's count is 2,736 passed, 1 skipped (the one wants `zstandard`, which your venv has). It took about nine minutes on the Studio
- [x] Deploy:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ./deploy/install.sh
  ```
  Expect "Version 0.50.0" and its checks passing

### 2. The app: merge, build, onto the phone

- [x] On the MacBook, in the watcher's Terminal window: Ctrl-C
- [x] Merge (one fast-forward of 24 commits, to `piece/N-38`):
  ```
  cd ~/Code/Duo && git fetch origin && git merge --ff-only origin/piece/N-38 && git push origin main
  ```
- [x] `cd ~/Code/Duo && sh Checks/version.sh` (it says 0.50.0 (5000))
- [x] `cd ~/Code/Duo && sh Checks/build.sh mac clean` (it ends with 0 errors, 0 warnings)
- [x] `cd ~/Code/Duo && sh Checks/build.sh watch` (the watcher again)
- [x] In Xcode, run Gofrado on the phone. The project file and the package's lock file are as your commit left them; only the version's own file changes. **If Xcode has changed either by opening it, tell me before you commit it**
- [x] Tell me "merged". I then read both `main`s on GitHub, compare the MacBook's two folders with them by digest (only the files git tracks, with no git run there), and read the build's status. The workshop's count of the app's checks at this state is 9,891

> [!NOTE] Claude
> **The lead, 4 December, 13:32. You said "0.50.0 merged" at 13:28; what I read:**
> - **GitHub:** the app's `main` is `piece/N-38` (5f13787), one fast-forward of 24 commits; the service's `main` is `piece/V-08` (924983c), 16 commits. No merge commits; no address that is not `noreply` (counted, not printed)
> - **Your app folder:** all 970 tracked files are the same as on GitHub, by digest, with no git run there
> - **Your service folder:** 297 of 303 tracked files are the same by digest. **Six could not be read from here** (Dropbox answered "Resource deadlock avoided", three tries): `allbooks.py`, `auth.py`, `cardsday.py`, `cardsorder.py`, `cardspicture.py`, `streaks.py`, all in `src/duo_service/`. Each has the size it has on GitHub, none was changed by 0.50.0, and each was last modified on your disk before 1 December. So I take them as unchanged, but I did not read them. Why Dropbox refused, I do not know
> - **The Mac's build:** `build-logs/status`: mac (clean) compiled at 13:28:10, 0 errors, 0 warnings; `mac.version`: 0.50.0 (5000)
> - **Not read:** whether the deployed service says 0.50.0 (it is tailnet-only; your install's last lines say it)
> - **Branches are not to be deleted yet:** the run's pieces still build and are checked against them. I give you the delete lines when run 19 closes
> - **The lead, 4 December, 15:14: the six files could be read now.** All 303 tracked files of your service folder are the same as on GitHub, by digest. Nothing is left open in this reading
> - The two lists I compared with are in `duo-team/claude-code/_to_delete/` (`tracked-app-0.50.0.txt`, `tracked-service-0.50.0.txt`): paths and digests only, yours to delete

## Must try

- [x] **"On this iPhone (try-out)":** open Gofrado after the update and go to "On this iPhone". Then Settings, "Export everything", and open the folder in Files beside the one from step 0. Right: your thoughts, words, books and days of reading are all there; Settings gives the same counts as before, and no line that begins "Your things are safe in their files"; the export has the files of before and two more, `cards.csv` and `reviews.csv`; `thoughts.csv`, `words.csv` and `books.csv` read as they did
- [x] **"On this iPhone (try-out)":** close the app, then ask Siri to capture a thought in Gofrado (or run your shortcut). Do it once more with the phone locked. Right: each time it says the thought was saved, and both thoughts are in Capture when you open the app. If it says "Not saved", tell me. If the locked phone asks you to unlock first, that is iOS's own rule and fine
- [x] **"On this iPhone (try-out)":** in Captured words, explain a word (or take one already explained) and tap "Make a card" on its row. Right: the row says "Card made". Once every explained word has its card, "Make cards for all explained words" and the line under it go at once, without your leaving the page
- [x] **"On this iPhone (try-out)":** make five cards, open Review and tap Begin. Answer them: the right half for Good, the left for Again. Right: each answer takes one tap; a card answered Again comes back about a minute later; the last page counts answers ("6 answers." when one card came back once) and says when the next card is due; Review then lists the five under "Answered today", each with when it comes back
- [x] **"On this iPhone (try-out)":** then Settings, "Export everything", and open `reviews.csv` in Files. Right: one line for each answer you gave, and none for one you took back, with its time, its rating and how long it took
- [x] **"On this iPhone (try-out)":** Settings, "Cards". Right: "The cards' day begins at 18:00", then four plain lines, the last "Anki also spreads due days a little; this iPhone does not yet." Change the hour to 20:00, close Settings, open Review. Right: Review's streak says the cards' day begins at 20:00; Reading and Word collection do not move. Set it back to 18:00
- [x] **"On my Mac":** on Home, Anki's card, "Review on this phone", Begin, and review three cards as on any day, taking one answer back and answering it again. Right: the count of cards due goes down by three; Anki's own browser on your Mac shows those three answered today, each once; nothing of the cards made in "On this iPhone" is in Anki
- [x] **"On my Mac":** the trial tool with made-up data:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ~/.venvs/duo-service/bin/python tools/coverage_trial.py run --stub
  ```
  Right: its first line says it is a stub run; it ends with counts and "nothing was sent to Claude"; no word of yours appears. It leaves a `run-…-stub` folder in `~/Gofrado-private/coverage-trial/` and in `duo-reports/coverage-trial/`: made up, safe to delete
- [x] **"On my Mac":** the shape of your word bank's dictionary entries, which the trial's second and third parts wait for:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ~/.venvs/duo-service/bin/python tools/coverage_trial.py shape
  ```
  Right: table names, column names and counts; key paths in which headwords and ids show as "(other)" or "(many keys)". **Read what it printed before you paste it to me, and do not send it if a word of yours or a dictionary's headword stands in it**
```
cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ~/.venvs/duo-service/bin/python tools/coverage_trial.py run --stub%                        (base) % cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ~/.venvs/duo-service/bin/python tools/coverage_trial.py run --stub
A stub run: made-up words and tiny made-up sources; no network, no key, nothing sent to Claude.
The marks, fixed before any run: seed 20261126; quotas S1 70, S2 70, S3 100, S4 60
  q1_overall = 0.97
  q1_s3 = 0.9
  q1_s4 = 0.8
  q2_overall = 0.9
  q2_s3 = 0.8
  q2_s4 = 0.75
  judge_a_share = 0.85
  judge_a_items = 100
  judge_a_per_stratum = 25
  judge_b_share = 0.9
  judge_b_decoys = 30
  judge_c_share = 0.9
  judge_c_shuffled = 40
  judge_d_right = 17
  judge_d_items = 20
  judge_d_fits = 10
  judge_d_none = 10
  q3_usable_english = 0.9
  q3_usable_chinese = 0.9
  q3_as_good_as_card = 0.6
  q3_pairs = 60
  q3_pairs_per_stratum = 15
  steadiness_same = 5
  steadiness_repeats = 6
Bounds: at least 800000 English Wiktionary lines, 120000 OEWN entries, 500000 ECDICT rows; at least 6 GB free before a download
Run run-20261204-1415-stub in /Users/chen/Gofrado-private/coverage-trial
fetch: the stand-in sources (no network)
fetch: ecdict: 4 rows
fetch: oewn: 4 entries
fetch: wiktionary: 17 lines read, 15 English taken
sample: S1: 6 drawn of 6 eligible (quota 70, shortfall 64; one sense 5, several 1)
sample: S2: 5 drawn of 5 eligible (quota 70, shortfall 65; one sense 4, several 1)
sample: S3: 7 drawn of 7 eligible (quota 100, shortfall 93; one sense 6, several 1)
sample: S4: 4 drawn of 4 eligible (quota 60, shortfall 56; one sense 4, several 0)
match: 22 items to match, 0 already matched; the phrase list v1.2 present
match: 22 items matched
S1: n 6 of 6 (quota 70, shortfall 64); Q1 83.3%
S2: n 5 of 5 (quota 70, shortfall 65); Q1 80.0%
S3: n 7 of 7 (quota 100, shortfall 93); Q1 85.7%
S4: n 4 of 4 (quota 60, shortfall 56); Q1 75.0%
q1_overall: 81.8% (41.4% to 96.7%) against 97.0%: fail
q1_s3: 85.7% (48.7% to 97.4%) against 90.0%: fail, borderline
q1_s4: 75.0% (30.1% to 95.4%) against 80.0%: fail, borderline
Results written to /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-reports/coverage-trial/run-20261204-1415-stub
Done. 22 items; private files in /Users/chen/Gofrado-private/coverage-trial/run-20261204-1415-stub
Next: D-02 asks Claude; nothing was sent to Claude in this run.
(base) (main) % cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ~/.venvs/duo-service/bin/python tools/coverage_trial.py shape
The marks, fixed before any run: seed 20261126; quotas S1 70, S2 70, S3 100, S4 60
  q1_overall = 0.97
  q1_s3 = 0.9
  q1_s4 = 0.8
  q2_overall = 0.9
  q2_s3 = 0.8
  q2_s4 = 0.75
  judge_a_share = 0.85
  judge_a_items = 100
  judge_a_per_stratum = 25
  judge_b_share = 0.9
  judge_b_decoys = 30
  judge_c_share = 0.9
  judge_c_shuffled = 40
  judge_d_right = 17
  judge_d_items = 20
  judge_d_fits = 10
  judge_d_none = 10
  q3_usable_english = 0.9
  q3_usable_chinese = 0.9
  q3_as_good_as_card = 0.6
  q3_pairs = 60
  q3_pairs_per_stratum = 15
  steadiness_same = 5
  steadiness_repeats = 6
Tables (name: rows), 16 tables
  anki_state: 5485
  book_progress: 4
  card_content: 5847
  card_image: 342
  card_sense: 9725
  dictionary_entry: 6716
  event_log: 50532
  form: 6815
  lemma: 6163
  occurrence: 8548
  phrase_alias: 1108
  review_item: 5
  schema_meta: 2
  sense_seen: 1
  sqlite_sequence: 10
  zh_pinyin: 43
Columns of lemma: lemma_id, lemma, status, notes, created_at, updated_at
Columns of form: form_id, lemma_id, surface, first_seen_at
Columns of occurrence: occurrence_id, lemma_id, form_id, book_title, book_author, page_or_chapter, sentence_full, sentence_context, sentence_card, trim_metadata, sense_id, raw_phrase, captured_at, usage_note, usage_note_source, sense_dict_id, sense_pos_snap, sense_gloss_key_snap, snap_taken_at
Columns of card_sense: sense_row_id, lemma_id, sense_no, pos, gloss, zh, dict_sense_id, source, created_at, ipa
Columns of dictionary_entry: entry_id, lemma_id, homograph_idx, bundle_entry_id, headword, raw_text, structured_json, parse_confidence, source_dictionary, looked_up_at
occurrence.sense_id: a number 8404, phrase 128, false 13, empty 3, other 0
occurrence.sense_dict_id: there, filled in 7653 rows
dictionary_entry.structured_json: key paths (count), 6716 entries read, 0 unreadable; a key is named when structural, or under its parent in at least 20 entries and 1% of them, among at most 50 keys
  derivatives: 6716
  derivatives[].pos: 2635
  derivatives[].pronunciation: 2635
  derivatives[].word: 2635
  etymology: 6716
  headword: 6716
  homograph: 6716
  parse_confidence: 6716
  parse_issues: 6716
  phrases: 6716
  phrases[].definition: 1112
  phrases[].examples: 1041
  phrases[].kind: 1112
  phrases[].phrase: 1112
  pronunciation: 6716
  raw_text: 6716
  senses: 6716
  senses[].examples: 15187
  senses[].gloss: 15187
  senses[].pos: 15187
  senses[].sense_id: 15187
```

> [!NOTE] Claude
> **The lead, 4 December, 15:20. Read: your six ticks and the two prints.**
> - **The move on your own things is ticked.** That was the one thing in 0.50.0 that nobody could verify here. If any of the six lines is ticked with a doubt, write it under the line
> - **`shape`: nothing of yours is in it.** Table names, column names, counts and key names only; no word and no headword. I have copied the structure (not the stub run) into the workshop's papers so that the briefs can name it
> - **What it settles:** an Oxford entry holds a list of senses, each with an id, a part of speech, a gloss and examples (15,187 senses in 6,716 entries), and a list of phrases (1,112). **What it does not show:** that a card's sense and an entry's sense carry the same id. The names say so; no value was printed. The trial's second part counts what it cannot link, and stops that check if fewer than 80 link
> - **The stub run is right:** its first line, 22 made-up items, "nothing was sent to Claude". Its three "fail" lines mean nothing: they are the marks applied to four to seven made-up words a group
> - **The trial's second and third parts (D-02, D-03) are now queued** in the room that builds your Mac's pieces, which stood idle. They are built with stand-ins: no session calls Claude or holds a key. They are checked after 0.51.0's pieces, tonight or in the next run, and come to you in a later release
> - **Still open:** the three cards in "On my Mac", with Anki's own browser
>
> **The lead, 4 December, 15:57. You said "Finished must try for 0.50.0" at 15:55: all nine lines are ticked, with no remark beside any.** So 0.50.0 stands as tried: the move, Siri, a card made, five cards reviewed, `reviews.csv`, the hour, and three cards in "On my Mac" seen answered once each in Anki's own browser. That last one is the check that counts for the rebuilt review pages, since the workshop's own whole comparison was not made (N-36). What stays under "Not verified": a Hard answer, a mark and a flag through those pages; a review across the real 18:00; months of answers
## Across 18:00 today, if you have a quarter of an hour (asked by you at 16:16)

> [!NOTE] Claude
> **The lead, 4 December, 16:17:** Every check in the workshop sets the clock by hand. Nobody has had the app running while the real clock passed 18:00, when the cards' day turns. All of it is in "On this iPhone (try-out)"; nothing in "On my Mac" changed at its turn. Leave the hour at 18:00. Your answers of this afternoon belong to the cards' day of 3 December, which began at 18:00 yesterday.

- [x] **"On this iPhone (try-out)", at about 17:50:** open Review and note three things: the streak's number, the date the map outlines (right: 3 December), and how many cards are due. If nothing is due, make two cards now, so that there is something to answer on both sides of the hour
- [x] **"On this iPhone (try-out)", at about 17:55:** answer one card. Right: nothing about the streak or the map changes (3 December already has answers). If the last page names a next card, note its words: "today at 18:00" is right for a card due at the turn
- [x] **"On this iPhone (try-out)", from 17:59 to 18:01:** stay on Review with the app open, and touch nothing. Tell me what you see. I do not know whether the page changes by itself at 18:00 or only when you leave it and come back; nothing here has run across the hour. Either answer is useful
> I didn’t see the moment it changed. But based on my memory, after 18:00 the reviews are all for cards that are due to day,  and there was no “Answered today” until I reviewed them. 

> [!NOTE] Claude
> **The lead, 4 December, 19:12:** Read: all seven lines ticked, and your remark. **The turn is right on your phone:** after 18:00 the cards offered were those due on the new day, "Answered today" was empty until you answered, the streak took both days, and `reviews.csv` has both times. **Still not known:** whether a page left open changes by itself at 18:00; you did not see the moment, and nothing here has run across it. It does no harm either way, since the page was right when you next looked. A check that runs the streak's own turn at 17:59 and 18:01 is owed to the run after. No fault found
- [x] **"On this iPhone (try-out)", just after 18:00:** leave Review and come back (or close and open the app). Right: the map outlines 4 December; "Answered today" is empty; Home's Review row is not ticked yet; the streak has not fallen to 0; a card that said "today at 18:00" is now due
- [x] **"On this iPhone (try-out)", at about 18:05:** answer one card. Right: the streak is one longer than at 17:50, because 3 and 4 December both count now (two cards' days inside one evening is the rule, as in your Anki); Home ticks Review
- [x] **"On this iPhone (try-out)":** Settings, "Export everything", open `reviews.csv`. Right: the two answers are there with their real times, one before 18:00 and one after
- [x] **"On this iPhone (try-out)":** Home. Right: Reading, Word collection and Exercise did not move at 18:00; they turn at 06:00

## Try later

- [ ] **"On this iPhone (try-out)":** the old files were not erased. They are inside Gofrado's own storage on this iPhone, in a folder named `_files` with the day and time of the move. Nothing in the app reads them again
- [ ] **"On this iPhone (try-out)":** if Settings ever says "Your things are safe in their files on this iPhone…", the move did not happen: your things are as they were, and it is tried again at the next opening. If "On this iPhone" stays closed with a reason, the database was written and could not be read back; your files are still in their place. Tell me in either case
- [ ] **"On this iPhone (try-out)":** a word explained before this update. Right: it shows "Make a card" at once, with no new call to Claude
- [ ] **"On this iPhone (try-out)":** remove a word that has a card. Right: Review's count of cards stays the same (the card stays: your answer 134)
- [ ] **"On this iPhone (try-out)":** answer a card, then "Take back" at the top. Right: the card is shown again and only your second answer counts. Take back cannot reach the last card of a review once it is answered, as on your Mac
- [ ] **"On this iPhone (try-out)":** leave the app in the middle of a review and come back. Right: you are on the same card
- [ ] **"On this iPhone (try-out)":** Home before 18:00, on a day after you answered cards in the evening. Right: Review is ticked; on Review's map the outlined day is yesterday's date, because the cards' day began at 18:00 yesterday
- [ ] **"On my Mac":** the cog on a card while reviewing. Right: the buttons' place, Higher and Lower, and "Meanings" are as you left them before the update
- [ ] **"On my Mac":** Review, Decks, "Try answering by meanings": Begin and answer two cards. Right: it looks and behaves as before, and nothing goes to Anki
- [ ] **"On my Mac":** the trial's first part in full, when you have the time and about 3 GB to spare:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && nice ~/.venvs/duo-service/bin/python tools/coverage_trial.py run
  ```
  Right: the marks first; the download and the English extract; then counts per group and the results folder. Stopped, the same command picks it up. Then open `results.md` in `duo-reports/coverage-trial/<run>/`: counts and shares only, and Anki's browser shows no new or changed note

## What changed that you did not ask for

- The cog's choices in a review in "On this iPhone" are not kept between reviews: each starts from the first settings. Your Mac's are untouched
- The last page of a review can say "today at 18:00" for the next card where you might expect "tomorrow": the cards' day turns at 18:00
- Before 18:00, Review's map outlines yesterday's date as today, while the other three maps outline today: a cards' day is named by the date it began, as in your Anki
- Home has a fourth row, Review (purple), before you make a card ("Not started yet"). VoiceOver reads its title as "Review streak", so that it is not taken for the Review tab. It reads the hour in Settings as its label and then the hour
- A word removed from Captured words keeps its card (your answer 134)
- An explanation is now tied to its word. Explanations saved before the update are tied once, at the first opening, by the same matching by text as before
- The export's `space.json` now ends with `"cards"` and `"reviews"`, empty lists when you have none. The hour of the cards' day is not in the export
- 0 answers reads "No answers."
- **On your Mac, once the phone's half arrives (0.51.0):** a late word fills the day it was captured, so a day that looked missed can become kept; a badge worked out afresh can go when a late word fills a day; a count already written into a day's note in Bear by a scheduled task is not rewritten. A meaning Claude made on the phone is marked as made on the phone, and adds no line to your Mac's record of Claude's cost

## Not verified

- **The move on your own things, on your phone.** Only made-up things in the simulator. The first Must try is that
- **The reviewer's own run of the third opening (no second move) at this state:** the runs were ended from outside before it. The builder's two whole runs showed it, and its code is as at N-19, where both rooms saw it
- **The database's protection on a real phone** (so that Siri can save with the phone locked): no session can see it. The second Must try is that
- **A replaced record keeping its place, and a database from a newer Gofrado being refused, on a real database:** read, not run. N-35 runs them (built; being checked)
- **Either failure after the move's mark on a real database:** run on a stand-in only; nobody knows how to make a real read fail there
- **Reviewing in "On my Mac" through the rebuilt pages:** the builder's comparison of a whole review was the same before and after; the reviewer's own stopped part-way more than once. N-34 and N-36 run it again (built; being checked). Also not run: a Hard answer, a mark or a flag going to Anki through the changed pages
- **The trial tool on your real word bank,** the real sources and a real download; the time and memory of a real run
- **Reviewing on your phone at all;** a review or a streak across the real 18:00; months of answers; VoiceOver on a device
- **Your Mac's new route with a real phone sending to it:** nothing in 0.50.0 sends to it

## Known limits

- A card has one sense: the meaning, its Chinese and the note, from the explanation. A fuller card comes later and keeps its answers
- A card can be made only from a word Claude has explained. No card can be removed on the phone
- No marks or flags in a review on the phone
- The phone does not spread due days a little as Anki does. The 30 new cards, the steps and the 9 in 10 are shown, not changeable; only the hour is
- Nothing is synced between the phone and your Mac, and nothing goes to iCloud. What "On this iPhone" keeps is in the iPhone's ordinary backups (your answer 135)
- The trial's second and third parts wait for what `shape` prints on your Mac

## The pieces of run 19, and where each stands

**Release 0.50.0: every piece has passed.** The cut is `piece/V-08` in the service and `piece/N-38` in the app.

| Piece | What it does | Where it is built | Stands at 22:19 |
|---|---|---|---|
| P-14 | A probe: the Studio builds the app with GRDB in it | app | **found: it does**, 0 warnings, 9,344 checks |
| P-15 | A probe: the workshop's pictures on the Duo's real inner screen, beside the iPad stand-in's | app | **found: it works, on its side only** (below) |
| N-15 | The schedule: a card's next day from its answers; the cards' day turns at 18:00, with a setting | app | **passed** |
| N-16 | The review's start pages handed what they need, with the proof that nothing changes in "On my Mac" | app | **passed**: the proof holds |
| N-20 | The reviewing page itself handed what it needs (the second half of N-16) | app | **passed**; I read the change myself as well |
| N-13 | The database under what "On this iPhone" keeps, proven on folders of the workshop's own | app | **passed** |
| N-19 | Your files moved into the database once, at the first launch, and set aside, never erased | app | **passed**; one narrow wrong turn is mended by N-37 |
| N-14 | "Make a card" from an explained word, and one tap for all | app | **held**: "Make cards for all" stays after the last card is made. N-37 mends it |
| N-17 | Reviewing in "On this iPhone": what is due, and a sitting | app | **passed**: nothing reaches Anki or your Mac |
| N-18 | `reviews.csv`, a Review streak by the cards' day, the hour in Settings | app | **passed**, with things left over |
| B-134 | Your Mac takes a word captured, and a meaning made, on the phone while it was out of reach | service | **passed**; released only with B-137 |
| B-137 | A word captured on the phone counts on the day you captured it (your answer 131) | service | **passed** |
| D-01 | The dictionary trial's tool, first part: the sources, the sample and the first question, with no call to Claude | service | **released with D-04**, which mends what held it |
| D-04 | The trial's tool mended: `shape` names no key that could be a word; three smaller faults | service | **passed** |
| V-08 | The service and the app say 0.50.0 | both | **passed** |
| N-37 | Three mends before 0.50.0: "Make cards for all" goes with the last card; the move never opens an emptied folder; a count of answers says "answers" | app | **passed**; released only with N-38 |
| N-38 | The move's own run of steps made to run again at the release's tip, and to prove that the move happened | app | **passed**, with things left over |

**After it, 0.51.0: every piece passed, and you merged it at 20:59:** [[Gofrado - release 0.51.0 your steps 4 December 2026|Gofrado: release 0.51.0, your steps (4 December 2026)]].

| Piece | What it does | Where it is built | Stands at 22:19 |
|---|---|---|---|
| B-135 | In "On my Mac" with your Mac out of reach: a captured word waits on the phone and goes to Captured words when your Mac is back | app | held, then **released with B-139**, which mends it |
| B-136 | In the same state, "Explain" asks Claude from the phone, with a permission of its own | app | held, then **released with B-139**, which mends it |
| S-26 | Titles at the left end with the phone opened upright; Home's bell beside the seal (your answer 129) | app | held: see below |
| N-34 | The reviewing page's proof made to run: a picture run fails if anything your Mac is asked, or anything stored, differs | app | **passed**, with things left over |
| N-35 | The database's proofs made to run on a real database | app | **passed**: a replaced record's place and a newer database refused now run on a real database |
| N-36 | The two rows that open a review run by steps, and the whole proof once more | app | **passed** for the two rows; **the whole proof was not made**, so reviewing in "On my Mac" stays under "Not verified" until your own try or the next run |
| R-39 | The review's count in the middle; the word of the day says "No meaning here yet." | app | **passed**. The count also moves to the middle on the cover screen with three buttons |
| B-130 | The picture run films a list of steps (a workshop tool) | app | **passed**. No film has yet caught a card sliding |
| B-139 | A waiting word is sent once, a removed word is never sent, and Claude is asked only while your Mac is away (the mend of B-135 and B-136) | app | **passed**: both faults are mended, and B-135 and B-136 are released with it |
| B-140 | A picture run ends only its own room's test runner (a workshop tool) | app | **passed**. The cause of the day's stopped picture runs is very likely this, not proven: tonight two rooms with the new tidy-up make pictures at once for the first time |
| J-01 | The three lines of run 19 joined into one | app | **passed** together with its mend: joined, nothing lost, nothing new, the count adds up (10,724). **The joined tree does not build yet** (one line in a test screen, where two lines met) and one check fails (two tidy-up checks that contradict each other). J-01-fix-1 mends both |
| J-01-fix-1 | The joined tree builds, and its two tidy-up checks agree | app | built 16:40: **the joined app builds**, 0 errors, 0 warnings, and says 0.51.0 (5100); all 10,741 checks pass. **Passed.** 0.51.0 is cut here: [[Gofrado - release 0.51.0 your steps 4 December 2026|Gofrado: release 0.51.0, your steps (4 December 2026)]] |
| V-09 | The app says 0.51.0. Your Mac's service stays 0.50.0: nothing to deploy | app | **passed**, checked together with J-01-fix-1 |
| D-02 | The dictionary trial's tool, second part: Claude judges whether an open sense fits your sentence and writes 60 glosses, under a cap of $8 held in the code. Not in 0.51.0 | service | **held**: the cap of $8 does not hold if a run is stopped and started again, and the same command after a finished run starts a new one with a fresh $8. Found by reading; no real run has been made. D-05 mends it |
| D-03 | The trial's tool, third part: the page on which you rate, on your Mac only, and the trial scored. Not in 0.51.0 | service | **passed**, with things left over; released only with D-02 and D-05 |
| D-05 | The trial's cap holds across a stop; a finished run is never run again unasked; your yes, on a whole plan, before the first real call | service | built 21:44, checked 21:55, **passed**: the recorded spend holds wherever a stop lands. One gap is closed first in run 20 (D-06: two copies of the tool on one run), then the service's release (V-10) |

**The second app line, in the new room.** Five of the seven pieces left from run 16. It is joined to the first line at the end.

| Piece | What it does | Where it is built | Stands at 22:19 |
|---|---|---|---|
| P-16 | A probe: the new room builds and checks the app | app | **found: it does** |
| S-24 | A book's mark says "Reading"; the finished day is one row | app | **passed**, after the probe P-18 |
| B-125 | "Scan a cover" under Scan's hold; a "+" on the Library's rail | app | **passed**, with things left over |
| B-123 | A spine removed from a bookcase goes to Recently Deleted | app | **passed**: nothing is erased before its question. Two things left over (a missing check; one line not shown in one case) |
| B-124 | Select in Recently Deleted, then Restore or Delete Now | app | **passed**: nothing is erased before a question that gives the count. Three things left over, for B-141 |
| P-18 | A probe: does the app end by itself at "Finished", or is it three rooms making pictures at once? | app | **found: the app does not end by itself** (ten runs, all well) |
| B-128 | Add its source to a word that has none | app | **passed**: the sheet opens with nothing chosen. A missing check, for B-141. Choosing a book your Mac does not know adds it to your Library and makes its Bear note, as adding a book does anywhere |
| B-141 | Recently Deleted: checks that hold "Delete now" behind its question, the line about a new photo kept, "not known" for a lost answer; a check that the source sheet chooses nothing by itself | app | **passed**, with two guards left over. Not in 0.51.0 (you merged at 20:59): the next release |

**What P-15 found.** The fold tool works on the Studio. The Duo simulator's inner screen can now be photographed and tapped, but only on its side: a turn does nothing while it is open. Your screenshots of 3 December were opened upright, so that view still has no true picture here, and S-26 is held (the question list, under 138). On the inner screen on its side the cog stands in the rail at three heights; question 138 asks what your phone shows.

**Not in the line:** the sweep of left-overs.