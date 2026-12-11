# Gofrado: the interface, a first review and a way of working (28 November 2026)
#gofrado/interface

**The chat that reads this note is the lead's: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw**

From the lead, 28 November 2026, 18:51, at your word (18:47): "study from the best designs and design principles of iOS/iPadOS/macOS UI, and think hard how we can improve Gofrado's UI ... in a proven workflow of design." The index of the evening is [[Gofrado - where to start at 23 -00 28 November 2026|Gofrado: where to start at 23:00 (28 November 2026)]]. Seven notes of the same date go with this one, each from a helper and checked by me: [[Gofrado - the interface screen by screen 28 November 2026|Gofrado: the interface, screen by screen (28 November 2026)]], [[Gofrado - the words on screen 28 November 2026|Gofrado: the words on screen (28 November 2026)]], [[Gofrado - where the screens are crowded with text 28 November 2026|Gofrado: where the screens are crowded with text (28 November 2026)]], [[Gofrado - the User Manual a first draft 28 November 2026|Gofrado: the User Manual, a first draft (28 November 2026)]], [[Gofrado - tutorials in the app and online a plan 28 November 2026|Gofrado: tutorials in the app and online, a plan (28 November 2026)]], [[Gofrado - tools for design work with an LLM 28 November 2026|Gofrado: tools for design work with an LLM (28 November 2026)]] and [[Gofrado - a website and a community plans to choose from 28 November 2026|Gofrado: a website and a community, plans to choose from (28 November 2026)]].

## After the helpers' notes: what I would do first (the lead, 28 November, 20:11)

Seven helpers read the app for you this evening and I have checked each note. Put together, they say three things, and they agree with each other.

- **The words.** One thing has up to five names (an image is a photograph, a picture, a photo or a scan), and many of the names are mine, from the briefs: "kept", "sitting", "notices", "said". Where iOS or Anki already has a word, a newcomer knows that word: notification, review, photo, save. Where the app names a thing of its own, its word should stay: shelf, bookcase, capture
- **The text on the pages.** Settings can show 673 words, 3 minutes 20 seconds of reading. 73 of 181 error texts give no next step. Most of the long texts explain how the app works inside. They are the manual's first draft, and it now exists
- **The system's places.** 49 toolbar buttons are words only, seven screens draw a foot bar of their own, and the sitting has a top bar of its own. On the Duo these are what keep the system from placing controls at the side

**An order of work, each step small:**

- [ ] **1. Three decisions of yours** (ten minutes): who the reader is (question 4 below); the handful of words that ripple most (photo, notification, saved, review, and "senses" or "meanings": questions 1 to 4 of the words note); the model screen (question 1 below)
- [ ] **2. Rails, with nothing to see** (three workshop pieces): the word list as a check that fails on a retired word; Apple's accessibility audit run over every screen by a UI test (P-10 showed tonight that such tests work on the Studio); previews for the model screen. The app has no previews at all, and most design tools start from them
- [ ] **3. A first round you can see, in one release:** the changes that are mechanical and can be counted down to zero. From the audit's list of 15: the sitting one tap from Today (1), Cancel and Done with symbols (2), one colour for a problem (5), no text under 11 points (6), the ellipsis kept for overflow (8), labels on the last symbol-only buttons (13), every empty page and error with a next step (14)
- [ ] **4. The text round:** Settings, the notices' settings and the start of a sitting, each cut to one line a row. The rest goes to the manual and to tips at first use
- [ ] **5. The structure round, one screen a release, each tried by you:** the foot bars as system toolbars (3), the sitting's top bar (7), the answer buttons placed by the system as a trial (9), the opened Read tab in a system container (10)

**What I would leave alone:** Figma (no designer, and Apple has no Duo template for it), and any redesign from an empty page. The app's shape is sound. The work is to make it say less and use the system's places.

**Where to read, in this order:** [[Gofrado - the interface screen by screen 28 November 2026|Gofrado: the interface, screen by screen (28 November 2026)]] (its first section is the 15 changes); [[Gofrado - the words on screen 28 November 2026|Gofrado: the words on screen (28 November 2026)]] (the word list and its 12 questions); [[Gofrado - where the screens are crowded with text 28 November 2026|Gofrado: where the screens are crowded with text (28 November 2026)]] (Settings first). The manual, the tutorials, the tools and the website can wait for a quieter day.

## What this rests on

- [x] **Read today, Apple's own pages:** "Designing for iPhone Duo" (new on 9 September 2026), "Writing", "Onboarding", "Offering help", and TipKit's page. Links at the foot
- [x] **Counted today, in the app's code** (the branch of B-72): every piece of text a person can see
- [x] **Looked at:** the pictures of every screen from the last whole run (101 pictures), at the size of a contact sheet. I can see how full a screen is and how it is built. I cannot read small print at that size
- [ ] **Not judged, because I cannot:** how anything feels in the hand, how it moves, how it looks on your phone. Every proposal here ends in a picture and then in your thumb

## Where Gofrado stands

It has grown one feature at a time, and each feature brought its own controls and its own explanation. That was the right way to find out what works. It leaves three marks:

- **The app explains itself at length, on the page.** 351 blocks of explanation longer than a line: about 8,000 words, a short manual's worth, most of it in small grey type under a group of rows. Settings alone takes about two and a half minutes to read
- **Controls stand where each piece put them.** The answer buttons are placed by a number measured from a picture (160, then 184). Sheets carry "Cancel" and "Done" as words in a bar across the top. Several menus share one symbol
- **Many colours mean something at once.** On a card: four button colours, the sense's blue, the sentence's yellow, a pink box, orange warnings, and the lights

What is already good, and should be kept: plain words with no jargon of the trade; system components nearly everywhere; one layout folded and one opened, with the Library showing a second level when open; pictures of every screen that a change can be checked against.

## What Apple's guidance says that bears on us

| Apple says | Gofrado today | What I would try |
|---|---|---|
| On the Duo the system puts toolbars and tab bars at the side, and an app should leave them where the system puts them. A button that is only words is kept in a horizontal bar, so such buttons should be few, and each item should have a title and a symbol | Sheets have "Cancel" and "Done" as words across the top, so a sheet's heading must be short enough to fit between them | Cancel and Done as system items with a symbol and a title, so that the system can stand them at the side and the top bar is free |
| The camera's corner is a reserved region, and the system keeps controls at the side clear of it by itself | The four answer buttons stand in the rail at a measured number, which the simulator and your phone disagreed about by 16 points | A trial: the four answers as system toolbar items, placed by the system. Their size and colour would then be the system's, so it may not suit. Worth one picture and one sitting |
| "Reserve the ellipsis symbol for overflow, and give other menus a distinct symbol" | The Read page's Options and a shelf's own sheet both use the ellipsis | Each its own symbol |
| Use containers that know the fold (split views, the new arrangement views, reserved regions), and set no fixed widths | The opened page is divided by our own measures, with a setting to explain the two ways of dividing it | One page moved to the system's container on a branch, and the pictures compared |
| The same things can be done on both displays, and the opened one shows one more level of hierarchy, as Mail does | The Library does this since B-56. Not checked tab by tab | A table: each tab, folded and opened, what is missing in either |
| Writing: keep a list of common terms; fewer words; a setting's line says what it does when on; buttons are verbs; link to a setting instead of describing where it is; an empty page says what to do next; an error says how to put it right | See the note on the words | See the note on the words |
| Onboarding: "consider providing a collection of context-specific tips instead of a single onboarding flow" | No tips. The explanations are on the page for good | Tips at first use, and a manual to hold the rest. See the notes on the tutorials and the manual |

## What I see across the screens

- **Small grey text under nearly every group.** The start of a sitting has about six paragraphs before "Begin". The book's page, the notices' settings and Settings itself are the same
- **The Today page is the fullest:** the date, the weather, the markets, the timetable and its blocks, each in small type
- **Problems are said in small orange type.** Orange on white at that size may be hard to read. I have not measured it
- **Titles differ from page to page** in size and form ("Capture" large, "Progress" small, "Done" as a page's title)
- **The cards page** is the most finished, and the one with the most colours at once. R-19's sheet of whole schemes is the first step there

## A way of working for the clean-up

This is the usual order in design work: know what is there, agree the rules, set the vocabulary, then change one screen at a time against the rules and look at each result.

- [x] **1. An inventory.** Every text (done today) and every screen (101 pictures, kept current by the picture runs)
- [ ] **2. The rules on one page**, agreed by you, kept in the repository, cited by every brief. A draft is below
- [ ] **3. A word list:** each thing has one name. A draft is in the note on the words
- [ ] **4. One place in the code for sizes, spacing and colours**, each colour with its one meaning. R-19's scheme is the start of it
- [ ] **5. Each screen read against the rules**, as a table: screen, rule, how serious (1 to 3). I can make it from the pictures once they can be read at full size
- [ ] **6. One screen cleaned from end to end as the model**, with pictures before and after, and tried by you. Then the rest, a few screens a run
- [ ] **7. Every change checked by pictures.** B-80 makes "looks as it did" a check, and P-10 may let a picture show a tap or a swipe
- [ ] **8. Your sitting with each release**, as now

## The rules, a draft

1. **One screen, one purpose.** The first thing seen is the thing to do there
2. **An explanation is not furniture.** A label says what. One line may say why. The rest lives in Help
3. **System controls in the system's places:** at the side on the Duo, each with a symbol and a title
4. **A search field at the top, its matches above the keyboard** (your rule of today)
5. **Each colour means one thing**, everywhere
6. **Text follows the phone's text size.** Nothing is set smaller than a footnote
7. **No gesture that competes with scrolling** (already our rule)
8. **The same things can be done folded and opened.** Opened shows one more level, never a different app
9. **An empty page says what to do next. A problem says how to put it right**
10. **Only words from the word list**

## Tools people use with an LLM for design work (added at your word of 18:50)

What each is for, and how it would sit with our rules. I have read about these today; I have used none of them on Gofrado.

| Tool | What it does | For us |
|---|---|---|
| **Xcode's own agent with previews** (Apple, WWDC 2026, "Create UI prototypes using agents in Xcode") | The agent writes several versions of a screen, each with its own preview, and you click between them. Apple's advice is to ask for many, mix the ones you like, and repeat | The first-party way, and you already have Claude signed in to Xcode. It runs on the MacBook with you at it. Best for step 6: trying ten shapes of one screen in an evening. What it makes is a sketch: the workshop then builds the chosen one properly |
| **Mock-ups made here, in this chat** (Claude's design pages) | A screen drawn from a description, several options side by side, to react to before any code | No set-up at all. Good for step 6 too, when you want to compare ideas quickly. They are pictures, not the app |
| **Figma, with its MCP server** | A design file as the one source: colours, type and spacing as named values, which an agent reads and turns into SwiftUI. Apple publishes its iOS kit for Figma. Figma lists support for Xcode 27 and for Claude Code | The usual choice where a designer and a developer work apart. For one person it is a second place to keep in step with the code. I would hold it until the rules and the named values exist in the code (step 4), then ask whether a design file adds anything |
| **A preview turned into a picture from the command line** (for example `snapview`, open source) | Renders a SwiftUI preview to an image file with no Xcode window, so an agent can look at the view it just wrote | This could give the Studio's sessions a quick look at one view, much faster than a picture run. It needs previews in the code and a probe like P-05. Not verified by me |
| **Driving the simulator** (MobileBuildMCP, Apple's UI tests) | Taps, typing, pictures of a running app | P-05 and P-10, today |
| **Libraries of real apps' screens** (Apple Design Award winners; Mobbin, which is paid) | Thousands of real screens and flows to study by pattern: a search sheet, an empty state, a settings page | For step 2 and step 6: before a screen is cleaned, look at how five good apps do the same job |

My suggestion: start with the two that cost nothing to try, Xcode's agent with previews (you) and mock-ups here (me), on the screen you choose in question 1. Decide on Figma after step 4.

## Yours to decide

**Synchronised by the lead, 29 November, 00:17.** Some of these were asked again in the helpers' notes. Each now has one home, and the other places link to it. Questions 2, 3 and 4 have their home here. Question 5 has its home in the tools note.

1. **Which screen first, as the model?** My suggestion: the start of a sitting and the card's page, because you use them daily and they show every rule at once. The other candidate is Settings, which has the most text.

   Your answer: As suggested.

   **Lead's reply, 29 November, 02:12:** The start of a sitting and the card's page are the model. Three things follow: I draw a few versions of each here for you to react to; a workshop piece gives those two screens previews (U-02), so that Xcode's agent has something to start from; and the cards pieces of tonight (R-21 to R-28) are finished first, since they change these very pages.

2. **The answer buttons placed by the system: shall I have it tried?** (The audit's question 3 points here.) One picture and one sitting. If the system's buttons are too small or cannot carry the four colours, we keep ours and the number you set.

   Your answer: Yes. 

   **Lead's reply, 29 November, 02:12:** It becomes a trial piece (U-03), built after R-19 so that the two do not collide: the four answers as the system's own toolbar items, behind a switch in the cog that is off by default. One picture folded and one opened, then one review by you. Your number for the buttons stays as it is.

3. **May the long explanations leave the pages?** (The crowded-screens note's questions 1 and 2 and the tutorials note's question 7 point here.) One line stays; the rest goes to tips at first use and to the manual. Nothing would be thrown away: the text becomes the manual's first draft.

   Your answer: OK. 

   **Lead's reply, 29 November, 02:12:** Then the text round is open. Order: the start of a sitting (with the model), Settings, the notification settings. Each removed text goes into the manual's draft in the same piece, so nothing is lost. I write the one line that stays for each row and show them to you in a note before a builder touches them.

4. **Who is the reader?** (The manual's question 3 and the tutorials note's question 1 point here.) You alone, for now, or someone who has never seen the app? The words and the tips are written differently for each. My suggestion: write for the newcomer; it costs you nothing and it is the harder test.

   Your answer: As suggested, for the newcomer.

   **Lead's reply, 29 November, 02:12:** The newcomer it is. It becomes rule 0 of the rules page, and every brief that changes a word cites it.

5. **A tool to try first?** **Asked once: answer it in [[Gofrado - tools for design work with an LLM 28 November 2026|Gofrado: tools for design work with an LLM (28 November 2026)]], question 1, where the three trials are set out. Leave this one empty.** My suggestion is above: Xcode's agent with previews, and mock-ups in this chat, on the model screen.

   Your answer: As suggested. 

   **Lead's reply, 29 November, 02:12:** Taken as your answer for the tools note too, and I have written it there so that the two agree: mock-ups here by me, Xcode's agent with previews by you, both on the model screens. Figma waits.

### What follows from your five answers (the lead, 29 November, 02:12)

- [ ] **U-01** Apple's accessibility audit run over every screen by a UI test (after B-81, which brings the test project)
- [ ] **U-02** previews for the start of a sitting and the card's page
- [ ] **U-03** the trial of the answer buttons placed by the system (after R-19)
- [ ] **Mock-ups of the two model screens**, by me, in this chat: a few versions each, with made-up cards
- [ ] **The rules on one page** in the repository, with "written for the newcomer" as its first line
- [ ] **The text round**, screen by screen, each with its lines shown to you first
- [ ] The words: see [[Gofrado - the words on screen 28 November 2026|Gofrado: the words on screen (28 November 2026)]], where your twelve answers become seven pieces (W-01 to W-07)

## Sources

- Apple, Human Interface Guidelines, "Designing for iPhone Duo": https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo
- Apple, Human Interface Guidelines, "Writing": https://developer.apple.com/design/human-interface-guidelines/writing
- Apple, Human Interface Guidelines, "Onboarding": https://developer.apple.com/design/human-interface-guidelines/onboarding
- Apple, Human Interface Guidelines, "Offering help": https://developer.apple.com/design/human-interface-guidelines/offering-help
- Apple, TipKit: https://developer.apple.com/documentation/tipkit
- Apple, tech talk "Design for iPhone Duo": https://developer.apple.com/videos/play/tech-talks/111466/
- Apple, WWDC 2026, "Create UI prototypes using agents in Xcode": https://developer.apple.com/videos/play/wwdc2026/227/
- Figma, its MCP server in Xcode: https://help.figma.com/hc/en-us/articles/41061095668759
- snapview, previews rendered to pictures: https://github.com/Abdo-codes/SnapView