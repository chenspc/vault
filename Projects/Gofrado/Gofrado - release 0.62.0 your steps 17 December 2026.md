# Gofrado: release 0.62.0, your steps (17 December 2026)

#gofrado/release

Written at 04:36 by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD). The app 0.62.0 (6200): five piece lines joined in J-16 (agy's level 3 review, Carbon: passes), then V-39 (the Studio's check: all 16540 checks pass; my level 1 review: passes). `main` is `8412359` (0.61.0), so it is a fast-forward: 22 commits, 31 files; every address `noreply`; the project file, `Info.plist` and the entitlements are not touched. [[Gofrado - release 0.61.0 your steps 16 December 2026|The last release]].

| Piece | What it does | Review |
|---|---|---|
| C-78 (+ fix-1, fix-2) | A passage shared from Safari: the Source shows the page's title with its site under it, and the link is kept (your note on 0.61.0's Must try); an Apple News share has no "apple.news" line | passed with two fixes (agy, Carbon); fixes passed |
| C-79 | A card's etymology: its words in black on the purple, on the back and on the third side (your note on 0.61.0) | passed (agy, Carbon) |
| C-69 (+ fix-1) | Dropbox behind the folder door, ready for C-70's screen. Nothing you see changes | passed (level 3, Carbon); fix passed |
| C-71-fix-3 | The Words-from-News check runs the real notes store. Checks only | passed (agy, Carbon) |
| Z-12 | Every screen is listed in the checks, and the version can't go backwards. Checks only | passed (agy, Carbon) |
| J-16, V-39 | The join and the version | J-16 passed (level 3, Carbon); V-39 checked and passed (lead) |

## Your steps: the merge

- [x] `chen ff app V-39` (it says the review passes, then moves `main` to `8bb9a18`)

## Your steps: the app (all in `~/Code/Duo`, the clone you build from)

- [x] **Update it first:**
  ```
  cd ~/Code/Duo && git fetch origin && git checkout main && git merge --ff-only origin/main
  ```
- [x] `cd ~/Code/Duo && sh Checks/version.sh` (it says 0.62.0 (6200))
- [x] `cd ~/Code/Duo && sh Checks/build.sh mac clean` (it ends with 0 errors, 0 warnings)
- [x] `cd ~/Code/Duo && sh Checks/build.sh watch` (the watcher again)
- [x] In Xcode, run Gofrado on the iPhone. Once it is on the phone, press Stop in Xcode and open Gofrado from the Home screen
- [x] Tell me "app built", with anything odd

**Tidy, when you like, after the build** (11 branches, each wholly inside `piece/V-39`, checked at 04:35; deleting `piece/C-71-fix-3` also closes app's Draft PR #1):
```
cd ~/Code/Duo && git push origin --delete piece/C-69 piece/C-69-fix-1 piece/C-71-fix-2 piece/C-71-fix-3 piece/C-78 piece/C-78-fix-1 piece/C-78-fix-2 piece/C-79 piece/Z-12 piece/J-16 piece/V-39
```

## Must try (about ten minutes)

On the iPhone, with Gofrado opened from the Home screen. "On this iPhone (try-out)" unless a line says otherwise. Made-up words are fine.

**Shares (C-78)**
- [x] Share a paragraph from Safari with "Read a passage": Capture's Source shows the page's title and, under it, the site's name (its host, without "www.")
>I went into Source, and toggled Title from the link on, the site name is without "www." which was in the link. 
>BTW, I think the detection should be automatic without needing me to toggle first. 
- [x] The same from a page whose address has a space or an accent in it: the site's name under the title, and the passage opens with its whole link kept

**Etymology (C-79)**
- [x] On a card's back with an etymology, the words are black on the purple and easy to read; the same on the third side

**Left from 0.61.0**
- [x] A word with two Oxford entries (`bear`, say): the word once with its IPA, and no stray number
>There are still problem with words like `paddy`, I think it should be three consecutive but consistent entries. At the moment, the entries from the second would be formatted differently. See my example in the vault (Attachements/paddy.png)

## Try later

- [ ] Share a passage from Apple News: the title and its paper, with no "apple.news" line under them
- [ ] In dark mode, the same two etymology places: the words are white on the dark purple
- [ ] With the largest text size, the Source row of a shared page: both lines readable
- [ ] Your note on 0.61.0's third side (example sentences under their definitions, coloured like the cards) is not in 0.62.0; it waits for its own piece
