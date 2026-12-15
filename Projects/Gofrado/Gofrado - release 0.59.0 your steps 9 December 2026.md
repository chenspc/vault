# Gofrado: release 0.59.0, your steps (9 December 2026)
#gofrado/release

Written at 14:07 by the lead of run 24 (https://claude.ai/code/session_01AyWSDb3hxS1J1WxF5uZTBg). The app only (the service's 0.54.0 is already in). [[Gofrado - all the notes|Gofrado: all the notes]]

| Piece | What it does | Review |
|---|---|---|
| D-21, D-21-fix-1 | On "Make cards", a row "Waiting for your accept" opens the meanings your Mac holds for your accept, each with where it came from; "Accept" and "Accept all" send your accept to the Mac. Nothing reaches the word bank or Anki before that tap | passed, with checks to add (level 3, Fable); fix passed |
| D-23 | The card's third side (the book button) says "No dictionary entry" for a meaning with no dictionary behind it | passed (level 2) |
| C-34, C-34-fix-1, C-34-fix-2 | A field that a later Gofrado, or the Android app, adds to a record is kept on this iPhone instead of dropped | passed with a fix (Fable); fixes passed |
| C-32, C-32-fix-1 | A read of the phone's database during a reading-in no longer stops; guards the next change | passed (Fable); fix passed |
| C-38 | Badges worked out on this iPhone by the Mac's rules, on the try-out's streaks | passed (level 2) |
| C-39 | A paper note's finder (pure; used by C-40, in the next cut) | passed (level 2) |
| C-36, C-36-fix-1 | The way Gofrado will lay its files in Dropbox, built on a plain folder; used by nothing yet | passed (Fable); fix passed |
| C-31, C-35, C-35-fix-1 | The workshop's checks and pictures only | passed |
| J-10 | The nine joined in order; only the checks' lists needed a hand | passed (level 3, Fable) |
| V-35 | The app is 0.59.0 (5900) | passed |

## Your steps: the app
- [x] Merge (a fast-forward of 35 commits, 9 of them the join's merges; 0 private addresses, counted; the project file, `Info.plist` and the entitlements are not touched):
  ```
  cd /Users/chen/Code/Duo && git fetch origin && git merge --ff-only origin/piece/V-35 && git push origin main
  ```
- [x] The push prints "Bypassed rule violations for refs/heads/main": your own account going through the lock
- [x] `cd /Users/chen/Code/Duo && sh Checks/version.sh` (it says 0.59.0 (5900))
- [x] `cd /Users/chen/Code/Duo && sh Checks/build.sh mac clean` (it ends with 0 errors, 0 warnings)
- [x] `cd /Users/chen/Code/Duo && sh Checks/build.sh watch` (the watcher again)
- [x] In Xcode, run Gofrado on the iPhone 14 Pro. Once it is on the phone, press Stop in Xcode and open Gofrado from the Home screen
- [x] Tell me "app merged" and I read the merge

> [!NOTE] Claude
> 14:11. Read on GitHub: `main` of `app` is `87078f2`, V-35's tip itself (a fast-forward, no merge commit); `Config/Version.xcconfig` says 0.59.0 (5900). Not seen by me: your build and the Must try lines.

**Tidy, when you like, after the merge** (17 branches, each wholly inside `piece/V-35`, checked at 14:07):
```
cd /Users/chen/Code/Duo && git push origin --delete piece/C-31 piece/C-32 piece/C-32-fix-1 piece/C-34 piece/C-34-fix-1 piece/C-34-fix-2 piece/C-35 piece/C-35-fix-1 piece/C-36 piece/C-36-fix-1 piece/C-38 piece/C-39 piece/D-21 piece/D-21-fix-1 piece/D-23 piece/J-10 piece/V-35
```

## Must try (about ten minutes)
**"On my Mac"** (Tailscale on):
- [x] Settings, scrolled to the very foot. Right: "Gofrado 0.59.0 (5900)"
- [x] The cog, then "Test connection". Right: "Connected to Gofrado on your Mac 0.54.0."
- [ ] "Capture", "Captured words", "Cards". On "Make cards", if meanings wait: the row "Waiting for your accept" with a count of words; tap it. Right: each word with its numbered meanings, each with its line: "From Wiktionary, in Claude's words", "From Open English WordNet, in Claude's words" or "No dictionary entry: written by Claude from your sentence". **Do not tap "Accept" or "Accept all" yet.** No meanings waiting: no row, and that is right
> I don't seem to have the options "Waiting for your accept". Maybe this is only triggered by certain words, so it's better you give me some example words in an example paragraph for testing. 
> [!NOTE] Claude (15 December, from the service's D-18 rules)
> A meaning waits for your accept only when **both** of these hold:
> - a captured word **Oxford has no entry for**
> - **the open dictionaries on your Mac**, in `~/.local/share/gofrado-open-data/` (Wiktionary, WordNet, ECDICT, fetched by the coverage tool)
>
> With the default "Oxford first", a word Oxford lacks and no open data is simply set aside ("no dictionary entry"), so nothing waits. That is the likely reason.
> - [ ] In Terminal: `ls ~/.local/share/gofrado-open-data/`. If it lacks `wiktionary-en.jsonl.gz`, `english-wordnet-2025.xml.gz` (or 2024) and `ecdict.csv`, nothing can wait, and the line is untestable until they are fetched
> - [ ] If they are there, capture these three words from this made-up paragraph (my guess is that Oxford lacks them and Wiktionary has them; I cannot check Oxford from here): *"The shop's vellichor, the sonder of strangers in the rain, and an odd anemoia for a decade she never lived through kept her there till closing."* Then "Make cards". Each should come back as "Its meaning was written from an open dictionary; it waits for your accept."
- [x] The Review tab, "Review by meanings", "Begin". On the answer side of a card made from Oxford, tap the book button. Right: its entry as before; "Done" closes it
> Two issues.
> 1. There are two "book buttons", one on the top row which is available to press; the other next to the word, greyed out and not for pressing. I think we can remove the grey one as it's misleading and pressing it would leave to wrong actions. For cards that don't have additional entry page, we can just grey out the top row blue button. 
> 2. For the entry page (the "third side" of the card), the title word appears twice, and the IPA currently is immediately after the second appearance, we should probably only leave one and move the IPA to a new line in a smaller font size just as it appears on the back side of the card.  

**"On this iPhone (try-out)":**
- [x] It opens with its thoughts and books as before
> Not sure what this means. The capture page has two fields, the first one says "What's on your mind?" with several thoughts saved on this phone displayed. Scroll down, there is "A passage" under which is the other input field saying "Or type a passage". 
- [x] In "Library", open a book; under "Reading or finished" tap "Finished" (or "Reading", if it is finished)
- [x] The cog ("Settings"), then "Export everything". Right: "Exported:" with today's date and the time stands under it
- [x] "Read in an export"; "On My iPhone", then "Gofrado", then the newest folder; tap `entries.gofrado`. Right: "Read in this export?" says "This iPhone already holds everything in this file." with "Cancel" alone. If it offers "Read in", do not tap it: tell me what it says. Tap "Cancel"
- [x] Its streaks: under the totals, a card headed "Badges" (with "(n of 19)" once one is earned)
> This behaves as expected – I completed the requirement for one of the badges and it shows up in the group as a orange block with the badge name. A few things of this badge system. 
> 1. The badge squares are off different sizes due to the number and length of the words, which don't look aesthetically pleasing together. 
> 2. Pressing a completed badge should at least show a bit more information (e.g. a longer description of the actions earning it) than what is displayed by default, which is only the name and the date on which it was earned.

## Try later
- [ ] **"Accept" on one open-dictionary meaning**, once I say the Mac's add is settled (D-19-fix-4's Found 6). Right: your Mac's own message, the word with "Made" (or "Waiting" and your Mac's reason), and the word gone from the list. Keep Gofrado open until the answer stands
- [ ] After that first accept, the book button on that card. Right: "No dictionary entry", in grey under the word; "Done" closes it. **A word for you to judge:** the page's title there is still "Full entry". Keep it, or say what it should be

## Not verified by anyone
An accept on a real phone and Mac; an accept that takes minutes; the app put in the background during one; the badges against your Mac's own; anything over Dropbox; VoiceOver.
