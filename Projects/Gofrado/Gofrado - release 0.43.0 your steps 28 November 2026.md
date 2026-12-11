# Gofrado: release 0.43.0, your steps (28 November 2026)
#gofrado/releases

**The chat that reads this note is the lead's: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw** (added 28 November, 15:19, so that answers reach the right chat).

Written by the lead, 28 November 2026, 08:47. Run 9 was the night's run on the Mac Studio. You opened it at 23:33 on 27 November; at 01:45 you moved its end to 10:00. I closed it to new sessions at 08:47, when every piece in the line had been started, and opened it once more at 09:13 for one short probe. 41 sessions were started by the runner, none by hand, and all 41 ended without error: about seven hours and three quarters of work between them. Twenty pieces passed, each read by me before the next was released. Nothing is merged, deployed or on the phone: that is below.

**The two probes that ended the night (written 09:26; it replaces an alarm I put here at 09:13).** P-06 took every picture in the list once, on the branch you are about to merge: 101 asked for and 101 taken, and the home-screen fault of run 8 not seen in 101 launches. All four sheets are in `team`, `pictures/P-06-sheet-1.jpg` to `-4.jpg`; I looked at each. Two of the 101 came out as empty white pages: the sitting's page when Anki's review screen is open, and when Anki is slow. Both had been filled on 26 November, so I sent a second probe, P-07, to take those two again on the same branch. **They came out filled, three runs of three**, each with its own orange line and "Try again". So the two empty pages belonged to that one run and not to the code: the run itself had said "2 still loading", the two were launched twenty seconds apart in the middle of a hundred, and something held the simulator for that long. What held it, nobody knows. **There is no reason to hold the merge.** What three good runs cannot show is that it never happens; and none of it says anything certain about the phone.

## Read first

- **The Mac first, then the app.** Two pieces need the Mac's new service: changing or removing an article you added (B-55) and the app's version at a check-in (B-64). With the app new and the Mac old, the phone says the service is older than this, and nothing breaks
- **Nothing to count before this deploy.** No stored file changes its form. Three files are new and appear when first needed: `saved-articles-removed.json`, `own-decks.json` and `own-decks-removed.json`. A device's entry in the notices' file gains one key at its next check-in
- **One merge in each repository.** The pieces stand on one another, so the last branch holds them all
- **Every one of your comments on 0.42.0 is built**, except Anki's short steps, which waits for your four answers in "Gofrado: short steps as Anki has them"
- **Nobody has seen any of this on a phone.** The pictures are the simulator's. The Must try below is where it is decided

## What is in it

| Piece | What it does | Without the Mac |
|---|---|---|
| R-14 | The four answer buttons stand high on the rail, just under the ring (160 points down, where they were 394); Clear and Send there too. Held on its side, as before | the phone's own |
| R-15 | A card's lights go to the one edge of the card's own answer, close on each other and turn to its colour on the way: one light arrives | the phone's own |
| R-16 | A lit sentence is gamboge while its sense stays blue; a card of one sense has its sentences lit; in dark the plain sentence and its bold word read better | the phone's own |
| R-17 | A lit sense's sentences stand right under its row and go back to the foot when it is answered; in dark the sense numbers are a lighter brown | the phone's own |
| B-62 | While a book is typed, the field is the first row and the matches stand above the keyboard; Kind and "Add a book from its cover" come back when the field is cleared | better with the Mac |
| B-63 | One slip is forgiven from five letters typed, in a whole word or a beginning: "Bleaj" finds Bleak House | the phone's own |
| B-55 | An article you added, with no word captured from it yet, can be changed or removed from its row; the Mac keeps what was removed in a file beside | the Mac's only |
| B-56 | With the phone open, a journal's spine opens its page on the left and is marked, as a book's is | the phone's own |
| B-57 | A try-out behind a switch: journals with their covers facing out. No logos | the phone's own |
| B-66 | A place of Gofrado's own for cards, on the Mac: decks and cards kept in `own-decks.json`, and a deck given as a text file that Anki's own import reads. Nothing is sent to Anki. No screen yet | the Mac's only |
| B-67 | Terms from a note, proposed for a deck: given a menu or other note as a PDF or a text file, a command on the Mac asks Claude which terms are worth a card and what each means, checks the answer against the note, and prints the list. With `--add Food` it adds them to that deck. The route for the phone is there; no screen yet | the Mac's only |
| B-69 | A command on the Mac lists Gofrado's own decks, shows a deck's cards, and with `--text` writes the deck's text file for Anki's import to your Desktop. No token needed | the Mac's only |
| B-64 | A check-in carries the app's version, build and the link forms it reads; the Mac keeps them; nothing writes `gofrado://` yet | the Mac's only |
| V-01 | The service says it is 0.43.0 | the Mac's only |
| B-54 | The workshop's own: a picture that needs an overlay says so, and a table says which | the Mac's only |
| B-60 | The workshop's own: a picture taken while the app was not running is taken again, and does not count if that fails twice | the Mac's only |
| B-68 | The workshop's own: two picture runs held against each other pixel by pixel (`keep=before`, then `compare=before`): each picture is "the same" or so many pixels differ, in which box, with a magnified picture of the two side by side | the Mac's only |
| B-61 | The workshop's own: an overlay of the pictures' fixtures can stand on another (the two copies B-53 needed are gone); and the comparing tool knows the simulator's black mark as it is really drawn | the Mac's only |
| B-58 | Findings only: every place the app names the Mac, listed (162 strings in the app, 43 in the service, 12 groups) | nothing built |

**Written and not built, kept for the next run:**

- B-59: the Library's page asks the Mac for the reading library once, where it asks twice. Time ran out before it
- P-05: the simulator driven through MobileBuildMCP. It waits for that to be installed on the Studio (section 6)
- A picture run made still, so that two runs of the same code give the same pictures (the clock pinned, spinners drawn still). New, from what B-68 and B-61 found (section 6)

**Waiting for your answers, not for building time:** Anki's short steps (the design note) and new cards from the phone (the tool's spec for your own server).

## Checked, on the last branches as they stand

- [x] 1,547 service tests pass and 1 is skipped, run by me on the tree of `piece/V-01`; the lint is silent
- [x] 2,668 app checks pass, the names' checks 66, the picture script's 64, run by me on the tree of `piece/B-61`; the type-check of its 91 Swift files is clean (run at B-64; no Swift file changed after it)
- [x] A clean build for the iPhone and for the Mac, 0 errors and 0 warnings each, by the builder and again by the reviewer of every piece that changed the app itself, on the Studio. The last of those is B-64; the two after it changed only the workshop's scripts
- [x] Every piece read by me before the next was released: the brief, the report, the reviewer's check, the whole diff, every sheet of pictures, the list of calls
- [x] For most pieces, a fault of my own planted in a copy, to see that the new checks can fail. They did
- [x] An app with the new check-in against the Mac as it runs today: the check-in goes through
- [x] The text file a deck gives, against Anki's manual, read by me (the Studio's sessions cannot fetch it): the headers, the quoting, the HTML, the deck made if it is not there, and what an import does with a row that matches
- [x] The decks' command run by me on a state folder of my own; the checks on Claude's answer tried by me with an answer of my own making. No real asking of Claude was made by anyone

## Not verified by anyone

- **Anything on the phone**, for any piece
- **Movement.** The lights closing on one another (R-15) and the sentences rising under a sense (R-17) were judged from stills taken a tenth of a second apart. Nobody has watched them move
- **Where your thumb falls.** The 160 points of R-14 are measured in the simulator
- **Whether the app's real version reads as digits and dots** (B-64). If not, the app sends none and the row in the settings does not show
- **The check's new line against your real state folder** (B-64), and **a change or a removal against your real saved list** (B-55)
- **The home-screen fault of run 8** was not seen again in the night, nor in the 101 launches of P-06's whole run, and its cause is still unknown. B-60 makes a run say so when it happens; it does not stop it happening
- **A real asking of Claude for a note's terms** (B-67): what it costs, whether it keeps to the form, whether the terms are the ones you would want. Your Must try is the first
- **A deck's text file in Anki itself** (B-66, B-69). The manual agrees with its form; no Anki has read one
- **The new runner on the real Claude Code.** It was tried on a stand-in only (section 6)

## 1. The Mac: merge, test, deploy

- [x] Merge:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git fetch origin && git merge --ff-only origin/piece/V-01 && git push origin main
  ```
- [x] Test:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && pip install -e ".[dev]" && pytest
  ```
  Expect 1,547 passed, 1 skipped (one more passed and none skipped if `zstandard` is installed).
- [x] Deploy:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ./deploy/install.sh
  ```
  Expect "Version 0.43.0" and its checks passing.

Your notes:

## 2. The app: merge, build, onto the phone

- [x] On the MacBook, in the watcher's Terminal window: Ctrl-C
- [x] `cd ~/Code/Duo && git fetch origin && git merge --ff-only origin/piece/B-61 && git push origin main`
- [x] `cd ~/Code/Duo && sh Checks/build.sh mac clean` (it ends with 0 errors, 0 warnings)
- [x] `cd ~/Code/Duo && sh Checks/build.sh watch` (the watcher again)
- [x] In Xcode, run Gofrado on the phone, after the deploy
- [x] Tell me "merged". I then run the app's checks from the MacBook's folder (2,668 are expected) and read the build's status
- [x] After that, the night's branches on GitHub can go. I give you the two lines when I have read the merge

Your notes:
**Merged, and read by me at 11:20** (your "merged", 11:18).

- [x] The app: `main` is 37b92b7 on the MacBook and on GitHub alike, which is `piece/B-61`. Run by me from the MacBook's folder: "names: all 66 checks pass.", "screens: all 64 checks pass.", "All 2668 checks pass."; the type-check, 91 files, clean. Your build for the Mac at 11:10: 0 errors, 0 warnings
- [x] The service: `main` is 1e9fc6f on the MacBook and on GitHub alike, which is `piece/V-01`; its two version lines say 0.43.0
- [x] Every branch of the night is held in `main` (14 in the app, 6 in the service), so clearing them loses nothing
- What I cannot see: that the service now running is 0.43.0, what your test run counted, and the app on the phone. You ticked all three

The night's branches on GitHub can go now:

- [x] `cd ~/Code/Duo && git push origin --delete piece/B-54 piece/B-55 piece/B-56 piece/B-57 piece/B-60 piece/B-61 piece/B-62 piece/B-63 piece/B-64 piece/B-68 piece/R-14 piece/R-15 piece/R-16 piece/R-17`
- [x] `cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git push origin --delete piece/B-55 piece/B-64 piece/B-66 piece/B-67 piece/B-69 piece/V-01`

## 3. Must try

About half an hour on the phone, and one line on the Mac. Write under any line; I answer under each comment.

### Cards (your comments on 0.42.0)

One sitting or one try-out on the cover screen covers all four.

- [x] **The buttons (R-14).** With the buttons at the side: can the right thumb reach all four without shifting the grip? Again is at the top, just under the ring. If the place is still wrong, say higher or lower and by about how much
- [x] Look once at the gap between the ring and Again: is anything of the system's (the ring's dots, a recording sign) touching Again or under it?
> Yes, part of the Again button is overlapped with the system’s signs. See screenshot
> **Reply (Claude, 28 Nov):** Seen on the screenshot (paddy, 11:42). The ring with the battery number (90), the Wi-Fi sign and the four dots below it reach about 7–8 points into the top of Again. The lock-screen/recording sign above the clock is clear. Suggestion for the next piece: start the column about 24 points lower (≈184 points instead of 160), so the dots get a full gap and Again keeps the top place. Answer 2 in section 5 can be "24 lower" unless your thumb says otherwise.
> **The lead (28 Nov, 15:02):** The replies marked "Reply (Claude, 28 Nov)" in this note are the other chat's. I have read them all; where I add "The lead", I am correcting, adding a fact from the code, or saying what becomes of it. Here: I have not seen the screenshot, which is in the other chat and not in this note, so I take its reading as it stands and brief the column 24 points lower, at 184. This is the second round on a number that only your thumb and the phone's own signs can settle, so the same piece adds "Higher" and "Lower" in the cog, four points a tap, kept on the phone: you set it once and tell me the number it shows.
- [x] **The lights (R-15).** A card of two senses, one answered Good and one Hard: the two lights go to one edge, close on each other and become one amber light at the foot
- [x] One Again and one Good: one red light at the left
- [x] **The lit sentence (R-16).** A card of several senses and a card of one sense: the lit sentence is gamboge, its sense stays blue. Look in light and in dark
- [x] In dark: do the plain sentence and its bold word now read easily?
- [x] **The sentences under the sense (R-17).** A card of two or three senses with sentences: as each sense lights, its sentences come up under it, and go back to the foot when it is answered. Does the movement help or distract?
- [x] When the first sense is answered, the next sense's row rises a little as the gap closes. Does that bother you?
> It works fine and doesn’t bother me. 

Your notes:

### A passage's source (your comments on 0.42.0)

- [x] **The matches above the keyboard (B-62).** A passage's source, Book: type three letters of a book you own. The field moves to the top, Kind and "Add a book from its cover" go, and at least three matches are in view above the keyboard
- [x] Clear the field with ⓧ: the sheet is as before, with Kind in its place
- [x] **One slip forgiven (B-63).** Type "Bleaj": Bleak House is offered under "Your books"
- [x] A title of yours with one letter wrong near its start: it is offered too

Your notes: 
> 1. So far so good. One improvement on the defaults: at the moment, after pressing “source not set”, the UI under “Of this passage” have a very much blank page. I think the “Not set” tab is useless can be be remove. Move Book to be the first option (default) in front of Article. We should also change the “Choose a saved article” to a search bar similar to the one in Book tab, and have the same behaviours such as the move the search bar to the top after typing and display the closest match. Actually, I think this should become the general design choice across the app due to the keyboard positioning in Duo – versions on other phones would probably benefit too. The link blank should have a one tap copy so that we can avoid the user having to tap and hold and paste which is a more tedious sequence. 
> **Reply (Claude, 28 Nov):** All clear. Proposed pieces: (a) take away "Not set" and make the order Book, Article, …, with Book the default; (b) "Choose a saved article" becomes a search field that works like the Book one (the field moves to the top while typing, closest matches above the keyboard, one slip forgiven); (c) make "field at the top, matches above the keyboard" the app's rule for every search sheet, and write it into the design rules so new sheets follow it; (d) add a one-tap paste button beside the link field (one tap pastes what is on the clipboard, so no tap-and-hold).
> **The lead:** All four are pieces for the next run. Two things from the code. "Choose a saved article" already opens a list with a search field ("Title or paper"); the piece brings that search into the sheet itself, as Book's is. And for the one-tap paste I would use the system's own paste button, which pastes at a tap without iOS asking leave each time; a button of our own would bring that question up.
> 2. One design change on the Passage UI. After a pssage is put into the “Or type of passage”, there’s no clear button. The “New” in the upper left corner serves the purpose but the positioning and name (“New”) of the button is not the most intuitive. I suggest we put a clear button next to “mark words” and shows up whenever there’s already text in the box. 
> **Reply (Claude, 28 Nov):** Agreed. A clear button (ⓧ) beside "Mark words" that shows only when there is text. Proposed with a question: does "New" stay as it is, or go once the clear button is in? My suggestion is that it goes, since the two would do the same thing.
> **Settled (28 Nov):** "New" goes in the same piece that adds the clear button.
> **The lead:** In the next run. The clear button will do all that "New" does today, so that nothing is left half cleared.

### The Library (your notes on run 8)

- [x] **An article you added (B-55).** On a journal's page, swipe left on an article you added with no words yet: Change and a red Remove. Hold the row: the same two in the menu.
> It works for the new additions but doesn’t for two of articles (in my collection, “The Economist” -> “New long-haul flights will connect unlikely cities in 2027” and “The New York Times” -> “25 November 2026”). Check if this is a bug or an incompatibility betwee the old records and the new version of app/server.
> **Reply (Claude, 28 Nov):** Most likely neither. Both probably have words captured from them, which is the case your later note describes: no swipe and no menu, by design, because their title, paper and link come from the captures. I can't check the state folder or the knowledge base from here, so this goes to the next run as a check: for each of the two, are there captures, and in which file is the record? If neither has captures, it's a bug in reading the older records.
> **The lead:** No run is needed to answer this. I read the rule in the code: a row gets Change and Remove when you added the article yourself **and** no word has been captured from it. It is not about old records: the mark of having been added has been written since the saved list began. You can tell on the page itself: each row shows its words after its day, and I expect both of these show some. If either shows none, tell me, and it is a fault to find. **And this was my miss:** the New York Times article with only its day is the very one you asked about on 27 November, and it has words, so B-55 was built for a case next to yours. What would serve it is under your question on the two kinds of record, below.
- [x] Change: give it a title or a link and tap Done. The page shows it changed. Change its paper: it moves to that journal
> I changed the the paper of an article from “The Economist” to “The New York Times”, the article moved to New York Times correctly. I went in to the article, now “incorrectly” in the New York Times, and toggled the “Title from the link”, it failed to update the paper to the correct “The Economist”
> **Reply (Claude, 28 Nov):** As built, "Title from the link" takes only the title from the page, not the paper, so the paper stayed as you had set it. You expected the link to set the paper too, and that's reasonable, since an economist.com link says which paper it is. Proposed: when the link's site matches a known paper, the paper follows the link, and the page says it has changed it.
> **The lead:** The cause is narrower than that reply says. In the Change sheet nothing you already have is replaced by what a link gives; its footer says "Only an empty field is filled from the link". I asked for that in B-55, so that opening an article could never undo a correction of yours. But turning the switch on by hand is an asking, and for a new article that already fills over what is there (B-46). The piece: in Change too, "Title from the link" turned on by hand fills the title, the paper and the day from the link, and the sheet says which fields it changed. The Mac already knows the papers by their sites.
- [x] Remove: the question names the article. Remove, and it is gone from the shelf
> It says “It goes from the Articles shelf. The maac keeps a copy aside, so that a slip can be put right.” This is good behaviour during development. We should, for now, introduce a “Deleted” shelf to act as a bin during the development period. We can decide whether to keep it or not when we polish the user experience later. 
> **Reply (Claude, 28 Nov):** Yes. A "Deleted" shelf, marked as temporary for development, that reads `saved-articles-removed.json` and puts an article back when you tap Restore. Removal already keeps everything needed, so this is mostly a screen and one restore route on the Mac.
> **The lead:** A piece for the next run, as described. The shelf shows only when it holds something.
- [x] An article with words captured from it: no swipe and no menu. That is meant: its title, paper and link come from those captures, and what is recorded of it is the knowledge base's
> I think this explains my early confusion. Nonetheless, this is a confusing behaviour. Can we find a way to unify these two tiers of article records? What’s blocking?
> **Reply (Claude, 28 Nov):** What's blocking it: there are two sources of truth. An article you add lives in the saved list on the Mac. An article with captures is put together from the knowledge base's capture records, where every capture carries its own copy of title, paper and link. Changing such an article means rewriting each capture, or giving the knowledge base an article record that captures point to. The second is the clean fix: one article record with an id, captures that refer to that id, and Change and Remove working the same way for both (a removal with captures would ask what to do with the words). This is a migration of stored data, so I'd write it as a design note for your yes before building it, not as a piece.
> **The lead:** That reply is right about what blocks the full answer, and the full answer belongs with the knowledge-base redesign, which we keep for discussion. There is a smaller step that touches neither the captures nor the knowledge base, and it would have served your New York Times article. The Mac keeps your correction beside the saved list: for that article, the title, paper, link and day as you want them. The shelf then shows the corrected article, and Change works on every article. What is recorded with each word stays as it was captured. Remove, for an article with words, would mean "take it off the shelf": its words stay where they are, and the Deleted shelf brings it back. Shall I build that step in the next run?
> 
> Your answer:
> Yes, build that step
> **The lead (15:19):** It is in the next run's list (section 7).
- [x] **The left side for a journal (B-56).** On the opened Duo, on the Articles shelf, tap a journal's spine at the right: its page opens on the left, the shelf stays, and the spine is marked. Tap another: that page is on the left instead
- [x] **Covers facing out (B-57).** On the Articles shelf, tap "⋯" and turn on "Covers facing out". Look folded, then opened. Tap a cover in each
- [x] Say: keep it, change it, or drop it
> This looks nice. But the two taps to get there can be improved, can we add a button after the shelf name to toggle? I would like this feature to be available for all shelves.
> **Reply (Claude, 28 Nov):** Noted: a toggle button just after each shelf's name, with covers facing out available on every shelf, books included. That also answers question 6 in section 5: keep it, move the switch, and include books.
> **The lead:** A piece for the next run.
> For the papers, can we use their logos on the facing out covers? If not, I think we should be allowed to use their colours?
> **Reply (Claude, 28 Nov):** Logos are trademarks. For an app only on your own phone that's not a real issue, but it would become one if Gofrado ever ships. So I'd build it with the paper's colours and its name in a typeface close to its own (for example, The Economist in white on its red, The New York Times in black on white with a serif), and keep logos as a switch for personal use only, if you want them.
> **The lead:** One correction to that reply. Whether a paper's logo may be shown, on your own phone or anywhere else, is not for me to say: it is a question for each paper's own terms or for a lawyer, and so is how closely a cover may copy a paper's look. What I can build without that question arising from my side: each journal's cover in a colour of its own with its name set in type, which is how the spines already are; and a way for you to give any cover a picture of your own choosing, from your photos or files, kept on the phone. No session puts a logo into the app or the repository.

Your notes:

### Settings

- [x] **The app's version at a check-in (B-64).** After both are deployed, open the app once, then Settings, Notifications: under "This device", the row "App, as your Mac has it" shows this phone's version and build. If the row is missing, tell me: the version is then not digits and dots

Your notes: 
> I can see 1.0(1). I’m not sure if this is just a test or we are already on “1.0”. What do the numbers mean?
> **Reply (Claude, 28 Nov):** It works: the row shows, so the version is read as digits and dots. 1.0 is the app's version and (1) is the build number. Both are Xcode's starting values and have never been changed, so they don't mean "we are at 1.0". The service is numbered 0.43.0 separately. Proposed: the app takes the same number as each release (0.43.0 now), with the build number going up on every build, so that "App, as your Mac has it" tells you something.
> **The lead:** The two numbers are settings of the Xcode project, which are yours and which no session changes. So it is a step of yours at each release, and I put it into every release note from now on. For this one, when it suits: in Xcode, the Gofrado target, General, Identity: Version 0.43.0, Build 43. At the next release: 0.44.0 and 44.

### A menu's terms, on the Mac (your idea in "Gofrado Ideas")

This one asks Claude with your own key, once a run: a few pence for a menu by my guess, and at most $0.50 by the cap. Nobody has made a real asking yet, so the cost and the quality are both yours to find.

- [x] **The list (B-67).** With a menu of your own as a PDF or a text file, here called `~/Desktop/menu.pdf`:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && python tools/note_terms.py ~/Downloads/SAMPLE-TASTING-MENU.pdf
  ```
  It prints a table of term, meaning and the menu's line, then what was dropped and what the asking cost. It writes nothing
> Results below. I didn’t understand teh connector problem. Should I be worried. Explain and tell me how to fix it? Can this also be done on the phone? I didn’t quite get why it needed to be carried out in the terminal. 
> **Reply (Claude, 28 Nov):** **No need to worry; the result is not affected.** The ⚠ line comes from Claude Code, which the tool uses to ask Claude. `ANTHROPIC_API_KEY` is set in your Terminal, so Claude Code uses the key (that is how the $0.023 was paid) and doesn't load your claude.ai connectors. The tool doesn't need connectors, so its answer is unaffected. The one thing to check: if the key is exported in your shell profile (`~/.zshrc`), every `claude` you start in Terminal is billed to the API and has no connectors. Run `grep -n ANTHROPIC_API_KEY ~/.zshrc ~/.zprofile`. If it's there, the fix is to move it into the service's own environment file and give it only to the tool, so that your own `claude` sessions use your login again. The next piece can also make the tool hide that line. **On the phone:** not yet. The route on the Mac is there but no screen has been built, which is the only reason it runs from the terminal. A phone version (share a PDF or a photo of a menu, see the list, choose a deck) is the obvious next piece.
> **The lead:** Two corrections. **Please do not run that `grep -n` line**; if you have, do not paste what it printed anywhere: it prints the whole line that holds the key. And there is nothing for you to fix. I read the code: the tool takes the key from the service's own env file and hands it to the one Claude Code process it starts, and to nothing else. That process then says, truly, that it is using a key and not your claude.ai login. It would say so whatever your shell's profile holds. If you still want to know whether the key is in your profile too, this prints only the names of the files that hold it, never the key: `cd ~ && grep -l ANTHROPIC_API_KEY ~/.zshrc ~/.zprofile ~/.zshenv 2>/dev/null`. A piece in the next run keeps that line out of what the tool prints. On the phone: yes, that is the next step, and the Mac's side of it is already there. A photograph of a menu would be read into text on the phone first, and only the text sent.
> On the terms themselves (I read the menu): the meanings are right. Two small points: Gran Kinara's main point is that it's a **vegetarian** hard cheese (made with thistle rennet), which the meaning leaves out; and "Flight" is a fair term but the wine names are more useful. Terms it could have picked up: truffle oil, broad beans, medium rare, blood orange, sorbet, and Nectar (the Pedro Ximénez sherry's name).
```
(base) % cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && python tools/note_terms.py ~/Downloads/SAMPLE-TASTING-MENU.pdf
⚠ claude.ai connectors are disabled because ANTHROPIC_API_KEY or another auth source is set and takes precedence over your claude.ai login · Unset it to load your organization's connectors
Terms proposed from SAMPLE-TASTING-MENU.pdf

Term                   Meaning                                                       Line
---------------------  ------------------------------------------------------------  ----
velouté                A smooth, creamy soup or sauce made with stock and thickene…  Broccoli velouté
gran kinara            A hard, aged Italian-style cheese, similar to Parmesan, usu…  gran kinara, preserved lemon, mint
preserved lemon        Lemons pickled in salt and their own juice, giving an inten…  gran kinara, preserved lemon, mint
Oscietra caviar        Fish eggs from the Russian sturgeon, with a nutty, briny fl…  apple, dill, vermouth, Oscietra caviar
vermouth               A fortified wine flavoured with herbs and spices, used in d…  apple, dill, vermouth, Oscietra caviar
foie gras              The enlarged, fatty liver of a duck or goose, served as a r…  seared foie gras, barley, trompettes, celeriac
trompettes             Trumpet-shaped dark wild mushrooms with a smoky, earthy tas…  seared foie gras, barley, trompettes, celeriac
celeriac               A knobbly root vegetable related to celery, with a mild cel…  seared foie gras, barley, trompettes, celeriac
praline creme          A cream flavoured with praline, a paste of caramelised nuts…  chocolate mousse, salted caramel, praline creme
soufflé                A light baked dish made with whisked egg whites that puffs …  Blood orange soufflé
Grand Marnier          A French orange-flavoured liqueur based on cognac.            chocolate sorbet, Grand Marnier custard
Pedro Ximenez          A Spanish white grape, used for very sweet, dark, raisiny d…  Prestige Wine Flight: Nectar, Pedro Ximenez, Gonz…
Monbazillac            A sweet French dessert wine from near Bergerac, made from g…  Classic Wine Flight: Monbazillac, Chateau Kalian …
Tokaji                 A famous sweet wine from Hungary's Tokaj region, made from …  Prestige Wine Flight: Tokaji ‘5 Puttonyos’, Puklu…
5 Puttonyos            A Tokaji sweetness grade, based on the number of baskets of…  Prestige Wine Flight: Tokaji ‘5 Puttonyos’, Puklu…
Durif                  A dark-skinned red grape (also called Petite Sirah) making …  Classic Wine Flight: Durif, M + CO, New South Wal…
Gruner Veltliner       Austria's signature white grape, making crisp, dry wines wi…  Classic Wine Flight: Gruner Veltliner, Domaine Ba…
Fiano                  A southern Italian white grape producing rich, textured win…  Classic Wine Flight: Fiano, Zensa, Puglia, Italy,…
Il Bruciato            A Tuscan red wine, a blend led by Cabernet Sauvignon and Me…  Prestige Wine Flight: Il Bruciato, “Tenuta Guado …
Pinot Blanc Auxerrois  A white wine from Alsace blending Pinot Blanc and Auxerrois…  Prestige Wine Flight: Pinot Blanc Auxerrois, Doma…
Flight                 A set of small servings of different wines chosen to go wit…  Classic Wine Flight: Gruner Veltliner, Domaine Ba…

Proposed: 21 of the 21 Claude gave.
Dropped: 0 not in the note, 0 repeated, 0 that could not go on a card, 0 over the 40.
Lines put right: 0; left empty: 0.
Cost: $0.0230 (claude-sonnet-5-5).
Nothing was written. To add these to a deck: --add <deck>.
(duo-service) (base) (main) %
```
- [x] Your judgement: are these the terms you would want a card for; are the meanings right; is anything missing or silly?
> I think it’s a start. Let’s build with it for now. 

Your notes:

## 4. Try later

- [ ] R-14: the Duo opened and held on its side, with the buttons at the side: where the column stands (low, as before)
- [ ] R-14: switch the cog to "at the foot" and back: the foot bar as before
- [ ] R-15: a card of three senses, two Good and one Hard: one amber light, and the colour on the way not muddy to your eye
- [ ] R-15: an Easy and a Hard on one card: whether the moment of green on the way bothers you
- [ ] R-15 and R-17, with Reduce Motion on: one glow at the card's edge and nothing travels; the sentences just appear in their place
- [ ] R-16: a card answered Hard on one sense with another lit: is the gamboge bar ever taken for the Hard capsule?
- [ ] R-17: a long card scrolled down: the page stays where you left it as a sense lights
- [ ] R-17, in dark: the sense numbers and the hollow "sense N" capsules are a lighter brown
- [ ] B-62: an article you added, with a day: Change, and turn on "Only the paper and the day". The picker starts on the article's day, not today
- [ ] B-62: type a few letters, send the keyboard away, then clear: the sheet comes back once, with nothing jumping
- [ ] B-63: a word of yours with a letter missing in its first half is offered; a four-letter word with a slip is not
- [ ] B-55: Change, then Done without altering anything: nothing is sent, the page does not flicker
- [ ] B-55: after a removal, `saved-articles-removed.json` in the state folder holds it with `removed_at`
- [ ] B-55, on the Mac app: a right click on such a row
- [ ] B-56: tap a journal's row in the left half's list: the same page, and its spine marked at the right
- [ ] B-56: with a journal open on the left: Back; another shelf; fold and open the phone
- [ ] B-57: turn the switch off: the shelf is as it was. Close and reopen the app: the switch is as you left it
- [ ] B-64, on the Mac: `cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && python -m duo_service.check` prints a line "Devices: … of … notified read gofrado links"
- [ ] B-54, on the MacBook: `cd ~/Code/Duo && sh Checks/build.sh screens only=library-articles sizes=folded` ends "not taken for want of an overlay: library-articles needs overlay=articles or overlay=articles-unasked"
- [ ] B-60, on the MacBook: `cd ~/Code/Duo && sh Checks/build.sh screens only=today,library,passage,settings sizes=folded`: the page as before, with `launches.txt` beside it and no "not counted" in it
- [ ] B-67: the same line with `--add Food` at its end: the deck "Food" is made and the terms added. It asks Claude again, so the list may differ a little from the one you read
- [ ] B-68, on the MacBook: `cd ~/Code/Duo && sh Checks/build.sh screens only=settings sizes=folded keep=before`, then the same line with `compare=before` in place of `keep=before`. The last line it prints ends either "compared with before: …", with how many pictures are the same, or "not compared: Pillow is not installed", which is what I expect on the MacBook and is not a fault. A difference there may well be the simulator's own (section 6)
- [ ] B-69, once "Food" has cards: the decks, then the deck's cards:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && python tools/own_decks.py && python tools/own_decks.py Food
  ```
- [ ] B-69 and B-66: the deck's text file onto your Desktop, then into Anki:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && python tools/own_decks.py Food --text
  ```
  In Anki: File, Import, the file "Gofrado - Food.txt" from the Desktop. **Before you press Import, set "Match scope" to "note type and deck"**: left as it is, a row whose front matches a Basic note anywhere in your collection would update that note. Anki shows what it will do first. Look that the back shows the meaning, then the menu's line in italics, then the menu's name small, and that the cards are tagged `gofrado`. A deck's name of two words goes in quotes on the command line

## 5. Yours to decide

Each has my suggestion. A word under "Your answer" is enough.

1. **The lit sentence's colour (R-16).** Built: gamboge. In dark its bar is close to Hard's orange (1.05 to 1 between them), which is why I ask. The three I would choose among, at their size on the open phone, are at the foot of `pictures/R-17-sheet.jpg` in the `team` repository: gamboge, Naples yellow, raw sienna. It is one line to change. My suggestion: judge gamboge on the phone first; if the bar is ever taken for Hard, Naples yellow.

   Your answer: Let’s try Naples Yellow. I’m not too stressed about this at the moment. I don’t think I was confused about it,  which was probably due to my familiarity with how things work in Anki and in our system. I do understand your concern about colour schemes too similar to the buttons colours. I’m not sure how easy it is to find a scheme that can completely avoid clashes – the four colours of the buttons covered a lot of the spectrum (The sense blue is fairly similar to that of the Easy button). Anyway, try by all means. If there’s one or more visually pleasing schemes, we may choose to adopt. 

   **Reply (Claude, 28 Nov):** Naples yellow it is, for the next build. You're right that the four buttons cover most of the spectrum, and the sense blue sits close to Easy. So, as well as the swap, the next run will make one sheet of two or three complete schemes (sense, lit sentence, and the four buttons together, in light and dark) for you to choose from, instead of changing one colour at a time.

   **The lead:** Both in the next run: Naples yellow, and one sheet of whole schemes in light and dark.

2. **The place of the four buttons (R-14).** 160 points down is my reading of the simulator. Your thumb decides: higher, lower, or right. And with the Duo opened and held on its side the column still stands low: should it stand high there too?

   Your answer: The position was OK for the thumb the second time around. But, as I’ve pointed out above, the hard button is now partially under the system signal strength sign.

   **Reply (Claude, 28 Nov):** In your screenshot the button under the signs is **Again** (the top one), not Hard. I take it that's the one you meant. Since your thumb is fine with this position, the smallest fix is to move the whole column down just enough to clear the ring's dots: about 24 points (≈184 instead of 160), which still leaves Easy within reach. On the opened Duo held on its side, I'll keep the column low until you've tried it there.

   **Settled (28 Nov):** it was Again, as the screenshot shows. Move the column down about 24 points.

   **The lead:** 184 points in the next run, with "Higher" and "Lower" in the cog, as I say under your comment in section 3.

3. **The lights' way to amber (R-15).** From blue to amber the colour passes through a clear green for a moment. Left as it is, or a way round green?

   Your answer: I’m not sure I have seen it. Leave it and maybe make a picture to demonstrate what you meant and we worry about it along with the issues in the next version. 

   **Reply (Claude, 28 Nov):** Left as it is. The next run will show the change from blue to amber as a strip of stills a tenth of a second apart, so you can see the green moment if there is one.

   **The lead:** No run is needed for that: the picture is in the chat now. It happens only when one card has an Easy and a Hard. Blue and amber lie on opposite sides of the colour wheel, and the light goes the short way round, which is through green. With a Good and a Hard, which is what you will have seen, there is no such moment. Left as it is.

4. **The matches while typing (B-62).** Three rows fit above the keyboard on the cover screen with 27 points to spare. Dropping each match's shelf line while you type would make room for a fourth. My suggestion: leave it until you have used it.

   Your answer: Leave it. From what I have tested so far, there seem to be enough good suggestions by the third. 

   **Reply (Claude, 28 Nov):** Left at three.

5. **The left half's list of journals (B-56).** To be marked as a book's row is, a journal's row lost its white card and its ">". Keep it so, or the card back?

   Your answer: I’m not sure what the white cards and “>” are. Remind me.

   **Reply (Claude, 28 Nov):** In the left half's list (opened Duo), each journal used to sit in its own white rounded box (the "card", iOS's usual list style) with a small grey arrow ">" at its right edge, which means "tap to open". The book rows next to them have neither: they are plain rows, and the one whose page is open is marked with a tint. To mark journals the same way, their white box and arrow were taken away, so journals and books now look alike. The choice: keep them alike (my suggestion), or give journals back their white box and arrow, which then makes the mark harder to see.

   **Settled (28 Nov):** keep them alike. Journals stay without the white box and the ">".

6. **Covers facing out (B-57).** Keep, change or drop. If kept: should books be able to face out too; should the cover's type follow your text size; is "⋯" the right place for the switch?

   Your answer: Yes. As I said above, books should be offered an option to face out too. Follow the text size and see how it looks. One fancier animation I would like to try: when there are more books a display can show as facing out, the books can have a “turning” animation near the edges of the shelf, so that as books goes out of the sight, it is turned back to its default sideview even when the “face out’ toggle is on. No animation is needed when the toggle is off. 

   **Reply (Claude, 28 Nov):** Kept, for books too, with the cover's type following your text size and the toggle beside each shelf's name (instead of under "⋯"). I like the turning idea: covers facing out in the middle of the shelf turn back to spines as they scroll towards either edge, and nothing turns when the switch is off. It's a scroll-driven 3D turn on each cover, worth its own piece after the toggle, with Reduce Motion simply showing spines at the edges. Like all movement, it can only really be judged on the phone, since the simulator pictures are stills.

   **The lead:** The toggle, and books too, in the next run. The turning is a piece of its own, after you have used the toggle.

7. **How loose a slip may be (B-63).** One slip from five letters also lets "there" find "three" and "house" find "horse". In a list of your own books I think that is harmless. Say if it gets in the way.

   Your answer: I agree it seems harmless. Leave it as is for now. 

   **Reply (Claude, 28 Nov):** Left as it is.

8. **"The Mac" in the app's words (B-58).** The list is made: 162 strings in the app and 43 in the service, in twelve groups, in `reports/B-58.md`. Many are written out again and again (the "service on your Mac is older" sentence 14 times). My suggestion for a next piece: bring each repeated sentence to one place, with no word changed, so that the wording pass after it is one edit a sentence. The wording itself is yours to set.

   Your answer: as suggested. We should gradually phase out “the Mac”, and use something more suitable for the future release such as “server”, “cloud” or “Gofrado”

   **Reply (Claude, 28 Nov):** First the piece as suggested: each repeated sentence brought to one place, no word changed. Then the wording pass. For that I'd suggest **"Gofrado"** where you'd otherwise say "the Mac" ("Gofrado keeps a copy aside", "Gofrado is older than this app"), since it stays true wherever the service runs. "Server" is for the few technical places such as Settings. "Cloud" isn't true while it runs on your Mac.

   **The lead:** The one-place piece is in the next run. After it I put the twelve groups in a note, each with its words as they are and a proposal beside them, for your yes: the words are yours to set.

9. **The runner's sessions a day.** 16 unless the runner is started with another number. Tonight needed 80. Shall the new runner's own number be higher, say 40?

   Your answer: 40

   **Reply (Claude, 28 Nov):** 40. It goes in with the install as `GOFRADO_RUN_A_DAY=40`, as already written in section 6.

   **The lead (15:00):** Done in the runner's own file: 40 is now its number when none is given, so the line in section 6 needs no number.

10. **Anki's manual for the Studio's sessions.** The one thing refused to a session all night that it had good use for: the builder and the reviewer of B-66 each tried to read Anki's manual page on text files, to check the file they had made, and were refused, as the walls are set. I read it for them. The pieces to come on Anki's short steps lean on the same manual. Shall the sessions be allowed to fetch that one site, `docs.ankiweb.net`, and no other? It is one line in the settings and goes in with the runner's install. My suggestion: yes. If yes, say so before you install and I add the line first.

   Your answer: Yes

   **Reply (Claude, 28 Nov):** Yes, `docs.ankiweb.net` only. ⚠ **Hold the runner's install in section 6** until the lead has added that line to the install files, as the question says. Otherwise the new runner goes in without it.

   **The lead (15:00):** The line is in. The install can go ahead: section 6 has the steps, and it now ends with the fingerprint 192367aa.

11. **A card's term as the menu writes it (B-67).** A menu set in capitals gives cards in capitals. As the note writes it, or softened to lower case with a capital where the menu has one?

   Your answer: Yes, soften when appropriate.

   **Reply (Claude, 28 Nov):** Softened: a term set all in capitals becomes lower case, and proper names keep their capitals (Grand Marnier, Tokaji, Pedro Ximénez). Terms in mixed case stay as the menu writes them.

   **The lead:** In the next run.

## 6. The workshop

### The runner, made new (not installed yet)

What it adds, all from change 1 and change 3 of the research note:

- After each session it tells me the number of turns, the cost at API prices by Claude Code's own count, and what was refused, by name
- A fix goes on in the session that built the piece, which still holds what it read, in place of a cold start. If that cannot be done it starts afresh and says so
- Nobody is asked: it passes `--permission-prompts none`, but only if the Claude Code on the Studio has that word. It looks once at the start and says what it found

It was tried on a stand-in of Claude Code, in seven cases, and behaved as designed in each. **It has not met the real Claude Code.** The names of the fields it reads are from the documentation. If the real one differs, it falls back to what the old runner did, and the line it prints at its start tells me which.

Install, about five minutes, when it suits you. The runner must be stopped first, and no run is open now. **Since 15:00 the folder also holds your two answers: Anki's manual may be fetched (question 10), and the day's number is 40 (question 9).**

- [x] On the Studio, in the runner's window: Ctrl-C
- [x] On the MacBook: `cd ~ && scp -r ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-team/claude-code STUDIO:claude-code-1128` (STUDIO is what you type after `ssh` for your own user there)
- [x] On the Studio, as yourself: `cd ~/claude-code-1128 && sudo sh install-as-admin.sh` (it ends "Fingerprint of the settings now installed: 192367aa"; tell me those eight characters)
> There was already a `claude-code-1128`, so I had to name the new one to `claude-code-1128a` and installed. The fingerprint says `192367aa`.
> **The lead (15:19):** Then the new settings and the new runner are both in: 192367aa is the one with Anki's manual. An older copy under the same name does no harm; both `claude-code-1128` and `claude-code-1128a` are only copies and can go whenever you like. The runner stays stopped until you open a run; noted that you want the workflow looked at first.
- [ ] When you next open a run, as `celebrimbor`: `cd ~ && caffeinate -is /usr/local/gofrado/run` (40 sessions a day is now its own number)
- [ ] Tell me the line it prints that begins "this Claude Code:"

Your notes:

### The rules, pruned

The research note's change 4. The three rule files a session reads at its start were 1,888 words when the night began and 1,946 by its end, as lines were added from what went wrong. Pruned, they are 1,891, with those lines kept and two more added: how to show that a picture "looks as it did" (B-68's `keep=` and `compare=`), and not to spend a call on fetching a page. What left them is history, about 500 words, kept in `rules/history.md`, which no session is told to read. The reviewer gained one line: "Say what touches correctness or the brief". The lines added in the night: where Pillow is (two builders looked in the wrong Python), and a builder's own sheet of pictures takes its own name (one took the reviewer's).

### What the night showed about the workshop

- **Pieces stacked on unmerged pieces work.** Fourteen app pieces stand on one another, each reviewed before the next was released
- **A small fault can ride in the next brief** in place of a fix session. Done ten times; each was built and checked in the next piece
- **Raising the day's limit in a run works**: `STOP` in, wait for the session to end, Ctrl-C, start with the number, "restarted". About five minutes, twice
- **Screen recording is not possible from the Studio's sessions as they stand.** `simctl` does not run inside the sandbox. A recording would have to be a word of the picture script. That is why movement is unverified
- **Remote Control**: the steps are in "Gofrado: Claude Code joined to Xcode, a twenty-minute trial, and Remote Control". It begins with a ten-minute test of whether the Studio's walls still hold for a session started that way. I do not know that they do
- **P-05, the simulator driven through MobileBuildMCP**, is written and waits for the install on the Studio, as yourself: `cd ~ && brew tap getsentry/xcodebuildmcp && brew install mobilebuildmcp`, then `cd ~ && mobilebuildmcp --help`. Nothing else is needed: it runs from the build script, which the settings already let out of the sandbox. Tell me when it is in and I release it in the next run
- **Comparing pictures pixel by pixel is a good witness and not yet a check** (B-68, B-61). On its first night it never once said "the same" for two runs of unchanged code on the simulator. Five things move by themselves there: the Today screen's "Now" card, which follows the real clock; a loading spinner caught at another moment; the home indicator, there in one picture and not the next; the simulator's black mark; and faint shading of at most 8 in 255. The tool says exactly where and by how much, which is what let each be named. To make it a check that passes when nothing changed, the picture run has first to be made still. That is a piece or two for the next run
- **The list of calls does not show what an agent started by a session did.** Both sessions of B-66 said so themselves. The tool is mine to mend

## Things to know

- **The black disc** on some pictures of the cover screen is the simulator's own, not the app's
- **Until the Mac is deployed** everything on the phone works as it did. Only Change and Remove of an article, and the settings' new row, wait for it
- **A removed article is kept**, in `saved-articles-removed.json` beside the saved list. Nothing reads it back yet: it is there so that a removal can be undone by hand
- **The removal question shows no Cancel on the cover screen**: the system draws it so there, and a tap outside cancels. I accepted it
- **"App, as your Mac has it"** is one more sentence that names the Mac, after B-58's list was made
- **Nothing writes `gofrado://` yet.** The Mac now knows which of your devices would read it. The change-over is its own step and waits for your word
- **Still waiting for you, from before the night**: your four answers in "Gofrado: short steps as Anki has them"; four in the new-cards tool's spec; three in "Gofrado Ideas"; six in the Xcode and Remote Control steps; the two numbers from Settings, Reading, "On this device"; your exported news list and your word on it
- **The pictures** of every piece are in the `team` repository on GitHub, under `pictures/`, one sheet a piece: `R-14-sheet.jpg` and so on
- **A deck of Gofrado's own named with `::`** (`Food::Menus`) becomes a deck under a deck when its file is imported into Anki. That is Anki's own way, and it is kept as you give it
- **Importing a deck's text file into Anki** (B-66, a Try later): Anki shows what it will do first. By default a row whose front matches a note of the same note type anywhere in your collection **updates that note**. Choosing "note type and deck" as the match scope in the import window keeps it to the file's own deck. The manual says so; no Anki has read one of these files yet
- **Terms from a note: what Claude is given and gives back.** It is sent the note's whole text. It gives back each term, a meaning in its own words, and the one line of the note the term stands in; the Mac drops any term that is not in the note and puts the note's own line in place of Claude's. For a page of a book I would rather Claude answered with a line's number than copied lines out: that goes into the piece that brings this to the phone
- **If Claude's filter withholds an answer**, the command says "Stopped by Claude's filter" and nothing is proposed. Nothing is tried a second way

## 7. What becomes of your comments: the next run (the lead, 28 November, 15:03)

Nothing is started. These are the pieces I would write for the next run, from your comments and answers above. Strike any you do not want; a word opens the run.

**The cards' page**

- [ ] The buttons' column 24 points lower, clear of the system's signs, with "Higher" and "Lower" in the cog
- [ ] The lit sentence in Naples yellow, and one sheet of whole colour schemes, light and dark, to choose from

**A passage and its source**

- [ ] "Not set" goes; Book is first and the one chosen to begin with
- [ ] A saved article found by typing in the sheet itself, as a book is: the field at the top, the closest matches above the keyboard
- [ ] A paste button beside the link
- [ ] On the Passage page, a clear button beside "Mark words", shown when there is text; "New" goes
- [ ] "The field at the top, the matches above the keyboard" written into the design rules, and the other search sheets brought to it

**The Library**

- [ ] In Change, "Title from the link" turned on by hand fills the title, the paper and the day, and says what it changed
- [ ] A "Deleted" shelf, for while Gofrado is being built, with Restore
- [ ] Change for every article, by a correction the Mac keeps beside the saved list (your yes, 28 November)
- [ ] Covers facing out: a toggle beside each shelf's name, for books too, the type following your text size
- [ ] Later, each a piece of its own: the turning at the shelf's edges; a cover picture of your own choosing

**Terms from a note**

- [ ] On the Mac: a term set in capitals softened; the stray warning kept out of what the tool prints; Claude answers with a line's number in place of a copied line
- [ ] On the phone: a PDF, a photograph or pasted text, then the list, your choice of terms, and a deck. This is the largest of the list and may take two pieces

**The app's words**

- [ ] Each sentence that names the Mac brought to one place, no word changed. The wording pass follows, from a note with a proposal for each group

**The workshop's own**

- [ ] B-59, held from last night: the Library's page asks the Mac once
- [ ] A picture run made still, so that two runs of the same code give the same pictures
- [ ] The list of calls reads what an agent started by a session did
- [ ] P-05, once MobileBuildMCP is on the Studio

**Not in this list, because they wait for your answers elsewhere:** Anki's short steps (four questions in its design note), new cards from the phone (four in the tool's spec), the three in "Gofrado Ideas", the six in the Xcode and Remote Control steps.

**Yours before the run, when it suits:**

- [x] The runner's install (section 6): done by you, fingerprint 192367aa
- [x] ~~In Xcode: Version 0.43.0, Build 43~~ No longer yours to do (the lead, 28 November, 19:01). Your change of Version was lost at 15:40 by a step of mine in the Xcode trial that put the project file back, so the project stands at 1.0 (1) again. Piece B-70 in run 10 takes this over: the version and build then come from one file, `Config/Version.xcconfig`, changed by `sh Checks/version.sh`, and no release asks you to type them
- [x] Your answer on Change for every article (section 3): yes
