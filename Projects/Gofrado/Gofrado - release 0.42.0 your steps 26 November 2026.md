# Gofrado: release 0.42.0, your steps (26 November 2026)
#gofrado/releases

From the lead, 26 November 2026, 17:42. The queue's seventh run went from 13:54 to 17:41 and is closed: **eleven pieces, each passed at its first report.** The service is 0.42.0. **Nothing is deployed or committed.**

## Read first

- **0.41.0, which is running now, can rate a card twice** when Anki takes an answer and its reply is lost. I found it in review today; it has been there since the sitting was built, and my review then missed it. 0.42.0 mends it (R-13). Until you deploy: if the page says "Anki is not open" while Anki is open, a card you answered Again or Hard just before may be taken twice when it is sent again.
- **Nothing to count before this deploy.** No stored file changes its form.
- **Have Anki open on its deck list, and synced, for the must-try.**

## What is in it

| Piece | What it does | Without the Mac |
|---|---|---|
| B-44 | Making the service's app writes nothing: the fault found at the last close, mended, with its test | the Mac's only |
| B-45 | The Articles shelf has its spines after a restart; an article added twice is one, and the one doubled this morning folds back; thicker spines with air; the next shelf comes forward after a hide | better with the Mac |
| R-10 | The sitting says which thing failed (Anki shut, slow or silent; the vocabulary server; the Mac out of reach; the review screen) and tries again by itself first | the Mac's only |
| R-11 | A handful is read from Anki directly, by reads only, in Anki's own order; "The weakest first" is a choice in the cog | the Mac's only |
| R-13 | A card cannot be rated twice: the Mac reads the card's count of reviews before asking Anki, and before any second asking | the Mac's only |
| R-12 | A sense's capsule is hollow until answered, then takes that answer's colour; the four buttons in a column at the right; the last sense sends the card, with the waves; "Clear and Send" a switch in the cog | the phone's own |
| B-46 | All books' two controls on one row; the "⋯" clear of the search field; "Title from the link" turned on again fills again; a link taken out of pasted words | the phone's own |
| B-47 | A book as a passage's source by one search: your books first, near spellings too; then Open Library; one tap to confirm; "as typed" for a book found nowhere | the Mac's only, today |
| B-49 | The Mac and the app both read `duo://` and `gofrado://` links; nothing writes the new form yet | notices are the Mac's |
| B-48 | The rename's code half: `GofradoShortcuts`, `GofradoIntents.swift`, names made on the fly, comments; and the scripts made ready for renaming the folder `Duo/` | the phone's own |

R-13 is the eleventh: I added it from the review of R-10, under your "Go for pieces that need no answer", and told you at 15:03.

## Checked, on the tree as it stands (17:36 to 17:41)

- [x] 1,416 service tests pass and 1 is skipped; pyflakes clean
- [x] 2,214 app checks pass; the names' checks 28; the type-check 90 files
- [x] A clean build for the iPhone and for the Mac: 0 errors, 0 warnings each
- [x] Your steps below walked on a scratch state folder shaped as 0.41.0 leaves one: making the app writes nothing; a start changes no file's form; the sitting's summary, the try-out's and the Library answer
- [x] Pictures of my own for every piece that shows, by the simulator on the cover screen
- [x] The double rating shown on a stand-in before R-13 (two answers in its Anki) and gone after it (one), with a stand-in of my own for the count

## Not verified by either chat

- **Whether the iPhone Duo passes a touch in the rail to an app.** The buttons are laid out there and the simulator draws them; only your thumb can say
- **The order of a handful against your own Anki.** It was never run against it
- The waves in motion: stills only
- Your saved shortcuts and Siri phrases after the provider's rename
- A real lost reply; a real share from The Economist's app; a real answer from Open Library
- How long the first handful takes on your Mac (about 800 cards read once; later ones are light)

## 1. Test and deploy

- [x] Test:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && pip install -e ".[dev]" && pytest
  ```
  Expect 1,416 passed, 1 skipped (1,417 passed if `zstandard` is installed).
- [x] Deploy:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ./deploy/install.sh
  ```
  Expect "Version 0.42.0" and its checks passing.

Your notes:

## 2. The app onto the phone

- [x] In Xcode, run Gofrado on the phone, after the deploy

Your notes:

## 3. Must try

**The sitting (Anki open on its deck list, synced)**

- [x] Progress → Decks → Vocabulary → Review by senses → Begin. **Touch one of the four buttons at the right.** If a touch in the rail is not taken: the cog → "Buttons at the foot", and tell me
> I think the four buttons are too low for the right thumb to comfortably press. I would like them to be lifted to a high position on the rail below the phone signal symbol. 
> **Lead, 28 Nov 00:32:** Taken as piece **R-14**. The column now stands at the foot of the rail (20 points up from the screen's foot); it will start just under the system's signs at the top of the rail. The simulator can show where the buttons sit; only your thumb can say whether that is right, so it comes back to you as a Must try.
> I noticed that when I chose different answers (1 green and 1 amber in this case) for the two senses, they move to different sides after the card is done. That’s not what I was trying to achieve. What I was hoping is that the two light blobs merge into the combined resulting colour while moving towards the save edge (which is where the cards is going considering the combined results). Later, we may develop something that split the card based on senses, in which case the halos shooting towards different sides may be a useful animation. Not now. 
> **Lead, 28 Nov 00:32:** Taken as piece **R-15**. As built, each sense's light goes to the edge of its own answer. It will be: the lights leave their rows, merge into one light in the colour of the card's own answer, and go to that answer's edge. Nothing about splitting a card by its senses is built.
- [x] **The first cards are the same, in the same order, as Anki's own review of Vocabulary** on the Mac (look there, do not answer there)
- [x] Answer three cards. A capsule fills with its colour at each answer. A card of several senses sends itself at its last answer, with the waves: say how they look
> This works. However, I notice three other design problems:
> 1. The sense highlight and the example sentence highlight is the same colour (blue). I would prefer the sentence highlight to be in a similar colour shade as the sentence background (e.g. gamboge) and different from the sense. 
> 2. When there is only one sence, the sentence is not highlighted. This creates a visual inconsistency compared to the multi-sense cards. I think we should highlight the sentences anyway even though there’s no potential confusion. (I found that sentences without highlight a shade difficult to read in dark mode.)
> 3. At the moment, the sentence aggregate at the bottom after all the senses. This makes it hard to read the sentence while the corresponding sense is highlighted. I suggest we make some animation to split the highlighted sense and the next sense, display the corresponding sentences in this gap – effectively bring it/them up from the bottom to right beneath the sense. After the answer is chosen for this sense, we can close the gap and put the sentence(s) where they normally are. 
> **Lead, 28 Nov 00:32:** Points 1 and 2 taken together as piece **R-16**: a lit sentence's mark (its bar and its ground, both the app's blue today) gets a warm colour of its own, apart from the sense's blue, and a card of one sense has its sentences marked too. The piece will bring pictures of two or three candidate colours on one card, light and dark, gamboge among them, for you to choose from. Point 3 taken as piece **R-17**: while a sense is lit, its sentences stand in a gap right under it; when it is answered the gap closes and they go back to their place. R-17 is the larger of the two and comes after it.
- [x] The swipe still takes the last card back
- [x] In Anki afterwards: today's reviewed count has risen by the number sent, each card once
- [x] Lock the phone for a minute, unlock: the card is there, no message, and the next answer goes
- [x] Quit Anki in the middle of a sitting: "Anki is not open on your Mac". Open it: the message goes at the next answer or at "Try again"

Your notes: We need to think if there is a way to better mimic the Anki short-term scheduling. Often, Anki brings back a “learning” or “again” cards in 1m/10min or similar short time frames that is well within the time needed for 20 cards. This causes the scheduling of our app different from the Anki official app. I wondered if this can be solved by a more intricate design. I understand the imperfect synchronisation, but maybe we could sync time and use a local timer and cache to resolve this.

> **Lead, 28 Nov 00:32:** Not for a builder tonight: it needs a design first, and I will write it for you as a short paper by the morning. What I can say now. Anki's own reviewer shows a card answered Again when its learning step has run out (a minute, ten minutes), or sooner when nothing else is left and the step ends within the preset's learn-ahead limit. Our handful is read once, so the card is not seen again until the next handful. To follow Anki, the Mac would read each answered card's new due time from Anki (a read, through the door it already uses), and the phone would keep the handful's own clock and put the card back when its time comes. The steps and the learn-ahead limit are the preset's, so this leans on your answer to question 5 below. Nothing here would be tried against your Anki by a chat.

**The Library**

- [x] Close the app from the app switcher, open it, go to the Library: the Articles shelf has its spines, and they are easy to hit
- [x] The article that was doubled this morning is one again, with its words
- [x] "Choose a saved article" on one already there: it stays one
- [x] All books on the cover screen: the two controls on one row. The "⋯" at a shelf's heading: clear of the search field
- [x] In The Economist's app, Share → Copy, then paste into the Link field of "Add an article": the link, the title and the paper each in its place
- [x] "Title from the link" off, change the title, on again: the title is fetched again

Your notes:

**A book as a source**

- [x] A passage's source → Book: type part of a title you own: it is offered at once
> The searching works. But due to the screen ratio of Duo, I don’t see the suggestions as they are hidden under the keyboard. I suggest that, as soon as the typing starts in the search field, we shift the UI upwards so that the search field is at the top fo the screen, also hide the “Add a book from its cover” which is probably not going to be used in such scenarios. This should allow at least a few top matches to be visible to the user. 
> **Lead, 28 Nov 00:32:** Taken as piece **B-62**: once typing begins in the book's field, the field moves to the top of the sheet and "Add a book from its cover" is hidden, so that the matches stand above the keyboard; cleared, the sheet is as before. The simulator's pictures have no keyboard, so this too is yours to judge on the phone.
- [x] Type one you do not own: after a moment Open Library's candidates appear. Tap one: it is the source, and All books has it with its author
- [x] A title you own with one letter wrong, then "as typed": it asks "Is it …?"
> I have Bleak House, but typing ‘Bleaj’ did not bring up the book as a suggestion.
> **Lead, 28 Nov 00:32:** A rule of mine that is too strict, found in the code (`BookSearch.near`): one wrong letter is forgiven only in a word of six letters or more, and only once the whole word is typed. "Bleaj" is five letters, so nothing matched; "Midlem" for Middlemarch would fail too, for the second reason. Taken as piece **B-63**: one slip forgiven from five letters typed, in a word's beginning as well as in a whole word; a true match still comes before a near one. Its checks will carry your example.

Your notes:

**After the rename's code half**

- [x] Each Shortcuts action once, and one Siri phrase
- [x] A notice that leads somewhere still leads there; the "Check Gofrado notices" automation still delivers
- [x] Open one visual; tap a word in a passage
> Not sure I understand this test
> **Lead, 28 Nov 00:32:** My wording was too short. The rename changed two names the app makes up for itself while it runs: the address it loads a visual's page from, and the link behind each word of a passage. If either had been renamed wrongly, a visual would open blank, or a tapped word would do nothing. So: (1) on the Visuals page, open any visual and see that its page shows; (2) on the Read tab, with any passage, tap a word and see that its card opens. Half a minute, and nothing else depends on it.
> **Chen, in chat at 00:39:** "Both worked".

Your notes:

## 4. Commit, once the must-try is done

- [x] Delete the two `_to_delete` folders first. They hold only scratch that the chats moved aside:
  ```
  cd ~/Code/Duo && rm -rf _to_delete && cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && rm -rf _to_delete
  ```
- [x] The app:
  ```
  cd ~/Code/Duo && git add -A && git commit -m "0.42.0: the Articles shelf mended; the sitting's look, order and failures; one search for a book; pasted links; both link forms; the rename's code half" -m $'Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw'
  ```
- [x] The service:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git add -A && git commit -m "0.42.0: making the app writes nothing; articles joined; the sitting says why, reads Anki directly and cannot rate a card twice; both link forms" -m $'Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw'
  ```
- [x] Then, when you choose: the folder `Duo/` renamed in Xcode. Its steps are a note of their own: "Gofrado: renaming the folder Duo in Xcode, your steps (26 November 2026)"

## 5. Try later

- [ ] "The weakest first" from the cog; how long a handful takes now (one line a handful in the service's log, with the order and the calls)
- [ ] Note any "Anki did not answer in time" or "Anki did not answer": the log has a line for each, with Anki's own words
- [ ] A line "found by the count" in the log: a reply was lost and the card was not asked twice
- [ ] "Clear and Send" on in the cog: as before. "Reduce Motion" on in iOS: one glow, nothing travels
- [ ] Opened on its side: the column of buttons in the rail at the right
- [ ] Take an answer back: its capsule is hollow again
- [ ] Hide Finished while it is at the front: Articles comes to the front
- [ ] The books on the front's large shelf are 12 points shorter than in 0.41.0: say if it shows
- [ ] A title Open Library does not have: "Not found in Open Library.", and "as typed" still works

## Yours to decide

1. **New cards: which door.** (a) A second answer tool in your own vocabulary server, using AnkiConnect's API v1. (b) The Mac answering Anki directly through API v1, a second way of writing to Anki.
   > My suggestion: (a). One door, one log, your rules in your own code.

   Your answer: as suggested
   > **Lead, 28 Nov 00:35:** Then the door for new cards is your vocabulary server. That server is yours and no chat changes it, so my part is a page saying exactly what the new tool takes, does and answers, and what the Mac will ask of it. You add it, or start a session on the MacBook to add it. The page comes with the morning's papers.

2. **Shall I look in Anki's log of reviews for a card answered twice this morning?** Counts only.
   > My suggestion: yes. It costs a minute and settles whether the fault ever bit.

   Your answer: as suggested
   > **Lead, 28 Nov 00:35:** Done at 00:34, through your server's read of Anki's review log (counts only; the file it wrote is in `improvement/anki_exports/`). **No card was answered twice by the fault, as far as Anki's log can show.** An answer sent by the app is recorded by Anki as taking under 0.3 seconds, which tells it from your own answers in Anki. On 26 November, 82 cards were answered through the app. Six of them were answered twice that day; in every one of those the first answer was Again, and no second answer came within five minutes of the first. A double rating would be the same answer twice, close together. One pair has the same answer twice: Again at 10:13 and Again at 14:55. That reads as a card missed in the morning and missed again in the afternoon. Anki's log alone cannot rule out that the second was a held answer sent late; the service's log for 14:55 that day would settle it, if you want it settled.

3. **The buttons at the side or at the foot**, once your thumb has tried both; and the waves as they are, softer, or gone.

   Your answer: As said above. Having two ooptions is good, but the side one needs to be lifted. I’ve commented above on the wave design too. 
   > **Lead, 28 Nov 00:35:** Both places for the buttons stay as a choice in the cog. R-14 lifts the side one; R-15 is the waves.

4. **Two articles with the same title and paper, no link, on different days** ("Letters" in two issues) are taken as one when the second is added.
   > My suggestion: where both carry a day and the days differ, they are two. A small piece.

   Your answer: see the Must try answer related to this
   > **Lead, 28 Nov 00:35:** I take this as your principle from the run 8 note: where what is known cannot tell two apart, they are one. So: the same title and paper with two different days are two; with no day, or the same day, they are one. I asked there for a plain yes before building it, and that line is still empty, so I ask once more in chat. The piece (B-65) is not written yet; it goes at the end of the line once you have said yes.
   > **Lead, 28 Nov 00:39:** You answered in chat at 00:38: "For the same title and paper, it should be the same article too. Reading it on a different day shouldn't change things. And I hope the paper doesn't have two articles of the same title on different days." So it stays as it is, **B-65 is dropped**, and nothing is built. Two things so that it is on record. The day in my question was the article's own day (its issue), not the day you read it; the day you read it never made a second article. And a column that keeps its title from issue to issue (a weekly "Letters") will be one entry when added without a link; with their links, two such pieces are already told apart.

5. **The preset's settings** (learn-ahead, how learning and reviews mix) are the ones read in May. Shall the Mac read them from Anki at each sitting, so that a change you make in Anki is followed?
   > My suggestion: yes. It is one more read through the same door.

   Your answer: see the Must try answer related to this
   > **Lead, 28 Nov 00:35:** I take this as yes: you want the sitting to follow Anki more closely, and the steps and the learn-ahead limit it would follow are the preset's. Reading them at each sitting goes into the same design as the short steps, and is built with it, not tonight. Say if I have read you wrongly.

6. **For the Mac to start writing `gofrado://`**, a device must tell the Mac its app's version when it checks in. May a check-in carry it?
   > My suggestion: yes.

   Your answer: as suggested
   > **Lead, 28 Nov 00:35:** Added to tonight's line as B-64: a check-in carries the app's version and the Mac keeps it. Nothing starts writing `gofrado://` in that piece; that is the step after, once the Mac can see that every device is new enough.

## Things to know

- **A card rated twice.** Your server's `anki_answer_card` asks Anki four things in a row, the third being the answer. If Anki took the answer and no reply reached the Mac, the Mac said "held", the phone sent it again, and Anki was asked again. I showed it on a stand-in on today's code and on 0.41.0's, never on your Anki. This morning's log had no warning, so the commonest way in (a wait running out) did not happen then
- **The first watcher you started after stage 1 failed every build.** Not the rename's doing: the watcher runs with file-name expansion off, and the script that finds the project used a pattern. I mended it myself while the queue was closed, and you committed it
- **My review of 0.41.0's Articles shelf passed a shelf that is empty after a restart.** Its pictures fed the articles in directly. They now load as the phone does
- **I added R-13 to the run myself**, under your word for pieces that need no answer, and said so at once
- The order of a handful rests on my reading of Anki's rules and on each card's time of change. Your look beside Anki is its test
- The builder ran one `git diff --stat` from its sandbox, against the rule, and said so. I found no lock file in either repo and the index as your commit of 13:51 left it
- The subagent that wrote paper S-21 printed twenty keys of a file of your words in its own tool output, and said so. They went nowhere else
- "Read a passage" takes its Link as a URL, so a shortcut should hand it the address alone
- The waves were seen only as stills. Two things the stills show: the glow at the foot ends in a straight line about 20 points above the screen's foot, and the rail's foot stays white
- "FT" and "Financial Times" with the same title and no link stay two on the Mac; the app shelves both under one journal