# Gofrado: release 0.61.0, your steps (16 December 2026)

#gofrado/release

Written at 03:44 by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD). The app 0.61.0 (6100): run 25's passed lines, joined in J-13 and checked, then V-38. You merged it before 03:36 (a fast-forward to `8412359`; 39 commits since 0.60.0; the project file, `Info.plist` and the entitlements are not touched). [[Gofrado - release 0.60.0 your steps 14 December 2026|The last release]].

| Piece | What it does | Review |
|---|---|---|
| C-44 (+ fix-1, fix-2) | Decks of the phone's own: "New deck" on Review, a new card goes into the deck chosen, one limit of new cards a day | passed (level 3, Fable); fixes checked |
| C-67 | A copy of Gofrado for someone else opens in "On this iPhone" with no Mac's address; your own copy opens as before | passed (level 3, Fable) |
| C-68 (+ fix-1) | Signing in to Dropbox on the phone with a code copied once (Settings, "Dropbox") | passed (level 3, Fable); fix checked |
| C-73 (+ fix-1, fix-2) | The folder sync's rule for every copy of a name, and a folder whose listing fails; nothing you see | passed (level 3, Fable); fixes checked |
| C-74 (+ fix-1) | A passage shared while a sheet is open still arrives; Apple News shares read on the phone | passed with a fix (lead); fix checked |
| C-75 (+ fix-1) | A card's third side: one book button, and the headword once with its IPA under it | passed with a fix (lead); fix checked |
| C-76 (+ fix-1) | Streak badges of one size; a tap says how one is earned | passed with a fix (lead); fix checked |
| C-77 | On "On my Mac", a passage shared from Safari keeps its title and link | passed (lead) |
| J-13, V-38 | The join and the version | checked; passed (lead) |

## Your steps: the app (all in `~/Code/Duo`, the clone you build from)

- [x] **Update it first:** it was 0.60.0 when you ran `version.sh` at 03:36
  ```
  cd ~/Code/Duo && git fetch origin && git checkout main && git merge --ff-only origin/main
  ```
- [x] `cd ~/Code/Duo && sh Checks/version.sh` (it says 0.61.0 (6100))
- [x] `cd ~/Code/Duo && sh Checks/build.sh mac clean` (it ends with 0 errors, 0 warnings)
- [x] `cd ~/Code/Duo && sh Checks/build.sh watch` (the watcher again)
- [x] In Xcode, run Gofrado on the iPhone. Once it is on the phone, press Stop in Xcode and open Gofrado from the Home screen
- [x] Tell me "app built", with anything odd

**Tidy, when you like, after the build** (18 branches, each wholly inside `main`, checked at 03:43):
```
cd ~/Code/Duo && git push origin --delete piece/C-44 piece/C-44-fix-1 piece/C-44-fix-2 piece/C-67 piece/C-68 piece/C-68-fix-1 piece/C-73 piece/C-73-fix-1 piece/C-73-fix-2 piece/C-74 piece/C-74-fix-1 piece/C-75 piece/C-75-fix-1 piece/C-76 piece/C-76-fix-1 piece/C-77 piece/J-13 piece/V-38
```

## Must try (about twenty minutes)

On the iPhone, with Gofrado opened from the Home screen. "On this iPhone (try-out)" unless a line says otherwise. Made-up words are fine.

**Decks (C-44)**
- [x] "Review": "New deck", a made-up name, "Make". The menu lists "All cards" and your deck
- [x] "Capture": "Make a card" on one explained word. In "Review", your deck: "1 new · 0 learning · 0 to review"; "Begin" shows that card alone. "All cards": every card, as before
- [x] "New deck" with the same name in other capitals: a red line under the menu says there is one already

**Dropbox (C-68)** (your real Dropbox account)
- [x] Settings, "Dropbox", "Sign in to Dropbox", then "Use this code" with anything pasted, **before** "Open Dropbox": a red line "Open Dropbox first: …", and nothing else happens
- [x] "Open Dropbox": Safari opens Dropbox's page. Sign in, allow Gofrado, copy the code; back in Gofrado, "Paste the code", "Use this code": "Signed in to Dropbox." within a few seconds
- [x] Close Gofrado from the app switcher and open it: still signed in. Then "Sign out of Dropbox", "Sign out": "Sign in to Dropbox" again, and still after closing and opening. Your Dropbox's "Gofrado" folder is unchanged

**Shares (C-74, C-77)**
- [x] Leave Gofrado on the "Source" sheet, go to Safari and share a paragraph with "Read a passage": Gofrado opens on Capture with the passage
>I noticed that for text copied from web pages and shared with "Read a passage", the source will have the title, but not the link. The link should be included. This may have been an oversight from us, unless the links for web pages and news articles were saved behind the scene.
- [x] From Apple News, share a selection: the passage arrives as text, with the article's title and paper as its source, and the link without `?highlight=`
>I'm assuming this was using "Share -> Read a passage". I don't see `?highlight=`
- [x] **In "On my Mac":** in Safari, select a paragraph, Safari's own Share button, "Read a passage": the Source shows the page's title, and the link is kept (C-77, yesterday's "Source not set")
>Yes the link is kept in this setting.

**A card's third side (C-75)**
- [x] In "Review by meanings", turn a card made from Oxford: one book button, at the top; on its third side, the word once, with the IPA under it in smaller type
>I noticed that the example sentences in the dictionary entries are not separated from the definition. I think this should be separate and mimic the layout (colour scheme) of the cards. We can display all sentences immediately after their definitions, no animation of moving sentences up and down is needed as in the case of the card's back side. This is also true for the etymology (purple). I also noticed that the text the etymology section on the back side of the card is hard to read, we should make the text colour black so that it's more pronounced agains the purple background. 
- [ ] A word with two Oxford entries (`bear`, say): the word once with its IPA, and no stray number
>I haven't come across a word like that today. I will confirm later.

**Badges (C-76)**
- [x] In a streak's history: the badges are tiles of one size, each showing its day whole; a tap says how it is earned, the day and the streak

**Not tried by the Studio** (its simulator is out of date: J-13's check). The lines above cover C-44's, C-68's and C-74's step lists on the phone.

## Try later

- [ ] Close the app fully and open it again: Review's menu is back on "All cards". Export everything: `decks.csv` and `deck_cards.csv` are in the folder
- [ ] With Larger Text set high: the badge tiles stand one a row, and the card's text is large too
- [ ] The first copy for someone else (TestFlight): C-67's steps, in `team/reports/C-67.md`
- [ ] Update the Studio's simulator (as `menglou`: Xcode's components), so its step lists run again
