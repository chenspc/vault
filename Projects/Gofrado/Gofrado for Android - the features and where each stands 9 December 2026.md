# Gofrado for Android: the features and where each stands (9 December 2026)
#gofrado #gofrado/start #gofrado/android

**Kept by the Android lead** (https://claude.ai/code/session_01AyWSDcn6QZYwZ1Eck4nyhP, run 24). Made on 9 December 2026 at your word of 02:29, after the iPhone's [[Gofrado - the features and where each stands 6 December 2026|Gofrado: the features and where each stands (6 December 2026)]]. Every note: [[Gofrado - all the notes|Gofrado: all the notes]]. What is open on your side: [[Gofrado - waiting for you|Gofrado: waiting for you]].

==Last brought up to date: 9 December 2026, 09:46== (`android` main at 09:45, the app's version still 0.1.0: 77 pieces merged overnight, nearly all **not yet on a screen**, because the screens and tabs that would show them wait for the held chain; the rooms run v6.4)

## How to read it

| Word | What it means here |
|---|---|
| **On main** | Built, checked and merged: in the app as built from `main` today. "Not yet on a screen" when the logic is merged but no screen shows it yet |
| **Waiting for your try** | Built and checked, on the held chain (A-44 to A-90): it becomes 0.2.0 once you have tried it on the Pixel and said merge |
| **Checked, to merge** | Built, its check passed, not on the chain, not yet merged |
| **Built, check to come** | Built; its check by a second session not yet done |
| **Queued** | Brief written and in the queue |
| **Spec only** | What the iPhone does is written for Android; no brief yet |
| **Waiting for your answer** | A question of yours decides it |
| **Not started** / **Withdrawn** | No spec or brief / never to merge |

**Where it comes from.** The app's code on `main` (which screens exist and which the tabs show), the piece branches with their reports and checks, `lead/orders.md` and the specs; a helper drafted it and I checked the doubtful rows. I tried nothing on a phone. ==On `main` today the app has three tabs (Capture, Library, Notes)==, Export and Read in at the foot of Capture, and no internet, camera or other permission.

## Capture
| Feature | Where it stands | Pieces |
|---|---|---|
| Type a thought, Capture, the list newest first, its time as the phone shows time, search | **On main** | A-01, A-02, A-03, A-07, A-08, A-17, A-303 |
| A passage: type it, Mark words, tap words, sentences, Source, Capture n words, Clear | **On main**, not yet on a screen | A-24-fix-1, A-25-fix-1, A-32, A-40, A-41-fix-1, A-64 |
| The passage on the Capture tab (a Thought / Passage switch) | **Waiting for your try** | A-67, A-93 |
| Paste button, and a passage shared in from another app | **Waiting for your try** | A-78, A-79 |
| Captured words page: ticks, Remove, source line | **On main**, not yet on a screen (shown with A-67) | A-41-fix-1, A-64 |
| Make a card / Make cards for all explained words | **Waiting for your try** | A-46 |
| The orange strip at the top of each tab | **On main**, not yet on a screen | A-312 |
| The page shown when the phone's store cannot open | **On main**, not yet on a screen | A-316 |

## Home and the day
| Feature | Where it stands | Pieces |
|---|---|---|
| The five-tab bar: Capture, Home, Library, Notes, Review | **Waiting for your try** | A-65 |
| Streaks card: reading, words and review streaks, the year map (a day turns at 06:00) | **On main**, not yet on a screen | A-38, A-39, A-48, A-51, A-60, A-62 |
| Word of the day card | **On main**, not yet on a screen | A-26, A-50, A-60, A-62 |
| Home and Review counted again when the day turns or the app comes back (tests) | **Waiting for your try** | A-95 |

## Library and reading, with Open Library
| Feature | Where it stands | Pieces |
|---|---|---|
| Library tab: Reading, Finished, All books, stars; Add a book by hand | **On main** | A-12-fix-3, A-15-rebase, A-35, A-35-fix-1 |
| A book's page: state, day finished, stars, its words, Remove; pages read today | **On main** | A-23-fix-1, A-36, A-55, A-72 |
| A state tap that changes nothing keeps "Not saved." | **Waiting for your try** | A-80, A-304 |
| Book search | **Withdrawn** (the iPhone has none) | A-14 |
| "Find books in Open Library" switch in Settings | **On main**, not yet on a screen | A-305 |
| Look a book up in Open Library from Add a book | **On main** (A-306, A-307), not yet on a screen; its section A-313 checked, tests to add; its internet door needs the held chain | A-306, A-307, A-313 |

## Review: streaks and cards
| Feature | Where it stands | Pieces |
|---|---|---|
| Streak cards and Totals on the Review tab | **On main**, not yet on a screen | A-61-fix-1, A-63, A-74 |
| The card schedule: FSRS-6, learning steps, 30 new a day, the day's queues | **On main** | A-28-fix-1, A-31-fix-1, A-42-fix-1, A-52 |
| Cards box with Begin, and Answered today | **Waiting for your try** | A-44, A-45, A-66, A-66-fix-1, A-92 |
| The sitting: two faces, the turn, Again / Hard / Good / Easy, undo, last page | **Waiting for your try** | A-68, A-69, A-70, A-91 |
| The sitting's cog (where the buttons sit, and the rest of its menu) | **On main**, not yet on a screen | A-310 |
| Clear and Send, where the answer buttons sit, the edge light | **On main**, not yet on a screen | A-315 |
| Sitting notices: Back again, Finding the next cards, the no-key hint (naming “AI on this phone”) | **On main**, not yet on a screen | A-317, A-317-fix-1 |
| Word of the day by written time; when the next card is due (tests) | **On main** | A-234 |
| Exercise streak from Health | **Not started** (stream not opened) | |

## Notes
| Feature | Where it stands | Pieces |
|---|---|---|
| Thoughts under their days, with times; one search (thoughts only until Words comes) | **On main** | A-10-fix-1, A-37-rebase, A-76 |
| Words: captured words by book | **On main**, not yet on a screen | A-308, A-308-fix-1 |
| Share as Markdown | **On main**, not yet on a screen | A-200, A-314 |

## Settings and between devices (export, read-in, info)
| Feature | Where it stands | Pieces |
|---|---|---|
| The Settings page from a cog on every tab, with the cards' day hour | **Waiting for your try** | A-44, A-77 |
| Export everything, Look inside an export, Read in an export of every kind (at the foot of Capture) | **On main** | A-04, A-06, A-09, A-11-fix-1, A-13-fix-1, A-16-rebase, A-18-rebase, A-30, A-32, A-43, A-49, A-75 |
| "Everything on this phone" section in Settings | **On main**, not yet on a screen | A-300 |
| "Reading in…" inside the sheet while it reads | **On main**, not yet on a screen | A-233 |
| This phone's first day, and reading in the space's info | **On main** | A-309, A-309-fix-1 |
| Every kind of record in the change log from the first start, as the iPhone seeds it | **On main** | A-302, A-302-fix-1, A-302-fix-2 |
| What this phone holds | **On main**, not yet on a screen | A-311 |
| Start afresh; Remind me to read | **Waiting for your answer** (294, in your list) | |
| The shared folder and Dropbox | **Not started** (stream not opened) | |

## Your own AI key and its cost
| Feature | Where it stands | Pieces |
|---|---|---|
| Key pasted and sealed on the phone; Test the key; the switch; "Before Claude is asked" | **Waiting for your try** | A-83, A-85 |
| Explain on a captured word: meaning, Chinese, note, phrase, kept | **Waiting for your try** | A-82, A-86 |
| Claude, ChatGPT and Gemini, with the provider picker | **Waiting for your try** | A-84, A-84-fix-1, A-87, A-88, A-88-fix-1 |
| Explain on a word tapped in a passage (not yet captured) | **Not started**: in the spec, no brief yet | |
| Each call's record, price, monthly limit, month's total | **On main**, not yet in use (wired after the chain) | A-240, A-240-fix-1 |
| Prices of ChatGPT and Gemini (your answer 281); their words on the cost page (yours to reword) | **On main**, not yet in use | A-242, A-242-fix-1, A-352 |
| The page "What Claude cost this month", and its row in Settings | **On main**, not yet on a screen | A-241, A-328 |
| The cost wired into each call, and its row in Settings | **Not started** (after the chain merges) | |

## On my Mac
| Feature | Where it stands | Pieces |
|---|---|---|
| The Mac's address cleaned; whether the Mac is in reach | **On main** | A-230 (inside A-232-fix-1) |
| Pairing code kept sealed; Test connection | **Waiting for your try** (stands on the held chain) | A-231 |
| Settings section with Test connection; "Your Mac is out of reach." with Try again | **Built, check to come**; then waits for the chain | A-235, A-237 |
| A thought sent to the Mac, and its screen: chips, outcome card, waiting list | **On main**, not yet on a screen | A-232-fix-1, A-236, A-331, A-346 |
| The first page, and choosing On my Mac or On this phone | **On main**, not yet on a screen | A-238 |
| Captured words, Home, Library, Notes, Review and Settings through the Mac | **Spec only** | |

## The camera
| Feature | Where it stands | Pieces |
|---|---|---|
| Camera permission rules, barcode filter (978/979), text layout; the camera's flows without a reader | **On main**, not yet on a screen | A-318, A-319, A-320, A-321, A-336 |
| Scan the barcode (ZXing, the app's own preview, camera permission) | **Not started** (after the chain merges) | |
| Side-by-side try of ML Kit and Tesseract on your Pixel | **Not started** (a later brief) | |
| Scan the cover; Scan a page; Read a screenshot or photo | **Spec only** (after that try) | |

## The app's version
| Feature | Where it stands | Pieces |
|---|---|---|
| Version read from one file (0.1.0) | **On main** | A-89 |
| Version line at the foot of Settings | **Waiting for your try** | A-90 |
| Never to merge | **Withdrawn** | A-81, A-81-rebase, A-205, A-210, A-211, A-212, A-213, A-214, A-220, A-301 |

## Overnight, 9 December (02:57 to 09:45): 77 pieces merged
Each was aligned by me and passed its check with 0 failed; nearly all wait for the screens of the held chain. By area:
- [x] **Capture:** the passage's footer and notices, its Source sheet, the Thought flow, outside passages and articles arriving (A-333-fix-1, A-340, A-349-fix-1, A-351)
- [x] **Library:** Add a book's form, Day finished, the book row's spine colour and stars, Open Library's box trigger (A-334, A-339, A-345-fix-1, A-348-fix-1)
- [x] **Review:** the sitting's top bar and banners, gestures, refill, tab refresh (A-338, A-343, A-347, A-353)
- [x] **Notes:** segment toggle and search (A-344)
- [x] **Settings and export:** the space's Settings navigation, the export's read-me and folder names, the top bar's cog (A-329, A-337, A-354)
- [x] **On my Mac:** the hubs, waiting words, passage marking and sending, the Mac's problem rows (A-325, A-326, A-327, A-330, A-335, A-342, A-350)
- [x] **AI cost:** the settlement of each call, kept explanations shown (A-332, A-341, A-352)
- [x] **Tests across whole streams:** A-355 to A-364

## What I am not sure of
- [ ] Explain on a word tapped in a passage (not yet captured): in the spec, but the briefs so far cover only captured words.
- [ ] The held chain: whether A-84-fix-1 and the screens above it (A-85 to A-90) merge together or in two steps is for you, after your try.
- [ ] Early pieces (A-03, A-10, A-15 to A-18) reached `main` inside combined branches; they are counted as on main from `main`'s code and tests, not from their own branches.