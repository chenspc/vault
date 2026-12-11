# Gofrado: the User Manual, a first draft (28 November 2026)
#gofrado/interface
The evening's index is [[Gofrado - where to start at 23 -00 28 November 2026|Gofrado: where to start at 23:00 (28 November 2026)]]. Three of the questions below are asked once elsewhere and link there (synchronised by the lead, 29 November).

**The chat that reads this note is the lead's: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw**
From the lead's helper, 28 November 2026, 19:07, for Chen's word of 18:47 to 18:52.

**What this is.** A first draft of Gofrado's User Manual, written from the app's code as it stands today (the app in `Gofrado/`, its Views and Model, and the service on the Mac, version 0.43.0). It says what the app does now, not what it is planned to do. Button names are written as the app words them today, in **bold**. Where I could not make sure of something from the code, the text says "(to check)". The same text is in `out/manual.md` on the workshop, with the questions and the "(to check)" list at its end; here they come first.

**Who it is for.** Someone who has just installed the app, is not a programmer, and may not have English as a first language. Sentences are short on purpose.

**What it is not yet.** Gofrado today works only with a service running on Chen's own Mac, reached over a private network. A way for anyone else to set it up does not exist, so the chapter "What you need" is a stub that lists what has to be decided first.

# For Chen first

## Questions for Chen

1. **Where should the manual live: in the app, on the website, or both?** **This is the home of that question. The website note's question 4 points here.**
   Your answer:
   My suggestion: both, with one source. Keep the manual as markdown in the repository, publish it as web pages on the website, and give each screen a small **?** that opens its chapter. Inside the app, use short tips in place (Apple's TipKit) rather than whole chapters. The long grey footers on screens can then shrink to one line, with the rest moved here.

2. **How is the manual kept in step with releases?**
   Your answer:
   My suggestion: each brief names the chapters its piece changes, and the builder updates them in the same branch. A check in `Checks/` compares every bold button name in the manual with `strings.json`, and fails when one is missing. The table "feature / chapter / source file" is updated with each piece. The manual's first line says which app and service version it describes.

3. **Who is the reader of this first version: you, or a member of the public?** **Asked once: answer it in [[Gofrado - the interface a first review and a way of working 28 November 2026|Gofrado: the interface, a first review and a way of working (28 November 2026)]], question 4, and leave this one empty.**
   Your answer:
   My suggestion: write for the public now (as this draft does), and mark plainly the parts that only work with your own set-up (Today from Bear, the knowledge base, the news pieces, Anki). Those parts can become an appendix, "If you run your own Mac service".

4. **Public set-up: where does the service run?** On each person's own Mac, as now, or on a server run for everyone?
   Your answer:
   My suggestion: decide this before anything else in the set-up chapter, since it decides all the rest. If it stays on each person's Mac, the set-up needs an installer and cannot ask a reader to use Terminal.

5. **Public set-up: how does the phone reach the Mac?** Tailscale today, typed address and token.
   Your answer:
   My suggestion: if the Mac stays, pair the phone with the Mac once (a code or a QR code shown on the Mac), so that no reader ever types an address or a token.

6. **Public set-up: whose Claude account pays?** The reader's own API key, or a charge through the app?
   Your answer:
   My suggestion: until this is decided, the manual keeps saying "uses a little API credit" and points to **Claude's use**. Pricing and any resale of Claude's service are questions for an accountant and a lawyer, and for Anthropic's terms.

7. **Public set-up: what replaces your own pieces for a new reader?** The daily note in Bear, the knowledge base and its language folder, the dictionary and frequency files, the Anki decks.
   Your answer:
   My suggestion: decide which of these a new reader needs on day one. The core (read, tap, capture, the queue, the library) could work without Bear and with a dictionary the reader can have; Today and Make cards could be "advanced" with their own chapter. The dictionary's licence is a question for a lawyer.

8. **Public set-up: is a Mac needed at all?**
   Your answer:
   My suggestion: worth a short study. Much of the reading of pages already happens on the phone. A phone-only version of the core would make the set-up chapter a few lines.

9. **Notifications for other people.** Push today works only for the test, with your own key.
   Your answer:
   My suggestion: the manual keeps describing the check-in and the Shortcuts automation, as now, until push carries every notice.

10. **Privacy.** What does the manual (and a privacy notice) say goes where?
   Your answer:
   My suggestion: one short page: what stays on the phone (page photographs, unless sent), what goes to the Mac (text, captures, marks), what goes to Claude (only when a step says so), and what goes to Open Library (titles, ISBNs). The privacy notice itself is a question for a lawyer.

11. **The word list.** Which word wins in each pair listed under "Where the app uses two words for one thing"? **Asked once: the pairs are questions 1 to 5 and 8 of [[Gofrado - the words on screen 28 November 2026|Gofrado: the words on screen (28 November 2026)]]. Answer there, and leave this one empty.**
   Your answer:
   My suggestion: photograph, your Mac, kept, notices, Captured words, Remove. And give the Capture tab another name (for example "Note" or "Thought"), so that "capture" means only a word.

12. **The try-out.** Should **Try answering by senses** be in the manual, or left out until it is decided?
   Your answer:
   My suggestion: leave it in a short section, as now, marked as a try-out, and take it out when the choice is made.

13. **Names of other products.** The manual names Anki, AnkiMobile, Bear, Claude, Open Library, Tailscale, Health and a scanner maker.
   Your answer:
   My suggestion: name them plainly, never with their logos. Whether and how a public manual may name them is a question for a lawyer.

14. **Pictures in the manual.** Should chapters carry screenshots?
   Your answer:
   My suggestion: yes, taken by the picture run with made-up books, so that no real data shows, and remade with each release by the same run.

15. **Language.** Should there be a Chinese version?
   Your answer:
   My suggestion: first settle the English with the word list; a Chinese version is easier once the words are fixed.

16. **Costs in the text.** The app says a shelf costs "about 25 to 35 cents". Should the manual give figures? **Goes with question 9 of [[Gofrado - the words on screen 28 November 2026|Gofrado: the words on screen (28 November 2026)]] (how Claude's cost shows in the app). Answer that one first; this one follows from it.**
   Your answer:
   My suggestion: no figures in the manual, as they change. Say which steps use Claude and point to **Claude's use**.

## The "(to check)" spots

Each is a place where the code did not let me make sure. All are best checked on the phone in a few minutes.

- [ ] Chapter 3, step 1: that the paste button is the system's, and what it is called on screen (the code uses `PasteButton`, whose words the system sets)
- [ ] Chapter 3, step 5: the exact words the streaks card on Today shows once a word has been captured
- [ ] Chapter 5, Make cards: the exact words of the button that starts a run on the Make cards page
- [ ] Chapter 7, the line of cases: that holding a case and dragging it moves it (the code has a drag on the cases; the service README says "a long press moves any of them")
- [ ] Chapter 10, Review by senses: which of the try-out's choices (buttons' place, way of answering) the sitting that counts offers in its menu
- [ ] Chapter 13, the inbox: that a swipe on a notice marks it read or unread
- [ ] Chapter 14: the phrases Siri actually answers to, on a device
- [ ] Chapter 15, Count Exercise from the Exercise ring: whether it is on to begin with, and on which devices it shows

Not marked in the text, but worth a look when the pictures are next made:

- [ ] The Mac and iPad: I took "the same tabs" from `ContentView.swift`, which has no device condition on the tabs; I did not see the Mac app run
- [ ] **Notify this iPhone**: the code builds the last word from the device's kind; on an iPad or Mac it will say otherwise

# Part one: the manual

## 1. What Gofrado is

Gofrado is a companion for reading. It helps you keep the words you meet in books and articles, with the sentence you met each one in, and turn them into flashcards later. It runs on iPhone, iPad and Mac. On a folding iPhone it uses both the cover screen and the larger inner screen.

The app has five tabs at the foot of the screen:

| Tab | What it is for |
|---|---|
| **Capture** | Send a quick thought to your notes on your Mac |
| **Today** | The day at a glance: the timetable, the day's reading, streaks, a word of the day, cards due |
| **Read** | Two parts, chosen at the top: **Passage**, where you read and tap words, and **Library**, your books and shelves |
| **Progress** | Streaks and badges, your flashcard decks, a map of the words you know, and an estimate of your vocabulary |
| **Visuals** | Pages of charts and maps kept on your Mac, to open on the phone |

Gofrado does not work alone. Most of what it shows, and everything it keeps, lives on **your Mac**, in a small program called the **service**. The phone asks your Mac, and your Mac answers. Some jobs on your Mac ask Claude, an AI model, for help: for example, to explain a word in its sentence or to read the spines of books in a photograph. Those jobs cost a little money, paid from an account with Anthropic (the "API credit"). The app always says when a step uses Claude.

**Worth knowing**

- Photographs of pages are read on the phone itself. Only the text goes to your Mac, unless you choose to send a photograph to Claude.
- The phone keeps very little. If your Mac cannot be reached, most screens say so and wait.

## 2. What you need

**Today, Gofrado is set up for one person only, on one Mac.** There is no set-up for anyone else yet. This chapter is a stub. It lists what the app needs today, and what would have to be decided before a member of the public could use it.

### What the app needs today

- [ ] A Mac that stays on, running the Gofrado service
- [ ] A private network between the phone and the Mac, so that the phone can reach the service from anywhere (today: Tailscale)
- [ ] An address for the service and an access token, typed into the app once
- [ ] An Anthropic API key on the Mac, for the steps that use Claude
- [ ] For the full app: Bear (notes) and Anki (flashcards) on the Mac, a dictionary and a word-frequency list on the Mac, and the "knowledge base" of words already learned

### What would have to be decided for a public set-up

- [ ] Where the service runs: on each person's own Mac, or on a server run for everyone
- [ ] How the phone reaches it: a private network each person sets up, or something built in
- [ ] Whose Claude account pays: each person's own API key, or a charge through the app
- [ ] What replaces Chen's own pieces for a new person: the daily note in Bear, the knowledge base, the dictionary files, the Anki decks
- [ ] Whether a Mac is needed at all, or the iPhone can work alone for the core (reading and collecting words)
- [ ] How notifications reach a phone that is not Chen's
- [ ] What the privacy notice says: what goes to the Mac, what goes to Claude, what stays on the phone

These are among the questions at the start of this note.

### Connecting the app to your Mac (as it works today)

The first time the app opens, it shows **Connect to your Mac**.

1. In **Mac address**, type the address of the service. (Today this is the address that the command "tailscale serve status" prints on the Mac.)
2. In **Access token**, type the token from the service's settings file on the Mac. The app keeps it in the phone's keychain.
3. Tap **Test connection**.
4. Tap **Save**.

**What you should see.** After **Test connection**, a line such as "Connected to duo-service 0.43.0. Found 6 plan hubs." After **Save**, the five tabs.

**Worth knowing**

- **Test the speed**, on the same page, times the link to your Mac and says how long a picture or a photograph would take to send. It is useful when scanning feels slow.
- You can change the address and token later in **Settings**.

## 3. The first ten minutes

A short tour, so that you have done each main thing once. The examples use a made-up novel, *The Lantern Keeper* by Mara Ellison.

1. **Read a passage.** Go to **Read**. Make sure **Passage** is chosen at the top. Copy a paragraph from any e-book or web page, then tap the **Paste** button (to check: it is the system's paste button). The passage appears with some words washed in colour.
2. **Tap a word.** Tap a coloured word, such as *palimpsest*. Its dictionary entry opens in the words pane. Tap another word if you like.
3. **Capture.** Tap **Capture 2 words** (the number follows how many you tapped). The app asks **Where is this passage from?** Choose **Add a source**, then **Book**, and find or type *The Lantern Keeper*. The words are captured.
4. **See them waiting.** Tap **Captured words** (the tray at the top). Your two words are there, each with its sentence.
5. **Look at Today.** Tap **Today**. On the streaks card, **Word collection** now counts today (to check the exact words the card shows).
6. **Look at the Library.** Go back to **Read** and choose **Library**. *The Lantern Keeper* is now one of your books.

**What you should see.** Your words in **Captured words**, and a book in your Library. Nothing has gone into your flashcards yet: that is a separate, deliberate step (chapter 5).

## 4. Reading and collecting words

**What it is for.** You read a passage in the app and tap the words you want to learn. Each is kept with its sentence and where it came from.

### Put a passage in

1. Go to **Read**, and choose **Passage** at the top.
2. Do one of these:
   - Copy text from another app and tap **Paste**.
   - Type or paste into the box **Or type a passage**, then tap **Mark words**.
   - Tap **Photograph a page of a paper book** (on iPhone and iPad). See chapter 6.
3. To start again with another passage, tap **New** at the top left. (On the open folding phone it is a round button with a pencil.)

**What you should see.** A line at the top such as "212 words · 4 suggested · 30 in your knowledge base". Words that may be new to you are washed in colour. Words you already have are underlined. A faint mark shows words that may be someone's name.

### Tap and capture words

1. Tap any word. It is looked up and selected. Tap it again to unselect it.
2. The words pane shows the word: its dictionary entry, how common it is (**Frequency band 14 of 25**, for example), and whether it is already in your knowledge base.
3. For the meaning in this sentence, tap **Explain in this sentence**. Claude answers. (This uses a little API credit.)
4. When you have the words you want, tap **Capture 3 words**.
5. If the passage has no source yet, the app asks **Where is this passage from?**
   - **Is this from *The Lantern Keeper*?** then **Yes, capture**, when the app has a likely guess
   - **Add a source**, to choose a book or an article
   - **Capture without a source**, to be asked later
   - **Cancel**

**What you should see.** "They are in the queue on your Mac. Nothing has been added to your knowledge base."

### Phrases

Sometimes the word is part of a phrase, such as *set store by*.

1. Tap the word. If the dictionary knows a phrase in this sentence, the pane offers it under **Part of a phrase here**. Tap **Take the phrase**.
2. To choose a phrase yourself, tap **Make it a phrase** (or **Choose the words of a phrase myself**), then tap the word at the other end of the phrase. **Back to the one word** undoes this.

### The source of a passage

The source sheet has two kinds, **Book** and **Article**.

- **Book**: type in **Title or author**. Your own books come first, then matches **From Open Library**. A book you type that is not found is used as typed, and joins your books. You can add **Chapter or page, if you know it**.
- **Article**: paste the article's share link in **Link**. With **Title from the link** on, the title, the paper and the day are filled in by your Mac. Check them, then tap **Done**. With it off, you type **Title**, **Publication** and **Day, if you know it** yourself.
- **Remove the source** takes the source off the passage.

### Names of people

A faint word may be part of a person's name. Tap it, then **Keep Ana Ross as a character** (with the name shown). The person is kept with the book, with the sentence and page. See "Characters" in chapter 7.

### The words waiting: Captured words

Tap **Captured words** (the tray icon) at the top of **Read** or of the **Library**.

- Each capture shows its word, its sentence and its source.
- **Select** and **Unselect** choose which will go to your knowledge base.
- Swipe a capture to the left and tap **Remove** to delete it.
- Tap a capture to open **Edit capture**: change **Word or phrase**, **Sentence** or **Source**. A phrase must appear in the sentence as written.

**Worth knowing**

- The coloured words are only suggestions, chosen by how rare the word is. Change how many are suggested in the **Options** menu (the circle with three dots), under **Suggest words from**: **Band 6 and rarer (more)**, band 8, band 10, or **Band 12 and rarer (fewer)**, or **The Mac's setting**.
- The colour of the wash is chosen in **Settings**, **Highlighter** (Blue to begin with). Names of a book's characters are always mauve.
- If your Mac's dictionary is not loaded, the app says so, and suggestions are rougher.

## 5. From captured words to flashcards

**What it is for.** Captured words wait on your Mac until you look at them and **record** them in your knowledge base. Then cards can be made for them in Anki.

### Record your words

1. Open **Captured words**.
2. Tap **Record 5 words** (the number follows how many are selected).
3. The app works out what would be written. For each word it shows **Filed under**: the dictionary's headword it will be kept under. Change it where a phrase, a name or another form should be filed differently.
4. Tap the circle beside a word to leave it out for now.
5. If the app offers **Claude 3**, Claude can copy each sentence again from the photograph of its page, for sentences the phone may have misread. Tap it, then **Ask Claude**. (This uses a little API credit. The photographs are not kept on your Mac.)
6. Tap **Record**, then confirm **Record these in your knowledge base?**

**What you should see.** Each word recorded, or **Not recorded** with the reason and what to do. A recorded word stays in the list, marked "in the knowledge base".

### Make cards

1. In **Captured words**, tap **Cards**. The page **Make cards** opens.
2. It lists what is **Ready** for a card, and what was **Set aside** and why.
3. Tap **Make cards**, and confirm **Make these 4 cards now?** (to check the button's exact words on this page)
4. You can leave the page. When the run ends, a notice says so.

**What you should see.** Under **What was done**: **Made**, **Brought up to date**, **Set aside**, and **Left waiting, to be tried again**.

**Worth knowing**

- Anki must be open on your Mac. If not, the page says "Anki is not open on your Mac. Open it before making cards."
- Before the first recording of each day, the knowledge base is backed up on your Mac.
- A word the dictionary does not have is set aside: its meaning has to be written another way. **Try again** sends set-aside words once more.
- Pictures are not added to cards here. The page lists the cards Claude would give a picture, under **Pictures to add on the Mac**.

## 6. Pages of a paper book

**What it is for.** When you read on paper, Gofrado can read the pages from photographs, find the words you noted, and capture them with their sentences.

There are four ways in, from the quickest to the fullest:

| You want to | Use |
|---|---|
| Read one page in the app and tap words | **Photograph a page of a paper book** on the **Passage** page |
| Keep pages of a book, to find words on them later | **From paper**, **Photograph pages** |
| Capture the words from a note you made while reading | **From paper**, **Capture from a note of pages and words** |
| Have Claude find your noted words as you photograph each page | **Scan with Claude**, from the note's page |

### Photograph pages

1. In **Read**, tap **From paper** (the page with a frame, at the top).
2. Choose the book the pages are from. A book that is not listed can be added from the same menu.
3. Tap **Photograph pages**. Take as many photographs as you like: each of one page, or of two facing pages of an open book. You can also tap **Choose pictures from Photos**.
4. The photographs are read, then shown one after another. Swipe through them. Check each page number.
5. Untick any page you do not want to keep.
6. Tap **Keep** (it shows the number, such as **Keep 6**).

**What you should see.** "6 pages kept." The pages are listed under **Scanned pages**, each with its number and how many words it has.

**Worth knowing**

- Pages that look doubtful are marked: no page number read, a number that does not follow its neighbours, letters that look misread, or lines that look out of order. Tap **Claude** to send the doubtful photographs to Claude together. Claude says how to put the phone's reading right; it does not copy the page. **Undo Claude's reading** puts a page back as the phone read it.
- A short line at the head of a page is left out as a running head. Lines in the margin are kept apart.
- With no book chosen (**No book: only read the pages**), pages are read but not kept.
- Tap a kept page to read it and tap its words. The pencil changes its number or note. Swipe to remove a page. **Move pages to another book** fixes pages kept under the wrong book.

### Capture from a note of pages and words

While reading on paper, write a note: a page number on its own line, then the words you met on that page.

```
31
quiescent
set store by, palimpsest
45
lugubrious
```

1. In **From paper**, choose the book, then tap **Capture from a note of pages and words**.
2. Bring the note in, in one of these ways:
   - **Bear**: takes the book's own note from Bear.
   - **Handwriting**: photograph a handwritten note.
   - **Photos**: choose a photograph of a note.
   - Or type the note in the box.
3. Then choose how to find the words:
   - **Find**: looks for each word on pages already scanned.
   - **PDF**: looks for each word in the book's PDF on your Mac, with no photographs.
   - **Scan with Claude**: photograph the pages now; see below.
4. Check the words found, page by page. Each shows where it was found. Words found only by a near spelling are flagged: check them.
5. Tap **Capture 8** (the number of ticked words).

**What you should see.** The words in **Captured words**, each with its sentence and page.

**Worth knowing**

- "31 quiescent, palimpsest" on one line works too.
- A page number with no words asks for that page's suggestions.
- A word with no page number is looked for on every scanned page.
- If a page has not been photographed, the app offers **Photograph page 31**.

### Scan with Claude

Each photograph goes to Claude as you take it, with your note. Claude reads the page numbers, finds your words and copies their sentences while you turn to the next page.

1. From the note's page, tap **Scan with Claude**.
2. Choose the camera: **This phone**, **The Mac's camera** (a camera lent by your Mac, see chapter 16), or **A scan** (pages saved by a scanner into your Mac's scans folder, or a PDF or pictures from **Files…**).
3. If you underline new words in the book, turn on **New words are underlined in the book**.
4. Photograph each page or open spread the note names, in any order. With the Mac's camera, tap the shutter or press a volume button.
5. Tap **Done** to look over what was found.
6. Tick any extra underlined words you want, then **Look up 2**.
7. Tap **Capture 10**.

**Worth knowing**

- Each photograph uses a little API credit. The summary line says what the readings cost.
- A sentence that runs past the edge of a photograph is joined when you photograph the page before or after.
- A note longer than Claude can take with each photograph is refused, with a message: keep only the pages and words to look for.

### Lists to tick

Before reading, Gofrado can print a numbered list of the words your scanned pages suggest. You tick them on paper as you read.

1. In **From paper**, under **Before reading: lists to tick**, choose **Words from** (a higher band gives a shorter list).
2. Optionally turn on **Ask Claude to trim the list**: Claude drops names and words you are sure to know. It takes up to a minute.
3. Tap **Make a list from the scanned pages**.
4. Open the list and tap **Print or share the list**.
5. After reading, tap **Read the ticks from a photograph** (or tap words on the screen to tick them).
6. Tap **Capture 12 ticked words**.

**Worth knowing.** Words written on the lines at the foot of the sheet are read as well. **Use these as a note of pages and words** takes them to the note's page.

### Chapters of a book

Chapters let the app say which chapter a page is in, and group characters by chapter.

1. Open the book's page in the Library and tap **Chapters: set them from the contents page**.
2. Bring the contents in: **Photograph**, **Photos**, **PDF**, or type them under **Or type the contents**, one chapter to a line, each ending in its page ("The Night Ferry 31"), then **Read the lines typed above**.
3. If the phone's reading is poor, tap **Claude** to have Claude read the photographs together into one list.
4. Swipe to remove a chapter. **Clear** takes them all off. **Undo** takes back the last change.

**What you should see.** "14 chapters, kept." Every change is kept on your Mac as you make it.

### Photographs of pages

When you keep a page, its photograph is kept too, inside Gofrado on the device that took it. Tap the picture beside a scanned page to see it again. The photographs are not sent anywhere unless you send one to Claude. See **Photographs of pages** in Settings (chapter 15).

## 7. The library and its shelves

**What it is for.** The Library holds every book Gofrado knows: books you added, books you met while reading, and books read from photographs of your bookcases. It draws them on shelves.

Go to **Read** and choose **Library** at the top.

### The line of cases

At the top is a line of small cases: the **Reading** shelf, the **Finished** shelf, the **Articles** shelf, your own shelves, and each bookcase you photographed. Tap one to see it larger. **As a list** shows its books as a list.

- To move a case along the line, hold it, then drag it (to check).
- The button at a shelf's heading opens its colours and what can be done with it: **Add books**, **Change the name**, **Change the rule or the name**, **Remove the shelf**, **Add an article**, **Hide this shelf**. A shelf offers only the ones that fit it.
- The **+** button offers **Scan a bookcase** and **A new shelf**.

### Add a book

1. Tap **Add a book: by its cover, its barcode or its ISBN**.
2. Choose one:
   - **Scan the cover**: the front cover gives the title and author.
   - **Scan the barcode**: names the exact edition, so the page count is the edition's own.
   - **Choose a picture of the cover from Photos**.
   - Type the number in **ISBN: the number under the barcode**, then **Look up**.
   - Or type **Title** and **Author**, then **Look this title up**.
3. The app asks **Is it one of these?** with books from Open Library. Choose one, or **None of these** to keep what was read or typed.
4. Check the title and **Number of pages, if you know it**, then tap **Add**.

**Worth knowing.** Type the last numbered page as the number of pages. A publisher's count can include unnumbered pages. Only text is sent to your Mac, never the photograph of the cover.

### A book's page

Tap a book to open its page.

- **Correct the author or the length**. The title cannot be changed here yet.
- **This book**: **Reading**, **Finished** or **Neither**. A book marked as being read stands on the Reading shelf, and its place on its bookcase shows a shadow. Turn off **Off its shelf while I read it** if you read another copy.
- When finished, **Give the day** (or a year) it was finished.
- **Stars**: one to five. Tap the star already given to take them away.
- **Today's reading**: **Mark the pages on a grid** or **Mark an e-book on a bar** (chapter 11).
- **Chapters**, **Characters**, **Scanned pages**: the book's companions.
- **Words**: how many are **Waiting in the queue** and how many **Sentences in the knowledge base**.
- **Take this book off the shelf**: for a book added by mistake. Its pages, chapters and words are left as they are.

### All books

Tap **All books** for every book as a list. Search with **Title or author**. The order can be **Recently read**, **Recently added**, **Recently finished**, **A to Z**, **Stars** or **By place**, and you can show all books or only those **From reading**, **On bookcases** or **Not on a bookcase**.

### Photograph a bookcase

Claude reads the books' spines from your photographs, so that the app knows where each book stands.

1. Tap **+**, then **Scan a bookcase**.
2. Read **Before you start**. Give the bookcase a name, or keep the one suggested.
3. Tap **Photograph the whole bookcase**. Stand square to it, in good light, with the phone level. (Or tap **Count its shelves myself instead**.)
4. Wait about half a minute while Claude finds the sections and shelves. Check **Is that right?**, then **Looks right: photograph the shelves**.
5. Photograph each shelf, filling the photograph from one upright to the other. **Skip this shelf** passes one over.
6. Tap **Done**, then **See this bookcase**.

**What you should see.** Each shelf drawn with its books in their spines' colours. A spine Claude could not read is a grey block.

**Worth knowing**

- Each shelf costs about 25 to 35 cents of API credit, as the app says. The bookcase's page shows what its readings have cost so far.
- On a shelf's page: **Ask Claude to look closer** at spines not read; tap a book to **Name it from its barcode, cover or title**, or say **It is not a book**; **Put a book on it by hand**; **Photograph this shelf again**. A shelf photographed again keeps the books you named.
- A title read with doubt is marked "to check". On the book's page, tap **The title is right** or **It is another book**.
- On the bookcase's page: **Rename**, **Colours**, **Change the number of shelves**, **Take this bookcase away**. Taking it away does not touch the books' own pages and words.

### Shelves of your own

1. Tap **+**, then **A new shelf**.
2. Choose **Books I choose** (you put books on it) or **By a rule** (it fills itself).
3. For a rule, choose one: **Being read**, **Finished**, **Finished in a year**, **Read in a year**, **Stars**, **By an author**. Under **It would hold** the app shows the books it would hold.
4. Give it a **Name**, or leave it empty to name it after its rule.
5. Tap **Add**.

**Worth knowing.** A book can stand on several of your shelves. Putting it on one moves nothing on a bookcase. A shelf's name is at most 60 letters.

### The Articles shelf

Articles you add, or capture words from, stand here: one spine for each paper.

- **Add an article** from the shelf's button.
- Swipe or hold an article you added to **Change** or **Remove** it. This works only while no word has been captured from it. A removed article is kept aside on your Mac, so a slip can be put right.

### Characters

For a long book, keep the people you meet.

1. Open the book's page and tap **Characters**, or in **Passage** use **Options**, **Characters**.
2. Tap **Add a character**. Give a **Name**, other names under **Also known as, with commas between**, and where you **First met** them.
3. Under **Ties**, tie them to someone else in a word or two: "son of", "serves".
4. Write a **Note**, or tap **Ask Claude to write the note**. Claude is given only the passages you kept with this person, so the note should not give away what comes later. Read it before saving: it can be wrong.
5. Tap **Save**.

## 8. Today

**What it is for.** One page for the day: what is on now and next, the timetable, the day's reading, your streaks, a word to look at again, and the cards due.

**Worth knowing first.** Today is built from a daily note in Bear, written each morning by a task on Chen's Mac. Without that note the page says "There is no daily note for today." For anyone else this would need a decision (see the questions).

### What the page shows

- **Now** and **Next**: the block of the timetable in progress, and the next.
- Tiles that open other apps: **Weather**, **Calendar**, **Markets** (only when the day's note has a list for it) and **Anki** (opens AnkiMobile).
- **Timetable**: one row a block. Tap **Tick as done**. Tap a block for **Done**, **Skipped**, **Neither** or **Add a note**, and to open its plan in Bear.
- **Today's projects** and **Carried over from yesterday**.
- **The day's reading**: a few longer pieces from newspapers, and your books with their pages a day (below).
- The streaks card, **Word of the day**, and the **Anki** card.

### The day's reading

1. Tap a piece to open it. Its time starts.
2. After a few minutes with it (four, as set today), tap **Write its line** and write **One line on it**.
3. The piece is marked **It counts**.

**What to read** sets **What you want to read** (a few lines Claude follows when it chooses pieces), and **Books, and their pages a day**. **Choose other pieces** asks for new ones for papers whose piece you have not opened.

### Close out the day

1. Tap **Close out the day** (top right).
2. Write a paragraph on the day.
3. Add **Something for tomorrow** for each thing that carries over.
4. Tap **Save**.

**What you should see.** The **Daily review** streak counts the day. What you wrote goes into the day's note in Bear, under Reflections and Tomorrow carryover.

**Worth knowing.** A block with no tick is taken as not done. Tick or skip blocks before closing out.

### Word of the day

One word you captured recently, to look at again. Tap **Show the meaning**. If neither the dictionary nor a card has it, tap **Ask Claude what it means here**.

## 9. Capturing a thought

**What it is for.** Send a thought from the phone to your notes on your Mac, without opening the notes.

1. Go to **Capture**.
2. Type in **What's on your mind?**
3. Under **Where it goes**, tap a place: **Today's note**, **Tomorrow**, **Inbox**, **Compare words**, **Deck ideas**, or one of your plan hubs. Tap it again to leave the choice to Claude (**Claude decides**).
4. Tap **Capture**.

**What you should see.** A line such as "Captured to Day 2026-11-28." and who chose the place: **Routed by Claude** or **Sent where you chose**.

**Worth knowing**

- If your Mac cannot be reached, the thought is **Saved on this phone** and sent later. **Waiting to send** lists them; **Send now** tries again, **Discard** deletes one.
- If Claude is not available, the thought goes to the inbox.

## 10. Cards and a sitting

**What it is for.** Review your Anki flashcards from the phone, and try a new way of answering a card, sense by sense.

There are three ways to review in Gofrado today:

| Way | Where | What happens |
|---|---|---|
| **Review on this phone** | The **Anki** card on **Today** | Plain cards; you rate each Again, Hard, Good or Easy; the rating goes to Anki |
| **Review by senses** | **Progress**, **Decks**, under the Vocabulary deck | Each sense of a card answered by itself; the card's answer (the worst of its senses) goes to Anki |
| **Try answering by senses** | **Progress**, **Decks**, under the Vocabulary deck | The same, as a try-out. Nothing is sent to Anki |

### A sitting: Review by senses

1. Go to **Progress**, choose **Decks** at the top, and tap **Review by senses**.
2. The page says how many cards are due. Tap **Begin**.
3. Tap anywhere to show the answer.
4. Answer each sense: tap the left half if you missed it, the right half if you knew it. The orange button means hard.
5. When every sense is answered, tap **Send**, or **Clear** to answer the card again.
6. Tap **Done** when you stop.

**What you should see.** At the end, how many cards went to Anki, and how many are still due.

**Worth knowing**

- New cards are not in a sitting. They stay in Anki.
- A card's answer goes to Anki once the next card is answered, or when you stop. Undo reaches the card not yet sent, and no further: Anki cannot take a review back.
- If Anki is not open, or your Mac cannot be reached, your answers wait on the phone and go later.
- If Anki's own review screen is open on the Mac, go back to its deck list first.
- The order can be **As Anki** or **The weakest first**, chosen with the cog. Other choices (where the buttons stand, the way of answering) are in the menu during a sitting (to check which of the try-out's settings the sitting shares).
- To carry on in Anki on another device, sync Anki on the Mac first.

### The try-out

**Try answering by senses** shows the day's cards and lets you choose among three ways to answer: **One at a time**, **A mark for each sense**, **Only what I missed**. Your answers are kept in a file on your Mac and nothing goes to Anki. **Mark** and **Flag** stay in the try-out. Swipe right to take back the last answer.

### Decks

**Progress**, **Decks** shows each Anki deck: its cards by kind (**New**, **Learning**, **Young**, **Mature**), what is due, and **Cards answered** over the year. **Open Anki** opens AnkiMobile. Anki must be open on your Mac; pull down to read the decks again.

## 11. Streaks and goals

**What it is for.** See what you keep up day by day, and be credited for it.

### Streaks

Go to **Progress** and choose **Streaks** at the top. The streaks are:

| Streak | A day counts when |
|---|---|
| Reading | you mark a passage, capture a word, or log pages read |
| Word collection | you capture at least one word |
| Exercise | the Exercise ring closes (or, without the ring, you tick it) |
| News | two of the day's pieces are read |
| Anki review | Anki has a card answered that day |
| Daily review | you close out the day with something written |
| Your own | a block of its activity is ticked on the timetable, or a line says what you did |

Most streaks count themselves from what you did. A streak that can be ticked by hand shows **Done today**. A day already past can be credited only with a line saying what was done (**Credit this day**).

### Log what you read

1. On the streaks card on **Today**, tap **Add where you read**.
2. Choose the book.
3. Choose how:
   - **Mark the pages on a grid**: tap a first and a last page; tap a chapter to mark all of it.
   - **Mark an e-book on a bar**: drag the two ends of a stretch to where you started and stopped.
   - **Or write it in**: **Started at** and **Ended at**, as pages (120, p. 151), percentages (34%) or locations (loc 1204).
4. Tap **Save**.

**Worth knowing.** A word captured with a page also widens the day's pages of that book. Books with front matter in roman numerals can have a section of their own: **Add a section with its own numbering**.

### Your own streak

1. On **Progress**, **Streaks**, tap **Add a streak of your own**.
2. Give it a name, such as "Piano practice".
3. Choose its **Timetable activity**: a day counts when a block with these words in its name is ticked.
4. Optionally add **Parts**: each gets its own tick, and the day counts when all are ticked.
5. Tap **Save**.

A streak you no longer keep can be retired: **Retire this streak**. Its days and badges are kept, and **Bring back** at the foot of the tab restores it.

### The year and badges

Each streak has a year of squares, one a day, shaded by how much was done. **Totals** gives pages and words by week, month, year and in all. **Badges** are earned by runs and totals: for example, three days running of any streak earns the first.

### Words and Terrain

- **Words** estimates how many word families you know, with a range. **The test**, **Sit it now**, asks about words to narrow the range: for each, **I know it** or **I don't**, and sometimes **Which is it?** with four meanings.
- **Terrain** is a map of the word families, a cell each, coloured by how well your card for it is held. **Find a word** finds a cell. **Play the map through time** shows it changing.

Both read Anki on your Mac, so Anki must be open.

## 12. Visuals

**What it is for.** Pages of charts, maps and book companions kept in a folder on your Mac, to open on the phone.

1. Go to **Visuals**.
2. Tap a page to open it.
3. Hold a page, or swipe it, for **Keep on this phone** or **Remove from this phone**.

**Worth knowing.** A page kept on the phone opens even when your Mac cannot be reached. Some entries are links that open on claude.ai. "Newer on your Mac" means the phone's copy is out of date.

## 13. Notices from the Mac

**What it is for.** Your Mac tells you things: when a run of **Make cards** ends, when a backup failed, and whatever a source you add finds. Each goes to the inbox, and, if you choose, to a notification.

### The inbox

Tap the bell at the top left of **Today**. It shows the notices, newest first. **Mark all read** clears the count. Swipe a notice to mark it read or unread (to check).

### When notices are said

Open **Settings**, **Notifications** (or, in the inbox, **When notices are said**).

1. **Allow notifications** for Gofrado, if it is not allowed yet.
2. Turn on **Notify this iPhone**.
3. Tap **Send a test**.
4. Set **Digest times** (08:00 and 18:00 to begin with) and **Quiet hours** (22:30 to 07:30 to begin with).
5. For each topic, choose: **At once**, **In the digests**, **Inbox only** or **Off**.

**Worth knowing**

- A new topic starts as **Inbox only**, so nothing new can sound until you choose.
- Your Mac cannot wake the phone (only the test is pushed today). Notifications go out when the app checks in with your Mac: when it opens, and when the **Check Gofrado notices** action runs. To have a digest arrive on time, add an automation in the Shortcuts app a few minutes before each digest time, as the page describes under **Arriving on time**.
- **Take its place** appears when the app was installed again under another identifier: it moves the notifications to this install.

## 14. Using Gofrado from other apps

Gofrado offers actions to the Shortcuts app and to Siri:

| Action | What it does |
|---|---|
| **Capture a thought** | Sends a thought to your Mac, to a place you choose. Waits on the phone if your Mac cannot be reached |
| **Read a passage** | Opens text you selected, copied or shared on the Read tab, with its words marked. With a link, it is taken as an article |
| **Read a page or screenshot** | Reads the text in a photograph or a screenshot on the phone, and opens it on the Read tab. Only the text goes to your Mac |
| **Check Gofrado notices** | Asks your Mac for its notices and schedules the coming digests |

The phrases Siri listens for include "Capture a thought in Gofrado", "Read a passage in Gofrado" and "Check notices in Gofrado" (to check on a device).

## 15. Settings

Open **Settings** from the gear on **Capture**, **Library** or **Progress**, or from **Options** on the **Passage** page.

| Setting | What it does |
|---|---|
| **Mac address**, **Access token** | Where your Mac's service is, and the key to it |
| **Test connection**, **Test the speed** | Check the link to your Mac |
| **A new day starts at** | Before this hour, captures, Today and the streaks still belong to the day before. Kept on your Mac. Six in the morning to begin with |
| **Notifications** | See chapter 13 |
| **Claude's use** | What the Mac's calls to Claude have cost, by job, this month and the last. Counts and costs only |
| **Highlighter** | The colour suggested words are washed in |
| **Keep the photographs of pages you keep** | On to begin with. Keeps each page's photograph inside Gofrado on this device |
| **Add them to Photos as well** | Off to begin with. Puts a copy in your photo library. Gofrado only adds and never reads |
| **Delete the photographs kept in Gofrado** | The pages' text on your Mac is not touched |
| **Let Claude look again without asking** | Off to begin with. When on, doubtful photographs and sentences go to Claude without the extra tap |
| **Count Exercise from the Exercise ring** | Reads each day's exercise minutes and goal from Health, and tells your Mac those two numbers only (to check: whether it is on to begin with, and on which devices it shows) |
| **Follow the fold** | On the open folding phone: on, the system divides the page; off, the line between the halves is on the crease. On to begin with |
| **Show the halves' measures** | A line of figures for finding a fault in the layout. Leave it off |
| **Back up now** | Makes today's copy of what the app keeps on your Mac. A copy is also made each night |
| **Lend this Mac's camera to the phone** (Mac) / **Lend this iPad's camera** (iPad) | See chapter 16 |

## 16. On the Mac and the iPad

Gofrado also runs on a Mac and an iPad, with the same tabs.

### Lend a camera to the phone

A document camera on a stand, plugged into the Mac, can take the photographs for **Scan with Claude** on the phone.

1. On the Mac, open Gofrado and choose **Window**, **Lend this camera** (or **Settings**, **Lend this Mac's camera to the phone**).
2. Choose the camera under **Camera**. **Turn** turns the picture.
3. Leave the window open. On the phone, in **Scan with Claude**, choose **The Mac's camera**.
4. Take pictures with the phone's shutter or volume buttons, or with Command and Return on the Mac.
5. Close the window to stop lending.

**Worth knowing.** Quit the camera maker's own app while lending: two programs setting one camera fight. The camera's own hand button and foot pedal do not work with Gofrado.

### Scan station

In **From paper**, **Scan with a camera on a stand** shows a camera's picture, reads each page, and keeps it after you look at it. Command and Return takes a picture. With **Keep a page as soon as it is read** on, a page with its printed number is kept without waiting.

## 17. When something goes wrong

| What you see | What to do |
|---|---|
| "Add your Mac's address and token in Settings." | Open **Settings** and fill in both |
| "Your Mac can't be reached." | Check the Mac is on and awake, and that the private network is on on the phone. Try **Test connection** |
| "The service on your Mac isn't running." | The service on the Mac has stopped. It must be started again on the Mac |
| "The Mac rejected the token. Check it in Settings." | Type the token again |
| "The service on your Mac is older than this…" | The Mac's service needs updating to the version named |
| "Anki is not open on your Mac." | Open Anki on the Mac, then pull down or try again |
| "Anki's review screen is open" | On the Mac, go back to Anki's deck list. Your answer is kept |
| "No text was found. Try again with the page filling the frame." | Take the photograph again, closer and square to the page |
| "This device has no camera that can scan." | Use **Photos** to choose a picture instead |
| Gofrado "may not use the camera" | Allow it in the phone's Settings, Privacy & Security, Camera |
| The link is slow | **Settings**, **Test the speed**. If phone and Mac are on the same Wi-Fi, turning the private network off and on again on the phone often mends it, as the app says |
| A thought was not sent | It waits under **Waiting to send** on **Capture**. Tap **Send now** |
| Claude's answer was "withheld by the content filter" | Claude will not copy a whole page of a published book. Correct the page by hand, or ask for the page numbers only |

## 18. Glossary

| Word | Meaning in Gofrado |
|---|---|
| Your Mac, the service | The program on your Mac that keeps your data and answers the app |
| Passage | Text you read on the **Passage** page |
| Capture | To keep a word with its sentence and source; also the tab for thoughts |
| Captured words (the queue) | Words captured and waiting to be recorded |
| Knowledge base | The record, on your Mac, of every word you have recorded, with its sentences |
| Record | To put captured words into the knowledge base |
| Band | How common a word is, from 1 (commonest) to 25 (rarest) |
| Source | The book or article a passage came from |
| Sense | One meaning of a word on a card |
| Sitting | One go at reviewing cards |
| Try-out | A trial that sends nothing to Anki |
| Streak | Days in a row of something you keep up |
| Notice | Something your Mac has to tell you |
| Digest | Notices gathered and said together at set times |
| Topic | A kind of notice, with its own rule for when it is said |
| Bookcase, section, shelf | A bookcase is photographed whole; a section is a column of shelves between uprights |
| Spine | The edge of a book that shows on the shelf |
| Shelf by a rule | A shelf that fills itself, such as "Finished in 2025" |
| Plan hub | A note in Bear for one area of your plans |
| Daily note | The note in Bear that Today is built from |
| Closeout | A few lines written at the day's end |
| Page grid | Pages drawn as squares, to tap what you read |
| Front matter | Pages before the main text, often numbered i, ii, iii |
| Scan with Claude | Photographing pages while Claude finds your noted words |
| API credit | Money on the Anthropic account that pays for Claude's work |

# Part two: keeping the manual in step with the code

The table of features, chapters and source files, the list of features left out, and the list of words the app uses two ways are in `out/manual.md` on the workshop, at its end (Part two). In short:

- **Left out, and why:** Gofrado's own decks and "Terms from a note" (service and Mac commands only, no screen yet); covers facing out on the Articles shelf (a try-out); the vocabulary estimate's method and Terrain's details (too technical for now); choosing a book's PDF (needs a folder of PDFs a new reader would not have); the older Today page; the layout measures; push keys, the notices folder, backups' restore and hand-built Shortcuts (for whoever runs the Mac); features in briefs that are not in the code yet (B-73's Clear beside **Mark words**, B-75's restore of a deleted shelf).
- **Words used two ways, with the manual's choice first:** photograph / picture, photo; your Mac / the Mac, the service; kept / saved; notices / notifications, digest; Captured words / the queue; Library / All books; Reading / Being read, Reading now; Remove / Take it off, Take it away, Take it out, Discard, Delete; Capture (a word) / Capture (the tab for thoughts); scan / photograph; article / piece; paper / publication, journal; New / Clear; sitting / session, batch; Progress / Streaks; Gofrado / Duo.
## Feature / chapter / source file

Paths are under `Gofrado/` for the app and `service/src/duo_service/` for the Mac.

| Feature | Chapter | Source file |
|---|---|---|
| The five tabs; first-run screen | 1, 2 | `ContentView.swift` |
| Connect to your Mac; Test connection; Test the speed | 2, 15 | `Views/SettingsView.swift`, `Model/CameraLending.swift`; service `speed_api.py` |
| Marking a passage; Paste; Mark words; New | 3, 4 | `Views/ReadView.swift`, `Model/ReadModel.swift`; service `read_api.py`, `reading.py` |
| Suggest words from (bands) | 4 | `Views/ReadView.swift` (`bandChoices` in `Model/ReadModel.swift`) |
| Word pane: entry, band, Explain in this sentence | 4 | `Views/WordPanel.swift`; service `explain.py` |
| Phrases | 4 | `Views/WordPanel.swift`, `Model/Phrase.swift`; service `phrases.py` |
| Capture with a source; Where is this passage from? | 4 | `Views/WordPanel.swift`, `Views/SourceEditor.swift`, `Model/SourcePicking.swift`, `Model/PastedLink.swift`, `Model/LinkTitles.swift`; service `sources.py` |
| Names as characters | 4, 7 | `Views/WordPanel.swift`, `Views/CharactersView.swift`, `Model/Names.swift`; service `characters.py` |
| Captured words (the queue) | 4 | `Views/QueueView.swift`; service `captures.py` |
| Highlighter colour | 4, 15 | `Views/Highlighter.swift` |
| Record in the knowledge base | 5 | `Views/FinishView.swift`, `Model/ReviewSession.swift`; service `finish.py`, `finish_api.py` |
| Make cards | 5 | `Views/CardsView.swift`, `Model/CardsLogic.swift`; service `cards.py`, `cards_api.py` |
| Photograph pages | 6 | `Views/PageScanView.swift`, `Model/ScanBatch.swift`, `Camera/TextReading.swift`; service `pages.py`, `scans_api.py` |
| From paper; scanned pages; move pages | 6 | `Views/PaperView.swift`; service `scans.py` |
| Note of pages and words (Bear, Handwriting, Photos, Find, PDF) | 6 | `Views/BatchNoteView.swift`; service `batch.py`, `bookpdf.py`, `pdfask.py` |
| Scan with Claude | 6 | `Views/ScanAsYouGoView.swift`, `Model/ScanAsYouGo.swift`, `Model/ScanFile.swift`; service `scanread.py` |
| Lists to tick | 6 | `Views/SheetView.swift`, `Model/TickReader.swift`; service `sheets.py` |
| Chapters | 6 | `Views/ChaptersView.swift`, `Model/Companion.swift`; service `companion.py`, `companion_api.py` |
| Photographs of pages | 6, 15 | `Model/PagePhotos.swift`, `Views/PagePhotoView.swift` |
| Library front: line of cases, shelf actions | 7 | `Views/Bookcases/LibraryFront.swift`, `Model/ShelfActions.swift`, `Model/BookcasesModel.swift`; service `bookcases_api.py` |
| Add a book | 7 | `Views/BookFinder.swift`, `Model/BookSearch.swift`; service `bookinfo.py`, `books.py` |
| A book's page: marks, stars, length, take off | 7 | `Views/LibraryView.swift`, `Views/FinishedDaySheet.swift`, `Model/FinishedDay.swift`; service `library_api.py`, `stars.py`, `readingstate.py` |
| All books, orders and filters | 7 | `Views/LibraryView.swift`, `Model/LibraryOrder.swift`, `Model/EveryBook.swift`; service `allbooks.py` |
| Photograph a bookcase; a shelf's page | 7 | `Views/Bookcases/BookcaseScanView.swift`, `BookcaseView.swift`, `ShelfView.swift`, `Model/BookcaseLogic.swift`; service `bookcases.py` |
| Shelves of your own (chosen, by a rule) | 7 | `Views/Bookcases/RuleShelfForm.swift`, `ChosenShelfBooks.swift`, `Model/RuleShelves.swift`; service `ruleshelves.py` |
| Articles shelf; change or remove an article | 7 | `Views/Bookcases/ArticlesViews.swift`, `Model/ArticlesShelf.swift`, `Model/ArticleSearch.swift`; service `savedarticles.py` |
| Characters, ties, Claude's note | 7 | `Views/CharactersView.swift`; service `characters.py` |
| Today: now, tiles, timetable, lists | 8 | `Views/TodayView.swift`, `Views/DayParts.swift`, `Model/DayLogic.swift`; service `daynote.py`, `day_api.py`, `dayrecord.py` |
| The day's reading | 8 | `Views/DayReadingCard.swift`, `Model/ReadingDayLogic.swift`; service `dayreading.py`, `dayreading_api.py` |
| Close out the day | 8 | `Views/DayParts.swift` (closeout sheet); service `day_api.py` |
| Word of the day | 8 | `Views/HabitsCard.swift`, `Model/WordMeaning.swift`; service `habits_api.py`, `streaks.py` |
| Capture a thought | 9 | `Views/CaptureView.swift`, `Model/CaptureChips.swift`, `Model/AppModel.swift`; service `app.py` (the capture route), `routing.py` |
| Review on this phone | 10 | `Views/AnkiView.swift`, `Model/ReviewSession.swift`; service `finish_api.py` (Anki routes) |
| Review by senses | 10 | `Views/CardsReview/CardsSittingStart.swift`, `TryoutView.swift`, `Model/CardsSitting.swift`; service `cardssitting.py`, `cardssitting_api.py` |
| Try answering by senses | 10 | `Views/CardsReview/TryoutStart.swift`, `TryoutView.swift`, `Model/CardsTryout.swift`; service `cardstryout.py` |
| Decks | 10 | `Views/DecksPanel.swift`, `Model/DeckLogic.swift`; service `ankidecks.py` |
| Streaks, credit, badges, totals | 11 | `Views/StreaksView.swift`, `Views/HabitsCard.swift`, `Model/StreakGrid.swift`; service `streaks.py`, `activity.py`, `badges.py` |
| Log reading: page grid, e-book bar, sections | 11 | `Views/PageRangeView.swift`, `Views/EbookBarView.swift`, `Views/SectionEditor.swift`, `Model/PageMarks.swift`, `Model/EbookStretches.swift`; service `streaks.py`, `numerals.py` |
| Exercise ring | 11, 15 | `Health/ExerciseRing.swift`, `Model/RingLogic.swift` |
| Words (estimate and test) | 11 | `Views/VocabularyPanel.swift`, `Model/VocabLogic.swift`; service `vocabmodel.py`, `vocabsize.py`, `vocabtest.py` |
| Terrain | 11 | `Views/TerrainPanel.swift`, `Model/TerrainLogic.swift`; service `ankicards.py` |
| Visuals | 12 | `Views/VisualsView.swift`, `Views/VisualPage.swift`, `Model/VisualsModel.swift`, `Model/VisualStore.swift`; service `visuals.py`, `visuals_api.py` |
| Notices inbox and settings | 13 | `Views/NoticesView.swift`, `Views/NoticeSettingsView.swift`, `Model/NoticesLogic.swift`, `Notices/`; service `notices.py`, `notices_api.py`, `apns.py` |
| Shortcuts and Siri actions | 14 | `Intents/GofradoIntents.swift`, `Model/AppModel.swift` (`GofradoShortcuts`) |
| Claude's use | 15 | `Views/ClaudeUseView.swift`, `Model/ClaudeUse.swift`; service `claudeuse.py` |
| Backups | 15 | `Model/BackupLogic.swift`; service `backup.py` |
| Follow the fold | 15 | `ContentView.swift`, `Model/PaneSplit.swift` |
| Lend a camera; scan station | 16 | `Views/CameraLendingView.swift`, `Views/ScanStationView.swift`, `Camera/LiveCamera.swift`; service `camera_relay.py`, `camera_api.py` |
| Error messages | 17 | `Service/ServiceClient.swift`, and the file of each screen |

**A suggested way to keep this table true:** each brief names the chapters its piece changes, and a check compares every bold button name in the manual with `strings.json`, so that a renamed button fails the check.
