# J-32: what to try

The app's release of 23 December 2026 (`f26f84e`, still 0.67.0). From the builder's report. Tick what works; write a line under what does not.

**Installed 23 December, 12:41 (J-34, `08c6a5f`). Your five first tries all passed; they are ticked below.** The rest is for whenever you pass that page.

## New in J-34 (`08c6a5f`, 23 December, 08:47)

- [x] **Your Mac off, "On my Mac":** in Captured words, "Add to word bank" and "Make cards" say that they go when your Mac is back. Turn the Mac on and bring Gofrado to the front: the words are on the Mac, once, and no card is made before you tap
- [ ] If the Mac refuses a word, it is named with the reason, and the others still go
- [ ] *Later, once the service's next version is deployed (J-36):* Settings, "From your Mac" brings your own streaks and their days. Until then it says "Your Mac does not offer its streaks yet."

## Must try

### On install (first open after 0.67.0)
- [x] On a phone with 0.67.0, a space with a few records and iCloud in step: install. The space opens with its books, shelves and rule shelves, every record is there, and iCloud stays in step without sending everything again (J-27, J-29)
- [ ] With "Never ask" given in "On my Mac" and words waiting for the Mac: open the new build. The space's Claude switch reads off, and the words are in Captured words, once. Open again: nothing moves twice, and no second prompt (J-28)

### Home
- [x] With the Mac in reach and with it away: the "Today's reading" card. Choose other articles, read one, write its line. The card's count says one more counts the day for News (J-26)
- [ ] With Dropbox signed in under Keep in step and the Mac away: Home shows "As your Mac left it …" (J-25)

### The bell (notifications)
- [ ] With the Mac away: the inbox shows the Mac's notifications from its copy in Dropbox (J-25)

### Notes
- [ ] With the Mac away: the Mac's visuals are listed, a downloaded one opens, and an online-only one says "Not downloaded on your Mac" (J-25)

### Library
- [x] Make a bookcase, rename it and give it a colour. Close the app and open it again: the bookcase is still there (J-27)

### The space's Settings
- [ ] "Find the day's articles" stands between Open Library and Dropbox. Under Dropbox come "Your Mac's word list" and the band, then Google Drive and Keep in step (J-26, J-30; joined order, held by c68)
- [ ] Sign in to Dropbox once: "Your Mac's word list" reads through that sign-in, and no second sign-in is asked for (J-30)
- [ ] Sign out: Keep in step through Dropbox stops, and the word list no longer reads from Dropbox (J-30)
- [ ] Read the Dropbox footer on the iPhone, and on the iPad ("this iPad's") (J-30)
- [ ] Export the space: it finishes, and `space.json` ends with `entry_mentions` (J-29)

### Switching modes
- [x] Switch "On my Mac" ↔ "On this iPhone": the copies are asked for at once on the switch to "On this iPhone" (J-25)

### Settings → Anki on another computer, and Review → Decks (J-31, U-1 §9, unchanged by J-31-fix-1)
- [ ] As in U-1 §9, decision (a): the pairing code is seen once, in your own SSH terminal as `puck`, copied by Universal Clipboard, then `clear`. Never in a chat or a note
- [ ] Phone: **Settings** → **Anki on another computer**: `uranus`'s address and the **Pairing code**, then **Save**. The line says "Set: a review asks the other computer."
- [ ] On the Mac: `pbcopy < /dev/null`, then **Cmd+K** in Terminal
- [ ] With the Mac off: **Review → Decks → Review by meanings**. Begin syncs, cards come, and answers land. After its sync, your Mac's Anki shows them
- [ ] With the Mac on: the same sitting's answers do not go to your Mac's Anki directly
- [ ] The try-out row above it ("Try answering your cards by meanings") still opens the space's try-out

