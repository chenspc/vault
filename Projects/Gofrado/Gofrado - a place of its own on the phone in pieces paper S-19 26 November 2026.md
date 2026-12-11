# Gofrado: a place of its own on the phone, in pieces (paper S-19, 26 November 2026)
#gofrado/papers

*From a subagent (Opus) for the lead chat, 26 November 2026. The paper is `duo-reports/2026-11-26-papers/S-19-a-place-of-its-own-on-the-phone-in-pieces.md`. **Checked by the lead, 26 Nov 01:27, lightly:** `MyApp.swift` does build `ContentView()` at its root, so the choice of mode can sit above it and leave `ContentView` untouched, as the paper says. To note: the export needs two keys in `Info.plist`, which are yours to set, not the chats'. Not checked: the five protocols against every caller, and anything about iOS that the paper itself marks as unverified.*

This turns step 1 of the S-12 paper, the iPhone's own space that you said yes to, into six pieces that can be built one a sitting. It is a design only: nothing was built. The app's code was read between 00:54 and 01:06 tonight, while the builder was working in it.

## Questions first

**The lead, 1 December, 11:45:** you answered all five "As suggested" in the chat at 11:44, and opened run 14 to build the space: [[Gofrado - run 14 the plan 1 December 2026|Gofrado: run 14, the plan (1 December 2026)]]. Any of the five can still be changed before its piece is built.

**1. While the iPhone keeps things on its own, should it still do the Mac mode's two quiet background jobs: sending thoughts that were already waiting for the Mac, and the notices check-in your 07:55 and 17:55 automations run?**
> Suggestion: yes. They belong to your real day, nothing from the iPhone's space goes with them, and if you left the switch on by mistake your notices would otherwise stop.

Your answer:

**2. On which devices should the choice be offered?**
> Suggestion: iPhone and iPad, not the Mac app. The Mac app sits beside your real data, and the way back through iOS's own Settings app (below) does not exist on the Mac.

Your answer:

**3. What should it be called?**
> Suggestion: the Settings line as agreed ("On my Mac | On this iPhone (try-out)"), but "On this iPhone" everywhere else, and `OwnSpace` in the code. "Try-out" already names the Cards try-out on the Progress tab and in the code.

Your answer:

**4. Should books be typed by hand in step 1, with no search on Open Library?**
> Suggestion: yes. A search sends the title to openlibrary.org, and the space is meant to send nothing anywhere. Reading the cover's text with the phone's camera stays, because that happens on the phone.

Your answer:

**5. Should the Exercise ring's minutes go into the export, in a file of their own?**
> Suggestion: yes, as `exercise.csv`, with a line in the read-me saying they are health information and that you choose where the export is saved. They are part of "everything", and a separate file lets you leave them out when you share the rest.

Your answer:

## The short of it

- **The gate leaves today's start-up code as it is.** Today the app shows only Settings until a Mac is entered (`ContentView`). That file is not changed at all. The choice is made one level up, in `MyApp.swift`, between today's `ContentView` and a new root for the iPhone's space. The proof that your usual mode is unchanged: the file's checksum (a fingerprint of its bytes) stays the same, the rule that makes the choice is checked on Linux, and the pictures of the usual mode, with the list of requests they make, are the same before and after. The one visible change is the new section in Settings, which is the switch itself
- **Three ways back.** The switch in Gofrado's Settings. A guard: if the iPhone's space fails to open twice in a row, the app opens on your Mac by itself and says why. And a toggle, "Open with my Mac next time", in iOS's own Settings app, which works even if Gofrado itself cannot start
- **No route to the Mac from the space.** The iPhone's space gets its own copy of the app's central model, built with no Mac address and no token, so no page in it can reach your Mac, and it reads none of your Mac mode's saved data
- **Five small seams, in the manner of R-08's two.** A thought; a passage split into words; the queue of words; books; streaks. Each has your Mac behind it in the usual mode (a one-line forward to the call made today) and the phone's own store in the iPhone's space. They answer in the shapes the pages already draw, so no page needs redrawing
- **Plain files for now.** The store keeps one JSON file for each kind of record, written whole each time so a crash cannot leave half a file, and it is checked on Linux. If you add GRDB, only that one file is replaced, and its JSON is read once into the database. Nothing else is thrown away
- **Export from the first record.** Export arrives in piece 2 and grows with each piece: a dated folder in Files (On My iPhone › Gofrado) with a read-me, one JSON file of everything, and CSV files that should open in Numbers. Your rule is that your data does not depend on the app, and from the first thought kept there, the space holds something that exists nowhere else

## The six pieces, and what you can try with the Mac switched off

- [ ] **1. The switch and the gate.** Switch to the iPhone; the five tabs say plainly what they will hold or that they need the Mac; switch back two ways; your Mac's data is all there
- [ ] **2. The store, thoughts, Export everything.** Capture two thoughts (one by Siri); quit and reopen; export; open `thoughts.csv` in Numbers
- [ ] **3. Words with their sentences.** Paste a passage, tap three words, capture them with a typed book; the queue; `words.csv`
- [ ] **4. Books.** Add two by hand; pages, stars, Reading, Finished; `books.csv`
- [ ] **5. Reading and three streaks.** Log pages: Reading and Word collection at 1; the ring's minutes under Exercise; the word of the day from your own captures, without its meaning
- [ ] **6. The finish.** "What this iPhone holds"; Start afresh (the old space is set aside, not erased); a passage shared from Safari lands in the space; the full set of pictures

## What the space never does

It never reads or writes your Mac's data, Bear, Anki or the knowledge base. It never sends anything anywhere: no Claude, no web search and no iCloud in step 1. It never shows things kept in your Mac mode, such as Visuals or page photographs. And it never sits beside your real data without saying which is which: an orange line on every tab, a "What this iPhone holds" line, and nothing ever moving between the two in step 1.

## Not verified

- Whether a Settings bundle placed in the project's folder is added to the app by itself or needs you to add it in Xcode
- That the two `Info.plist` keys show the export folder in Files on iOS 27
- That Numbers opens the CSV as written. All three are to be seen on the phone in pieces 1 and 2
