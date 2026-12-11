# Gofrado: data that travels between devices and platforms, the options (7 December 2026)
#gofrado/start

**From the lead** (run 22's chat: https://claude.ai/code/session_01AyWSDd9qcg2MvuhismCRya), 7 December 2026, 01:10, at your word under question 213 ("I would like you to explore data synchronisation possiblities across platforms. Will Obsidian be helpful in some ways?") and your comment in [[Gofrado - what still needs your Mac and how likely each can do without 7 December 2026|Gofrado: what still needs your Mac, and how likely each can do without (7 December 2026)]] ("a synced database that is independent from devices"). Drafted by a helper on Opus, who read the app's sync code and Apple's, Google's, Dropbox's and Obsidian's own pages tonight; read whole and corrected by me. ==I opened none of the web pages myself: each fact about another company's product is the helper's reading of the page linked beside it, and a few pages came from a cache some weeks old.== Its questions for you are 216 to 219 in [[Gofrado - questions for you 30 November 2026|Gofrado: questions for you (30 November 2026)]]. The week: [[Gofrado - the week of 7 December 2026 the plan|Gofrado: the week of 7 December 2026, the plan]]. Every note: [[Gofrado - all the notes|Gofrado: all the notes]].

**Words used here.** "A place" is wherever the shared copy lives (iCloud, a Dropbox folder, a Drive folder). "The door" is the app's small interface to a place. "An entry" is one record as it travels. "A mark" is an entry that says "removed, at this moment". "The merge rule" is the app's own rule for weighing two copies of one record.

## In short

- Nothing ready-made reaches the same data on iPhone and Android with no server of ours, except folders of files in the person's own Dropbox or Google Drive (or storage they own).
- An Android app cannot use iCloud in practice. Apple's web route needs a browser sign-in that lasts two weeks at most, and Gofrado's records are in encrypted fields, which that route probably cannot read.
- The groundwork already built travels well. The entry and the merge rule are plain values with no Apple code in them, so a second place behind the door is a new file, not a new design.
- One folder layout works for every file store: **each device writes only its own files** (its changes, in numbered parts) and reads everyone else's. No two devices ever write one file, so the store needs no conflict handling. The merge rule does the merging, as it does for iCloud.
- **Obsidian is a good home for notes as Markdown on every platform. It is not a home for cards, reviews or streaks.**
- To fix now, in the Android specification: names, one way of writing ids and times, the same kinds and JSON, the log of changes with marks, the shape number, and an export file made of entries that both apps can read back.

## What the code holds today

Read at `origin/main` of the app, reading only.

- **The kinds that travel** (`Gofrado/Model/SpaceCloud.swift` :86-99): `info`, `thoughts`, `words` (captured words), `books`, `reading`, `passage-days`, `word-of-day`, `explanations`, `cards-day`, `cards`, `reviews`. Three stay on each device: `switches`, `claude-answer`, `reminders`.
- **An entry** (:8-52): kind, id, body (the record's JSON, byte for byte), `changed`, `first`, `removed` (on a mark only, and then the body is empty), and `shape`. All moments are whole seconds.
- **The door** (:68-84): three operations. `send` gives one answer for each entry: saved, refused with the place's copy, or failed for one of five reasons. `fetch` returns what other devices sent since the last fetch. `forget` drops what it knows of the place, so the next fetch starts afresh.
- **The name and the shape** (`SpaceCloudMapping.swift`): the name is `kind/id` (:61-72). An entry of a higher shape than this app reads is never written over (:97-106). Only `body` is marked for encryption (:51-53).
- **How two copies are weighed** (`SpaceMerge.swift`): a rule for each kind (:86-103). The latest change wins for thoughts, words, books, reading, explanations, cards and cards-day; a tie goes to the body whose bytes sort first, so both sides choose the same (:240-244). A removal beats any copy changed before it and loses to one changed after (:195-207). Reviews are only ever added (:246-268). The rule reads no clock and imports no Apple code.
- **The log of changes** (`SpaceCloudLog.swift` :1-140): each name has a `changed`, a `first` (set once) and a `removed` moment, plus a change number. Its clock never goes back (:34-63). Changes are still logged after iCloud is turned off (:10-22).

So the rule, the log and the entry can serve any place. Only the file behind the door is Apple's.

## The options

### (a) iCloud (the person's private database)

- **How:** as designed: Apple's sync engine, one entry for each iCloud record.
- **Needs:** an Apple Account with iCloud on; it uses the person's own iCloud storage.
- **Android:** there is no Android kit. The only route is Apple's web services. A request needs a user token, which the app gets by opening Apple's sign-in page in a browser; it lasts 30 minutes, or two weeks if the person ticks "Keep me signed in" ([Apple archive](https://developer.apple.com/library/content/documentation/DataManagement/Conceptual/CloudKitWebServicesReference/SettingUpWebServices.html)). On encrypted fields, an Apple engineer wrote in 2022 that the web library cannot read them ([forum](https://developer.apple.com/forums/thread/689463)); a July 2026 question asking whether that still holds has no answer ([forum](https://developer.apple.com/forums/thread/839408)). **Not realistic:** a new sign-in every two weeks, nothing in the background, and the records may be unreadable. Whether Apple's terms allow it is a question for Apple's review or a lawyer.
- **Who can read:** Apple cannot read the records' bodies (as the paper of 4 December has it, from Apple's page); it can read their names and times.
- **Risks:** Apple devices only.

### (b) A folder in the person's own Dropbox

- **How:** each app signs in to the person's Dropbox and reads and writes files in an "App folder", the only place the app can reach ([Dropbox guide](https://docs.dropboxapi.com/dropbox-api/docs/developer-resources/developer-guide)).
- **Needs:** a Dropbox account; the free tier is likely enough for text (not verified).
- **iPhone:** the official Swift kit signs in with no secret and no server, and has supported transfers in the background since version 10 ([SwiftyDropbox](https://github.com/dropbox/SwiftyDropbox)).
- **Android:** the official Java kit supports Android 8 and later, with the same kind of sign-in ([dropbox-sdk-java](https://github.com/dropbox/dropbox-sdk-java)). Versions before 7.0.0 stopped working in January 2026, so the kit must be kept current.
- **Two devices:** a write can be made to go through only if the file's version is the one given ([reference](https://dropbox-sdk-python.readthedocs.io/en/latest/api/files.html)). That is the door's refusal, one file at a time. Changes since a saved position can be listed.
- **Who can read:** Dropbox (it is not end-to-end encrypted), anyone with access to the person's Dropbox, and the person, who can see the folder.
- **What we need:** an app registered with Dropbox. A new app is in development status: up to 500 users, and once 50 have linked it, two weeks to apply for production status (the guide above). No server.
- **Risks:** a third company's account and review; Dropbox can read the data unless the app encrypts it.

### (c) The person's own Google Drive

- **How:** files in a hidden folder that only the app can reach, or in a visible folder the app made. Both need only the light kind of permission ([scopes](https://developers.google.com/workspace/drive/api/guides/api-specific-auth)).
- **The hidden folder:** the person cannot see it; it is deleted when the person removes the app from their Drive ([app data](https://developers.google.com/workspace/drive/api/guides/appdata)).
- **Android:** Google's own sign-in; the access lasts one hour. Google's page sends longer access through a server of the app's ([Android](https://developer.android.com/identity/authorization)). Whether a phone alone can sync in the background without a server is **not verified**.
- **iPhone:** Google's sign-in for iOS ([setup](https://developers.google.com/identity/sign-in/ios/start-integrating)); no Drive kit of Google's for Swift, so the web interface is called.
- **Two devices:** the update call documents no "only if unchanged" condition ([files.update](https://developers.google.com/workspace/drive/api/reference/rest/v3/files/update)), and a forum question of November 2026 about it is unanswered ([forum](https://discuss.google.dev/t/drive-api-v3-supported-if-match-contract-for-media-only-file-replacement/410305)). So Drive cannot promise the door's refusal for a shared file. The layout below avoids the need: no file is ever written by two devices.
- **Who can read:** Google, and the person through their account.
- **What we need:** a Google Cloud project and a consent screen. No server.
- **Risks:** no "only if unchanged"; the doubt about the background.

### (d) Obsidian

- **What a vault is:** a plain folder of Markdown files, plus a hidden settings folder.
- **Obsidian Sync:** Obsidian's own paid service, said to be end-to-end encrypted. Its sync page gives Standard at $4 a month paid yearly ($5 monthly) and Plus at $8 ($10) ([Sync](https://obsidian.md/sync)); its pricing page shows one tier only ([pricing](https://obsidian.md/pricing)). **The two pages disagree.**
- **Two edits of one file:** Sync merges Markdown as text, and for other files the latest copy wins ([troubleshoot](https://obsidian.md/help/sync/troubleshoot)). A text merge is fine for notes and dangerous for records.
- **Without Sync:** on iPhone, Obsidian recommends iCloud Drive; on Android it lists Sync, a community tool and limited Google Drive ([guide](https://obsidian.md/help/sync-notes)). **No free route reaches both iPhone and Android with official support.**
- **Can Gofrado write into a vault?** On Android the person picks a folder and the app keeps the right to it ([Android](https://developer.android.com/training/data-storage/shared/documents-files)). On iPhone a folder outside the app can be opened ([Apple](https://developer.apple.com/documentation/uikit/providing-access-to-directories)); whether that right lasts across launches for Obsidian's folder is **not verified**. Obsidian also has a link that creates a note or adds to one ([URI](https://obsidian.md/help/uri)); whether it works on a phone is not stated.
- **Good for:** a home on every platform for reading notes, thoughts and a word's explanation, written by Gofrado as Markdown and read by you anywhere. It fits your choice of 30 November, "Obsidian beside Bear".
- **Not good for:** cards, review lines and streaks. A text merge or "latest copy wins" can spoil a structured file with no warning, and there is no record of removals.
- **So:** a one-way export. Never behind the door.

### (e) Storage the person owns (WebDAV, S3)

- **How:** the same files on a server the person runs or rents.
- **Two devices:** S3 now refuses a write when the file changed in between ([AWS](https://docs.aws.amazon.com/AmazonS3/latest/userguide/conditional-writes.html)); WebDAV servers vary (not verified).
- **Needs:** a server address and credentials typed in. Nothing for us to register.
- **Risks:** an expert's option; many servers we cannot test.

### (f) Device to device, no cloud

- **A file handed over:** the export file, sent by AirDrop, email or the Files app. Simple, private, by hand. It needs an export that can be read back in, which "Export everything" cannot do yet.
- **The local network:** the two apps find each other on one Wi-Fi and swap entries. No account, but both apps must be open, and it is a large job.
- **Syncthing:** folder sync between devices with no company in between. Its official Android app was retired in December 2024 ([forum](https://forum.syncthing.net/t/discontinuing-syncthing-android/23002)); what remains are community apps. Fragile to depend on.

### (g) Libraries that merge with no server

- **What:** data types that any two copies can merge without asking anyone.
- **Where they stand:** Automerge has Swift support, and its Android part is at an early version ([automerge-java](https://github.com/automerge/automerge-java)); cr-sqlite names no iPhone or Android build ([cr-sqlite](https://github.com/vlcn-io/cr-sqlite)); sqlite-sync covers both under a licence that needs a commercial one for production use ([sqlite-sync](https://github.com/sqliteai/sqlite-sync)): a lawyer's question.
- **Fit:** each would **replace** the app's merge rule and the store's shape: a second data model. **Not recommended now.**

### (h) Hosted sync services (outside your rule of no server of ours)

- Firebase, PowerSync, Electric, Supabase and the like. They mean an account and a service run by us, our terms, our bill, and we and the host could read the data. Best for sharing between people and for the web. A business decision for later (your answer 201 (a)).

## Comparison

| Option | iPhone | Android | A server of ours | The person pays | Two devices, one record | Who else can read | Effort | To try first |
|---|---|---|---|---|---|---|---|---|
| (a) iCloud | Yes | Not realistically | No | iCloud storage if full | Refused, then merged | Apple: names and times only | Groundwork built; the engine is next | The four trials |
| (b) Dropbox | Kit | Kit | No | Free tier likely | Refused by version, or one writer a file | Dropbox | Medium | The background on both |
| (c) Google Drive | Web calls | Google sign-in | No (unsure for the background) | Free tier | One writer a file only | Google | Medium | The background with no server |
| (d) Obsidian | Folder or link | Folder | No | Sync $4 to $10 a month, or nothing | Text merge: notes only | Nobody, with Sync | Small (an export) | Folder access on iPhone |
| (e) Own storage | Plain web calls | Plain web calls | No | Their own server | Where the server supports it | Whoever runs it | Medium | Two servers |
| (f) By hand | Yes | Yes | No | No | Merged on import | Nobody | Small (a file) | The export read back |
| (g) Merge library | Some | Some | No | No | Automatic, a new model | As its store | Large | Maturity, licence |
| (h) Hosted | Yes | Yes | **Yes** | Maybe, to us | Mostly "last write wins" | We and the host | Large | A business case |

## A layout that suits every file store

- [ ] Each device has an id, made once, and a folder of its own
- [ ] A device adds its entries to numbered parts in that folder and never rewrites a part once it is closed. Now and then it writes a whole snapshot
- [ ] `send` writes my next part: nobody else writes there, so a refusal cannot happen. `fetch` reads the parts of other devices that I have not read. `forget` drops my positions
- [ ] Merging goes through the app's merge rule, unchanged. With three devices the rule is applied for each other device in turn: a trial must show that the order does not matter
- [ ] The same layout serves Dropbox, Drive, own storage and a hand-over (a zip of the folder). Only the transport differs

## Recommendation, in stages

Each stage is useful by itself.

1. **Now: the Android specification fixes the common language** (the list below). Each app keeps its own store and gets an export that the other can read back. A person can then move everything across by hand.
2. **iCloud between Apple devices**, as planned.
3. **Notes to Obsidian as Markdown**, one way, on both platforms, into a folder the person picks. Low risk, because Obsidian never writes back into Gofrado's records.
4. **One place both platforms reach: a Dropbox or a Google Drive folder**, with the layout above, behind the same door, in both apps. The helper leans to **Dropbox first** (official kits on both platforms, a sign-in with no server, transfers in the background on iPhone) and Drive second, because many Android users have Drive already. A trial on both must show the sign-in, a send while the app is in the background, and a week without trouble. I agree with the order, and I am not sure of it before that trial.
5. **Later, a business decision:** a hosted service of ours, or own storage for experts.

**What the Android specification should fix now:**

- [ ] Names `kind/id`, with the same kind names and the same list of what travels
- [ ] Ids written one way. Swift writes them in capitals and Kotlin in small letters, so one case is fixed (the iPhone's real ids were not checked for this paper)
- [ ] Moments written one way: whole seconds, with the device's own offset, the form the iPhone writes

> [!NOTE] Claude
> **The lead, 7 December, 02:49:** Corrected. This line said "UTC". I read the iPhone's code for the Android format tonight: it writes each moment with the device's own offset (`+00:00` in winter here, `+01:00` in summer), never "Z", and reads any offset back. The Android format now asks the same. The iPhone's ids are capitals; that is checked too.

- [ ] The same JSON field names, and one way of encoding, so that equal records are equal bytes: the merge rule's tie-break compares bytes (the iPhone's encoder was not read for this paper)
- [ ] The log of changes with `first`, marks for removals, a clock that never goes back, and change numbers, from the first day, even with no sync
- [ ] Reviews only added, with ids of their own, never removed
- [ ] The shape number, and an entry of a higher shape never written over
- [ ] The export file as a list of entries, read back by both apps through the merge rule
- [ ] The merge rule's table copied exactly, with the iPhone's checks as shared test cases

## Word banks merged later: principles

- [ ] Each word has an id that is never reused, made where the word was first added
- [ ] A separate **match key** recognises "the same word" across word banks: the headword in one normal form, the language, and the sense if senses exist. Two ids with one key are a duplicate to join, not a clash
- [ ] Joining keeps the id first made and leaves a mark, "merged into X", on the other, so that cards and reviews that point to the old id follow
- [ ] Cards point to words by id, and reviews to cards by id. Reviews are only added, so two histories simply join
- [ ] Sources (a book, a passage) are records of their own, not text copied into each word
- [ ] A rule for each field where "the latest whole record wins" would lose work: notes added on both sides, for example

These are principles only. Nobody looked at your word bank for this paper.

## What nobody here knows yet

- [ ] Whether Apple's web route can read encrypted fields today: a small web test
- [ ] Whether an Android app can sync Drive in the background with no server: a phone left alone overnight
- [ ] Whether Dropbox's transfers on iPhone run without the app being opened, and how far the free tier goes: a week's trial
- [ ] Whether the merge rule, applied over three devices in any order, gives one result: a check in the workshop with three stand-ins
- [ ] Whether the sync code's guards (run 22's pieces) hold with a place that never refuses a save. They were written for iCloud, which refuses: a walk through the code before a second place is built
- [ ] Whether the iPhone can keep its right to Obsidian's folder across launches, and whether Obsidian's link works on a phone: a trial
- [ ] How large a person's log grows in a year, and when to write a snapshot: a measurement
- [ ] Whether to encrypt the files in Dropbox or Drive with a passphrase of the person's (losing it loses the copy): your decision (question 219), then a trial
- [ ] What Apple's, Google's and Dropbox's terms and reviews say of each use: a question for each store's review or a lawyer

## Questions for you

Four, as 216 to 219 in the question list: the export file read back by both apps; the first place both platforms reach; Obsidian's part; privacy in Dropbox or Drive. Two of the helper's six I left out: a hosted service of ours (settled by your answer 201 (a)), and whether one device may use iCloud and a second place at once (it can wait until a second place exists; my view is one place for each device).

## Sources

All read by the helper on 7 December 2026; a date in brackets is the cached copy it was served.

- [Apple: setting up CloudKit Web Services](https://developer.apple.com/library/content/documentation/DataManagement/Conceptual/CloudKitWebServicesReference/SettingUpWebServices.html)
- [Apple forums: encrypted fields and the web library](https://developer.apple.com/forums/thread/689463) (24 October 2026)
- [Apple forums: the same question in 2026](https://developer.apple.com/forums/thread/839408) (25 October 2026)
- [Dropbox developer guide](https://docs.dropboxapi.com/dropbox-api/docs/developer-resources/developer-guide) (6 December 2026)
- [Dropbox files reference](https://dropbox-sdk-python.readthedocs.io/en/latest/api/files.html)
- [SwiftyDropbox](https://github.com/dropbox/SwiftyDropbox) (12 November 2026)
- [dropbox-sdk-java](https://github.com/dropbox/dropbox-sdk-java) (10 November 2026)
- [Google Drive: scopes](https://developers.google.com/workspace/drive/api/guides/api-specific-auth) (6 December 2026)
- [Google Drive: app data](https://developers.google.com/workspace/drive/api/guides/appdata) (5 December 2026)
- [Google Drive: files.update](https://developers.google.com/workspace/drive/api/reference/rest/v3/files/update) (6 December 2026)
- [Google forum: the "only if unchanged" question](https://discuss.google.dev/t/drive-api-v3-supported-if-match-contract-for-media-only-file-replacement/410305)
- [Android: authorisation](https://developer.android.com/identity/authorization) (6 December 2026)
- [Google Sign-In for iOS](https://developers.google.com/identity/sign-in/ios/start-integrating) (6 December 2026)
- [Obsidian Sync](https://obsidian.md/sync), [its pricing page](https://obsidian.md/pricing), [conflicts](https://obsidian.md/help/sync/troubleshoot), [syncing notes](https://obsidian.md/help/sync-notes), [the link](https://obsidian.md/help/uri) (all 6 December 2026)
- [Android: documents and folders](https://developer.android.com/training/data-storage/shared/documents-files) (6 December 2026)
- [Apple: access to directories](https://developer.apple.com/documentation/uikit/providing-access-to-directories) (3 December 2026)
- [AWS: conditional writes](https://docs.aws.amazon.com/AmazonS3/latest/userguide/conditional-writes.html) (5 December 2026)
- [Syncthing forum: the Android app discontinued](https://forum.syncthing.net/t/discontinuing-syncthing-android/23002)
- [automerge-java](https://github.com/automerge/automerge-java) (6 October 2026), [cr-sqlite](https://github.com/vlcn-io/cr-sqlite) (28 October 2026), [sqlite-sync](https://github.com/sqliteai/sqlite-sync) (14 September 2026)
