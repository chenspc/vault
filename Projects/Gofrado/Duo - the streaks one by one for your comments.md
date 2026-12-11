# Duo: the streaks, one by one (for your comments)
#gofrado/duo

*Written by subagent S-06 (Claude Opus 5.5) for the lead chat, 23 November 2026. It covers only what the code does today: no proposals. Sources: the service at version 0.33.0 (`streaks.py`, `activity.py`, `habits_api.py`, `dayrecord.py`, `day_api.py`, `dayreading.py`, `dayreading_api.py`, `ankidays.py`, `config.py`, the README's section "Streaks and the word of the day", and the tests named below); the app's `StreaksView.swift`, `StreakGrid.swift`, `HabitsCard.swift`, `HabitModel.swift` and the fixtures `streaks-today.json` and `streaks-history.json`. Your own streaks are kept in the service's state folder, which this sandbox cannot see, so the defaults in the code and the two streaks of your own in the fixtures (Piano, Sketching) stand in for them. The same text is in `duo-team/reports/S-06.md`.*

**Questions first**

- [x] Answered by the lead, 23 November: the subagent asked whether the Anki streak still uses the add-on's older count by day. It does not. `habits_api.py` installs the older count first, and `decks_api.py`, installed after it in `app.py`, replaces it with the reading of the decks (`app.state.anki_days = days_answered`). So the README is right: reviews are dated by Anki's own day, with its turn at 18:00.
- [ ] The note "Duo: the week's board (23 to 29 November)" carries no tags, so this note has none either.

In the examples, "Tuesday" is Tuesday 24 November. The service's day turns at 06:00 (`day_start_hour = 6`, `notes.day_in_progress`), so 01:30 on Wednesday is still Tuesday.

## The table

| Streak (key) | A day counts when | Evidence comes from | Ticked by hand today? What the app says if not | A past day credited? | Parts | Edges |
|---|---|---|---|---|---|---|
| Reading (`reading`) | a passage is marked, a word is captured, or a reading record exists for the day (any record, even a note alone) | the reader (`/v1/read/mark`, captures), records and the page grid; all on the Mac | No (`pages`): "Reading cannot be ticked by hand. Log the pages you read that day, and the day counts." | Yes, by logging a record for that day with a book and a start or an end; a note alone is refused | None: fixed, cannot be split, renamed or retired | Day 06:00 to 06:00. A capture counts by its queue time. A passage counts once a day however often marked |
| Word collection (`words`) | at least one word is captured (the day's count, or captures in the queue made that day, whichever is more) | the capture queue on the Mac | No (`none`): "Word collection counts by itself and cannot be ticked by hand." | No | None: fixed | Day 06:00 to 06:00, by the capture's time. A queue that cannot be read gives no queue words, but the day's own count stays |
| Exercise (`exercise`) | with the ring: the minutes reach the ring's goal (goal above 0). Without it: a hand tick (all parts ticked, if it has parts) | the phone reads the Exercise ring from Health and sends minutes and goal; or a hand tick | With the ring reported in the last 7 days (`RING_DAYS`): no (`none`), "A day counts when the Exercise ring closes. The ring last reported on …". Otherwise yes (`tick`) | Without the ring: with a line of at least 8 characters, whole. With the ring: no, for any day | Yes, up to 12, ticked one by one, today only | Ring days run from midnight on the phone; a day ahead of the service's is passed over and sent again later. A goal of 0 counts nothing |
| News (`news`) | two of the day's pieces are read (`NEWS_GOAL = 2`): each opened from the app, at least 4 minutes with it (`MIN_AWAY_S = 240`, capped by the app's own count), and a line of at least 8 characters (`MIN_LINE`) | the day's reading on the Mac (`dayreading.py`), kept as a measure of pieces against a goal of 2 | No (`past`): "News cannot be ticked by hand today. A day counts when two of the day's pieces are read …" | Yes, with a line of at least 8 characters; no pieces needed | The old sources are kept in the file but no longer given or ticked | Day 06:00 to 06:00. Pieces are chosen once a day. Reading a piece in the paper's own app, not opened from Duo, does not count |
| Anki review (`anki`) | Anki's record has at least `DUO_ANKI_GOAL` cards (1 by default) answered on that day, all decks | Anki on the Mac through AnkiConnect, asked at most once a minute (every 2 minutes after a failure) | No (`none`): "Anki review cannot be ticked by hand. A day counts when Anki has a card answered on it. Anki's own record decides, by Anki's own day." With `DUO_ANKI_STREAK=off` it becomes a plain `tick` streak | Not by hand; Anki's record fills in past days when it is next read (the last 371 days each time) | Can be set (it is not fixed) but are not given or used while Anki is read | Anki's own day, not 06:00. A day of Anki's that is ahead of the service's is passed over. Anki closed: nothing changes, the streak carries a note; reviews on another device count once the Mac's Anki has synchronised |
| Daily review (`review`) | the day is closed out with a summary that is not blank (any length, even one character) | the closeout (`PUT /v1/day/closeout`) | No (`none`): "Daily review counts by itself and cannot be ticked by hand." | No | None: fixed | Only the day in progress can be closed out, so 01:30 on Wednesday closes Tuesday. A closeout with only carry-over counts nothing. Bear being out of reach does not matter |

## The general kind: a streak of your own

**Fields** (`streaks.json`, `StreakList.add`): `id` (`own-` and 8 hex characters), `title` (up to 40 characters, unique whatever its capitals, also against the built-in names), `parts` (up to 12; kept, but not given to the app and not tickable), `activity` (up to 40 characters), `retired`, `added_at`. Up to 20 of your own (`MAX_OWN`).

**How a day is credited** (`tick_rule`, `refusal_to_tick`):

| `credit` | Today | A day already past | Who has it today |
|---|---|---|---|
| `tick` | a plain tick; parts one by one | only with a line of 8 or more characters, whole, not by part | Exercise without the ring; Anki with reading off |
| `past` | not at all | only with such a line | News |
| `line` | only with such a line (the usual way is the ticked block) | only with such a line | your own, once tied to an activity |
| `pages` | not by hand: by a reading record | by a reading record with a book and a start or end | Reading |
| `none` | not at all | not at all | Words, Daily review, Anki, Exercise with the ring, your own before it has an activity (`needs_activity`) |

A day still to come is never credited. A tick can always be taken away. A tick already in the record from before these rules stays as it was lived.

**The tie to the timetable** (`is_block_of`, `day_api.mark_slot`): a day counts when a slot of that day's timetable is ticked "done" and the activity's words stand together, as whole words, in the slot's name or its hub's name ("Piano" meets "Piano practice" and "Piano-practice", not "Pianoforte"). Slots can be marked only for the day in progress, so a block can credit only today. The slots ticked are copied into the day's record as `blocks`; whether a day counts is worked out afresh each time from those blocks and the streak's activity as it stands now.

**The shortest line accepted:** 8 characters after runs of spaces are collapsed (`MIN_EVIDENCE = 8`, counted in Unicode code points). The app disables its button below 8 characters (`StreakWords.saysEnough`, counted in Swift characters). "Ran 5 km" passes; "Ran 5km", "Gym 1hr" and "跑了五公里" do not (checked by calling `refusal_to_tick`).

**What the grid shows:** each day of the last 53 weeks that counts, shaded 1 to 4. A day of a streak of your own is always full (4), unless a device has sent it measures, when it is shaded against the goal as the ring is. Tapping a day shows "Counted" or "Not counted", the line written with a tick ("Credited by hand, with this line"), and, for a day not counted, a box for a line ("What did you do?"). The Today card shows no button for it (`by_hand` is false) and says "1 block ticked" when a block counted the day.

## Reading

**The rule today.** A passage marked, a word captured, or any reading record for the day counts it. A past day counts only by a record with a book and a place. Shading by pages: none measured 1, 1 to 19 pages 2, 20 to 49 pages 3, 50 or more 4.

- On Tuesday Chen marks a passage at 23:50, so the day is credited, because a marked passage counts the day as read (`test_marking_a_passage_counts_the_day_as_read`).
- On Tuesday Chen reads until 01:30 on Wednesday and logs pages 120 to 151 then, so Tuesday is credited, because the day turns at 06:00 (`test_the_day_turns_at_six_and_a_streak_runs_across_days`, where 02:00 belongs to the day before).
- Awkward: on Tuesday Chen reads nothing, but saves a record whose note says "didn't get to it", so the day is credited, because any record of the day counts, a note alone included (`test_where_the_days_reading_started_and_ended` saves a note-only record; checked by calling `day_counts`). On Wednesday the same note for Tuesday is refused: "For a day already past, say which book and which pages" (`test_the_reading_of_a_day_already_past_is_logged_afterwards`).

**Your comment:**

## Word collection

**The rule today.** One word captured counts the day; it also counts Reading. Shading by words: 1 to 2 is 1, 3 to 5 is 2, 6 to 10 is 3, more is 4.

- On Tuesday Chen captures two words at 23:50, so both Word collection and Reading are credited (`test_capturing_a_word_counts_for_both_streaks`).
- On Tuesday Chen only marks a passage, so Word collection is not credited, because reading is not collecting (`test_marking_a_passage_counts_the_day_as_read`).
- Awkward: on Tuesday Chen captures a word, then removes it from the queue on Wednesday, so Tuesday stays credited, because the day's count was written when the word was captured and is never taken back (from the code, `ActivityLog.add`; not tested). And a Tuesday missed cannot be credited afterwards in any way.

**Your comment:**

## Exercise

**The rule today.** With the ring reporting, the ring decides: the day counts when minutes reach the ring's goal; no hand tick for 7 days after its last report, for any day. Without it, a plain tick today, a line for a past day. Shading with the ring: goal met 2, one and a half times 3, twice 4.

- Ring off: on Tuesday Chen taps "Done today" at 23:50, so the day is credited (`test_a_streak_the_app_cannot_see_is_ticked_by_hand`).
- Ring on: on Tuesday the ring shows 22 of 30 minutes at 23:50, so the day is not credited, and a tick, even with the line "A swim the ring knew nothing of", is refused (`test_the_exercise_ring_counts_a_day_when_it_closes`).
- Awkward: ring on, Chen trains from 00:30 to 01:00 on Wednesday. The service is still on Tuesday, but Health files the minutes under Wednesday, which is ahead, so they are passed over and later count for Wednesday; Tuesday is not helped (README, "Measured by a device"; the 17th passed over in the same test). A second: if the ring sends nothing for 7 days (the phone writes no day with 0 minutes), hand ticks come back, and then a line can credit any past day, including days in the ring's time, because the rule is judged by today (`tick_rule` uses `today`; the 7-day edge is in `test_what_makes_a_day_count_and_how_far_a_hand_can_credit_one`).

**Your comment:**

## News

**The rule today.** Two of the day's pieces read on evidence; today cannot be ticked; a past day is credited by a line alone. Shading: 2 pieces 2, 3 pieces 3, 4 or more 4.

- On Tuesday Chen opens two pieces from the app, spends 9 and 20 minutes with them and writes a line on each, so the day is credited (`test_a_piece_is_read_on_evidence_and_two_count_the_day_for_the_news`).
- On Tuesday Chen reads one piece at 23:50, so the day is not credited ("1 of 2 pieces"), and a tick is refused (same test).
- Awkward: on Wednesday Chen credits Tuesday with the line "The Economist's briefing on the boom", so Tuesday counts with no piece opened or timed, because a past day needs only a line (`test_a_past_day_of_news_is_credited_with_a_line_and_its_sources_are_no_longer_ticked`). On the day the bar is two timed pieces; afterwards it is one line.

**Your comment:**

## Anki review

**The rule today.** Anki's own count of cards answered decides, by Anki's own day, at least `DUO_ANKI_GOAL` cards (1). Never ticked by hand. Shading against your own days, by quarters.

- On Tuesday Chen answers 57 cards at noon on the Mac, so the day is credited at the next look, at most a minute later (`test_anki_reviews_count_the_day_by_themselves`).
- On Tuesday Chen reviews on the phone and the Mac's Anki is closed, so Tuesday is not credited until the Mac's Anki has synchronised and is read; it cannot be ticked meanwhile (`test_anki_is_never_ticked_by_hand_and_its_own_record_decides`, `test_with_anki_closed_the_streak_says_so_and_keeps_what_it_had`).
- Awkward: your Anki day starts at 18:00. By Anki's own reckoning, reviews at 19:00 on Tuesday belong to Wednesday, which is ahead of the service until 06:00 on Wednesday, so they do not count for Tuesday. The add-on's older count, which would have filed a review at 15:00 on Tuesday under Monday, is no longer used (see the lead's answer at the top).

**Your comment:**

## Daily review

**The rule today.** A closeout of the day in progress with a summary that is not blank. Nothing can credit a past day.

- On Tuesday Chen closes the day out at 23:50 with a few lines, so the day is credited (the closeout route says so; `test_the_closeout_is_kept_and_written_into_the_note`).
- On Tuesday Chen writes only "Ring the dentist" as carry-over and leaves the summary blank, so the day is not credited (`test_a_closeout_with_nothing_written_is_kept_but_does_not_count`).
- Awkward: a summary of "ok" (two characters) credits the day, while every other written line in the streaks needs eight. And if Chen forgets until 06:05 on Wednesday, Tuesday can no longer be closed out or credited (from the code: `in_progress` in `day_api.py`).

**Your comment:**

## A streak of your own (Piano, Sketching in the fixtures)

**The rule today.** Tied to a timetable activity, a day counts by a ticked block of it; any day can also be credited with a line of 8 characters or more. Not tied, it cannot be credited at all.

- On Tuesday Chen ticks the block "Piano practice" at 23:50, so Piano is credited (the fixture's "1 block ticked"; the same pattern in `test_a_streak_of_ones_own_counts_by_a_ticked_block_of_its_activity`, where "Drawing" is met by "Life drawing class").
- On Tuesday the Piano block is marked skipped, so the day is not credited; with the line "Half an hour of the Bach" it is (`test_when_a_tick_is_refused_and_in_what_words`; skipped blocks in the test above).
- Awkward, three ways. Activity "Run" is not met by a block "Running", but activity "Plan" is met by every block of every hub, since hubs are named "… — Plan hub" (checked by calling `is_block_of`). A new streak "Latin" credits at once a day whose Latin block was ticked before it existed (the same test, `latin["days"] == {"2026-11-16": 4}`). And changing Piano's activity to "Violin" takes away every past day that Piano blocks had counted, since days are worked out afresh (checked by calling `day_counts`).

**Your comment:**

## Inconsistencies, as observations

- [ ] **Written lines differ in length:** a streak's line and a news piece's line need 8 characters; a closeout summary needs one.
- [ ] **Past days differ:** News credits a past day by a line alone, though today needs two timed pieces; Exercise without the ring by a line; Reading only by book and pages; Words, Daily review and Anki never by hand; Exercise with the ring not at all, even for days before the ring was turned on.
- [ ] **Days turn at three times:** 06:00 for the service, midnight for the ring, Anki's own hour (18:00 for you) for Anki.
- [ ] **Reading takes a note-only record today but not for a past day.**
- [ ] **Only your own streaks are tied to the timetable;** a built-in streak cannot be ("only a streak of your own is").
- [ ] **Parts:** Exercise can be ticked by parts today; your own streaks keep parts in the file that are never given or ticked; the app's editor shows a parts section for News, Anki and Exercise but not for your own streaks.
- [ ] **The app still describes the old News rule:** on the Streaks tab, "Tap the pencil to list your sources. The day then counts when each has been ticked."; in the editor, "Each gets its own tick, and the day counts when all are ticked." The service no longer gives or ticks sources. (Older comments also say "I read today" in `HabitsCard.swift`, and the `credit` comment in `HabitModels.swift` leaves out `past`.)
- [ ] **Shading of a day credited by a line depends on the rest of the streak:** for News, a past day credited by a line is shaded 4 when the period has no measured pieces (the test above) and 2 once any day has them.
- [ ] **A streak of your own can take a device's measures** (`test_only_a_streak_ticked_by_hand_takes_a_measure`, "Steps"), and is then shaded like the ring; no built-in other than Exercise, News and Anki does.
- [ ] **A captured word from a news piece counts Reading and Word collection,** whatever its source.

**Your comment:**

## Rules that could apply to every streak of your own

These are the rules every streak of your own follows today.

- [ ] It needs a timetable activity; without one it cannot be credited at all.
  **Your comment:**

- [ ] A day counts when a block of the day's timetable is ticked done and the activity's words stand together, as whole words, in the block's name or its hub's name. A skipped block does not count.
  **Your comment:**

- [ ] Any day, today or past, can be credited with a line of at least 8 characters saying what was done, whole and not part by part.
  **Your comment:**

- [ ] A day still to come cannot be credited. A tick can always be taken away; a day counted by a block is undone only by unticking the block, which can be done only on the day itself.
  **Your comment:**

- [ ] The day runs from 06:00 to 06:00.
  **Your comment:**

- [ ] A run reaching yesterday is still alive today, until today ends.
  **Your comment:**

- [ ] Days are worked out afresh from the blocks and the activity as it stands now: a new activity, or a new streak, changes past days.
  **Your comment:**

- [ ] Up to 20 streaks of your own, each name used once; a streak is retired, not deleted, and keeps its days and badges.
  **Your comment:**

- [ ] On the grid every counted day is full; the line written with a tick is shown when the day is tapped.
  **Your comment:**

## What was and was not done

- [x] Read the service code, the README section and the tests named above from the repo as it stood on 23 November (version 0.33.0); read the app files and fixtures named in the brief.
- [x] Checked a handful of edge cases by calling the service's own functions from a scratch copy (`refusal_to_tick`, `is_block_of`, `day_counts`, `level`); no service was run and no state was touched.
- [ ] Not verified: your own streaks (state folder not connected); what your installed AnkiConnect returns for `getNumCardsReviewedByDay` with an 18:00 day; the phone's Health behaviour; the app's behaviour on a device.
- [ ] No git, no network, no vocabulary or Anki tools. One Bear note created; no other Bear writes.
- [ ] Unsure: the brief names `activity.measure`; the code has `ActivityLog.measure`, which is what I read.