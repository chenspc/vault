# Gofrado: release 0.46.0, your steps (1 December 2026)
#gofrado/releases

**The chat that reads this note is the lead's: https://claude.ai/code/session_01AyWSDbMdy611Yg3YsR3utc**

Begun by the lead of run 13, 1 December 2026, 02:44 (the same chat that led run 12). **Finished at the close of run 13, 09:51.** Nothing below is merged, deployed or on your phone until you do "Your steps".

Before it: [[Gofrado - release 0.45.0 your steps 30 November 2026|Gofrado: release 0.45.0, your steps (30 November 2026)]]. The plan: [[Gofrado - run 13 the plan 1 December 2026|Gofrado: run 13, the plan (1 December 2026)]]. The rules and the state: [[Gofrado - the leads handover|Gofrado: the lead's handover]]. Your answers: [[Gofrado - questions for you 30 November 2026|Gofrado: questions for you (30 November 2026)]]. Every idea's row: [[Gofrado - ideas and plans the index from 30 November 2026|Gofrado: ideas and plans, the index (from 30 November 2026)]].

## The run

- **Opened at your word at 02:37** ("Let's also do run 13 here. run 13 until 10:00"). The end was set and `STOP` taken out at 02:41; the runner, still running from yesterday, started W-11's builder at 02:42 by itself. **Closed at 09:51:** `STOP` is in `runs`, so no new session starts. Two sessions were still under way then and run to their end: S-14's reviewer and B-106's builder
- **18 pieces are in the release, each reviewed by the workshop's reviewer and by me:** W-11, U-04, B-101, B-101-fix-1, B-103, B-102, S-12, S-09, S-10, S-11, S-11-fix-1, S-13, R-36, R-37, V-04, B-100, B-105, and S-14, which I reviewed at 10:15 at your word. Seventeen passed. One, S-11, did not pass as built (on the cover screen) and is mended by S-11-fix-1
- **Built and not in the release, each on its branch, the next run's first work:** B-104 (a late thought's time sent apart, the Mac's problems on Settings, "Meanings" hidden in the try-out; built, no review), B-106 (the tool that counts the full entries' class names; its builder was at work at the close)
- **Not built:** the sweep (Z-03). Its list is in [[Gofrado - the leads handover|Gofrado: the lead's handover]]
- **The order changed four times in the night,** each time before the pieces moved had started; the plan note says when and why. The largest: at 05:17 the version piece went into the line, since the reviewer could not reach every piece by 10:00; at 05:55 S-11's fix went next, since six app pieces stood on S-11
- Questions 83 to 88 were answered before the run. Two are new, 89 and 90, in section 15 of the questions note; neither holds anything

## What is in it

| Piece | What it does | Level | Verdict |
|---|---|---|---|
| W-11 | The words you chose in answers 75 to 78 are on screen | 1 | Passed. Answer 76 is met for the vocabulary server only: a stopped service never read the same (it says "Your Mac cannot be reached"), so my question 76 had that wrong |
| U-04 | A preview in Xcode neither reads nor writes the keychain; the app reaches its pairing code as before | 3 | Passed. I read the four places against the old code. Two planted faults in the app's own path were not caught by a check: two checks for the sweep |
| B-101 | The Mac follows an Apple News link to the article behind it, and reads the paper and the day there | 2 | Passed as built. **Whether a real link is followed is not known:** nobody could open Apple's page. A fix, B-101-fix-1, adds the form Apple's page most likely uses |
| B-103 | The Mac: a late thought's "(noted …)" comes in a field of its own and stays out of the store and the exported file; `created` is written as `exported` is; `GET /v1/state` says when the store of thoughts is damaged | 3 | Passed. Eight planted faults all caught |
| S-09 | Capture shows what is needed when it is needed: the two boxes first; Paste when the passage's box is tapped; "Mark words" once there is text; a paste marks nothing; the source's row under the passage where you mark; a thought's "sent" line leaves after five seconds | 2 | Passed, with one fix sent on (S-09-fix-1): folded, with the box awake, the source's row was laid out behind the keyboard |
| S-10 | Marking is a switch: "Mark words" dim while you type or after a paste, lit while you mark; pressed again, the text is yours to edit and your marks are kept for the same text; the dots follow, and folded they are pills as tall as the button; the end sentence of a long mark shortens it, its middle lets it go | 2 | Passed. Two rules have no check that runs them: for the sweep |
| S-11 | Capture's rail: Settings first; Thought and Passage lit as a tab is, and opened too; the ⋯ menu, "From paper" and "Characters" out of Capture; "Suggest words from" in Settings | 2 | **Not passed as built.** Opened it is as asked. On the cover screen the system kept three items and put Passage and Captured words under its own "More". The builder stopped there, as the brief said. Mended by S-11-fix-1, which passed |
| S-11-fix-1 | On the cover screen the rail holds its four (the cog, Thought, Passage, Captured words) with no ⋯; with the passage's box awake, the source's row stands above the keyboard; the Mac's bar is as it was | 2 | Passed. The gap that gave the cog a ground of its own was what cost the rail its fourth place: folded it is gone, opened it stays. The Mac's bar is right by the code; nobody could picture it |
| B-102 | The Mac: a removed book's row is kept whole for thirty days, listed for "Recently Deleted", put back as it was by Restore, or deleted at once; nothing else kept under its name is ever touched | 3 | Passed. The phone's half is B-105 |
| S-12 | The Mac: a Capture with no source keeps its names and sentences as one note in the store, with the capture's time; nothing of them goes to Bear; the export writes the note | 3 | Passed. Eight planted faults all caught. Works with the app of 0.45.0 too; the phone's half is S-14 |
| S-13 | The tab "Progress" is "Review"; new symbols for Notes and Review; the five titles in one size | 2 | Passed for the name, the links and the symbols. **The titles are one size and not yet in one place:** folded, Capture's is in the middle and the other four at the left; opened, Home, Notes and Review show none. My brief asked for one place and for Capture's tap on its title, and the system does not give both: question 89 |
| B-101-fix-1 | The Mac: the article behind an Apple News link is also the one plain link on Apple's page that leaves Apple's hosts; with none, or two different ones, it declines as before | 2 | Passed. Whether a real link is followed is still not known. A link written without quotes round its address is not seen by the reader: for the sweep |
| R-36 | In a review, the cog's "Buttons": Left, Bottom, Right, kept for the cover screen and the opened phone each, with a height of its own for each; both begin at the right. The trial "Answer buttons placed by iOS" is gone | 3 | Passed. I read the rules and the page's added lines whole. Nobody has seen the opened phone: the pictures use stand-ins |
| R-37 | The top of a review says "12/984": the card's number, and the cards due when the review began | 2 | Passed. Nine of ten planted faults caught; the tenth is a missing check, the shipped line is right |
| V-04 | The service is 0.46.0; the app is 0.46.0 (4600) | 1 | Passed. Each chain is a fast-forward from `main` |
| B-100 | A card's third side comes in from the right, over the whole review; its entry is drawn in the back's colours and type; the etymology box at its top is gone; "Picture" over a picture alone | 3 | Passed. Eight planted faults all caught. Nobody has seen a real entry, the swipe to the right or VoiceOver over the page |
| B-105 | The app: "Recently Deleted" holds books too, "Books" above "Articles", with the days left, Restore, and "Delete now" after a red question | 2 | Passed. I read the lines of Restore and "Delete now" myself: two planted faults there went uncaught by the checks |
| S-14 | The app's half of S-12: the question says names and sentences with no source will be kept as a note; the Capture carries the moment of your tap; the line afterwards says "kept as a note" | 2 | Passed. Reviewed at 10:15, after the close, at your word ("review S-14"); its reviewer had started in the run |

## Must try

- [ ] W-11: the scan station's button says "Save the page"
> How to test this?
**The lead, 1 December, 16:32:** Library, a book, "Scanned pages", "Scan with a camera on a stand". With a camera chosen the round button says "Take a photo"; once a page is taken it says "Save the page", where it said "Keep the page" before.

> An independent issue: I was scanning a page (p77) and captured a word near the beginning of the page, when adding to the knowledge base, it was refused because “The knowledge base's check would refuse it: sentence looks truncated (trailing … or starts mid-sentence). It begins on the page before 77, which is not scanned: photograph that page, then check again.” I wish we can just press on “…photgraph that page...” can immediately be in the scanning tool, after the scan it is then fixed. We have all the capabilities, just need a smooth internal mechanism to make this work. Since this is a typical problem, we should have this mechanism added. 
**The lead, 1 December, 16:32:** Taken: one tap on that refusal opens the scanner on the page before, and when the page is scanned the check runs again by itself. A piece for the next run; the Record page and the scanner have to be read first. The sentence itself is your Mac's own and still says "knowledge base" and "photograph": it goes with the piece I owe on the Mac's own messages.
**The lead, 1 December, 16:52:** Your pictures of 14:55 and 16:48 (IMG_7651, IMG_7657) are with that piece. They show three of your Mac's messages that still say "knowledge base", "photograph" and "queue": the refusal above; "Claude did not find … in the photograph. Correct the sentence in the queue."; and "It has no source. Give it a book or an article in the queue first."

- [x] U-04: after the update the app is still paired: Home loads from your Mac without asking for the pairing code
- [x] B-101 and its fix: on Article, paste your Apple News link: the paper should be the article's own, with its day. If it reads "Apple News", Apple's page names the article in a way the Mac does not read: tell me, and say whether I may open Apple's page from this chat
> 1. The link `https://apple.news/A4G6mwXNcQAWw_-LVgYQwOQ` , when copied to the “Search title/link/publication” box, gives only “Apple News” when it should be “The Economist”. 
> 2. An independent issue: After I copied the text below to the Capture -> passage box, it correctly recognised the title – although in gratuitous quotation marks that should have been removed – AND the paper, which is The Economist. However, when I press the source, it goes into the Source page’s book tap and starts search “From Open Library”. This was clearly identified as an Article so we should be at the Article tab. If I goes into the Article tab, there’s nothing identified or chosen and it appears the expected action is to paste in the link or title to search, which is the wrong behaviour. I understand we designed the tab this way so that we can search for an article from scratch. But in this scenario, Gofrado clearly has done the work already, why hasn’t this page got updated when we got here. Not to mention after pasting the link, we didn’t get the correct paper information (see point 1). I think there are two Article search mechnism built in the app by us at different stages, one from the link of news sources and one from the exerpt appending text from Apple News. They should not only agree with each other, but also hopefully be unified so that regardless where we input the information for the article, it gets recognised and updated in the library records. Sources that have already been identified should go to their corresponding page when the source row is pressed. 
> 
> Copied text: 
> ---
> “Chinese bureaucrats have spent much of this year trying to dig a moat around the country’s AI assets. First they forced Manus, a Singaporean AI company with Chinese origins, to pull out of a deal with Meta, an American tech giant. Then they told homegrown AI companies to seek permission before raising Western money and passed laws banning the export of AI technologies, including frontier models and source code. In the span of a few months Chinese authorities developed an elaborate system of controls. But much like the one built by their counterparts in America, it is leaky.”
> Excerpt From
> “China’s AI entrepreneurs are trying to leave the country”
> The Economist
> https://apple.news/A4G6mwXNcQAWw_-LVgYQwOQ
> This material may be protected by copyright.
**The lead, 1 December, 16:32:** (1) So Apple's page names the article in a way the Mac does not read: that fix was written with nobody having seen such a page. Question 94 asks whether I may open your one link, once, from this chat; until then a pasted Apple News link stays "Apple News". (2) Found in the code: the Mac takes every "Excerpt From" note for a book. Your article came back as a book whose title kept its quotation marks and whose author was the paper, so the sheet opened on Book and searched Open Library. Piece **B-108** (the Mac), in this run: a note whose link is on `apple.news` is an article, with its title without quotation marks, its paper and its link, and the sheet then opens on Article with them filled in. Piece **S-16** (the app) shows that and holds it by a check. One way of reading an article wherever it is put in (the note, a link, the search), and its place in the Library's records: a plan of its own at the next planning, after question 94.
**The lead, 1 December, 16:52:** With your yes to question 94 I opened your link once, at 16:43. Apple's page holds one link that leaves Apple, to the paper's own site with the day in its address, and the paper's name in a line of its head. Your Mac's rule of B-101-fix-1 should find that link. What fails after that nobody has seen: most likely the paper's site refuses your Mac's request for the article, and your Mac then threw away what it had found and said "Apple News". Piece **B-111** (the Mac), in this run after N-03: once the article's address is found, the paper, the day and the title come from Apple's page and from the address, whether or not the article's own page can be had. No refusal is worked round.

- [x] B-103: capture a thought, then look at its file in Obsidian: `created` and `exported` are written alike, your local time with no zone
> both without zone. But I thought by unifying them you meant adding zone to both. That would make more sense
**The lead, 1 December, 16:32:** Understood: the zone on both. Piece **B-109** (the Mac): `created` and `exported` written alike with the zone, as `2026-12-01T14:15:04+00:00`. Files already written keep the head they have.
- [x] S-09: Capture opens on the two boxes alone. Tap "Or type a passage": the thought's box goes and Paste comes. Paste: the text is in the box, yours to edit, and nothing is marked until you press "Mark words"
- [x] S-09: on the page where you mark, the source's row is directly under the passage
> 1. In the source page, “Add a book from its cover” should be “Add a book from its cover or barcode”. 
> 2. After scanning the barcode and the title is correctly identified and selected, we should directly go back to the Capture’s mark words interface rather than to the source page and needing one more click to go back. Unless the correct book was not found, in that case, going back to the source page for further search makes sense. 
**The lead, 1 December, 16:32:** Both in piece **S-16**: the words "Add a book from its cover or barcode"; and after a barcode's book is chosen you are straight back where you mark, and on the source's page only when the book was not found.
**The lead, 1 December, 16:58:** S-16 is written and in the line, after N-03 and before N-04. It holds four things: the row with no source says "Source not set" and nothing else; an article your Mac identified opens the sheet on Article, filled in; "Add a book from its cover or barcode"; a book chosen from its cover or barcode brings you straight back.
- [x] S-09: capture a thought: "Sent to …" leaves by itself after five seconds; a failure stays
> The animation is a little too sudden, I wonder if things can be smoother, in which the “Sent to …” moves out of the screen and the other two fields adjust their sizes gradually in the process. Doesn’t have to be slow, but just not this sudden.
**The lead, 1 December, 16:32:** Piece **S-17**: the line slides away in about a third of a second and the two boxes grow into its place as it goes.
- [x] S-10: type or paste a passage: "Mark words" is dim. Press it: it lights and the words can be tapped. Press it again: the text is yours to edit, and marking the same text again brings your marks back
- [x] S-10: a dot pressed while dim marks with its kind. Folded, the dots are pills as tall as the button
- [x] S-10: sentences: mark three in a row; tap the last, the mark is two; tap the middle of a long mark, it goes
> 1. The test works.

- [x] S-11 and its fix: on the cover screen, Capture's rail from the top: the cog, Thought, Passage, Captured words, and no ⋯. Tap Thought, then Passage: the chosen one is tinted on a darker ground, as a tab is
- [x] S-11 and its fix: tap "Or type a passage": Paste and the source's row are both in sight above the keyboard. Type a word: "Mark words" comes and the source's row stays
> 1. I think the “Take a photo of a page of a paper book” can not be moved next to “Paste”, become two buttons “Scan” and “Photos”. We can remove the “Paste”, “Scan”, “Phots” text and only leave them with their icons since they are common enought to be self-explantory. At the moment “Take a photo of a page of a paper book” leads to “Scan pages”, in which the top half is for book title. Since we have the source row on this page, we don’t need this part anymore. With the two new buttons, this “Scan pages” can be removed. If the user press the scan button, after the camera UI comes up, there should be two modes: scan and barcode. Give visual sign if helpful. 
> 2. An independent issue: I ran into a state where the paste button is no longer there. I’m not sure the cause of it. But if I close the app in switcher and reopen it, the paste button comes  back. However, this time, the paste button doesn’t trigger an automatic processing of the text I copied from Apple news where the appended text should have been used to identify the paper. I had to press Mark words as if this was manually input. Investigate this inconsistency.
**The lead, 1 December, 16:32:** (1) Taken as a new design of Capture's buttons. Question 96 gives my reading in three points for your yes; the piece follows your answer. (2) Not explained yet. What I can say from the brief of S-09: since 0.46.0 nothing is marked until you press "Mark words", and the "Excerpt From" note is read at the marking, so a paste alone no longer names the paper; if a paste did so earlier in the same day, that is the inconsistency to find. Why the Paste button was gone I do not know. I owe a look at the code and will write what I find here.
**The lead, 1 December, 16:52:** The look at the code, with your picture of 15:32 (IMG_7653).
- **The Paste button.** The app asks for it whenever the passage's box is awake and empty, and it did so here. The button is the system's own (that is what lets you paste without the "Allow Paste" question), and in your picture its row has no height at all: the system gave no button. Others report the same on Apple's developer forums ([one](https://developer.apple.com/forums/thread/756627), [two](https://developer.apple.com/forums/thread/745337)): the system's paste button goes after an app has been to the background or has run a long time, and is back when the app is started afresh, which is what you saw. **Not verified:** I have not seen it fail, and the cause is Apple's, not proved from here
- **Until a piece:** touch and hold in the box and choose Paste. No need to close the app
- **The piece:** with Capture's three buttons, **S-18** (next run). The button is made anew each time the app comes to the front; where the system still gives it no size, the app's own Paste stands in its place. The system may then ask "Allow Paste" each time
- **The paste that named no paper.** There is one path in the code: a paste puts the text in the box and nothing more, whether the button was there before or not. So the two states do not differ in 0.46.0. A paste that marked and named the paper by itself was 0.45: S-09 changed it. The note under the passage is read when you press "Mark words". Whether it should be read at the paste itself is **question 97**
- [x] S-11: opened, the cog, Thought and Passage stand in Capture's bar. The ⋯ menu, "From paper" and "Characters" are gone from Capture; photographing a page is under a book's "Scanned pages" in the Library
> I would like the cog to be on its own as opposed to be grouped with Thought and Passage. The design I want to intorduce is that the cog is always in the same place across the five Tabs (Capture, Home, Library, Notes, Review). In Library and Review, the cog already looks as what I want; it’s missing in Home and Notes.
**The lead, 1 December, 16:32:** Taken: the cog in one place on all five tabs, on its own; Home and Notes gain it. Piece **S-15**, with the titles of question 89.
**The lead, 1 December, 16:52:** From your picture of 15:46 (IMG_7654): opened, a shelf's list says its name twice, in the bar ("Reading") and at the head of the list ("Reading · 8 books"). The top one goes, in **S-15**.
- [x] S-13: the fifth tab is "Review", with a stack of cards for its symbol; Notes has a page of lines
- [x] S-13: folded, the five titles are one size; four stand at the left and Capture's in the middle. Opened, Home, Notes and Review show no title under the top bar. Question 89 asks what you want
- [x] R-36: in a review, the cog's "Buttons": Left, Bottom, Right. On the cover screen try each, and answer a few cards in each
- [x] R-36: open the phone: the buttons are at the right, at the cover screen's height. Choose another place there: the cover screen keeps its own
- [x] R-36: opened, at the right: does the column clear the system's signs at the top? "Lower" moves it, for the opened phone alone
> 1. The height is fine. A small asthetic issue when the buttons are at the bottom, the gray bottom rail is asymmetical. I think it’s better to remove it or make the colour the same as the background so that we son’t see it. 
> 2. When opened, the card is visually not centered. Since there are no displayed rail in this UI, I would prefer a more symmetrical positioning of things. 
**The lead, 1 December, 16:32:** Piece **R-38**: with the buttons at the bottom, the grey strip under them takes the page's own ground; opened, the card stands in the middle of the page.
**The lead, 1 December, 16:52:** Your picture of 16:00 (IMG_7655) shows both: the strip under the buttons stops short of the right edge, and the card stands in the middle of the page less the column of the system's signs, so a little left of the screen's middle. Both are in R-38's brief as seen. It is a picture of a real card: nothing of the card is written anywhere.
- [x] R-37: begin a review: the top says "1/" and the number Anki shows as due (learning and to review) at that moment. The second number stays while the first climbs
- [x] B-100: on an answer, swipe to the left: the full entry comes in from the right, over the card and the buttons. It leaves by "Done" or by a swipe to the right. The etymology box at its top is gone
> It works as expected. I think now we should give all cards full dictionary entry. There should also be an indicator of this on the card, positioned similarly to the image sign. 
**The lead, 1 December, 16:32:** The sign on the card, beside the picture's: in piece **R-38**. "All cards": question 95 asks whether you mean shown in Gofrado from your dictionary files, with nothing written, or written into Anki.
- [x] B-100: does the entry read like the card's back? Each meaning is a row on the lit row's ground. Nobody here has seen a real entry: say what looks wrong
> Yes to an extend. The meanings are blue as the card, but the sentenses are not separated from teh meaning. The etymology is not in the purple box as in the card. There’s no Chinese but I understand because this is only the english dictionary. I think we can worry about a second language added by AI later. But add this as an idea. 
**The lead, 1 December, 16:32:** Taken: the sentences set apart from their meaning, and the etymology in the card's purple box. To style an entry nobody in the workshop may see, I need its shape: the tool of B-106 counts it, and it reaches your Mac with 0.47.0 (your line for it is under "Try later" there). A second language added by AI: in the index as an idea.
- [x] B-102 and B-105: remove a book you added in the app: it stands in "Recently Deleted" under "Books", with 30 days left. Restore puts it back on its shelf with its pages
> 1. First of all, the book didn’t go immediately and I didn’t see the Recently Deleted line until after leaving and coming back to the library tab again. Second, the book still appears on the bookshelf. I think it should be removed but its space kept blank until it’s fully deleted, then the space on the shelf can be closed. 
**The lead, 1 December, 16:32:** Two faults. Piece **B-110**: after Remove the Library is read again at once, so the book leaves its lists and "Recently Deleted" is there without leaving the tab; on the shelf its place stays, blank, until it is deleted for good, and closes then.
**The lead, 1 December, 16:58:** A correction to the line above, after reading the code. **B-110, in this run, is the first fault only:** after Remove the Library was not read again, which is why the book stayed and "Recently Deleted" was missing until you came back to the tab. The blank place is not in B-110: I cannot tell which shelf you saw the book on, and a drawn shelf and a bookcase from a photo are built differently. **Question 98** asks; the piece follows your answer, in the next run.
- [x] S-12 and S-14: mark a name and a sentence in a passage with no source and tap Capture: the question says they will be kept as a note. "Capture without a source": the line says "kept as a note", and within a minute a new note is in Obsidian with the moment of your tap: the sentence, an empty line, the name
> 1. I don’t see the new note in Obsidian. 
> 2. An independent issue: I think we should remove the text “Same as …” and “You will be asked when you capture” (in/near the source line) if the source is not set. And simply ask at the point of Capture. 
**The lead, 1 December, 16:32:** (1) By the Mac's code such a note is written to the export folder straight after the capture, and I cannot see from here why yours is not there. One look, which prints counts and no text of yours:
```
cd ~/Library/Logs && grep -E 'export: files written|read.capture: no note kept' duo-service.log | tail -n 8
```
Paste what it shows under this line. Two things to tell me with it: whether the line on the phone said "kept as a note", and whether a thought captured just after did reach Obsidian. (2) Taken: with no source set, no "Same as …" and no "You will be asked when you capture"; you are asked at Capture. In piece **S-16**.
**The lead, 1 December, 16:52:** From your message of 16:50 and its two pictures (IMG_7656, IMG_7657). **As built, and no fault:**
- A note is written only for a **name** (the purple dot) and a **sentence** (the yellow dot)
- A **word** (blue) or a **phrase** (green) is for the word bank. Without a source it goes to Captured words and waits there; the word bank refuses it until it has one, as the red line says
- In your picture of 16:47 both marks are words: the question speaks only of the word bank. With a name or a sentence in the capture it also says "Without a source, names and sentences are kept as a note with the time of this capture."
- [ ] So, to try: mark a name or a sentence with its dot, Capture, "Capture without a source". The line then says "kept as a note", and the note is in Obsidian within a minute
- Your log of 16:42 shows your Mac writing one file at 15:21, at 15:24 and at 15:26, and no failure. It cannot say which were thoughts
- If you want a word without a source kept as a note too, say so: that is a change of design, not a fix

## Try later

- [ ] W-11: with the Developer switch on and the vocabulary server stopped, a second line under "Gofrado on your Mac did not answer" names the vocabulary server
- [ ] W-11: two more of the scan station's texts still say "before keeping it"; they go to "saving" in the sweep (Z-03)
- [ ] U-04: in Xcode, a preview of the two model screens draws with no keychain prompt. Nobody here can open Xcode's canvas
- [ ] U-04: the Shortcuts action "Check Gofrado notifications" still runs with the phone locked
- [ ] B-103: thoughts exported before the update keep the head they have; only new files are written the new way
- [ ] S-09: the system's own paste button was pressed by nobody here. Does the box stay awake after it?
- [ ] S-09: with VoiceOver on, the "sent" line stays
- [ ] S-10: is the dim look dim enough? It is the text's colour inside a ring of the kind's colour
- [ ] S-10: at the largest text size Capture's row of buttons is wider than the cover screen (it was so before): a piece for later
- [ ] B-102: remove a book you added in the app, then capture a word from it: the book is back on its shelf with its pages
- [ ] B-105: "Delete now" on a removed book: the red question says only its place on the shelf goes; adding it again by its title brings its pages and records back. The question before removing a book now adds "It stays in Recently Deleted for 30 days."
- [ ] S-13: say if either new symbol should be another: each is one word to change
- [ ] R-37: the second number is the count at the start and does not fall as you answer. Say if you would rather see what is left
- [ ] R-36: opened and upright, nobody here could say whether the system gives a rail: say where the column stands. The row says "Buttons ›" and shows the choice only when opened, as "Meanings" does
- [ ] B-100: does the swipe to the right close the entry every time, or does the page's scroll take it? A card with a picture and no entry is titled "Picture"
- [ ] B-100: with VoiceOver on, the review under the entry should not be read: not verified, and the builder saw a sign against it
- [ ] S-11: Settings, "Words in a passage": "Suggest words from" holds the choice that the ⋯ menu had
- [ ] S-11: on the Mac, Capture's bar has its one Thought button. Nobody here could picture the Mac's bar
- [ ] S-12: the Notes tab does not list these notes yet: a later piece
- [ ] S-14: if you cancel the question and capture the same marks later, the note carries the first tap's time: for the sweep

## Not verified by anyone

- **What Apple's page for an Apple News link holds** (B-101). My brief asked the builder to open your example; the workshop's rules forbid a builder any page that is not documentation, and rightly. I tried from this chat at 03:57: the fetch asked for your approval, nobody answered, and I did not try again. If you want me to look, say so and I will ask once more
- **The opened phone, for the answer buttons** (R-36): the pictures use stand-ins. On its side the stand-in gives the page no rail; upright it is an iPad mini. Whether the real phone gives a rail in either, and whether the column clears the system's signs, only the phone can say
- **A real full entry in the new style** (B-100): no session may see one. The style knows two class names for certain and three by guess
- **The swipe to the right that closes the third side, and VoiceOver over it** (B-100): no list of steps can swipe, and nobody ran VoiceOver
- **The Mac's Capture bar** (S-11-fix-1): right by the code; the Mac's picture draws no bar
- **The system's own paste button** (S-09): the picture run uses a stand-in that calls the same code
- **Anything on the phone, and anything against your real Mac, Bear, Anki or Obsidian**, as always

## Your steps

Written at 08:58 and brought to the last passed tips at the close, 09:51. I tried each merge in my own copies first, with nothing pushed: each is one fast-forward from `main`.

**Three things to know before you begin:**

- **The Mac opens two pages for an Apple News link** from this release: Apple's own, then the article's, each once, under the app's own name, eight seconds at most each (B-101). For any other link it does as before
- **A removed book is now kept on the Mac for thirty days** in a new file beside the shelf, `books-removed.json`, which the nightly archive takes with the rest (B-102). The phone's half, B-105, is in this release too: "Recently Deleted" shows them
- **Nothing must be added to the env file**, and nothing new is installed

### 1. The Mac: merge, test, deploy

- [x] Merge (one fast-forward):
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git fetch origin && git merge --ff-only origin/piece/V-04 && git push origin main
  ```
- [x] Test:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && pip install -e ".[dev]" && pytest
  ```
  Expect 2,365 tests in all and none failed. The workshop's count is 2,364 passed, 1 skipped (the one wants `zstandard`). **Yours at 11:03 was 2,363 passed, 2 skipped, which is the same 2,365:** three tests skip by what is installed, one wanting `zstandard` and two wanting PyYAML (they read an exported file's head back with a real YAML reader). The workshop has PyYAML and not `zstandard`; your count fits a venv with `zstandard` and without PyYAML. To see the reasons: `cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && pytest -rs tests/test_thoughts_exported.py tests/test_anki_package.py`
- [x] Deploy:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ./deploy/install.sh
  ```
  Expect "Version 0.46.0" and its checks passing

Your notes:

### 2. The app: merge, build, onto the phone

- [x] On the MacBook, in the watcher's Terminal window: Ctrl-C
- [x] The run's pieces with the version among them (one fast-forward of 28 commits, to `piece/S-14`; changed at 10:15 from `piece/B-105`, on which S-14 is built):
  ```
  cd ~/Code/Duo && git fetch origin && git merge --ff-only origin/piece/S-14 && git push origin main
  ```
- [x] `cd ~/Code/Duo && sh Checks/version.sh` (it says 0.46.0 (4600))
- [x] `cd ~/Code/Duo && sh Checks/build.sh mac clean` (it ends with 0 errors, 0 warnings)
- [x] `cd ~/Code/Duo && sh Checks/build.sh watch` (the watcher again)
- [x] In Xcode, run Gofrado on the phone, after the deploy. The General tab shows Version 0.46.0 and Build 4600 without your typing them. **If Xcode has changed the project file by opening it, tell me before you commit it**
- [x] Tell me "merged". I then read both `main`s on GitHub, compare the MacBook's two folders with them by digest, and read the build's status. To see the app's own count of checks yourself: `cd ~/Code/Duo && sh Checks/run.sh` (the workshop's count at this tip is 4,953)
- [x] After that the run's branches on GitHub can go: the two lines are below, under what I read

Your notes:
**Merged, and read by me at 11:14** (1 December; you said "merged" at 11:13; your build for the Mac was at 10:49).

- [x] The service: `main` is 3464841 on GitHub, which is `piece/V-04`: 12 new commits, a fast-forward. The MacBook's folder holds the same files, compared by digest with no git run there: 108 source files, 141 files of tests, the deploy scripts with `pyproject.toml` and the README. Its two version lines say 0.46.0
- [x] The app: `main` is 2d25e0c on GitHub, which is `piece/S-14`: 28 new commits, a fast-forward. The MacBook's folder holds the same files: the 194 Swift files, the 430 files of `Checks`, the version file, `Info.plist`, both entitlements, and the project file and its workspace. **So Xcode has not changed the project file**
- [x] The build: "mac (clean) compiled at 2026-12-01 10:49:28: 0 errors, 0 warnings", and the product says 0.46.0 (4600)
- [x] The new history carries no private address: 28 commits in the app and 12 in the service, counted, none shown
- **Not done by me:** the app's 4,953 checks run from the MacBook's folder (my shell there has no Swift). The code in the folder is, file for file, what the workshop checked twice. To see the count yourself: `cd ~/Code/Duo && sh Checks/run.sh`
- What I cannot see: that the service now running says 0.46.0, and the app on the phone. You ticked both. Your test of the service gave 2,363 passed and 2 skipped, the same 2,365 tests as the workshop's 2,364 and 1; you have since put PyYAML into that venv

The run's branches on GitHub can go now. **Three stay:** `piece/B-104` in the app and `piece/B-106` in the service are built and not reviewed, and are the next run's first work; the probes `piece/P-05` and `piece/P-10` stay as before.

- [x] `cd ~/Code/Duo && git push origin --delete piece/B-100 piece/B-105 piece/R-36 piece/R-37 piece/S-09 piece/S-10 piece/S-11 piece/S-11-fix-1 piece/S-13 piece/S-14 piece/U-04 piece/V-04 piece/W-11`
- [x] `cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git push origin --delete piece/B-101 piece/B-101-fix-1 piece/B-102 piece/B-103 piece/S-12 piece/V-04`

Each branch named is an ancestor of `main` on GitHub: I checked each one. Deleting `piece/S-14` and `piece/V-04` does not touch B-104 or B-106, which carry their own history


### 3. On the phone

- [ ] "Must try" above. Begin with what nobody could try for you: the opened phone's answer buttons (R-36), your Apple News link (B-101), and Capture's rail and source's row on the real cover screen (S-11)
- [ ] Questions 89 and 90 are in [[Gofrado - questions for you 30 November 2026|Gofrado: questions for you (30 November 2026)]], section 15. Neither holds anything

## The workshop

Written at the close, 09:51.

- **What the run took:** 38 sessions started between 02:42 and 09:47 (20 of the builder, 18 of the reviewer); the 36 that had ended took 12.5 session hours and $91.20 at API prices by Claude Code's own count. Two were still under way at the close
- **Refused:** nothing, in any session. One fetch of mine asked for your approval and went unanswered (Apple's page, 03:57); I did not try again
- **The pace:** the builder took 8 to 41 minutes a piece, the reviewer 10 to 36; for the app's pieces the reviewer was the slower. That is why the version piece went into the line at 05:17 and the sweep was let go
- **My own slips, each said where it happened:** B-101's brief asked the builder to open a page on the web, which the rules forbid; S-11's brief turned your "on its own" into a ground of its own, which cost the cover screen's rail its fourth place; S-13's brief asked for one place for the five titles and for Capture's tap on its title, which the system does not give together; two briefs pointed at files that did not say what I wrote they said (put right before either started)
- **One thing in the workshop to put right:** B-103's builder cleared its whole scratch folder, earlier runs' files with it. Nothing of this run needed them. A line for the builder's rules is on the sweep's list
- **Waiting on a branch for the next run:** `piece/B-104` in the app, built on `piece/S-14`; `piece/B-106` in the service, built on `piece/V-04`. Both are built and have no reviewer's check. Do not delete these two with the run's branches
