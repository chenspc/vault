# Gofrado: sixteen imaginary readers, and what they show (24 December 2026)
#gofrado/start

Written by the Claude lead (https://claude.ai/code/session_01AyWSDZnVPQVfNzDM6NvZyT) at your asking, 02:24 (answer 568). The whole set, each reader on half a page, is in `team`, `spec/readers/`. **They are imagined, and walked on paper:** the taps are counted from the app's step lists and code at 0.69.0, "On this iPhone", with no Mac. How often each does a thing is my judgement. Strike, add or reorder anything.

## The readers

| | Reader | Reads | Comes for | Gives up when | |
|---|---|---|---|---|---|
| Nell | Reads novels for pleasure, English her first language | Four novels a month, from the library and second-hand, all levels | To remember what she loved, and what to read next | The app shows her cards due, streaks and words she did not ask for | Core |
| Tom | Doctoral student in history | Monographs, printed sources, scans and PDFs, some in old spelling | Exact quotations with their pages, to write from later | A quotation loses its page once | Core |
| Mei | University student from Chengdu reading English to improve it | A modern novel a little too hard, and news | To know the words she meets, and still finish the book | Every page takes longer to capture than to read | Core |
| Lin | Chinese speaker learning Japanese | Light novels in vertical print, manga, web pages | To read Japanese without a dictionary beside her | The word chosen is a whole clause | Core |
| Aisha | Pupil of 14, with exams in May | Textbooks for biology, history and English literature, a teacher's hand-outs | Cards for terms and ideas, ready before the exam | She must find a sentence for every term | Core |
| Daniel | Reads English as a second language, very well, and collects rare words | Literary fiction and long journalism, two books at once | A wider vocabulary, kept for good | The same word becomes two cards | Core |
| Karim | Engineer who reads articles and non-fiction | Newsletters, long articles, one business book at a time | To use what he reads at work | It is one more place to look | Core |
| Margaret | Retired teacher of 74, reads with large text | Biography and crime, on paper, with a magnifier | To look up what she cannot recall, and to keep a list | A page is cut off, or a word is an icon only | Served |
| Ilse | Blind translator who reads by ear | E-books and web pages by VoiceOver, German and English | Words and turns of phrase, by voice | Focus is lost after one action | Served |
| Hana | Essayist who keeps linked notes | Essays, philosophy, old paper notebooks | Ideas that meet other ideas | The app writes her notes for her | Served |
| Pedro | Medical student with 12,000 cards in Anki | Lecture notes, a textbook, papers | New terms into the deck he already has | He must review in two places | Served |
| Grace | Book-club reader with a reading journal | One novel a month, with pencil, tabs and a notebook | To say something good on Thursday | The app wants her to stop using paper | Served |
| Viktor | Beginner in French, second year | Graded readers and a comic | To read a whole page without stopping | Forty words are waiting on the second day | Served |
| Ms Okafor | English teacher of a class of 12-year-olds | The class novel and its difficult words | A word list for each chapter, on paper | The list cannot leave the phone | Served |
| Omar | Grew up speaking Arabic, now learning to read it well | Newspapers and short stories, right to left, few vowels written | To read what his parents read | The letters come apart | Later |
| Priya | Keeps thoughts all day, reads little | Her own ideas, meetings, voice memos | A quick place for a thought, and an AI to sort it | She expects a notebook for everything: this is where Gofrado says no | Edge |

## Most used, so first

| | What the walk shows | For whom | What to do | Where |
|---|---|---|---|---|
| 1 | **The book is forgotten with every passage.** `OwnPassage.source` starts each new text with no source: 3 of the 9 taps of every page | 13 of 16 | One chip, "Same book: Orrick Bay", beside "No source". **Offered, never chosen by itself:** Chen's rule since November stands | N-261 |
| 2 | **No key, no meaning.** With no AI key a word cannot be understood in the app, only written down | 13, and most of them will never have a key | Wiktionary on the phone (C-91, built as a trial on 19 December, never joined) | N-267 |
| 3 | **A sentence cannot be kept.** The commonest wish of Nell, Tom, Karim and Grace | 11 | N-205 is built next after the word bank's first pieces, not after the languages | N-205 |
| 4 | **The page number is typed by hand,** though it is in the photograph | 13 | Read it from the page's edge and offer it: "Page 143?", one tap | N-263 |
| 5 | **Share from another app** | 10 | Built; waits for Chen's steps in Xcode | N-222 |

## Steps to take out

- [ ] The three taps of row 1. "Done" after a book is chosen: the choice is enough; the page is asked in the same line, not in a form
- [ ] Making a card is a step apart, for every word. With the bank (D-108) an explained word can offer it where the meaning stands
- [ ] Pages read are six taps away, in the Library. After a capture from a book, Capture knows the book: "Read to page 143?" when the day ends, from the pages captured (offered)

## What confuses

- [ ] **Two boxes, a thought and a passage.** The one-page Capture mends it, and it is a trial behind a switch: three journeys begin there
- [ ] **"Capture from reading notes"** says nothing to someone new. "Type words from a paper list"
- [ ] **"Capture" is a tab, a button and what is done to words, passages and thoughts.** Named in November; the one-page Capture has only a tick
- [ ] "Mark words" is needed after a paste, and not after a photograph

## What overwhelms

- [ ] **Nell meets cards, streaks and maps she did not ask for.** What is empty and never used is not shown: Review with no card is one quiet line, a streak begins when its thing is first done
- [ ] **Settings** has about a dozen sections for a person with no Mac. Highlighters, reading reminders and "Your things" first; Claude, Open Library and the articles under one row, "What may leave this iPhone"

## Where nobody is guided

- [ ] **One question on the first day,** with "Not now": "What do you read for?" Pleasure · To learn a language · To study · For research. It turns on nothing that sends anything; it sets the highlighters' first names, what Home shows and which hint comes first. Changed at any time in Settings
- [ ] **After the first capture,** one line, once: what can be done with it now
- [ ] **For exams:** a card of a term and its meaning with no sentence; a deck by subject; "ready by 12 May?" from the schedule. The bank has the type (`term`), and no page makes one

## Not for us

- [ ] Priya's calendar, tasks and meetings. A thought by voice in one tap, sent on to her notes: yes. A place for everything: no
- [ ] Notes written for Hana by an AI
- [ ] Making Grace give up her pencil. Her marked page photographed, with its marks kept in the picture, is enough


## The journeys


What each reader sets out to do, and what it takes. Taps are counted from the app's step lists and code at `02057644` (0.69.0), "On this iPhone", with no Mac; typing is not counted; the shutter and Save are the system's camera. A dash: it cannot be done today, or not as asked. **Wanted** is a budget, the lead's proposal.

| | Reader | Sets out to | Taps today | Wanted | Today | What stands in the way |
|---|---|---|---|---|---|---|
| J01 | Nell | Open Gofrado for the first time and keep one sentence | – | 6 | partly | The first page is one tap. Capture then shows two boxes, four buttons and two rows, and nothing says which to use first |
| J02 | Mei | A page of a novel already in the Library: two words captured, the book named | 9 | 8 | works | Scan a page, shutter, Save; two words; No source, the book, Done; Capture |
| J03 | Mei | The next page of the same book: two words more | 9 | 7 | works | The book is forgotten with every new passage, so three of the nine taps name it again |
| J04 | Mei | What does this word mean here, in Chinese, before going on | 2 | 2 | partly | Two taps with an AI key saved: the word, Explain. With no key there is no meaning at all, only one written by hand |
| J05 | Daniel | Four words of a page become cards | 6 | 2 | works | With a key: Explain each of the four, then make all the cards. With none: a meaning typed for each |
| J06 | Aisha | Twelve terms and their meanings from a chapter, no sentences | – | 14 | blocked | A card is made only from a captured word with a sentence and a meaning |
| J07 | Aisha | Ten cards on the bus | 22 | 22 | works | Review, Begin, then two taps a card |
| J08 | Tom | A quotation kept with its page | – | 4 | blocked | A sentence cannot be kept by itself today (N-205). The page is typed by hand, though the photograph shows it |
| J09 | Nell | One line she loved, from bed, one hand | – | 3 | blocked | As J08 |
| J10 | Grace | A thought about this page of this book | – | 3 | partly | A thought is two taps, but it cannot name its book |
| J11 | Tom | That sentence about the harbour, from last month | – | 3 | partly | Thoughts and words can be searched in Notes; quotations not yet |
| J12 | Hana | A book's marks and notes into Obsidian | – | 4 | partly | Thoughts go out as Markdown, one file each; a book's own page of notes does not (N-206) |
| J13 | Ms Okafor | Twelve words with their sentences, printed | – | 4 | blocked | No sheet to print on the phone alone |
| J14 | Pedro | Thirty new cards into Anki | – | 3 | blocked | Only through a Mac |
| J15 | Karim | A paragraph from Safari, with its address | – | 3 | partly | Copy, go to Gofrado, paste: the address is lost. The share sheet waits for steps in Xcode (N-222) |
| J16 | Ilse | The same, by VoiceOver | – | 6 | partly | As J15. Moving word by word in a passage is not tried by ear |
| J17 | Karim | Keep an article, and meet it again tomorrow | – | 2 | blocked | Built on Android; on the iPhone N-203 and N-204 |
| J18 | Nell | Thirty pages read tonight | 6 | 3 | works | Library, All books, the book, From, To, Save. Not reached from Capture, where she already is |
| J19 | Lin | A vertical Japanese page: three words with their readings | – | 8 | blocked | A clause is taken as one word (N-240 to N-245) |
| J20 | Margaret | A paragraph photographed and read large | 4 | 4 | partly | The passage grows with the text size; the row of tabs covers the last lines at the largest |
| J21 | Viktor | Two pages, and only the five words that matter | – | 8 | blocked | Nothing says which new words are worth it with no Mac (N-211) |
| J22 | Priya | A thought by voice, hands busy | 1 | 1 | works | Siri: "Capture a thought". And it stops there, on purpose |
| J23 | Omar | A word in Arabic with three things joined to it | – | 3 | blocked | Right to left and joined words are not built. N-240 leaves room for them |

### Where the use is

Each reader's frequency (0 to 3) times the weight of the tier (core 3, served 2, others 1). It says where a saved tap is worth most, no more than that.

| Rank | What readers do | Weight | Of 16 readers | Journeys |
|---|---|---|---|---|
| 1 | A page of paper into Gofrado | 77 | 13 | J02 works, J19 blocked, J20 partly, J21 blocked |
| 2 | The next page of the same book | 71 | 13 | J03 works |
| 3 | Understand a word now | 69 | 13 | J04 partly, J23 blocked |
| 4 | Text from a screen into Gofrado | 65 | 10 | J15 partly, J16 partly |
| 5 | Keep a sentence, with its page | 60 | 11 | J08 blocked, J09 blocked |
| 6 | Find it again | 58 | 12 | J11 partly |
| 7 | Take it out: notes, Anki, print, a citation | 56 | 10 | J12 partly, J13 blocked, J14 blocked |
| 8 | Keep a thought, tied to what is read | 54 | 10 | J10 partly, J22 works |
| 9 | A word becomes a card | 50 | 9 | J05 works |
| 10 | Review cards | 48 | 7 | J07 works |
| 11 | Pages read, and what to read next | 40 | 7 | J18 works |
| 12 | Save something to read later | 37 | 7 | J17 blocked |
| 13 | The first five minutes | 34 | 15 | J01 partly |
| 14 | A card of a term and its meaning, with no sentence | 19 | 3 | J06 blocked |
