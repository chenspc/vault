# Gofrado: an entry in a file, the export read back, and the Dropbox folder, a design (7 December 2026)
#gofrado/papers

**From the lead** (https://claude.ai/code/session_01AyWSDd9qcg2MvuhismCRya), 7 December 2026, 05:34, while you slept. It is the design I promised under your answer 216: how one record lies in a file, what "Export everything" becomes, and how the Dropbox folder is laid out. ==Nothing is built from it yet.== A helper read the iPhone app's code and drafted it; I read the draft whole and checked the lines I name below. Every example is made up.

Your questions are 227 to 231 in [[Gofrado - questions for you 30 November 2026#46. From the run's second stretch (7 December 2026)]]. Where it sits in the week: [[Gofrado - the week of 7 December 2026 the plan|Gofrado: the week of 7 December 2026, the plan]]. The paper before it: [[Gofrado - data that travels between devices and platforms the options 7 December 2026|Gofrado: data that travels between devices and platforms, the options (7 December 2026)]]. All notes: [[Gofrado - all the notes|Gofrado: all the notes]].

## In short

- **An entry** is one record as it travels: a thought, a word, a book, a card, an answer to a card. In a file it is one line
- **"Export everything"** keeps what it writes today and gains one file of entries, which both apps can read back in
- **In Dropbox** each device writes only in a folder of its own, one new file a send, never changed afterwards. So Dropbox never holds two versions of one file
- **Locking** can be turned on later with no new layout
- **Five questions for you**; two things I decided, for you to overrule; one fault found in the iPhone app

## 1. What an entry is

- It holds the record's kind and id, the record itself exactly as it was saved, when it was last changed, when it was first put, and a shape number (1 today)
- A removal travels as a **mark**: the same kind and id, no record, and the moment it was removed
- The times inside a record stay as the app wrote them, with the device's own offset. The entry's own three times (changed, first put, removed) are always written at `+00:00`: the app holds them as instants, and one offset makes the same entries the same file on every device

A thought, as one line of a file:

```
{"body":"{\"created_at\":\"2026-12-01T14:15:04+00:00\",\"id\":\"6F2C0D1E-3A4B-4C5D-8E9F-0A1B2C3D4E5F\",\"text\":\"A made-up thought about a ferry timetable.\"}","changed":"2026-12-01T14:15:04+00:00","first":"2026-12-01T14:15:04+00:00","id":"6F2C0D1E-3A4B-4C5D-8E9F-0A1B2C3D4E5F","kind":"thoughts","shape":1}
```

A book removed (a mark):

```
{"body":"","changed":"2026-12-03T09:02:11+00:00","first":"2026-11-20T18:40:00+00:00","id":"0B7A2C44-91D3-4E6F-A2B8-5C9D0E1F2A3B","kind":"books","removed":"2026-12-03T09:02:11+00:00","shape":1}
```

## 2. The export

**Today** "Export everything", in the Settings of "On this iPhone (try-out)", makes a folder such as `Gofrado on this iPhone 2026-12-07 0915`: a read-me, `space.json` and spreadsheets. Nothing reads it back, and `space.json` lacks what a read-back needs: when each record changed, what was removed, and a few fields.

**Proposed:** the folder gains one file of entries. Its first line says what it is (which device, when, locked or not). Then one line an entry. Its last line counts the lines and carries a checksum, so a file cut short or changed by hand is refused whole.

**Reading it back** (a new row beside "Export everything") weighs each entry against what the device holds, by the rule the app's sync groundwork already has:

- An entry not there yet: added
- There, and older than the file's: replaced by the file's
- There, and newer than the file's: kept; the file's copy is passed over
- Removed on one side: the removal stands, unless the record was changed after the removal; then the record stays
- Answers to cards are only ever added. A day's passages are joined. A day's word stays as first chosen

Reading the same file twice changes nothing the second time.

**It does not carry:** each device's own settings (switches, Claude's permission, the reading reminder), the Claude key, the Exercise minutes (read fresh from Health), and nothing of "On my Mac" (the word bank, Anki, Bear).

## 3. The Dropbox folder

```
Apps/Gofrado/                         the app's own folder; Gofrado reaches nothing else in your Dropbox
  gofrado.json                        what this folder is; "lock": "none"
  read-me.txt
  devices/
    3A9E51C0-…/                       the iPhone (a long id made once on it)
      about.json                      "iPhone", and when it first wrote here
      000001.entries                  its first send
      000002.entries                  its next send; never changed once written
      summary-000040.entries          now and then: everything it holds, in one file
    D41B07E2-…/                       the Android phone
      about.json
      000001.entries
```

- **Why this layout:** each device writes only in its own folder, so two devices never write the same file, and a file once written is never written again. A send is one new file, not hundreds
- **Who can read it:** Dropbox, and anyone who can open your Dropbox, can read everything in it, until locking is turned on. That is everything "On this iPhone" keeps: thoughts, words, books, cards and reviews
- **Two devices change the same thing:** each writes in its own folder and reads the other's; the same rule (section 2) picks one result on both

## 4. Room for locking later (your answer 219 (c))

- `gofrado.json` and the first line of every file say `"lock": "none"` from the first day
- When locking comes: the same folder, the same names. The first line names the lock; what follows is sealed
- A lost passphrase would lose the Dropbox copy only; each device keeps its own

## 5. What I decided, for you to overrule

- **A file in Dropbox that is cut short or changed by hand is set aside whole and named in Settings; nothing in it is taken.** It is the rule you already have for the bookcases file. Half a file could hold a removal without the record that overrules it
- **What locking hides is decided when locking is built.** The layout allows either: the records only, or everything but each file's first line

## 6. One fault found in the iPhone app, and one sentence of mine that was wrong

- **The iPhone drops a field it does not know.** When it takes in a record and writes it again, it writes only the fields this version of the app knows. If the Android app later adds a field to a thought, the iPhone would lose it. It must be mended before both platforms write the same kind of record: a piece of its own
- In the Android repository's `spec/format.md` I wrote that a record's bytes are "never decoded and written again". The iPhone app does decode and write them again (I read `SpaceSync.swift` :516 to :528). The bytes come out equal only because one encoder always writes the same way. I am putting that sentence right

## 7. What comes next

- [ ] **From me, before your answers:** the format written into the Android repository (`spec/format.md`, with example files); then one piece in the iPhone app that only reads and writes a file of entries, used by nothing yet
- [ ] **After your answers 227 to 231:** the log switched on; "Export everything" with the entries file; reading an export back; the same on Android
- [ ] **Before any piece writes to Dropbox:** the points under "Not known" settled, and your step of registering Gofrado with Dropbox, which I write out for you

## Not known

- Whether a file being uploaded to Dropbox can be seen half-written by another device; what Dropbox does when two devices write the same name; whether it has an "add, never overwrite" way of writing; its limits on many small uploads. The earlier paper's research does not say. To settle: Dropbox's own reference, then a trial with two devices
- Whether iOS offers to open a file with an ending of Gofrado's own from Mail and AirDrop, and Android likewise: a trial
- How large a year of sends grows, and how often a device should write its summary: to be measured

## Where the facts are

The helper's full paper, with every file and line it read in the app: `team/plans/2026-12-07/drafts/entry-in-a-file-export-and-dropbox-layout.md` (its part B). Read by me in the code: where the phone decides whether changes are noted (`SpaceCloudLog.swift` :10 to :22) and where records are written again (`SpaceSync.swift` :516 to :528). The rest of part B is the helper's reading, not mine.
## Reading an export back: how it is cut into pieces, and what I decided (7 December 2026, 16:40)

Written by the lead (https://claude.ai/code/session_01AyWSDb2CB4jkd1YN6HESk8). A helper read the code that would do the reading and found fourteen places where the design left a choice. None changes your answer 230 (a). The helper's paper with every option is `plans/2026-12-07/drafts/C-22-draft.md` in `team`.

**Three pieces, in this order**

- [ ] **C-22** (queued 16:39): the code that settles entries from another device today weighs and writes in one go, so it cannot say what it would do. This piece cuts the weighing free. Nothing you see changes
- [ ] **C-23:** the plan for a file: "12 new, 3 replaced, 1 removed, 40 kept", worked out with nothing written, and a file that is not whole refused with its reason
- [ ] **C-24** (queued 17:43; since 17:42 the third piece is cut in two): the reading itself, with no screen yet, proved on a real database in the simulator
- [ ] **C-25:** the row under "Export everything", the picker, the sheet with the counts, "Read in" and "Cancel". This is the first piece that comes to your phone

**What I decided, where it touches what you will see**

- The four numbers count the file's entries, not everything the phone holds. "40 kept" means 40 entries of the file change nothing here
- A record the file changed after this phone removed it comes back, and is counted among "new"
- A removal in the file for something this phone never held is remembered, so that an older copy read later does not bring it back. It is not counted among the four
- An entry this Gofrado cannot read yet (a kind or a shape of a later Gofrado) is left out and counted: the sheet says so only when there is one
- A file that holds one name twice is refused whole. No export of Gofrado's writes one
- "Read in" is done entry by entry. If it is stopped half-way, reading the same file again finishes it; reading a file twice changes nothing the second time
- Gofrado does not read in a file that holds a time more than a day ahead of this phone's clock: it would move this phone's own clock for good. The sheet says so and offers "Cancel" alone (decided 17:15)
- If the file's space is the older, "since <first day>" moves to its first day, and the sheet says so in one line before you tap "Read in" (decided 17:15)
- "Read in" is offered whenever reading would write anything: a record, the space's first day, or a removal to remember (decided 17:42)
- "kept" stays, as you said it, though the word list uses "saved" elsewhere: here it means "left as it is"

**A duty for the piece that turns Dropbox on** (found by the helper, 17:40): a record read in from a file stops waiting to be sent, because the code treats the file as if it were the other side. Nothing reads that today. The piece that turns Dropbox on must make every record wait first, or what came from a file would stay on this device alone. C-24 pins what happens, so that it cannot be forgotten.

**Still open**

- A record that holds a field this Gofrado does not know: by the helper's reading it could be told as "replaced" at every reading. C-22 reports what really happens
- Your step in Xcode for the ending `.gofrado` comes with C-24's cut. The picker inside Gofrado needs no such step
## Dropbox's open points, from its own pages (7 December 2026, 21:11)

From the lead (https://claude.ai/code/session_01AyWSDb2CB4jkd1YN6HESk8). A helper read Dropbox's own pages for the points under "Not known" above; its paper, with a link beside every claim, is `team/plans/2026-12-07/dropbox-unknowns.md`. I read the paper whole and opened none of the pages myself. Nothing is built from it yet.

**What the pages say**
- **A half-written file:** not seen by another device, by what the pages say of how an upload is committed. No page says it in so many words: a trial must show it
- **Two devices, one name:** written in the mode Dropbox calls `add`, with renaming off, the second writer is refused and told so. The same bytes sent again to the same name write nothing and are not refused, so a send repeated after a lost reply does no harm
- **Noticing new files:** one listing of the whole `devices` folder that Dropbox continues from where it stopped, and a call that waits until something changes. Order is not promised; removals show; after a long idle time the listing starts again from nothing
- **Limits:** Dropbox publishes no numbers. A call made too often is told how long to wait. Files written at the same moment in one account get in each other's way
- **The app's own folder:** Gofrado sees that folder and nothing else of your Dropbox. Three permissions: read file contents, write file contents, read the list
- **Signing in with no server of ours:** Dropbox's recommended way for a phone app needs the app's key and no secret. The sign-in lasts until you revoke it. An app left in "Development" works for its owner without Dropbox's approval

**What I decided from it, for you to overrule**
- Every send is written in the `add` mode with renaming off: a name is never written twice
- A device writes its files one after another, never two at once, and waits as long as Dropbox says when told to
- Files are ordered by their number in the name, never by a time
- Every download is checked against the fingerprint Dropbox gives for it
- In the drawing of section 3 the folder reads `Apps/Gofrado/…` as you see it in Dropbox; to the app the same file is `/devices/<device>/000001.entries`

**Your steps to register Gofrado with Dropbox** (about ten minutes; ==not needed until the first piece that talks to Dropbox is cut, and I say so then==). The words in quotation marks are as Dropbox's guides give them; the console itself is behind your sign-in and was seen by nobody here, so a label may differ:
- [x] In Dropbox's Developer Console, "Create app"
- [x] Choose "Scoped access", then "App folder" (not "Full Dropbox")
- [x] Name it Gofrado, and "Create app". The name is the folder's name in your Dropbox under Apps
- [x] On "Permissions", tick `files.metadata.read`, `files.content.read` and `files.content.write`, and nothing else; "Save changes"
- [x] On "Settings": leave "Status" at Development, and leave "Allow public clients" on
- [x] The "App key" on that page goes into the app when a piece asks for it. ==The "App secret" beside it is never copied anywhere: not into the app, a repository, a note or a chat==

**Still to settle, before any piece writes to Dropbox**
- [ ] A trial with two devices (ten points, listed at the paper's end): the half-written file, the repeated send, the refused second writer, how soon the other device sees a file, what a burst of 500 small files is told
- [ ] Whether Gofrado takes Dropbox's own package for the sign-in and the calls, or does both itself with what iOS has: a probe, then a question to you (a package is yours to add in Xcode)
- [ ] Whether the app's key may stand in the repositories. It is not a secret by Dropbox's design, since it ships inside every copy of the app; it is still a key, so it is your decision
> [!NOTE] Claude
> **The lead, 7 December, 21:41.** The second paper is in (`team/plans/2026-12-07/dropbox-package-or-none.md`): Dropbox's own package against none, with no verdict. What it adds:
> - With no return address given, Dropbox shows a code to copy into the app. That way needs no package, nothing in `Info.plist` and no address registered: question 248 (a)
> - Whether an app's own return address is allowed is not settled on paper: Dropbox's reference says a web address or localhost only, its forum says an app's own address works
> - The package (SwiftyDropbox 10.2.4) needs three `Info.plist` entries and stops the app without them; it signs in through the Dropbox app when that is installed
> - The five calls and the refresh are plain web calls; three of their addresses are read from Dropbox's own specification rather than from a reference page
> - The two points above ("its own package or none", "whether the key may stand in the repositories") are now questions 248 and 249: [[Gofrado - questions for you 30 November 2026#55. Dropbox from the iPhone: its own package or none, and where the app's key stands (7 December 2026)]]
