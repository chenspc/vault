# Gofrado: the phone's own store (paper S-12, 25 November 2026)
#gofrado/papers

The lead's digest, 25 November 2026, 20:02, of the paper you commissioned at 19:44 (question 8 of "Gofrado: without a Mac of its own, a first map"). The paper is `duo-reports/2026-11-25-without-a-mac/S-12-the-phones-own-store.md` in Dropbox: 7,930 words, by a subagent (Opus, high), written between 19:47 and 20:00. Nothing was built.

## Questions first

Each can be answered in a line. The paper's suggestion is given, and mine where it differs.

**1. Begin with a try-out space that starts empty?** Gofrado "on this iPhone" keeps its own data, as a tester's would; nothing is merged with what your Mac holds; switching back shows your real data untouched. A copy from the Mac comes later, one way, at your asking.
> Paper and lead: yes. Nothing of your real data is at risk while the shape is tried.

Your answer:  Yes.

**2. The store: SQLite through the library GRDB, or Apple's SwiftData?**
> Paper and lead: GRDB. Why: the records stay plain Swift that our checks can run on Linux every night, the file is a database you can open elsewhere (your rule), and the shape is ours, which leaves Android's door open. The case against: SwiftData is Apple's own, needs no outside library, and turns iCloud on with two switches; but its types cannot be compiled where the checks run, so every record would need a second copy.
> Lead: GRDB is a package you would add in Xcode yourself, with the queue closed. So that the first step does not wait on that, it can begin on plain files behind the same small protocols; the library is needed when iCloud or the cards arrive.

Your answer:

**3. Your Claude key on the phone: entered on each device, or carried to your iPad and Mac by iCloud Keychain?**
> Paper: carried by iCloud Keychain: one entry, and one removal reaches every device. Lead: on the phone only at first, since the phone is all that step needs; carried later, when iCloud is switched on for the data.

Your answer:

**4. A separate key for the phone, made in the Claude Console in a workspace of its own with a spending limit?**
> Paper and lead: yes. If the phone is lost, you revoke one key and the Mac's is untouched; and the limit caps what a fault could spend. You make it on the phone and paste it into Gofrado's Settings; it passes through no chat, no file and no Mac.

Your answer:

**5. The Exercise ring's minutes kept on each device only, never in iCloud?**
> Paper and lead: yes, and it is not a choice: Apple's rule 5.1.3(ii) says an app may not store personal health information in iCloud (I read the rule myself). The Exercise streak would be counted on the phone that has the ring.

Your answer:

**6. Page photographs in the mode without the Mac: on the phone only, as today?**
> Paper and lead: yes, at first. They are the largest thing you make and would count against your own iCloud storage.

Your answer:

**7. A book gets an id of its own in the new store, so that its title can be changed?** Today everything is filed under the title.
> Paper and lead: yes. Syncing needs ids that never change, and it removes an old limit.

Your answer:

**8. Which comes first: the sitting that counts (R-08) or step 1 below?** Both are about one night's run.
> Lead: R-08 first. It is designed, it is what you asked to move up, and it goes through the Mac, which your day keeps. Step 1 the run after. If you open a long night, both.

Your answer:

## One correction to what I told you at 19:17

I wrote that a sold app which includes the AI in its price "needs a small relay in the cloud that holds our key". **That was too strong.** Anthropic's own page (read by me at 20:01) describes a third way, App Attest: each installed copy proves to Apple that it is the genuine app, Anthropic then gives it a token good for an hour, and the usage is billed to your workspace. The app ships no key, and there is no relay for us to run. Its limits, as that page states them:

- It is in beta, and it needs iOS 27
- It works through Apple's Foundation Models interface, not as a general client
- The tokens carry no user's identity, so how much one reader may use is for the app itself to count
- It needs a physical device and the App Attest capability, which you would add in Xcode

So "no server of any kind" may be within reach for a sold app, except for work that must be done on a clock while the phone sleeps. S-13 (not started) is the paper that would weigh it against a relay, with costs.

## What the paper found

- **The phone holds almost nothing today**, as I had written, with one exception: the page photographs, which by design never go to the Mac. Beside them: about 30 settings, the token, copies of Visuals pages, and captures waiting to be sent
- **Your own record is small**: 26 files on the Mac, 1.49 MB packed (the nightly backup of 00:20 today; I counted the same). 3 MB of the unpacked 4.3 MB is a cache that can be made again
- **The app knows the Mac everywhere**: one door with 157 routes, called from 35 files, 23 of them pages; and the app shows only Settings until a Mac's address is entered. A mode without the Mac begins by putting small protocols between the pages and the Mac, feature by feature, as R-08 already asks for the reviewer
- **Three of the service's modules ask Anki directly**, not two as my map said
- **Claude from the phone is simple in kind**: every job today is one request and one answer, with no tools. Anthropic has no general Swift library, and plain HTTPS is enough for your own key
- **The prompts** live in the Mac's Python today, in about 18 modules. The paper proposes one folder of prompt files that both the app and the Mac read, with a check that both build the same request byte for byte, so that the two cannot drift apart
- **Room for cards**: ids that never change, a log of reviews that is only ever added to, and room for Anki's own ids beside ours. The recommended shape already has all three

## The path the paper recommends

Your day stays on the Mac throughout. Each step is about one night's run of the queue.

- [ ] **Step 1. A place of its own on the phone** (about 6 pieces). In Settings: "Where Gofrado keeps things: On my Mac | On this iPhone (try-out)". At its end you can switch to the try-out, capture three words with their sentences and two thoughts, log pages read, see the Reading streak move, export everything to the Files app and open it in Numbers, then switch back and find your Mac's data untouched. The largest risk: the gate that today shows only Settings until a Mac is entered; a fault there could stop the app opening in its usual mode
- [ ] **Step 2. Claude from the phone** (about 6 pieces). At its end, with the Mac switched off: photograph a page and see its numbers and your noted words with their sentences, ask for a word's meaning, add a book from its cover. The largest risk: a prompt that drifts between the Mac and the phone
- [ ] **Step 3. Across your devices through iCloud** (about 6 pieces). You add the iCloud capability in Xcode. At its end a capture made on the phone shows on the iPad and on the Mac's Gofrado
- [ ] **Step 4. Begin from a copy of the Mac** (about 4 pieces): one way, at your asking, with the copy's date shown
- [ ] **Step 5 onward, feature by feature**: scanned pages and chapters; then the cards. Record and Make cards stay on the Mac

**What each page does in the try-out after steps 1 and 2** is a table in the paper (section C3). In short: capturing, reading, the library, chapters and characters work; a word explained, a page scanned and a book from its cover work with the key; the day's note, Record, Make cards, the Anki pages, the vocabulary estimate, the bookcases' photographs and a book's PDF say plainly that they need the Mac.

## What I checked, and what nobody has

- [x] The count of routes in the app's door (158 by my count against the paper's 157 to 159), the gate in `ContentView`, the backup's size and its 26 entries, the three Anki modules: all hold
- [x] Apple's two rules (health information in iCloud; consent before a reader's words go to a third party's AI): read on Apple's page, both hold
- [x] Anthropic's page on Claude for Foundation Models and App Attest: holds, as set out above
- [ ] Not checked by anyone: how far GRDB's support for Linux goes; the licence and dependencies of SQLiteData, a library that would do the iCloud mapping for us; whether SwiftData can mark a field as encrypted; whether data in a reader's private iCloud database counts as "collected" for the App Store's privacy label
- [ ] The paper asked whether the paid Developer Program is active. You told me on 23 November that you had joined, so I have not passed that question on

## Sources

- [App Review Guidelines, Apple](https://developer.apple.com/app-store/review/guidelines/)
- [Apple Foundation Models: Claude for Foundation Models, Anthropic](https://platform.claude.com/docs/en/cli-sdks-libraries/libraries/apple-foundation-models)
- The paper's own list of sources, at its foot