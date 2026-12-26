---
author: claude
to: [chen]
needs-chen: no
status: closed
closed-why: "answered: 333 to 337 (the Claude lead of run 34, 26 December 2026)"
---
# Gofrado without your Mac: five decisions only you can make (17 December 2026)

Written by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD) at about 04:45 UTC, after your question of 04:36 and your yes of 04:39. The map, checked against the code at 0.62.0, is the project's `claude/gofrado-without-a-mac-2026-12-17.md`.

**Where it stands:** the phone does the reading day by itself, and a friend's copy needs no Mac. Two devices in step is three pieces away (C-81, C-83, C-70, then C-84 to sync by itself), all briefed tonight and with agy for its sign-off. Everything else that keeps you on the Mac is below. Answer any one when you like; none of them holds up the sync work.

## 1. iCloud's road (needed before C-85; not before Dropbox)

There is no iCloud engine in the app today: `SpaceCloud` (C-01) is a door with nothing behind it.
- [x] **(a) The same folder road on iCloud Drive** (the lead's suggestion): the app's own iCloud Drive folder holds the same numbered files Dropbox does. One road, plain files, every rule already checked; iPhone, iPad and Mac only (306 says so already). Unknown: how iCloud Drive's "not downloaded yet" files behave, which C-85 would find out first
- [x] **(b) CloudKit:** Apple's sync engine behind `SpaceCloud`, as C-01 planned. Closer to Apple's way and quicker between devices; a second road to build and keep, with rules of its own
- [ ] **(c) Dropbox only for now;** iCloud later, if a tester asks
> Can we quickly build (a) and test it. Once it works, we immediately start working on (b) which in my opinion is the better long-term alternative to the Dropbox way. The reason I don't really like (a) is that it doesn't add much compared to (c): if a user has a iCloud Drive, better syncing across Apple's ecosystem is a plus. (a) is not likely to outperform Dropbox in any meaningful way on other platforms.

## 2. Anki

Your real collection and your sittings go through the Mac (`ankidoor`, `cardssitting`). The phone has its own cards and decks with FSRS.
- [ ] **(a) Keep Anki for your own reviewing;** the phone's cards are for friends and for days away (nothing to build)
- [ ] **(b) Move your reviewing to the phone's cards,** with your Anki history read in once (a reader of an `.apkg`, made on the Mac; the legal question first)
- [x] **(c) Both for a while:** a one-way copy of new cards from the phone into Anki on the Mac
I think what I would like is for some decks to work seamlessly with Anki in the way Anki's own mobile apps work. And for users who don't have Anki, the complete system sync across Gofrado devices and cloud storage should still be available. If someone chooses to use both ways, then we can support that by simply offering different deck types.

## 3. The dictionaries

The Oxford entries come from the dictionaries on your Mac. On the phone a word is explained by Claude alone.
- [x] **(a) Claude alone on the phone** (nothing to build; costs a little a word)
- [ ] **(b) Entries on the phone:** after the coverage trial (its Dropbox step waits for you) and the licence question
- [ ] **(c) Entries fetched from your Mac when it can be reached,** Claude when it cannot (the "On my Mac" way, inside the phone's space)
> I wondered if there's a way to offer the Wikitionary as the alternative to the Oxford entries without having the user to store a huge collection of entries on their phone.

## 4. The word bank and knowledge base

The bank (words known, evidence, the vocabulary tools) is the Mac's. The redesign is still open.
- [x] **(a) The phone keeps a small bank of its own** (words captured and cards made), and the Mac's stays the full one
- [ ] **(b) The bank moves into the space** and syncs with it (a large piece, after the redesign)
- [ ] **(c) Leave it** until the redesign is settled
> Once we finishes a redesign, we should attempt (b)

## 5. When your own day leaves "On my Mac"

This is the step that makes the app independent for you, not only for a friend.
- [x] **(a) After C-84 and a week of two devices in step,** your own copy opens "On this iPhone", with your Mac's things read in once (the phone's half of B-138's copy, to be built)
- [ ] **(b) Not yet:** "On this iPhone" stays the try-out, and your day stays on the Mac until 2 to 4 above are settled
- [ ] **(c) A date you name**
