# Gofrado: without a Mac of its own, a first map (25 November 2026)
#gofrado/papers

Written by the lead, 25 November 2026, 19:17, at your asking (19:09): "discuss how we could potentially move away from needing a dedicated Mac server … consider the key road blocks and identify what sacrifices are unavoidable." Read from the service's code as it stands today and three look-ups on the web (sources at the foot). Nothing is built or changed by this note. It is an opening, not a plan.

## The short of it

- **Most of what the Mac does can move to the phone with nothing lost.** It is work, not sacrifice: the app's own data, the papers' feeds, the book look-ups, the streaks, the notices that go by the clock, the scheduling of cards
- **Three things are roadblocks**, because everything else leans on them: (1) where the data lives when there is no Mac, (2) how the app reaches Claude, (3) who schedules the cards
- **Six things cannot be had by a phone alone**, by other people's rules or by iOS's own: a live link to Anki; Bear read or written in silence; the Oxford dictionary; work done punctually while the phone sleeps; the CZUR and a lent camera; one live knowledge base shared with your Claude sessions on the Mac
- **None of the six need be lost by you.** They are lost by someone who has no Mac. If the Mac changes from the server the app cannot live without into a helper that adds things, you keep them and a tester without a Mac gets the rest. That is the shape I would aim for

## What the Mac does today, and where each job could go

The service is 85 modules, about 30,500 lines of Python. Counted by what each needs outside itself: 15 modules ask Claude, 6 work with Bear, 4 go through your vocabulary server (to the knowledge base and to Anki), 2 more ask Anki directly and only read, 1 sends through Apple's push.

| The job | How it is done today | Without a Mac | What is lost |
|---|---|---|---|
| **The app's own data**: captures waiting, reading records, the days of each streak, the bookcases, notices, the try-out's file | Files in one folder on the Mac, packed each night into a backup. The phone holds almost nothing | A store on the phone, shared among your devices through iCloud, and written out as plain files (your rule: data independent of the app) | Nothing. Gained: it works anywhere, with no Tailscale |
| **Claude**: a word explained in its sentence, a capture routed, cards made, the day's pieces picked, the companion, a PDF asked, a scan read, visuals | One door, `claude.py`; the key is in a file on the Mac and never leaves it | The phone calls Claude itself with a key in its Keychain; or Apple's own model for the jobs it does well enough (paper S-11); or, for a sold app, a small relay in the cloud | For you, nothing. For a buyer: the bother of a key of their own, or a server of ours in the cloud (see "Two meanings") |
| **The knowledge base**: Record, Make cards, the vocabulary estimate, word families | A SQLite file in the language folder, written only through your vocabulary server | The app's own store in the new shape (the redesign you have asked for), run beside the established one until they agree | One live database shared by the app and by your Claude sessions on the Mac (reading-note, vocab-scan, compare-words). They would work from an export instead |
| **Anki**: what is due, the review streak by Anki's own count, the decks as numbers, cards made straight into Anki, and from the next run the sitting that counts | Anki open on the Mac with AnkiConnect, mostly through your vocabulary server | Gofrado keeps and schedules its own cards (stage 2 of the spaced-repetition plan); cards go to and from Anki as deck files | **Any live link to Anki.** See the first sacrifice below |
| **Bear**: today's note read and written back, a note for each book, "Words from News" | Bear's own command-line tool, which exists only on the Mac | The app keeps the day and its notes itself and hands text to Bear when you tap | Bear read or written in silence |
| **The dictionary and the frequency bands**: look-up, headwords, guessing the words you may not know | The Oxford bundle and the BNC/COCA table in the language folder | An open dictionary and open frequency lists inside the app; glosses from a model | The Oxford entries. A matter of licence, not of engineering |
| **The papers' feeds, Open Library, a link's title** | Fetched by the Mac | Fetched by the phone. B-29, in tonight's queue, already asks the phone first for a link's title | Nothing, but see the clock, two rows down |
| **A book as a PDF, pages from the CZUR, a camera lent to another device** | Files and hardware at the Mac | A PDF kept in the app or in iCloud Drive and read there; the phone's own camera | The CZUR and the lent camera: they are the Mac's by nature |
| **Notices, and anything done on a clock**: the morning's pieces chosen before you wake, a notice at a set hour | The Mac's clock; Apple's push sent from the Mac | Notifications the phone sets for itself; work done when the app is opened, or when iOS grants it time in the background | Punctual work while the phone sleeps. iOS decides when a sleeping app may run |
| **Reaching it** | Tailscale and a token | Not needed | Nothing |

## The sacrifices I think are unavoidable

Each is for a user with no computer in the loop. With your Mac as a helper, you keep all of them.

1. **A live link to Anki.** From another iPhone app the only doors into AnkiMobile are its URL schemes: add a note, run a search, start a sync, open a deck to study. Nothing reads what is due and nothing records an answer. AnkiWeb's terms keep syncing to the approved clients (Anki, AnkiMobile, AnkiDroid, AnkiUniversal) and say plainly that third-party clients are not allowed. So without a computer running desktop Anki there is no sitting that counts through Anki, no review streak by Anki's own record, and no deck numbers. The way through is the one your plan already ends with: Gofrado schedules what lives in Gofrado, with the same scheduler (FSRS has Swift packages under the MIT licence), and Anki is reached by deck files. That reverses "Anki stays the scheduler" for those cards. It is the largest decision here and it is yours
2. **Bear in silence.** As far as I know, on iOS Bear can be reached only by its URL scheme and its Shortcuts actions, both of which bring Bear to the front. To be checked before anything is built on it. The day's note would live in Gofrado and be handed to Bear on a tap
3. **The Oxford dictionary.** iOS will show its own look-up sheet but gives an app no dictionary text. A sold app needs a dictionary it may ship
4. **Punctual work while the phone sleeps.** Fine for "remind me at eight"; not for "have the morning's pieces chosen by six" unless you open the app, or a server in the cloud does it
5. **The CZUR and the lent camera**
6. **One live knowledge base shared with Claude on the Mac.** Two writers on two machines need either a sync you can trust or one owner and an export. I would choose one owner

## Two meanings of "no Mac"

- **No Mac of yours running all day.** Reachable in full: the phone holds the data and does the work, and iCloud carries it between your devices
- **No server of any kind.** Reachable only if every user brings a Claude key of their own, or Apple's models do all the AI. A sold app that includes the AI in its price needs a small relay in the cloud that holds our key and counts usage. That is a server we would run and pay for, though not a Mac and not in your study

These are different products with different costs. The first is the next step whichever you choose.

> **Corrected by the lead, 20:02:** the second meaning is nearer than I wrote. Anthropic offers a way (App Attest, in beta, iOS 27) for a genuine copy of an app to reach Claude with no key inside it and no relay of ours, billed to our workspace. So a sold app with the AI in its price may need no server of ours, except for work done on a clock. See the note "Gofrado: the phone's own store (paper S-12, 25 November 2026)". And three of the service's modules ask Anki directly, not two.

## A way to go about it, with no hurry

- [ ] **A rule for every brief from now on:** it says what the piece does with the Mac out of reach, as one of three: works on the phone alone; better with the Mac; the Mac's only. R-08 (the sitting that counts) already carries it: the reviewing page takes cards from one small protocol and gives answers to another, so only what stands behind them changes later
- [ ] **A ledger of the Mac's jobs** in the Project, from the table above, each with its way out and how far along it is
- [ ] **First real step: the phone's own store** for what the app itself makes (captures, reading records, streak days, bookcases), with the Mac as a second copy instead of the only one. A design paper first; it is the foundation for all the rest, and for the iPad and Mac versions you want
- [ ] **Then Claude from the phone**, with a key in the Keychain, behind the one door the app already has
- [ ] **Then cards**: stage 2 of the spaced-repetition plan, and deck files in and out of Anki (the point for a lawyer comes first)
- [ ] **The knowledge-base redesign** alongside, the established one staying the ground truth until both agree
- [ ] **The Mac stays as a helper** for what is its own by nature: Bear, desktop Anki, the CZUR, your Claude sessions

## Questions

**1. Which "no Mac" is the aim: no Mac of yours running all day, or no server of any kind?**

Your answer: I think what I’m aiming at is a potential release of the software that is sold on app store and served somewhere more independent and permanent than my own macbook pro. I’m not familiar with this side of the development, so would like you to explore possible solutions and estimate the cost. 

> **Lead, 19:49:** so the aim is a sold app served from somewhere that is not your MacBook, and you want the ways and the costs laid out. That is a paper of its own, **S-13**: the shapes a release could take (nothing of ours at all; a thin relay for Claude only; the relay with jobs on a clock; today's whole service hosted for every reader; a stopgap for a handful of testers, such as your idle Mac Studio), prices from the providers' own pages, what a reader costs a month for three or four kinds of reader, and what price covers it after Apple's share. It is to be written for someone new to this side. The brief is ready and starts at your word.

**2. For your own daily use, may the Mac stay as an optional helper** (Bear, desktop Anki, the CZUR), with the phone-alone core being what a tester or a buyer gets? Or do you want your own day free of the Mac too? The second makes sacrifices 1 and 2 yours as well.

Your answer: For my own daily use, all of these can stay, both for the ease of it and for cost-saving since using my Mac is essentially free and I have easy control of data. But at some point, if some testers and users want to use the app, I don’t think my Mac is suitable. Obviously I would like to test the app myself too, so even I could be attempting to use the app without my Mac server at some point. 

> **Lead, 19:49:** understood. Your day stays on the Mac; the phone-alone app is for testers and buyers, and for you when you choose. So the app gets two modes, and nothing is taken from the first to build the second.

**3. Anki: is "Gofrado schedules what lives in Gofrado; Anki by deck file" acceptable as the phone-alone answer**, given that no live link to AnkiMobile exists? It need not be decided before the sitting that counts has run for a while through the Mac.

Your answer: If we do go ahead with the no personal Mac set up, we should aim to have an independent Anki-like spaced repetition system for vocabulary first, then aim to be able to export/import to and from Anki to see how difficult is it for people to adopt and move away Gofrado if they want to. A way to fully sync with Anki without a Mac server would be ambitious and chanllenging. But if it is achievable, we should keep it on our to-do list. 

> **Lead, 19:49:** agreed as the order: Gofrado's own schedule for vocabulary first, then deck files out and in. On full sync without a Mac, two gates stand in the way and both are other people's. AnkiWeb allows only its approved clients (an exception is asked for by a private ticket). And Anki's own sync code is under the AGPL, which, as I understand it, would ask a sold app built on it to publish its own source: a point for a lawyer. It stays on the list as a long shot, with those two questions first.

**4. iCloud as the way your devices share the data** (free, no server of ours, tied to an Apple account, with a plain-file export beside it). Yes, or is something not tied to Apple wanted?

Your answer: iCloud is what I imagine where data would end up be on. I see other apps use iCloud for data too. And I’m assuming this is the most straightforward way to avoiding storing user data while still making the app work for users. I don’t mind the app to be tied up in the Apple ecosystem. However, if there is oppotunity to expand to the Android world we should do it – when it’s possible and when we have time. 

> **Lead, 19:49:** iCloud it is. To keep the Android door open at no cost now, the store's shape and its export are written down as plain formats another platform could read; S-12 is asked what each choice of store would cost on that day.

**5. Claude from the phone with your own key as the first step**, for you and for testers. What a buyer gets (a key of their own, Apple's models, or a relay and a subscription) can wait for the cost figures you asked for.

Your answer: Yes, I’m happy to let my phone keep a Claude key. I guess we can worry about how to serve users with Claude answers later. But keep that in your design. 

> **Lead, 19:49:** yes. The app gets one door to Claude with three kinds of supplier behind it: the Mac (today), the phone with your key in its Keychain, and later whatever serves buyers. S-12 designs the door so that the third needs no page changed. You put the key in on the phone yourself; it never passes through a chat or a file.

**6. The dictionary: an open one plus glosses from a model in the phone-alone app**, your Oxford bundle staying a Mac extra for you?

Your answer: For my own cards, I would still like to use the Oxford bundle while I’m still relying on my Mac server. But we need to find a solution without this source. I’m not sure how realistic or costly to purchase access to the Oxford Dictionary API for this product. Can you estimate while also designing other solutions. Compare all of them with pros/cons along with the potential cost ranges. 

> **Lead, 19:49:** your cards keep the Oxford bundle for as long as the Mac serves you. For the rest, a paper of its own, **S-14**: Oxford's own API (its prices and, above all, whether an entry may be kept on a card, synced and exported), other publishers, iOS's own look-up sheet, open dictionaries, glosses written by a model, and mixtures of these; one table of what each can do and one of cost ranges at 20 testers and at 100, 1,000 and 10,000 readers. If a publisher must be asked for a price, the paper drafts the enquiry for you to send. The brief is ready and starts at your word.

**7. Bear: the day's note kept in Gofrado and handed to Bear on a tap** when there is no Mac?

Your answer: Let’s leave the day’s note out of this move for now. My guess is that the daily note system is too intertwined with my Bear notes and there’s no good way to disentangle the two. We should aim for a simpler “daily note for reading” as a potential replacement of the daily note. Since Gofrado will be focusing on people’s reading life, I think it would be nice to have a daily note that can simply help people find time to read and somehow schedule that into their calendars or simply by reminders/notifications when there’s time availabe. This may require calendar access, which we can explore. Another aspect of the daily note that was important for how design was the news sections curated by the daily-note routine scheduled by Claude. We should explore alternative ways for generating similar-quality news feed as a replacement. Having the app living on the iPhone may provide some potential solutions that I don’t know of. Making use of other public resources, such as RSS etc. could be another idea. 

> **Lead, 19:49:** the day's note stays out of this move. Noted as a later piece of its own, "a reading day": time found for reading from your calendar, a reminder when there is time, and the day's pieces without the morning routine (feeds read by the phone, picked by a model). It needs calendar access, a capability you would add in Xcode. Not before the store is settled.

**8. Shall I commission the design paper for the phone's own store** (question 4 decides part of it), as the first piece of this road?

Your answer: Yes commision the paper. The design should provide options first as opposed a hard switch from day one. I’m still enjoying the ease of having a Mac readily available. There could be a “Mac-less” most that I can try from time to time when I find suitable. 

> **Lead, 19:49:** commissioned at 19:47: **S-12**, a subagent (Opus, high effort). It is asked for options and not a switch: four designs of a mode without the Mac (its own set of data; the same begun from a copy of the Mac's; one set with the phone first; feature by feature), a table of what every page does in that mode, the door to Claude, room for cards, and a first step small enough for one night's run.

## The plan after your answers (the lead, 19:49)

**What your answers settle**

- Your own day stays on the Mac. Nothing is taken from it
- Gofrado gets a second mode, on its own: the phone's store, iCloud between your devices, Claude by a key on the phone. You try it when you choose; a tester has only that
- A sold app is served from somewhere that is not your MacBook. Where, and at what cost, is to be found out before anything is built for it
- Cards on its own: Gofrado's own schedule for vocabulary first, then deck files to and from Anki. Full sync without a Mac stays a long shot
- The day's note is left out. A simpler reading day comes later

**Papers first (no code)**

- [x] **S-12, the phone's own store and a mode without the Mac**: started 19:47, back at 20:00, digested in the note "Gofrado: the phone's own store (paper S-12, 25 November 2026)" with eight questions
- [x] **S-13, where a sold Gofrado is served from, and what it costs**: started 20:52, at your word of 20:51
- [x] **S-14, a dictionary Gofrado may ship**: started 20:52, at your word of 20:51
- [ ] Each paper checked by the lead and digested into a Bear note with its questions first, as S-11 was

**Then building, a step at a time. None of it tonight: tonight's queue goes on as it is**

- [ ] **Step 0, at tonight's close:** the rule in the briefs (every piece says what it does with the Mac out of reach), and a ledger of the Mac's jobs in the Project
- [ ] **Step 1, after S-12 and your answers to it: the mode itself.** A switch in Settings; the app opens with no Mac; every page says plainly what it can do; the door to Claude with your key. What you can try at its end: look up a word and have it explained with the Mac switched off
- [ ] **Step 2: the reading core in the phone's store**: captures, reading records, the days of each streak, the bookcases; iCloud between your devices; an export as plain files
- [ ] **Step 3: cards on its own**: vocabulary cards and their schedule in Gofrado, on the page the try-out already has; then deck files out to Anki and in from it (the point for a lawyer first)
- [ ] **Step 4: the dictionary** S-14 recommends
- [ ] **Step 5: a reading day**
- [ ] **Step 6: for buyers**, what S-13 recommends; testers before that, by its cheapest honest route
- [ ] **Kept as long shots:** full sync with Anki without a Mac; Android

**Two rules for every step:** your day on the Mac is never made worse by it, and it ends with something you can try with the Mac switched off.

**The sitting that counts (R-08) stays the next run's main piece.** It goes through the Mac, which fits: your own day stays there. Its page is built so that Step 3 changes only what stands behind it.

**What I need from you now:** a word on S-13 and S-14: start both, one, or neither for now.

## Sources

- [AnkiMobile's manual, URL schemes](https://docs.ankiweb.net/ankimobile/url-schemes)
- [AnkiMobile on the App Store, release notes (the scheme to study a deck)](https://apps.apple.com/ly/app/id373493387)
- [AnkiWeb, terms and conditions](https://ankiweb.net/account/terms)
- [Anki's manual, the self-hosted sync server](https://docs.ankiweb.net/manual/sync-server)
- [swift-fsrs, as listed with its licence](https://awesome.ecosyste.ms/projects/github.com%2Fopen-spaced-repetition%2Fswift-fsrs)
- The service's own code, read 25 November 19:10 to 19:16; paper S-11 on Apple's models; the Project's `claude/gofrado-spaced-repetition-plan.md`