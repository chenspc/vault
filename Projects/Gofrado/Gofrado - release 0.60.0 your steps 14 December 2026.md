# Gofrado: release 0.60.0, your steps (14 December 2026)

#gofrado/release

Written after 01:38 by the Claude lead of the Monday rejoin (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD). The app 0.60.0 (6000): run 24's passed lines and the weekend's, joined by agy (J-11, J-11-fix-1) and reviewed by Claude (P-01). [[Gofrado - all the notes|Gofrado: all the notes]]

| Piece | What it does | Review |
|---|---|---|
| C-40 (+ fix-1) | "Capture from reading notes": type pages and noted words, photograph each page, the phone finds and ticks each word in its sentence | passed (level 3); fix passed (agy) |
| C-41 (+ fix-1, fix-2) | an article you capture from is kept as a record of its own, and goes into Export everything as `articles.csv` | passed (level 3, Fable) |
| C-71 (+ fix-1, fix-2) | Notes › Words: words from an article stand under that article, after your books | passed (level 3); fix-2 passed (Claude) |
| C-47 (+ fix-1) | Settings: "Where this iPhone stores your things", in plain words | passed (agy); fix passed (Claude) |
| C-37 (+ fix-1) | the sync over a folder of files: groundwork, used by no screen | passed (level 3); fix passed (agy) |
| C-72 | a guard on the database during a reading-in; nothing you see | passed (level 3) |
| J-11, J-11-fix-1, V-36 | the join; articles now keep fields this app does not know (found at the join); the version | passed (Claude) |

## Your steps: the app

- [x] Merge (a fast-forward of 29 commits; 0 private addresses, counted; the project file, `Info.plist` and the entitlements are not touched):
  ```
  cd /Users/chen/Code/Duo && git fetch origin && git merge --ff-only origin/piece/V-36 && git push origin main
  ```
- [x] The push prints "Bypassed rule violations for refs/heads/main": your own account going through the lock
- [x] `cd /Users/chen/Code/Duo && sh Checks/version.sh` (it says 0.60.0 (6000))
- [x] `cd /Users/chen/Code/Duo && sh Checks/build.sh mac clean` (it ends with 0 errors, 0 warnings)
- [x] `cd /Users/chen/Code/Duo && sh Checks/build.sh watch` (the watcher again)
- [x] In Xcode, run Gofrado on the iPhone. Once it is on the phone, press Stop in Xcode and open Gofrado from the Home screen
- [x] Tell me "app merged" and I read the merge

> [!NOTE] Claude
> After 01:49. Read on GitHub: `main` of `app` is `a3bc73b8`, V-36's tip itself (a fast-forward, no merge commit); `Config/Version.xcconfig` says 0.60.0 (6000). The tidy line below is safe. Not seen by me: your build and the Must try lines.

**Tidy, when you like, after the merge** (16 branches, each wholly inside `piece/V-36`, checked after 01:38):
```
cd /Users/chen/Code/Duo && git push origin --delete piece/C-37 piece/C-37-fix-1 piece/C-40 piece/C-40-fix-1 piece/C-41 piece/C-41-fix-1 piece/C-41-fix-2 piece/C-47 piece/C-47-fix-1 piece/C-71 piece/C-71-fix-1 piece/C-71-fix-2 piece/C-72 piece/J-11 piece/J-11-fix-1 piece/V-36
```

## Must try (about fifteen minutes)

All in "On this iPhone (try-out)", on the iPhone, with Tailscale off. Made-up notes are fine.

**Capture from reading notes (C-40)**
- [x] "Capture", then "Capture from reading notes". Type a page number of a book in front of you and three words: two from that page (spell one wrong by a letter) and one not on it, as `12 word, word, word`. Tap "Find". Right: each word under "Page 12" (your number), each with "No photo has been taken of its page."
> (I was mistaken and did this step in the On my Mac mode... so take that into account for the following two points. )
> 1.  I don't think there is a quick way to tap "Capture from reading notes" except for going "Library -> select a book -> Scanned pages -> Capture from reading notes". So this is not accessible from the "Capture" tab. We need to in the future improved this in the capture page re-design. 
> 2. One of the words has "no photo has been taken of its page", another "not on page 12: found on page 85.", the other "not on page 12: found on page 76. Also on 85, so it is left unticked: tick it if this is the place you met it.". All sound reasonable. 
- [x] "Take a photo of page 12", photograph the page, then the camera's own button to save it (allow the camera if asked). Right: "2 of 3 words found."; the two words ticked with their sentences; the misspelt one with "Noted as … found by a near spelling, so check it." in orange; the third unticked with "Not found on this page. Check the spelling, or take the photo of the page again."
> (I was mistaken and did this step in the On my Mac mode... so take that into account. )
> After taking the photo, the default behaviour should be returning to this page, instead, the user could press keep and read, and got led to the "Mark word" page, which is possibly useful, but need a better design to come back to this "Capture from reading notes" page where the step starts.  
- [x] "Source", a book under "Your books", "Done", then "Capture 2 words". Right: "2 captured" and the ticks cleared; "Captured words" lists both with their sentences; Photos has nothing new

**An article kept, and in Notes (C-41, C-71)**
- [x] In Safari, share a paragraph with your "Read a passage" shortcut. Right: Gofrado opens on Capture with the passage, and the row "Source" shows the page's title
> The source is not detected and the link is not shown either. I also noticed that if the app was left in certain UI page (e.g. the "source" page), the "Read a passage" won't work. When it does work, sometimes the passage seem to be mixed into a link. For example, the passage:
>  "“Buffett’s family also faced quite a conundrum come December each year: How do you reciprocate a gift worth $10,000 or more? This was made all the more complicated by the question of what to buy a billionaire.
>  Mary decided the best gift she could give her father-in-law was to demonstrate that his children and their families were successful in their own right. “The first year we were married, I realized, ‘Warren is very rich. Therefore, he doesn’t want anything,’” Mary recalled, and instead shared with him the balance sheet for the music company she ran. “I just wanted to show him, ‘Look, we’re doing good,’” she added.” Excerpt From
>  “Warren Buffett used to hand every family member $10,000 each in cash at Christmas. He stopped when he saw how quickly they were spending it”
>  Eleanor Pringle
>  FORTUNE (Remembering Warren Buffett)
>  https://apple.news/An_TIBq45QDW8SyUb0iSc3Q
>  This material may be protected by copyright."
>  
>  ended up become 
>  
>  Warren Buffett used to hand every family member $10,000 each in cash at Christmas.
He stopped when he saw how quickly they were spending it - FORTUNE
https://apple.news/
An_TIBq45QDW8SyUb0iSc3Q?
highlight=Buffett%E2%80%99s%20family%
20also%20faced%20 quite%20a%20 conun-drum%20come%20December%20each%20
year:
%20How/20do%20you%20reciprocate%20
a%20gift%20worth%20$10,000%20or%20-more?
%20This%20was%20made%20all%20the%
20more%20complicated%20by/%20the20
question%20of%20what%20to%20buy%20 a%20billionaire.
%0AMary/20decided/%20the%20best%20-
gift%20she%20could%20give%20her/%20-
father-in-law%20was%20to%20demonstrate%20that
%20his%20children%20and%20their%20-families%20were%20successful%20in%20-their%20own%20right.
%20%E2%80%9CThe%20first%20year%20
we%20were%20married, %201%20realized,
%20%E2%80%98Warren%20is%20very%2
Orich. %20Therefore,
%20he%20doesn%E2%80%99t%20want%2
Oanything,
%E2%80%99%E2%80%9D%20Mary%20re-
called,
%20and%20instead%20shared%20with%20
him%20the%20balance%20sheet%20for%2
Othe%20music%20company%20she%20ran
%20%E2%80%9CI%20just%20wanted%20t
0%20show%20him, 20%E2%80%98Look, %20we%E2%80%99re%20doing%20good,
%E2%80%99%E2%80%9D%20she%20ad-
ded.


- [x] Tap one word, then "Capture 1 word". Then "Notes", then "Words". Right: under "Words from News", the page's title, its paper (and its day, if it had one) and your word; the word is not under "Not from a book"
- [x] In "Search thoughts and words", type the start of the paper's name. Right: only that paper's articles stay

**Where things are kept, and the export (C-47, C-41)**
- [x] The cog ("Settings"): above "What this iPhone holds", the section "Where this iPhone stores your things" and its four lines. Right: plain words, none about your Mac
- [x] "Export everything". Right: the line under it names the folder, then "Exported:" and the folder's name
- [ ] In Files, "On My iPhone", "Gofrado", that folder. Right: `articles.csv` holds one row with the page's title and link, and 1 in its last column

## Try later

- [ ] Settings › your name › iCloud › iCloud Backup: when it is on, Gofrado is listed among the apps it backs up (C-47)

## Not verified by anyone

- The folder sync (C-37) against Dropbox or a phone, or two devices writing at once; it is used by no screen yet
- Two threads at the database at once (C-72): read in the code, never run
- An article from another device carrying a field this app does not know (J-11-fix-1): checked with made-up records only
