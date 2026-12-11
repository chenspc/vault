# Gofrado: release 0.54.0, your steps (6 December 2026)

#gofrado/releases

**The lead's chat: https://claude.ai/code/session_01AyWSDd9qcg2MvuhismCRya** (Claude Fable 5.2). Run 21's second cut: the service 0.52.2 and the app 0.54.0 (5400). Every note: [[Gofrado - all the notes|Gofrado: all the notes]]. The first cut: [[Gofrado - release 0.53.0 your steps 5 December 2026|Gofrado: release 0.53.0, your steps (5 December 2026)]]. What is open on your side: [[Gofrado - waiting for you|Gofrado: waiting for you]].

==Both parts are ready, in either order.== ==The service is ready since 03:13==: [[Gofrado - release 0.54.0 your steps 6 December 2026#Your steps: the service]], its two Must try lines, then the dictionary trial when you choose. ==The app is ready since 06:36==: [[Gofrado - release 0.54.0 your steps 6 December 2026#Your steps: the app]], then its five Must try lines. Every piece of both parts has passed my review.

## The pieces of the second cut

As of 6 December, 06:36: every piece has passed. "Passed" is my review; the time is when it was signed.

**Your Mac's service, 0.52.2 (`piece/V-17`):**

| Piece | What it does | Level | Where it stands |
|---|---|---|---|
| B-142-fix-1 | Removing a word that came from the phone is refused when its id cannot be saved; the ids file is written only when it changes (your answer 172) | 3 | ==Passed== (00:41) |
| D-13 | The dictionary trial's last line can never be a page of Python | 3 | ==Passed== (5 December, 20:12) |
| B-151 | At its start your Mac never writes over a bookcases file it cannot read | 3 | ==Passed== (00:54) |
| B-152 | A book back on your shelf is never hidden by the thirty days of an older removal | 3 | ==Passed== (00:13) |
| D-14 | The dictionary trial's cap of $8.00 rests only on figures it can trust | 3 | ==Passed== (01:18), read by me line by line |
| B-153 | Notes never fails whole when your Mac cannot read a page; the page is left out and named | 2 | ==Passed== (03:12). A page Dropbox keeps online-only is never opened: it is left out and named |
| B-154 | A test of the workshop's own that failed when the Studio was busy | 1 | ==Passed== (04:27) |
| V-17 | The service says 0.52.2 | 1 | ==Passed== (03:07) |

**The app, 0.54.0 (5400):**

| Piece | What it does | Level | Where it stands |
|---|---|---|---|
| N-39 | The try-out's cards and words are made-up ones | 1 | ==Passed== (5 December, 21:34) |
| Z-05 | The sweep of small things from earlier reviews, part one | 2 | ==Passed== (5 December, 22:25) |
| Z-06 | The sweep, part two: Open Library's look-up, two lines of words | 3 | ==Passed== (02:11). Its one doubt (a second look-up in one sheet cancelling itself) did not show in the simulator; the fifth Must try line is its real test |
| N-47 | "Lives on your Mac" is off the tabs; Settings says it once, under "What your Mac adds" (your answers 180 and 183) | 2 | ==Passed== (00:21) |
| Z-06-fix-1 | Library's line under "What your Mac adds"; the sweep's checks made cheap | 2 | ==Passed== (02:09) |
| N-46-fix-1 | "On this iPhone", opened: no second title row | 2 | ==Passed== (03:12) |
| N-43-fix-1 | The first page's two ways in, each held by a step list | 2 | ==Passed== (04:18). One of its two lists cannot pass as written: the list's fault, not the app's; mended in run 22 |
| C-04, C-09, C-05 | iCloud for "On this iPhone", still with a stand-in: nothing reaches iCloud | 3 | All three ==passed==, their lines read by me: C-04 (04:31) and C-09 (04:20), each with one thing to mend before iCloud is used, and C-05 (05:35) |
| N-48 | Notes says what your Mac left out, and a saved page stays listed (the app's half of B-153) | 2 | ==Passed== (04:18) |
| N-41, N-41-fix-1 | "On this iPhone": the store finds a record by its id at once | 3, 2 | N-41 ==passed== (00:11) and its fix, checks only, ==passed== (05:37) |
| B-150 | Folded, a capture that does not go through says "Not captured" in the low row and stays (your answers 173 and 176) | 2 | ==Passed== (01:30) |
| B-149-fix-1 | Step lists only: the record of Settings' bar leaving on a scroll | 1 | ==Passed== (00:17) |
| J-05 | The second builder's two branches joined | 3 | ==Passed== as a joining (03:11) |
| J-06 | The app's two lines joined | 3 | ==Passed== (05:34), the join read by me: the joined tree is the two lines together, nothing lost and nothing new; 13,692 checks pass in both rooms |
| V-16 | The app says 0.54.0 (5400); no tracked file may hold a host name of your private network | 2 | ==Passed== (06:36): 13,694 checks pass in both rooms; four builds clean at 0.54.0 (5400). The new check reads text files only: made whole in run 22 |
| Z-06-fix-2 | A second look-up in the same sheet | 2 | ==Passed== (05:33). The app is not changed. A second look-up answers in the simulator, and the reviewer's own trial showed why; the new step list proves less than its heading says (put right in run 22) |

## Your steps: the service

**Ready since 6 December, 03:13.** The cut is `piece/V-17`: eight pieces, all passed (the eighth, B-154, a test of the workshop's own, at 04:27). The cut adds no route, so the app you have works with it, and it does not wait for the app.

- [x] Merge (one fast-forward of 12 commits, to `piece/V-17`; none is a merge commit; by my count no commit carries an address that is not `noreply`):
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git fetch origin && git merge --ff-only origin/piece/V-17 && git push origin main
  ```
- [x] Test:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && pip install -e ".[dev]" && pytest
  ```
  Expect 3,439 tests in all and none failed (the workshop's count, by both sessions: 3,438 passed, 1 skipped). The Studio takes about fifteen minutes
- [x] Deploy:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ./deploy/install.sh
  ```
  Expect "Version 0.52.2" and its checks passing
- [x] Tell me "service merged" and I read the merge
> [!NOTE] Claude
> **The lead, 6 December, 09:10. Your "merged" of 09:10 is taken: the service's merge is read, and it is right.**
> - GitHub's `main` of the service is the cut, `piece/V-17` (886e1af), and both its version lines say 0.52.2
> - From the old `main` (33ab48c): 12 commits, none a merge, none with an address that is not `noreply`
> - **Not seen by me: your test run and your deploy.** You ticked both; your Mac's folder and its log are not read by this chat. "Test connection" in the first Must try line shows the deploy: it should say 0.52.2
> - Yours now: the two lines of [[Gofrado - release 0.54.0 your steps 6 December 2026#Must try: the service]], then the dictionary trial when you choose

## Your steps: the app

**Ready since 6 December, 06:36.** The cut is `piece/Z-06-fix-2`: the app 0.54.0 (5400). All nineteen pieces under it have passed my review, the two joins and the three iCloud pieces among them, and the whole suite passes on its tip in two rooms (13,696 checks by the reviewer's count, 13,697 by the builder's: one room is known to count one more). It works with the service you have (0.52.1) and with 0.52.2, so the two parts can be done in either order.

- [x] The watcher's window: Ctrl-C
- [x] Merge (one fast-forward of 43 commits, to `piece/Z-06-fix-2`; two of the 43 are merge commits, where the second builder's branches and then the run's two lines were joined; by my count no commit carries an address that is not `noreply`, and no file holds your Mac's name):
  ```
  cd ~/Code/Duo && git fetch origin && git merge --ff-only origin/piece/Z-06-fix-2 && git push origin main
  ```
- [x] `cd ~/Code/Duo && sh Checks/version.sh` (it says 0.54.0 (5400))
- [x] `cd ~/Code/Duo && sh Checks/build.sh mac clean` (it ends with 0 errors, 0 warnings)
- [x] `cd ~/Code/Duo && sh Checks/build.sh watch` (the watcher again)
- [x] In Xcode, run Gofrado on the phone. Once it is on the phone, press Stop in Xcode and open Gofrado from the Home screen (your word of 5 December)
- [x] Tell me "merged" and I read the merge
- [ ] Then, when you like today: your step in Xcode for iCloud's real engine (C-06, your answer 188 (a)). Its steps are in [[Gofrado - iCloud for what On this iPhone keeps the design in pieces 4 December 2026|Gofrado: iCloud for what "On this iPhone" keeps, the design in pieces (4 December 2026)]]. Two mends of the groundwork come first in run 22 (see Known limits), so C-06 starts in the late afternoon at the earliest and may lead the run after; your step is needed either way
> [!NOTE] Claude
> **The lead, 6 December, 09:10. Your "merged" of 09:10 is taken: the app's merge is read, and it is right.**
> - GitHub's `main` of the app is the cut, `piece/Z-06-fix-2` (cf4f04c), and its version file says 0.54.0 (5400)
> - From the old `main` (9f1bc31): 43 commits, 2 of them merges, none with an address that is not `noreply`
> - Your Mac's name is in no file of `main`, in any bytes and any case (counted, nothing printed)
> - **Not compared by me: the files in your `~/Code/Duo`, and the app on your phone.** Your push shows that the folder's `main` is the cut; the first Must try line shows the phone
> - **Tidy: not yet.** The delete lines for the branches of both cuts come at the run's close, in one list
> - Yours now: the five lines of [[Gofrado - release 0.54.0 your steps 6 December 2026#Must try: the app]]. The last open step here, in Xcode for iCloud, can wait for any hour today

## Must try: the service

Two lines, about a minute.

- [x] **"On my Mac":** in Settings, tap "Test connection". Right: "Connected to Gofrado on your Mac 0.52.2."
- [x] **"On my Mac":** open Library. Right: your bookcases and shelves are there as before. (B-151 runs at every start beside your real bookcases file. If they were ever missing, the file would stand whole beside the store and nothing would have been written: tell me, and I give you the one step to put it back.)

## The dictionary trial: yours to start, when you choose

Not a Must try: it takes about two hours with about 40 minutes of your own. ==Only after the service 0.52.2 is deployed.== One Terminal window, your MacBook awake.

- [x] **The plan** (two minutes; nothing is sent and no key is read):
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ~/.venvs/duo-service/bin/python tools/coverage_trial.py run --oxford --plan
  ```
  Right: the whole plan, a line "check A: N items can be linked, of the 80 it needs", a line beginning "The cap $8.00; this run has spent $0.0000 already", and last "--plan: nothing was sent and no key was read." **Send me the check A line and the dollar lines** (counts only). If the check A line ends "Q2 cannot be decided in this run", stop there
- [x] **Your decision on `--oxford`.** With it, one check gives Claude your stored Oxford meanings of the linked entries. Whether Oxford's text may be sent to such a service is a question for the licence you hold, or a lawyer; I do not answer it. Without it nothing of Oxford is sent, and the run cannot decide its second question
- [x] **The run** (you type "yes" once; then about an hour alone, by the paper's guess; at most $8.00 from your Claude Console balance):
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && nice ~/.venvs/duo-service/bin/python tools/coverage_trial.py run --oxford
  ```
  It prints the same plan, then "Type yes to go on". Only "yes" sends anything. If it stops, send me its last line
- [x] **The rating page** (about 25 minutes, best in one sitting; on your Mac only):
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ~/.venvs/duo-service/bin/python tools/coverage_trial.py rate
  ```
> I started the trial. After finishing the first one and pressed “Save and go on”, the page then only says one word “Refused”.

> [!NOTE] Claude
> **The lead, 7 December, 19:16, on "Refused".** It is a fault in the page, not in anything you did, and nothing is lost.
> - **What happened** (by reading the page's code and the browsers' standard; I ran no browser): the page tells your browser to send no referrer. Under that setting a browser marks the form it posts as coming from nowhere, and the page's own guard against other pages then refuses it. The workshop's tests never posted as a browser does, so they did not see it. It would have refused every answer, in any browser
> - **Nothing was saved** of your first screen, and nothing is harmed: the run's results and the order of the screens are as they were. Stop the page with Ctrl+C in its Terminal window
> - **The mend:** D-16 is queued on the service's line since 19:16, with the version piece V-25 (the service 0.52.5) behind it. About 40 minutes if both pass. Then one merge line, and the rating page again from its first screen. The page needs no deploy
> - The guard stays as strict as it was: a form from another page is still refused

> [!NOTE] Claude
> **The lead, 7 December, 19:48.** The mend is on your Mac: `main` of `service` is D-16's change (your answer 245 (a); read at 19:44). The rating page again, with the line below (the same as above, beginning with the whole path). It starts from its first screen: nothing of your first try was saved. Right: screen 1; choose; "Save and go on"; screen 2 stands. If it says "Refused" again, stop and tell me which browser it opened in: then my reading was wrong. The workshop's own checks of the mend are still running; I write here when they have passed.

```
cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ~/.venvs/duo-service/bin/python tools/coverage_trial.py rate
```

- [x] **The score:**
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ~/.venvs/duo-service/bin/python tools/coverage_trial.py score
  ```
  Then paste the text of its `results.md` to me (counts and shares only, by the tool's own guard)
```
(base) (main) % cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ~/.venvs/duo-service/bin/python tools/coverage_trial.py score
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
Run run-20261205-0016 in /Users/chen/Gofrado-private/coverage-trial
S1: n 70 of 1863 (quota 70, shortfall 0); Q1 100.0%
S2: n 70 of 2443 (quota 70, shortfall 0); Q1 100.0%
S3: n 100 of 1135 (quota 100, shortfall 0); Q1 87.0%
S4: n 60 of 542 (quota 60, shortfall 0); Q1 60.0%
q1_overall: 93.9% (87.5% to 95.9%) against 97.0%: fail
q1_s3: 87.0% (79.0% to 92.2%) against 90.0%: fail, borderline
q1_s4: 60.0% (47.4% to 71.4%) against 80.0%: fail
Q2 S1: fits 63, close 6, none 1 (of which not found 0, unreadable 1), blocked 0, not asked 0; fits or close 98.6%
Q2 S2: fits 65, close 4, none 1 (of which not found 0, unreadable 0), blocked 0, not asked 0; fits or close 98.6%
Q2 S3: fits 71, close 10, none 19 (of which not found 15, unreadable 0), blocked 0, not asked 0; fits or close 81.0%
Q2 S4: fits 30, close 6, none 24 (of which not found 24, unreadable 0), blocked 0, not asked 0; fits or close 60.0%
q2_overall: 91.7% (84.5% to 94.9%) against 90.0%: pass, borderline; not decided
q2_s3: 81.0% (72.2% to 87.5%) against 80.0%: pass, borderline; not decided
q2_s4: 60.0% (47.4% to 71.4%) against 75.0%: fail; not decided
Check A: 0 of 0 (blocked 0; the only fit 0) against 85.0%: not run: the entries' senses could not be linked
Check B: 30 of 30 (blocked 0; unreadable 0, not a pass) against 90.0%: pass
Check C: 38 of 40 (blocked 0) against 90.0%: pass
Check D: 14 of 15 (blocked 0) against 17 right: fail
Q3: 60 written of 60 drawn (0 left out: your card's sense has no gloss or no Chinese); copied five words 8, too long 0, bad Chinese 0, blocked 0, unreadable 0
Claude: 399 calls, 232775 tokens in, 46140 out, $1.8539 spent of the cap $8.00
Check D: right 14 of 15 drawn (15 answered, not sure 0); at least 17 right to pass: fail
Q2: not decided (check A not run: the entries' senses could not be linked, check D fail)
q3_usable_english: 100.0% against 90.0%: pass, borderline
q3_usable_chinese: 100.0% against 90.0%: pass, borderline
q3_as_good_as_card: 94.6% against 60.0%: pass
Steadiness: 5 of 6: steady
End to end: English 91.7%, Chinese 91.7%
Q1 fails: too many of his words are not in the open dictionaries; nothing further is worth deciding on.
Results written to /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-reports/coverage-trial/run-20261205-0016
(base) (main) %
```


> [!NOTE] Claude
> **The lead, 7 December, 23:23, on your score.** Read whole. By the marks you fixed, the trial fails at its first question: 93.9% of your words by weight are in an open dictionary, against 97%; the misses are in S3 (87%) and S4 (60%). Where the word is found, a meaning fits or comes close almost always, and you rated the meaning made from it usable in all 60 pairs and at least as good as your card's in 94.6%. Check D's "fail" is a fault of the rule (14 of 15 right, where 17 are asked and only 15 could be drawn); check A never ran. What to do with the result is question 251: [[Gofrado - questions for you 30 November 2026#57. The dictionary trial's result, and what to do with it (7 December 2026)]]

What leaves your Mac when you type yes is listed in [[Gofrado - release 0.52.0 your steps 5 December 2026|Gofrado: release 0.52.0, your steps (5 December 2026)]], under "The real run"; nothing in that list has changed.

> [!NOTE] Claude
> **The lead, 6 December, 10:29, on your plan of 10:22. ==Do not start the run yet.==**
> - **What the plan shows:** the three open sources are whole, the sample is drawn in full (70, 70, 100, 60; no shortfall), all 300 items are matched, the cap is $8.00 with nothing spent, and the run would cost at most $5.0589. All of that is as it should be
> - **What stops it:** "check A: 0 items can be linked, of the 80 it needs". Check A is the one that sends your stored Oxford meanings, and it works only for a card whose meaning carries a link to one of them. The tool found that link for none of the 300. Without check A the second question (do the open dictionaries hold the right meaning) cannot be decided, and the run would still spend up to about $5 on it
> - **What I do not know: why.** By the tool's code there are four possible reasons for each item: the card is a phrase; the card's meaning holds no link; your word bank holds no Oxford entry for the word that the tool can read; or the link is not among that entry's meanings. The plan prints the count and not the reason, which is a gap in the tool. I may not read your word bank, so I cannot tell which
> - **What I have done:** a small piece, D-15, is queued on the service's line since 10:28: the plan then says the reason, by counts only (nothing of an entry or a card is printed). It is in tonight's cut. After you merge that cut, the same `--plan` command, two minutes, shows one or two more lines; send me those, and I can say what the trial needs
> - **Nothing was sent and nothing spent** by what you ran, and nothing of yours left your Mac

> [!NOTE] Claude
> **The lead, 6 December, 18:32, on what ChatGPT found for you about Open English WordNet** (pasted into the chat at 18:31): the site en-word.net does not answer, and the download links in the release's description all point to it; but the same release, "2025-edition" in the project's own repository `globalwordnet/english-wordnet` on GitHub, has an Assets part with the files held by GitHub itself (XML, JSON, RDF and WNDB, each also as "2025+" with proper names).
> - **Nothing of yours is held up by it today:** your plan of 10:22 showed every source present, so the trial already has its WordNet file
> - **What it is good for:** a second place, the project's own, to take the file from while the site is down; a later small piece could let the tool's fetch use it. Which of the formats the tool reads I have not looked up now
> - **Where it belongs:** WordNet's site and questions 163 and 164 are with the older lead chat; I leave them there and note this here so that it is not lost
> **Not checked by me:** I opened none of the links and did not try the site (to spare the allowance; and a page a web tool returns is no proof either way)
> [!NOTE] Claude
> **The lead, 7 December, 22:48: what the trial is for, and how to judge a pair** (your question in chat at 22:46; nothing of your example is copied here).
> - **What it is for:** to find out whether a card's meaning can be made from open dictionaries (Wiktionary, Open English WordNet, ECDICT) with Claude, in place of your stored Oxford entries. Three questions, each with a pass mark you chose on 3 December: is the word in an open dictionary at all (answered by the run, no rating); do the open dictionaries hold a meaning that fits the sentence (Claude judges, and the 20 audit screens check Claude); and is the meaning written from them usable, in English and in Chinese, and at least as good as the one on your card (the 60 pairs). The reasoning behind it is in your own paper S-18 of 26 November, which is kept out of the repositories and which I have not read
> - **On a pair's screen one gloss is your card's and the other is the open one.** Which side is which is drawn by chance and never shown: do not try to guess
> - **The page's own question is the rule:** "How good are A and B for the word in bold, in this sentence?" Judge each gloss against this sentence, not against the dictionary
> - **good:** with this gloss on the card you would read the sentence rightly, and nothing in it is off. **usable:** you would still read the sentence rightly, with a small leap or a nuance missing. **wrong:** it gives a meaning the sentence does not use and would lead you away from it, or it is mistaken
> - **A true meaning that is not the one in use** (the original sense where the sentence uses a figurative one, say) is usable if the sentence's meaning follows from it plainly, and wrong if it does not. That it is worth knowing does not make it good for this sentence
> - **"Which is better?"** is which you would rather have on the card for this sentence. "the same" is a real answer and counts in the open dictionaries' favour, so choose it when you would truly be as content with either, not when you are unsure
> [!NOTE] Claude
> **The lead, 7 December, 22:53: a screen whose word is not really a word in its sentence** (a name, or a play on words; your second example in chat, not copied here).
> - Rate each gloss as it serves the sentence: a dictionary's meaning that the sentence does not use is **wrong**, on both sides if both miss it, and then "the same"
> - It does not treat the open dictionaries unfairly: your own card's gloss is rated on the same screen, and the results set the open side's share beside your cards' share. A sentence no dictionary can serve lowers both alike
> - Keep a tally of such screens (a count, no words) and tell the lead with the results, so that they are read with it
> - Whether the capture stays in your word bank is yours to settle in your own tools; the trial changes nothing there, and neither does the lead

## Must try: the app

**Ready since 6 December, 06:36,** once the app is on your phone. Five lines, about five minutes. No line waits more than ten seconds.

- [x] **Either mode:** in Settings, scroll to the very foot. Right: "Gofrado 0.54.0 (5400)"
- [x] **"On my Mac":** open Notes. Right: your pages are listed as before, with no grey line above them. (Nobody has yet seen the new app read a real answer of your Mac's; with 0.52.1 or 0.52.2 on your Mac the page should look the same)
- [x] **"On my Mac", folded, your Mac out of reach (Tailscale off on the phone):** switch away from Gofrado and back. On Capture, paste a passage that holds a name, tap "Mark words", tap one word, then the small Capture button at the right of the low row. Right: the low row shows the start of "Your Mac is out of reach. 1 word is saved …", cut to one line, and it goes by itself after about five seconds. The tray in the rail then shows "Saved on this iPhone" with your word
- [x] **The same page, Tailscale still off:** tap the purple dot, tap the name in the passage, then the small Capture button. (If the passage has gone, paste it and tap "Mark words" again first.) Right: the low row says "Not captured" in red, the Capture button beside it, and it is still there after ten seconds; a tap on the name takes it away. ==Then turn Tailscale on again.== The word of the line before then goes to "Captured words" on your Mac, where you can remove it; nothing goes to your word bank
- [x] **"On this iPhone (try-out)"**, with "Find books in Open Library" on in its Settings (it needs your phone and the real Open Library; the workshop has only a stand-in): in Library, tap "Add a book", type a made-up title and author, and tap "Look up in Open Library". Right: "Open Library has no book that matches." and under it "Sent to Open Library: the title and the author." Then, in the same sheet, put a real book's title and author in their place and tap "Look up in Open Library" again. Right: rows of books come, the first line is gone, and no red "Open Library could not be reached." appears. Tap "Cancel": no book is added. (Only the title and the author you type go to Open Library, with your phone's internet address as for any website. On your phone each ask waits on the network, which the workshop's stand-in never does: this line is the one real test of Z-06's doubt)
> This works. A small detail to improve: the search can happen as soon as the title is typed in and the user taps the author field. Often, the title would have been enough. The reverse is true too, after the author is in, search for books written by the author. This can happen before the user tap “Find books in Open Library”. We can keep the “Find books in Open Library” for now, but we don’t need to wait for it to be tapped. A search is free. 

> [!NOTE] Claude
> **The lead, 6 December, 10:25. All five lines ticked: the app 0.54.0 is tried, and the service's two lines with it.** Your fifth line is the first time anyone saw two look-ups in one sheet against the real Open Library: Z-06's doubt is settled on a phone.
> **Your comment is taken as a piece of run 22 (N-53), clear enough to build without a question:** with "Find books in Open Library" on, the look-up starts by itself when you leave the title's box with something typed, and again when you leave the author's; an author alone looks for that author's books. The button stays. What I add, so that it stays honest and cheap:
> - It asks when a box is left, not at each letter, and a newer look-up stops the one before it
> - The line "Sent to Open Library: …" still says what went, each time
> - Nothing is asked while the switch is off
> It is drafted today and goes on the first app line after the streaks' pieces

## Try later

**The service, 0.52.2:**

- [ ] **"On my Mac":** in the Library, open "Hidden books" and look for a book you know you put back on your shelf. If one is there, "Show again" puts it back on your lists. (B-152 stops this from happening again; it does not undo a book already hidden.)
- [ ] **"On my Mac":** capture a word with your Mac out of reach (Tailscale off on the phone), turn Tailscale on, wait until the word has gone to your Mac, then in "Captured words" remove it. Right: it goes, and does not come back

**The app, 0.54.0:**

- [ ] **"On my Mac":** after "Not captured" for a name with your Mac out of reach (Tailscale off on the phone), tap "Show the words". Right: "Not captured" and under it "Your Mac is out of reach. Words can be captured when it is back; your marks stay on this page."
- [ ] **"On my Mac":** after the same "Not captured", turn Tailscale on and come back to Gofrado. Right: "Not captured" goes when your Mac answers, and the name can be captured
- [ ] **"On my Mac", opened:** the same capture of only a name with your Mac out of reach (Tailscale off on the phone). Right: the side pane says "Not captured" and the reason
- [ ] **"On my Mac":** with your Mac in reach, mark one word and Capture. Right: "✓ 1 word kept." goes by itself after about five seconds, as before
- [ ] **"On my Mac":** in Notes, press and hold a page and tap "Save on this phone". Right: it is saved as before, with its tick, and no red line at the top
- [ ] **"On my Mac":** with your Mac out of reach (Tailscale off on the phone), open Notes and tap a page you saved. Right: "Your Mac is out of reach." with "Try again", then "The pages saved on this phone still open.", your list below, and the saved page opens
- **If a Notes page were ever online-only again** (do not make one on purpose), with the service 0.52.2: above the list a small grey line, "“<name>” is not downloaded on your Mac (it is online-only in Dropbox). In Finder, choose “Make available offline” for the folder <folder>." If you had saved that page on this phone, it stays listed under "Saved on this phone" with "Not readable on your Mac just now. The copy saved on this phone opens.", and opens
- [ ] **"On this iPhone (try-out)":** tap the cog and scroll to "What your Mac adds". Right: Capture, Home, Library and Review, each with its line, and no page of the tabs ends with "Lives on your Mac" any more. With "Find books in Open Library" off, Library's line reads "Bookcases and shelves read from photos. Finding a book by its title. Chapters, characters and scanned pages."
- [ ] **"On this iPhone (try-out)":** answer three cards in Review, quit Gofrado and open it again, then open Review. Right: "Answered today" lists the three, and the Review streak counts today, as before
- [ ] **"On this iPhone (try-out)", opened:** open Home, Notes and Review. Right: the row of tabs at the top with the cog at its right end, and no second row with the tab's name under it, as in "On my Mac"
- [ ] **"On this iPhone (try-out)":** in Settings, read the footer under "Find books in Open Library". Right: it says "the title and the author you look up" and "this iPhone's internet address"
- [ ] **"On this iPhone (try-out)":** with no key saved under "Claude on this iPhone" and no card, open Review. Right: under "No cards yet. Make one from an explained word in Captured words." stands "Explaining a word needs Claude and a key of your own: see “Claude on this iPhone” in Settings."

## What changed that you did not ask for

**The service, 0.52.2:**

- A bookcases file that your Mac cannot read when it starts is moved aside whole, under its own name with the day and time added, and nothing is written. Before, the start could write over it
- With the file of phone ids damaged, removing a word that came from the phone is refused with a sentence, until that file is moved aside by hand
- A record of the dictionary trial's spend that holds anything but a plain number of nought or more stops the trial with one line, before the plan and before any call
- Notes leaves out a page it cannot read and names it, instead of failing whole. The app 0.54.0 shows the names; the app you have now ignores them

**The app, 0.54.0:**

- Notes shows, small and grey above the list, each sentence your Mac sends about a page it left out, and keeps a page you saved on this phone listed under "Saved on this phone" while your Mac names it. "Save on this phone" on a page your Mac cannot read says your Mac's reason, not "can't be reached"
- "On this iPhone", opened: no second row with the tab's name under the row of tabs
- Looking a book up in Open Library says what was sent even when nothing is found, stops asking once "Add a book" is closed, and reads at most a fixed size of answer. Its footer in Settings names your device. Review says, while no key is saved, that explaining a word needs Claude and a key
- Under "What your Mac adds", Library's line no longer says a book is found "by its cover", since the phone reads a cover itself
- The workshop's own checks now fail if any tracked file of the app holds a name of your private network. Nothing you can see

## Not verified by anyone

**The service, 0.52.2:**

- The deploy on your Mac
- A real run of the dictionary trial; a damaged record of its spend on your Mac
- A damaged or unreadable bookcases file, ids file or page on your Mac: the workshop made each by hand in a test

**The app, 0.54.0:**

- Your phone, your iPad and your Mac's app: every picture is the simulator's, with made-up pages, words and books
- The new Notes reading a real answer of your Mac's, and a real page kept online-only by Dropbox
- The real Open Library, and a slow answer from it: the workshop asks a stand-in that answers at once
- "Not captured" in the low row on a real phone, and a real refusal by your Mac
- Save on the first page with both boxes filled, on any screen: the step list for it cannot pass as written (the list's fault), so it is held by reading the code. Your devices never met the first page at 0.53.0
- iCloud: nothing reaches it. SQLite's own all-or-nothing write on a phone is modelled, not run
- VoiceOver and the largest text size

## Known limits

**The service, 0.52.2:**

- Nothing on a screen tells you that a bookcases file was moved aside or that the ids file is damaged: only your Mac's log does. A piece of run 22
- The guard on the bookcases file holds at the start only. A file damaged while the service runs can still be written over at the next bookcase change: a piece of run 22
- "Delete now" on an older removal of a book that is back on your shelf still hides the book, until the piece of your answer 185 is built (run 22)
- A book hidden before 0.52.2 while it stood on your shelf stays hidden until you show it again
- Between this deploy and the app 0.54.0, a Notes page that your Mac leaves out is missing from the list without a word, because the app you have does not show the names. None of your pages is online-only since you made the folder available offline on 5 December

**The app, 0.54.0:**

- Nobody has measured Review in "On this iPhone" at a year of answers on a phone. N-41 takes away one cause of slowness; whether a pause remains is not known
- The three iCloud pieces (C-04, C-09, C-05) are groundwork behind a switch that is off: nothing reaches iCloud, and the app calls none of this code yet (checked by me at the cut's tip). My reviews found two gaps in it. A removal would go unrecorded for a store that is not the database (C-09). And a newer copy from iCloud that is held back for a moment is kept only in memory, so a restart at the wrong moment could let this device's older copy be sent over it (C-04). Both are mended in run 22, in two pieces of their own, before the piece that needs your step in Xcode. That piece (C-06) therefore starts later in the day than I told you, and may lead the run after
- Folded, with your Mac out of reach, the line that a word is saved on this iPhone is cut to one line; and when names stay marked the line is not seen at all before it goes. Question 196 asks what you want there
- In Notes, a page under "Saved on this phone" stays listed after "Remove from this phone" until the list is next asked of your Mac
- Two of the workshop's own step lists fail on this cut, both by the lists' fault and not the app's (one waits for a sentence that is now below the screen; one taps a heading where it means a box). They are mended first in run 22
- The workshop's stand-in for Open Library answers at once. So no check there can show a look-up cut short while it waits on the network: the fifth Must try line is the only test of that, until run 22 gives the stand-in an answer that waits. For the same reason, whether a look-up under way is stopped when its part of the sheet is scrolled out of sight is not shown by anyone: folded, that part cannot leave the screen
- The workshop's new check that no file of the app holds a name of your private network reads text files only; a file that is not text is passed over, and file names are not searched. By my own count at this cut, none of its 1,272 files and none of their names holds one. Run 22 makes the check read every file whole. Until then, as before, no copy of the app goes to anyone
