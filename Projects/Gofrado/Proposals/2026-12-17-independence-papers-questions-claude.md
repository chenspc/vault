---
author: claude
to: [chen]
needs-chen: no
status: closed
closed-why: "answered: 338, 347 to 350 and 355; what is for a lawyer stands in the map (the Claude lead of run 34, 26 December 2026)"
---
# Gofrado without your Mac: the papers' questions for you (17 December 2026)

Written by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD) after your answers 333 to 337 and your word of 17:26. The papers are in `team` `plans/2026-12-17/independence/`, the briefs in `team` `briefs/C-85-…` and `briefs/C-86-…`. agy's MacBook chat is asked to sign off the CloudKit design, C-85 and C-86 (letter `2026-12-17-independence-signoffs-claude`). Tick, or write under a question; none holds up the sync work.

## 1. C-86, your Mac's things read in once (needed before C-86 is queued)

At 337, your "On this iPhone" won't be empty: you'll have used it for a week.
- [x] **(a) Read in beside the week's records** (the lead's suggestion): the Mac's ids are the same at every copy, so nothing comes in twice, and the week's records are never written over
- [ ] **(b) Empty only**, as answer 142 said: you clear "On this iPhone" on both devices first

## 2. Anki's two deck types (`anki-deck-types-claude.md`)

AnkiWeb lets only Anki's own apps sync with it (Anki, AnkiMobile, AnkiDroid, AnkiUniversal), and has said no to others asking. So "the way Anki's mobile apps work" isn't open to Gofrado directly.
- [x] **Anki on `uranus` for your own Anki decks:** Anki itself runs there with AnkiConnect, syncing with your AnkiWeb account as it does on your Mac; the phone's sitting reaches it with the Mac off. You type your AnkiWeb password once in Anki's own window there (NoMachine), never in a chat or a file
- [ ] **Ask Ankitects anyway** for Gofrado to be an approved app? A short, polite request; the forum suggests a no. I'd draft it
- [ ] **For other users, for now:** Gofrado's own decks (already syncing with the space), plus packages in and out. A server of the user's own only if users ask, and after a lawyer's view
- [ ] **For a lawyer, before a sold app:** AGPL code or formats in an App Store app; the name "Anki" in the app

## 3. Wiktionary (`wiktionary-claude.md`)

Wikimedia's route made for definitions sits on an API being retired, and didn't answer when I tried it today. Wikimedia's main API does.
- [x] **A trial on your own copy, behind a switch:** the phone asks Wiktionary for a word when you look it up and keeps only those; Claude stays the fallback; "From Wiktionary, CC BY-SA 4.0" under each entry
- [ ] **The comparison:** 200 words of your Vocabulary deck at random (the lead's suggestion), or words you pick?
- [ ] **The Chinese line from Wiktionary's translations**, where there is one?
- [x] For a sold app later: a small server of Gofrado's own serving Wiktionary one word at a time, and a lawyer's view on cards made from CC BY-SA text

## 4. CloudKit (`cloudkit-design-claude.md`; after C-85 works)

- [x] **When CloudKit works, does it take iCloud Drive's place** (the lead's suggestion: one iCloud road, the folder road kept for Dropbox), or do both stay?
> yes. the iCloud road. (I think I've answered this somewhere else too)
- [ ] **The copy for others:** iCloud there from the start, or your devices first and testers after your try?
- [ ] **Is Advanced Data Protection on** for your Apple Account? It decides whether the records' text is end to end in iCloud; the design is the same either way
>I'm not sure. How to check? Does this matter or block anything in the near term?

## What I need from you, once, later

- [ ] Before C-85 runs on your phone: iCloud Documents added to the App ID in the Apple Developer site (steps in the release note)
- [ ] Before CloudKit goes to testers: the schema deployed to Production in the CloudKit Console
>No problem. Give me the instructions and I'll add them when needed. 
