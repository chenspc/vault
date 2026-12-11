# Gofrado: run 8, the first on the Studio; your steps (27 November 2026)
#gofrado/workshop

Written by the lead at the close, 27 November 2026, 21:47. Run 8 was the first run built on the Mac Studio by sessions that nobody started by hand. You opened it at 17:13 until 22:00. It stopped at 18:29, when the runner's limit of eight sessions a day was reached, and I closed it at 21:46. Nothing was merged, deployed or sent to the phone: that is below.

## What was built

| Piece | What it does | How it went |
|---|---|---|
| B-51 | When a clone's room is refused, `build-logs/status` now says that nothing was started and why. Before, it kept the line of an earlier build that went well | Passed at its first report |
| B-52 | The pictures' page takes the names of its two build caches from the one place they are worked out | Passed at its first report. The first piece built on another that was not merged yet |
| B-53 | **The Articles shelf says when the Mac could not be asked.** If the bookcases arrive and the reading library does not, the shelf no longer says "No articles yet". With nothing held it says "The Mac could not be asked · pull down to ask again", with the reason below. With articles held from earlier it keeps them and says "May be out of date: the Mac could not be asked" | Passed after one fix |
| B-54 | A picture run asked for a screen without the overlay it needs takes no picture and says which overlay to ask for | Written, not run: the day's limit |

All three passed pieces are on one branch of the app, `piece/B-53`. The service did not change, so there is nothing to deploy.

**The fix to B-53.** In reading the change I found that a request that was merely cancelled (you open a shelf's page and go back before the Mac has answered) would be remembered as a failure, and the shelf would then say the Mac could not be asked when nothing had failed. The reviewer on the Studio flagged the same thing on its own. The fix also made the Duo's upper half and the case's tile stop saying "No articles" in that state.

## Your steps

- [x] On the MacBook, in the watcher's Terminal window: Ctrl-C
- [x] `cd ~/Code/Duo && git fetch origin && git merge --ff-only origin/piece/B-53 && git push origin main`
- [x] `cd ~/Code/Duo && GOFRADO_ROOM='a b' sh Checks/build.sh mac; cat build-logs/status` (Must try, B-51: the line reads "mac not started at ...", with the reason; nothing is built)
- [x] `cd ~/Code/Duo && sh Checks/build.sh mac clean` (it ends with 0 errors, 0 warnings, and `status` is a good line again)
- [x] `cd ~/Code/Duo && sh Checks/build.sh screens only=today sizes=folded; grep -c 'In the room' build-logs/screens/index.md` (Must try, B-52: about a minute and a half; the last line it prints is 0)
- [x] `cd ~/Code/Duo && sh Checks/build.sh watch` (the watcher again)
- [x] The app from Xcode to the phone, as usual
- [x] `cd ~/Code/Duo && git push origin --delete piece/B-51 piece/B-52 piece/B-53`
- [x] Tell me "merged". I then run the app's checks from the MacBook's folder (2,247 are expected, the names checks 66) and read the build's status

**Merged, and read by me at 22:51** (your "merged", 22:50). `main` is 7c3dd0d in the app, on the MacBook and on GitHub alike, and the three piece branches are gone from GitHub. Run by me from the MacBook's folder: all 2,247 checks pass, the names checks 66; the type-check, 90 files, clean. Your build for the Mac at 22:49: 0 errors, 0 warnings. Your picture run at 22:49: one picture by the simulator, and no "In the room" line in its page, which is B-52's Must try done. What I cannot see: whether you ran the refused-room line (B-51's Must try; the clean build after it wrote over `status`), and whether the app is on the phone.

### Must try, on the phone

- [x] The Library with the Mac in reach: the Articles shelf reads as it did, with its papers and articles counted. This piece must change nothing in the ordinary case
> Previously the one article in the New York Times record only got the date (by choice). However, there’s no machenism to update/delete it when I want to give it more information. 
> Also, the article bookcase update the leftside, but pressing individual volume on the shelf doesn’t change the left side, instead, it goes in to the journal on the right side. This potentially creates a situation where both sides of the app are displaying the same information. Not the best design choice. I think we should make use of the left hand side for this when the phone is open.

**My reply (27 November, 23:25).** Both are right, and both are pieces for the night. (a) A saved article can only be added today: the Mac has no way to change or remove one, and the app has no menu for it. The piece: change a saved article's title, link, paper or day, or remove it. An article that is listed only because words were captured from it is not removed that way: its words are in the knowledge base, which only Record writes. (b) With the phone open, a tap on a journal's spine will show that journal's articles on the left and leave the shelf where it is on the right. Folded, it goes on as now.
 

> I have an exported list of news reading from before. Some may be correlated with my Bear note “Words from News”. I would like you to use it to test our articles systems by adding them to it.

**My reply.** Yes. It is a job for me on the MacBook and not for the Studio: the list is yours, and nothing of yours goes there. I need two things. Where the exported file is, in a folder I can be given. And your word that the articles go into your real saved list, by the Mac's own way of adding one: first a count on a scratch copy, then the real list with a copy kept beside it. I report counts, not titles. Tell me too what you want from "Words from News": only how many of its articles are in the list, or more.
 

> I would also like to explore a possibility of haveing some volumes on the bookshelf to be cover facing the user. Currently, everthing stays sideways, which is fine. But journals are particularly good for having a coving facing out orientation, with the cover having their official logos (if they are publically available for use. If not, use the official abbreviations.

**My reply.** A good fit for journals, and a piece for the night as a try-out: a switch, off unless you turn it on, that stands each journal cover-out with its name set in type, or its usual abbreviation where the name is long, in the journal's colour. You judge it on the phone. Logos I leave out for now. A paper's logo is its trade mark, and whether an app may show it, a sold one above all, is a question for each paper's own terms or for a lawyer. I cannot settle it. Abbreviations need no one's leave.
 

### Try later

- [x] **The cancelled case.** Close the app from the switcher, open it, go to the Library, open a shelf's page and come straight back, a few times. With the Mac in reach the Articles shelf must never say "May be out of date" or "could not be asked"
- [ ] The state itself is hard to make on the phone: it needs the Mac to answer one question and not the next. The evidence is the pictures, in the `team` repository on GitHub: `pictures/B-53-sheet.jpg` (nine) and `pictures/B-53-fix-1-sheet.jpg` (four). I looked at each
> It looks like your sentence was cut off midway.

**My reply.** It was whole, but badly put: "I looked at each" meant each picture on the two sheets. Nothing in that line is for you to do.

- [ ] Still open from B-50: two picture runs at once on the Studio

> I’m not sure what the last two points require me to do. Is there a problem of reading pictures during the development process?

**My reply.** Neither needs anything of you now. The first only says where the evidence is. The second is a two-minute trial, two picture runs at the same moment in two windows on the Studio, and it is needed only before two builders work at once, which I am not proposing yet. There is no trouble reading pictures: the sessions read them, and I look at every sheet. One fault did show. Twice a picture run handed over the simulator's home screen in place of the app and reported nothing wrong; the reviewer saw it and took the picture again. A piece that makes the run say so itself is on the night's list.


## Yours to decide

1. **The tile's words** when the Mac could not be asked and nothing is held: "Mac not asked", as built, or "Not asked", which is shorter and does not say who.

   Your answer: I don’t think we should use the word “Mac” which is too specific. If you mean the server thanI think Server not asked is the better version. However, I’m not sure even that is the best wording as I think a user wouldn’t know what it means either way. We need to add a point in our UI design as a future design/improvement.

   **My reply.** Agreed, and it is wider than this tile: the app says "the Mac" or "Your Mac" in many places. Two steps. First a piece that changes nothing and lists every place the app names the Mac, with the words and where they show, so that you choose the words once for all of them. Then a piece that changes them. I have begun a list of design points for later in the plan note, with this as its first line. Until then the tile stays as built.


2. **Two articles with no link, the same title and the same paper, on different days: one article or two?** Today they are one. I had listed this as a small thing and took it out of the run when I read the code: the answer touches three places, and it decides which article a capture belongs to.

   Your answer: I think if the information is not enough to distinguish the two but they also point to the same thing based on the information provided, then it’s a strong indication that they should be merged. I’m not sure the exact example is in this case, but I think the principle makes sense regardless.

   **My reply.** The rule I take from it: with no link, the same title and the same paper, two articles are one **unless something tells them apart**, and a different day does. "Letters" on the 20th and "Letters" on the 24th are two. "Letters" twice with no day, or with the same day, is one. A capture that names no day goes to the latest of them. It is on the night's list, and it goes in only with your yes to this reading.

   Your yes or no:
 

3. **The limit of eight sessions a day** ended this run with three and a half hours of its time left. I told you how to lift it and could not lift it myself, which is as it should be. For a run day, start the runner with a higher number: `GOFRADO_RUN_A_DAY=30 caffeinate -is /usr/local/gofrado/run`. Or shall the number built in be higher?
   > My suggestion: keep eight built in, and use the higher number on days you open a run.

   Your answer: Maybe double it to 16 as there seem to be times where fixes are needed.

   **My reply.** Done in the runner: sixteen, from the next install. For one long night a higher number can still be given by hand when it is started.
 

4. **One more switch at the next change of the Studio's settings**: let a shell command inside the sandbox pass on the sandbox's own word. It may let through the shapes that were still refused tonight (below). It needs an install by you.
   > My suggestion: yes, with the next install, and a probe after it.

   Your answer: OK. Give me instructions.

   **My reply.** Ready. The settings are of fingerprint `c7f74d23`, and the steps are in the note "Gofrado: a long overnight run, the plan (27 November 2026)", with the runner's new number in the same install.
 

## How the workshop did

| | Builder | Reviewer | My review |
|---|---|---|---|
| B-51 | 3 min 15 s | 3 min 20 s | about 2 min |
| B-52 | 2 min 50 s | 3 min 10 s | about 2 min |
| B-53 | 18 min 35 s | 11 min 50 s | 11 min, begun while the reviewer worked |
| B-53's fix | 7 min 15 s | 5 min 30 s | 3 min |

- From the first session's start to the last one's end: 72 minutes, of which the sessions worked 56. Each new piece started within about a minute of my passing the one before
- **Nobody was asked anything.** 310 calls over the eight sessions, as the call lists count them, and none decided by a person
- **Two calls were refused**, both in the fix, and both were listed by the sessions and in Claude Code's own record. The builder could not look at a picture it had copied to the temporary folder; my own brief had sent it there. The reviewer could not rename its copies there. Neither needed a new permission: the rules now say to keep such copies in a scratch folder inside the role's own folder. The record is `rules/permissions.md` in `team`
- **What I ran myself.** For the two script pieces: the names checks on the branch and cases of my own. For B-53 and its fix: all the app's checks and the type-check, on a copy of the branch brought to my own machine on the MacBook (2,233, then 2,247; 90 files, clean), and a probe of my own that ran the piece's code inside tasks that really were cancelled. Clean builds and pictures were the Studio's; I looked at every sheet

**Proven tonight:** the runner on the real Studio; a session started with nobody typing; one piece built on another; a fix sent back and passed; the refusals reaching me without you.

**Not proven:** the cancelled case on a real phone; a run of more than eight sessions; two builders at once; a sign-in that needs renewing while the runner runs.

## Seen and left, for later pieces

- [ ] A picture run can hand over the wrong picture without saying so: two of the reviewer's pictures caught the simulator's home screen, and the run reported no problem. A third try drew the app
- [ ] A black disc at the top right of some folded pictures and not others. It is in the system's strip, not the app's page. Not known what it is
- [ ] The Library's page asks for the reading library, and the model asks again straight after. One asking would be better
- [ ] Two whole copies of one overlay's fixtures were made to change a single route
- [ ] `build.sh`'s head comment could say that a refused room's line lands in `status`
- [ ] My list of small things was out of date: two of the five pieces I offered you at 17:17 had been done in run 7. I found that by reading the code before briefing, and the list wants striking through

## What happens next

- A file named `STOP` is in the queue, so nothing starts after midnight when the day's count begins again. The runner's window can stay open or be closed with Ctrl-C
- B-54's brief is written. Say when to open the next run, and whether B-54 goes first
