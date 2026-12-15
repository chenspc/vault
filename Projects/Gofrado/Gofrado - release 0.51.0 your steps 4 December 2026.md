# Gofrado: release 0.51.0, your steps (4 December 2026)
#gofrado/releases

From the lead (Claude Fable 5.2), 4 December 2026, 20:05. The lead's chat: https://claude.ai/code/session_01AyWSDbMdy611Yg3YsR3utc

**Merged by you at 20:59 on 4 December, and read by me (under step 1). Must try and Try later are below. It is the app only. Gofrado on your Mac stays 0.50.0, and there is nothing to deploy.** Every note: [[Gofrado - all the notes|Gofrado: all the notes]]. The release before: [[Gofrado - release 0.50.0 your steps 4 December 2026|Gofrado: release 0.50.0, your steps (4 December 2026)]], whose table shows each piece of run 19.

> [!NOTE] Claude
> **The lead, 4 December, 21:01: you merged before B-141's check was read, so B-141 is not in 0.51.0 and waits for the next release.** The merge line in step 1 stays as it was. What B-141 mends stays under "Known limits" until then.
> **The lead, 4 December, 20:05:** One small piece more, B-141, is built and waits for its check: it adds the checks that hold "Delete now" behind its question in Recently Deleted, and mends three small things on that page (they are under "Known limits"). **It is not in this merge.** If it has passed before you merge, I change the merge line in step 1 to name it, and say so here. Once you have merged, it waits for the next release: one version number must not name two different apps.

## In short

- **Words captured while your Mac is out of reach are no longer refused.** In "On my Mac", with your Mac out of reach (Tailscale off on the phone), a captured word is saved on this iPhone at once, with the moment you captured it, and shown in Captured words under "Saved on this iPhone". When your Mac is back it goes to your Mac's Captured words by itself, and counts on the day you captured it
- **"Explain" works from the phone while your Mac is out of reach.** It asks Claude from this iPhone, with your own key, only after a page of its own has asked your permission. The meaning stays with the word and goes to your Mac with it. Claude is asked only while the phone knows your Mac is out of reach, and only for a word still waiting with no meaning
- **A removed word is never sent, and a waiting word is sent once**
- **The Library:** a book you are reading is marked "Reading"; a finished book has one row for its day. "Scan a cover" is a choice under Scan's hold, and the Library's rail has a "+" for "Add a book"
- **Recently Deleted:** a spine (the edge with the title on it) removed from a bookcase waits there for 30 days and can be restored to its place. "Select" lets you restore or delete several at once
- **A word with no source** can be given one on the page before "Add to word bank"
- **Reviewing:** the count at the top stands in the middle of the screen. In "On this iPhone", the word of the day says "No meaning here yet." where it has none
- **What it does not do:** nothing new goes to Anki or your word bank by itself; nothing that "On this iPhone" keeps goes to your Mac, and nothing it keeps is moved or changed by this release; reviewing in "On my Mac" is meant to answer Anki exactly as before

## Your steps

### 1. The app: merge, build, onto the phone

- [x] On the MacBook, in the watcher's Terminal window: Ctrl-C
- [x] Merge (one fast-forward of 33 commits, to `piece/J-01-fix-1`; two of the 33 are merge commits, where the run's three lines were joined):
  ```
  cd ~/Code/Duo && git fetch origin && git merge --ff-only origin/piece/J-01-fix-1 && git push origin main
  ```
- [x] `cd ~/Code/Duo && sh Checks/version.sh` (it says 0.51.0 (5100))
- [x] `cd ~/Code/Duo && sh Checks/build.sh mac clean` (it ends with 0 errors, 0 warnings)
- [x] `cd ~/Code/Duo && sh Checks/build.sh watch` (the watcher again)
- [x] In Xcode, run Gofrado on the phone. The project file and the package's lock file are as your commit left them; only the version's own file changes. **If Xcode has changed either by opening it, tell me before you commit it**
- [x] Tell me "merged". I then read `main` on GitHub, compare your app folder with it by digest (only the files git tracks, with no git run there), and read the build's status. The workshop's count of the app's checks at this state is 10,741

> [!NOTE] Claude
> **The lead, 4 December, 21:01. You said "merged" at 20:59; what I read:**
> - **GitHub:** the app's `main` is `piece/J-01-fix-1` (51d72ad), one fast-forward of 33 commits, two of them the join's merge commits; no address that is not `noreply` (counted, not printed). The service's `main` is unchanged (924983c, 0.50.0)
> - **Your app folder:** all 1,082 tracked files are the same as on GitHub, by digest, with no git run there
> - **The Mac's build:** `build-logs/status`: mac (clean) compiled at 20:59:39, 0 errors, 0 warnings; `mac.version`: 0.51.0 (5100)
> - **Branches:** the two delete lines are in step 2 below. **Read at 22:11: both done.** GitHub has, of the app, `main`, `piece/B-141` and the three old probes; of the service, `main`, `piece/D-02`, `piece/D-03` and `piece/D-05`
> - The list I compared with is in `duo-team/claude-code/_to_delete/` (`tracked-app-0.51.0.txt`): paths and digests only, yours to delete

**No step for your Mac's service:** it stays 0.50.0. Everything below works with the service you deployed today.

### 2. Tidy the branches (any time)

> [!NOTE] Claude
> **The lead, 4 December, 21:07:** These are the branches that are wholly inside each `main` now: 28 of the app, 5 of the service. Deleting them loses nothing. **Left alone on purpose:** the app's `piece/B-141` (passed; the next release starts from it) and three old probes that were never merged (`piece/P-05`, `piece/P-10`, `piece/P-15`); the service's `piece/D-02` and `piece/D-03` (the dictionary trial's second and third parts, not yet released).

- [x] The app's 28:
  ```
  cd ~/Code/Duo && git push origin --delete piece/B-123 piece/B-124 piece/B-125 piece/B-128 piece/B-130 piece/B-135 piece/B-136 piece/B-139 piece/B-140 piece/J-01 piece/J-01-fix-1 piece/N-13 piece/N-14 piece/N-15 piece/N-16 piece/N-17 piece/N-18 piece/N-19 piece/N-20 piece/N-34 piece/N-35 piece/N-36 piece/N-37 piece/N-38 piece/R-39 piece/S-24 piece/V-08 piece/V-09
  ```
- [x] The service's 5:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git push origin --delete piece/B-134 piece/B-137 piece/D-01 piece/D-04 piece/V-08
  ```

## Must try

- [x] **"On my Mac":** your Mac out of reach (Tailscale off on the phone). Open Gofrado, wait a few seconds, paste a passage into Capture, Mark words, tap two words, tap Capture. Right: the line under Capture begins "Your Mac is out of reach. 2 words are saved…" (pull the pane up to read it whole); Captured words shows the two under "Saved on this iPhone", each with the time you captured it. Then turn Tailscale on and come back to Gofrado. Right: within a few seconds, with no pull, "Saved on this iPhone" goes, and the two words are in your Mac's Captured words once each, at the time you captured them, not the time they arrived

> [!NOTE] Claude
> **The lead, 4 December, 22:07. You asked how to check the time on the Mac.** The app does not show it: a row of your Mac's Captured words has no time on it (only a word still waiting on the phone says "Captured at …"). My line above promised more than the page gives. Your Mac keeps both times in the service's own file, outside Dropbox. The command below prints only times, no word, for the words that came from the phone. Right: one line for each such word still in Captured words, with "captured" at the moment you tapped Capture and "arrived" later, when Tailscale was back. If it says the file is not there, your state folder is not the usual one: the line "Capture queue:" in your install's checks names it.

```
cd ~/.local/share/duo-service/state && python3 -c "import json; [print('captured', c['created_at'], '| arrived', c.get('received_at')) for c in json.load(open('reading-captures.json'))['captures'] if c.get('phone_id')]"
```

> It mostly worked as expected. However, after the reconnection. how to check the time of the captured words on Mac.
> After running the command above, I can see both times (captured and arrived). So I think it works.

> [!NOTE] Claude
> **The lead, 4 December, 22:11:** Taken: the words waited, went to your Mac when Tailscale was back, and your Mac holds both times, the captured one and the later arrival. That is what this line asks for; the missing way to see it was my fault, not the app's. You wrote "mostly": if anything else was not as expected, write it here and I take it up. If you want a row in Captured words to show when it was captured, say so and I brief it for the next run.
- [x] **"On my Mac":** your Mac out of reach (Tailscale off on the phone). Capture two words. Turn Tailscale on, come back to Gofrado, and at once open Captured words and remove the second word. Right: the second word never appears in your Mac's Captured words, and the first is there once. (If the second had already gone before your tap, it will be on your Mac: try again quicker, or count it as not tried)
- [x] **"On my Mac":** your Mac out of reach (Tailscale off on the phone). Capture a word, open Captured words and tap "Explain" on it under "Saved on this iPhone". Right: before anything is sent, the page "Before Claude is asked from this iPhone" says what is sent (the word and its sentence), to whom ("To Anthropic, which runs Claude"), when (only while your Mac is out of reach) and, if you scroll, what it costs. Tap "Allow". Right: in a few seconds the meaning shows under the word, the Chinese on its own line, and "Asked of Claude from this iPhone." (If "Explain" does not show, open Settings once in "On my Mac" or start the app again: a known limit, below. This is a real call with your own key)
- [x] **"On my Mac":** then turn Tailscale on and come back to Gofrado. Right: the word is in your Mac's Captured words; tap it: "Claude's explanation" shows the same meaning, with "Asked of Claude from this iPhone while your Mac was out of reach."
- [x] **"On my Mac":** open a book from one of your bookcases, "Remove it from the bookcase". Right: the question says it goes to Recently Deleted for 30 days. Remove, then open Recently Deleted. Right: it is under "Books", with "from \<bookcase\>, shelf \<n\>", the day removed and 30 days left. Restore it (touch and hold the row, or swipe left). Right: the row goes, and on that shelf it stands between the same two books as before
- [ ] **"On my Mac":** with something else still in Recently Deleted (a made-up book removed for the purpose will do), remove a spine, photograph that shelf again, then Restore the spine. Right: it is back on the shelf, and a grey line on the page says to check where it stands
- [ ] **"On my Mac":** remove a spine, swipe its row in Recently Deleted and tap "Delete now". Right: a red question comes first; Cancel leaves the row as it was. (Restore it afterwards)
- [x] **"On my Mac":** add two made-up books ("Test One", "Test Two") with the Library's "+", and remove both. In Recently Deleted, tap "Select", choose those two, tap "Delete now", and answer the question. Right: one question that says "Delete 2 books now?"; both rows go; nothing else on the page changes
> After Delete now. There is a new list of Hidden books where the books Deleted just now were there.

> [!NOTE] Claude
> **The lead, 5 December, 01:15:** That is as built, and my line did not prepare you for it. "Delete now" of a book does not erase its title. By your answer 102 of 2 December it stays off your shelves for good, and your Mac keeps the title in a list, "Hidden books", in the Library under "Recently Deleted", each with "Show again". The row is shown only when the list holds something, so you met it at your first "Delete now". The red question before the delete says it: "You can show it again from Hidden books in the Library."
> **What my line cost you:** "Test One" and "Test Two" now stand in Hidden books. They do no harm there, but nothing in the app takes a title out of that list except "Show again", which puts the book back. Whether you want a way to forget such a title is question 159 in [[Gofrado - questions for you 30 November 2026|Gofrado: questions for you (30 November 2026)]].

- [x] **"On my Mac":** capture a word from a passage with no source, open "Add to word bank". Right: under the red line the row has "Add its source". Tap it. Right: the sheet starts empty; the book you are reading is offered in its list but not chosen for you. Choose a book and tap Done. Right: the sheet closes, the row says it is asking your Mac again, then the red line is gone and the book is in the row; any word you unticked is still unticked; nothing is added until you tap "Add … to word bank"
- [x] **"On my Mac":** Capture, tap "Or type a passage", touch and hold Scan. Right: four, in this order: "Scan a page", "Scan a barcode", "Scan a cover", "Scan with Gofrado's camera". Choose "Scan a cover". Right: the camera comes at once; photograph a book's cover; your Mac's books for it are listed; tap one and "Add", and you are back on Capture with the source's row naming it. Then the Library, folded. Right: a "+" directly under the cog; a tap opens "Add a book"; "All books" has no "+"
- [x] **"On my Mac":** on Home, Anki's card, "Review on this phone", Begin, the phone opened, and review three cards as on any day. Right: the count at the top ("1 of …") stands in the middle of the screen, over the card's middle, with the cross and the buttons where they were; Anki's own browser on your Mac shows those three answered today, each once
- [x] **"On my Mac" and "On this iPhone (try-out)":** where the app shows its own version. Right: 0.51.0 (5100)
> How to check thsi number. I could only find the server number, which is 0.50.0

> [!NOTE] Claude
> **The lead, 4 December, 23:34:** My line did not say where, and it named the try-out wrongly. The app shows its own version in one place only:
> - **"On my Mac":** the cog, "Notifications", under "This device", the row "App, as your Mac has it". Right: 0.51.0 (5100). It is what the phone told your Mac at its last contact, so your Mac must have been in reach once since you installed the new build; pull the page down to ask again.
> - **"On this iPhone (try-out)":** no page shows the version. That half of my line cannot be tried; count it as not asked.
> - **The server number 0.50.0 is right.** Release 0.51.0 changed only the app. The service becomes 0.51.0 with the release of this run.
> - Outside the app, as far as I know and not tried on your phone: the phone's own Settings, General, iPhone Storage, Gofrado shows the version under the app's name.
> 
> I am briefing a small piece in this run: the app's version at the foot of its Settings, in both modes, so no later release has to send you looking.

> 0.51.0 (5100)

> [!NOTE] Claude
> **The lead, 5 December, 01:15:** Found, and right. Taken with your message of 01:14: every Must try line is done but the one that needs a shelf photographed again, which waits for you. Nothing in this run depends on it.
## Try later

- [ ] **"On my Mac":** your Mac out of reach (Tailscale off on the phone). Capture a word, open Captured words, tap "Remove" on its row, then "Remove". Right: it is gone, and after Tailscale is back it never appears in your Mac's Captured words
- [ ] **"On my Mac":** only if the page that asks your permission still comes up (once you have allowed, it does not ask again). Your Mac out of reach; capture a word; tap "Explain" and leave the page up. Turn Tailscale on, wait until the word is in your Mac's Captured words, then tap "Allow". Right: the page closes and no meaning is asked for; the word is on your Mac without a meaning; "What Claude cost this month" has no new line
- [ ] **"On this iPhone (try-out)":** after an "Explain" from the phone, Settings, "What Claude cost this month". Right: the call is there as "A word explained". And **"On my Mac":** Settings, "Claude from this iPhone": the month's line shows the same amount
- [ ] **"On my Mac":** your Mac out of reach (Tailscale off on the phone), "Scan a cover" and photograph a cover. Right: the finder says your Mac is away and asks nothing
- [ ] **"On my Mac":** the Library with the phone opened. Right: the "+" stands just left of the cog, and the cog where it is on the other pages
- [ ] **"On my Mac":** Library, a book you are reading. Right: its row says "Reading", not "Being read"; "+", then "A shelf by a rule", calls the choice "Reading"; on the Reading shelf, a book's swipe says "Neither"
- [ ] **"On my Mac":** a finished book with no day: the row says "Add a day". Tap it, pick a day in the calendar, Save. Right: "Finished on …" with an "x"; a tap on the "x" brings back "Add a day". Then "Only the year", pick a year, Save. Right: "Finished in …". Mark it Reading, then Finished again. Right: its day comes back, with "The day you gave before is back."
- [ ] **"On this iPhone (try-out)":** the same with a book of the try-out's Library. Right: the same row and the same sheet, with no word of your Mac
- [ ] **"On this iPhone (try-out)":** Home, with a word captured on an earlier day. Right: under the word of the day, "No meaning here yet."
- [ ] **"On my Mac":** a review on the cover screen. Right: with three buttons, a short count stands in the middle; on a card's answer side with four buttons, it stands as before, clear of the buttons
- [ ] **"On my Mac":** hold a spine on a shelf, "Remove it from the shelf". Right: the question says it goes to Recently Deleted for 30 days
- [ ] **"On my Mac":** your Mac out of reach (Tailscale off on the phone), Restore a row in Recently Deleted. Right: a message that your Mac cannot be reached, and the row stays
- [ ] **"On my Mac":** in Recently Deleted, "Select", choose two, "Restore". Right: both are back on their shelves, and their places on the drawn shelf are filled
- [ ] **"On my Mac":** in Recently Deleted, "Select", then "Select All". Right: "Deselect All", the title says how many are chosen, Restore and a red "Delete now" at the foot. Tap "Cancel" (not "Delete now": that would delete them all, after its question)
- [ ] **"On my Mac":** "Add its source", then Cancel. Right: the row is as it was

## What changed that you did not ask for

- **"Add its source" can add a book to your Library and make its Bear note.** If you choose a book your Mac does not know (typed in the sheet and used as typed), your Mac adds it to the Library and makes its Bear note, as adding a book does anywhere. A tap on an Open Library result in the sheet adds that book at once, and Cancel does not undo it. Both are the sheet's and your Mac's behaviour of before; the phone does not say so at the time
- **The count stands in the middle on the cover screen too,** when the review shows three buttons (with four it stays as before). That is the rule you asked for, applied where there is room. My brief had said the folded review would look the same; if you want it so, it is one line: tell me
- **Reviewing in "On this iPhone" opens the same page,** so its count moves to the middle too
- **A call to Claude already under way when you remove its word** is still paid and counted, and its meaning is dropped
- **In the few seconds before the phone notices that your Mac is back,** a tap on "Explain" still counts as away: the word and its sentence go to Anthropic though your Mac could already be reached. A call under way when your Mac comes back was sent while it was away; its meaning goes to your Mac with the word
- **Things waiting for your Mac still go while the app is set to "On this iPhone"** (your answer 150 (a)): only words and thoughts captured in "On my Mac", and only to your Mac
- A word whose meaning arrives while other words are being sent waits for the next start, return to Gofrado or pull before it goes to your Mac
- Remove's question on a waiting word says "It has not reached your Mac." For a word removed in the very second its own sending is under way, that is not true: it reaches your Mac
- On the cover screen, the permission's page shows what Claude costs below the fold: scroll to read it before "Allow"
- "A day / A year / Not known" is gone. "Add a day" opens on today, so Save at once saves today; to leave no day, Cancel. In "On this iPhone" the sheet opens at full height
- Choosing a book in "Add its source" takes two taps: the book, then Done. "Add its source" is on the Mac app's page too
- While choosing in Recently Deleted, the page's title says "Select Items" until something is chosen, and the back button is hidden; one row chosen gets the question in the singular
- The page's footer ("… Bear note are never deleted.") now stands under removed spines too, and is true of them: a shelf's photo is never deleted

## Not verified

- **Reviewing in "On my Mac" through the rebuilt pages, from end to end:** the workshop's whole comparison of a review before and after was still not made (N-36). Your own three cards are the check that counts, today's and the Must try above
- A Hard answer, a mark and a flag going to Anki through those pages
- **Your real Mac taking a word from a real phone:** nothing in the workshop has a phone. Also how long iOS takes to give up on a request with Tailscale off
- **A real call to Claude from the phone:** no session holds a key or calls Claude
- A word reaching your Mac twice, when your Mac took it, its answer was lost, and you had already dealt with the first copy on your Mac. The piece of your Mac's service that closes this (your Mac remembering the words it has taken) is owed
- A real camera for "Scan a cover" (the photo, its reading, Cancel in it, the book becoming the source), and VoiceOver on Scan's four choices and the "+"
- In Recently Deleted: a spine's swipe, "Delete now" and its question, a refused Restore and the grey line about a new photo were never shown on a screen in the workshop; they rest on checks and lists. Nothing was run against your own bookcases
- Your Mac's Save and "x" on a finished book's day, and a calendar day tapped and saved in either mode: held by reading the code only
- The count on your own opened phone (the workshop's "opened" is an iPad standing in); VoiceOver reading the count; a large text size
- Choosing by a click on the Mac app; "Restoring 2 of 5…" at the foot; VoiceOver while choosing
- "Asking your Mac again, with the source" and the line after a refusal, on screen; a book added to your Library and its Bear note on your real Mac
- The "Sent to…" card sliding away: no film in the workshop has caught it; you have it on your phone
- About a dozen of the workshop's step lists have not yet run on the joined app (they ran on their own lines, and the files they rest on are unchanged by the join). B-141's check runs them tonight

## Known limits

- **Recently Deleted, mended by B-141 (built, not in this merge):** no check that runs with the others holds "Delete now" behind its question, though the code is right; when the restored spine was the last thing there, or when several are restored at once, the line about a new photo of the shelf is not seen; when a run of several stops, a row whose answer was lost is counted "not tried", though your Mac may have done it; an error of your Mac's own counts as a refusal and the run goes on
- A waiting word that your Mac refuses is tried again at every start, return and pull, with no end and no way to send it again by hand. Its row shows your Mac's words
- A word captured from an article while your Mac is out of reach loses the article's issue on the phone
- After Claude is set up in "On this iPhone", "Explain" in "On my Mac" may not show until you open "On my Mac"'s Settings once, or start the app again
- "Explain" from the phone is only for a word saved on this iPhone while your Mac is out of reach; with your Mac in reach, your Mac explains as before
- Several rows in Recently Deleted are asked of your Mac one after another, not at once: a long choice can take a while on your tailnet
- The try-out's cards in the workshop's pictures are common English words with glosses in a dictionary's style, not made-up words. They are not taken from your deck: no builder's room holds anything of yours. Whether one of them is also in your deck, nobody here can tell. Made-up words will replace them
- The dictionary trial's second and third parts (D-02, D-03) are built, and not in this release