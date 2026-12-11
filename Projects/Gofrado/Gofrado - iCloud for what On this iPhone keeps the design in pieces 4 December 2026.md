# Gofrado: iCloud for what "On this iPhone" keeps, the design in pieces (4 December 2026)
#gofrado/papers

From the lead (Claude Fable 5.2), 4 December 2026, 22:34. The lead's chat: https://claude.ai/code/session_01AyWSDbMdy611Yg3YsR3utc

At your word of 4 December, 22:15: iCloud building starts in run 20, behind a switch that is off; the paper first, then the first pieces; you add CloudKit to the app in Xcode yourself when a piece asks for it. This is the digest of a paper a helper wrote tonight (about 4,500 words, in the workshop's papers: `team/plans/2026-12-05/icloud-paper.md`). **Its eight questions are in [[Gofrado - questions for you 30 November 2026|Gofrado: questions for you (30 November 2026)]], section 29, numbers 151 to 158.** Every note: [[Gofrado - all the notes|Gofrado: all the notes]].

> [!NOTE] Claude
> **The lead, 4 December, 22:34:** I have read the paper's questions, its summary, its section on what only you can do, and its sources; the rest I know from the helper's report and read as the briefs are cut. What I checked myself is little: this is a design, and its claims about Apple's services rest on the pages listed at the end, read by the helper today. Two of those pages could not be fetched, so two points rest on a summary. Nothing here is built yet.

## In short

- **The way:** Apple's own sync engine (`CKSyncEngine`), over the database the phone already has, into a zone of your private iCloud database. One thing of ours is one iCloud record
- **Removals travel as marks** (a thing emptied, with the moment it was removed), so that the rule for two devices can weigh them. Answers to cards are never removed
- **When two devices changed the same thing,** the rule for two devices (the piece N-27 of this run) settles it
- **Off by default.** Off and never turned on, the app writes the same bytes as 0.51.0 and makes nothing of iCloud's
- **The first five pieces need nothing from Xcode.** The sixth is the first that needs your step
- **The workshop proves the logic** with two stores and a stand-in for iCloud. **Only you can prove the real thing,** on the Duo and the iPad
- **Before any TestFlight build** with the engine in it, you deploy the schema to production in the CloudKit Console

## The pieces, in order

| Piece | What it does | Needs your Xcode step |
|---|---|---|
| C-01 | The seam in front of iCloud, and how one thing of ours maps to one iCloud record and back. Used by nothing yet | no |
| C-02 | The log of what changed since the last sync, and a clock that never goes backwards. With the switch off, the database's bytes are as today | no |
| C-03 | A stand-in second device: two stores exchange changes in every order, with conflicts, removals, a device off for a month, a full quota, a sign-out | no |
| C-04 | The database's half: what it must keep for syncing, added only when iCloud is first turned on; a whole copy of the database before that | no |
| C-05 | The switch and its page, doing nothing yet | no |
| **C-06** | **The real engine.** The one file that talks to iCloud, on iPhone and iPad only | **yes: the first** |
| C-07 | The first time, a changed or signed-out account, a full quota, "Delete iCloud's copy" | nothing more than C-06's |
| C-08 | Ready for TestFlight: the schema deployed to production; the export's read-me | yes: in the CloudKit Console |

C-01 to C-03 are in run 20, after the five pieces already on that builder's line (from about 03:00). The names are the paper's proposals.

## What only you can do, once, before C-06 is built

- [x] **Membership:** an active paid Apple Developer Program membership, as Account Holder or Admin (to make a container)
- [ ] **The capability** (rewritten on 6 December, 10:28, after your try; see my note under this list): in Xcode, the target Gofrado, Signing & Capabilities, "Automatically manage signing" on. "+ Capability", iCloud. Under Services tick CloudKit. Then the container, by whichever of the three ways below your Xcode offers
  - **The container's name: `iCloud.com.gofradoapp.gofrado`**. It is Apple's own default: your app's bundle identifier with "iCloud." before it. The name is yours to choose, and ==a container is permanent: never renamed, never deleted==; I suggest exactly this one
  - [ ] **Way 1, in Xcode's iCloud section:** under the three Services, a list headed "Containers", which is empty when your account has none, with small buttons below it: "+", a refresh arrow and "CloudKit Console". Click "+", type the name, OK. It then stands in the list, ticked. (Apple's page says that ticking CloudKit may make this default container by itself: if the name already stands in the list, tick it)
  - [x] **Way 2, if your Xcode shows a field or a list called "iCloud Container Identifiers" instead:** add one item there with the same name. That is the entitlement's own name, so it is the same thing
  - [ ] **Way 3, on Apple's site, if Xcode offers neither:** at developer.apple.com, Account, "Certificates, Identifiers & Profiles", "Identifiers", "+", choose "iCloud Containers", Continue; Description "Gofrado", Identifier `iCloud.com.gofradoapp.gofrado`, Register. Then, in the same "Identifiers" list, open the App ID `com.gofradoapp.gofrado`, find iCloud, "Configure" (or "Edit"), tick the new container, Save. Back in Xcode: the refresh arrow under "Containers", and tick it
  - [ ] **Then commit and push** (one line; it names only the two things Xcode changed):
    ```
    cd ~/Code/Duo && git add Gofrado.xcodeproj Gofrado/Gofrado.entitlements && git commit -m "iCloud capability with CloudKit and its container (the step for C-06)" -m "Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>" -m "Claude-Session: https://claude.ai/code/session_01AyWSDd9qcg2MvuhismCRya" && git push origin main
    ```
    and tell me "iCloud step pushed": I read what Xcode wrote
- [ ] **Check what Xcode wrote** (I check it too, after your push): `Gofrado/Gofrado.entitlements` gains "iCloud Container Identifiers" with the one name, and "iCloud Services" with "CloudKit". If `Gofrado/GofradoMac.entitlements` gained them too, tell me and do not push that file: the Mac app gets no iCloud (question 155). How Xcode 27 treats a target with one entitlements file for each platform could not be confirmed
- [ ] **Background modes:** nothing to do. "Remote notifications" is already on, for your Mac's pushes, and the engine needs it
- [ ] **Your devices:** the Duo and the iPad on the same Apple Account, iCloud on, Gofrado allowed to use iCloud in Settings
- [ ] **Two environments:** builds run from Xcode use CloudKit's Development database; TestFlight and App Store builds always use Production. They are separate: what you sync with Xcode builds will not appear in TestFlight
- [ ] **The schema, before TestFlight:** after C-06 has run on your devices, open the CloudKit Console, check the record type and its fields, and deploy to Production. After that it can only grow

> [!NOTE] Claude
> **The lead, 6 December, 10:28, on your two issues of 10:22.**
> - **The name was never given to you, and that is my fault.** This list said "I ask you for it when C-06 is briefed", and I sent you to the step without it. It is above now: `iCloud.com.gofradoapp.gofrado`
> - **"No container options":** I cannot see your Xcode, and your project file is of a newer kind than the Xcode I know from Apple's pages. What I can say from evidence: Apple's own page "Configuring iCloud services", as it stood on 5 December, still describes a list "Containers" under the Services, with "+" and a refresh button below it, and its page "Enabling CloudKit in Your App" says that ticking CloudKit makes the default container by itself. I found nothing that says the list was replaced. "iCloud Container Identifiers" is the name of the entitlement that the list writes, and also a kind of identifier on Apple's site, which is why a search leads there. So I have written three ways, and the third does not depend on Xcode's screen at all
> - **If none of the three matches what you see,** a screenshot of the iCloud section tells me which
> - **Until the container is set,** leave the half-made capability uncommitted. If you want to run the app from Xcode meanwhile and signing complains, remove the capability with the "x" at the right of its heading and add it again later
> - **No hurry today:** C-06 follows two mends (C-10, C-11) that must pass first, so it starts in the late afternoon at the earliest and may lead the next run

> [!NOTE] Claude
> **The lead, 6 December, 10:40, on the commit line you ran at 10:39.** Nothing was committed or pushed: the commit found nothing staged. Its output shows that ==Xcode wrote the iCloud keys into the Mac's file==, `Gofrado/GofradoMac.entitlements`, and left `Gofrado/Gofrado.entitlements` and the project file as they were. That is the wrong file (question 155: the Mac app gets no iCloud).
> **Most likely why, not confirmed:** Xcode edits the entitlements file of whatever is chosen in its toolbar as the place to run, and "My Mac" was chosen. This list said I could not confirm how your Xcode treats one file for each platform; this is the first evidence.
> - [ ] Show me what Xcode wrote (it holds no key), pasted into the chat: `cd ~/Code/Duo && git diff Gofrado/GofradoMac.entitlements`
> - [ ] Put the Mac's file back as `main` has it (it discards only Xcode's change to that one file; the iCloud capability then disappears from the list in Xcode): `cd ~/Code/Duo && git restore Gofrado/GofradoMac.entitlements`
> - [ ] In Xcode's toolbar choose your iPhone as the place to run, not "My Mac". Then the capability step above again, with the container `iCloud.com.gofradoapp.gofrado`
> - [ ] Before committing: `cd ~/Code/Duo && git status --short`. Right: a line for `Gofrado/Gofrado.entitlements` and none for `GofradoMac.entitlements`. Then the commit line above
> - [ ] If the Mac's file changes again with the iPhone chosen, stop and tell me: I then give you the two keys to put into the iPhone's file by hand

> [!NOTE] Claude
> **The lead, 6 December, 10:46, on your word of 10:45** ("My Mac" was the device; the diff; the Mac's file modified again after the restore).
> - **The diff is exactly what is wanted, in the wrong file:** the container `iCloud.com.gofradoapp.gofrado` and CloudKit. So the container was made, and your first problem is behind you
> - **Why the Mac's file:** read in the project file as `main` has it (`Gofrado.xcodeproj/project.xcproj` :80 to :81): `Gofrado/Gofrado.entitlements` is the file for every build but a Mac build, which takes `Gofrado/GofradoMac.entitlements`. With "My Mac" chosen, Xcode edits the Mac's file. That settles what this list could not confirm
> - **Why it changed again after the restore: I cannot tell from here** (Xcode may have saved its own copy back, or the capability was added again with "My Mac" still chosen). The steps below do not depend on which: Xcode is closed first, and the two keys go into the iPhone's file by one command
> - [ ] Quit Xcode (Command-Q)
> - [ ] `cd ~/Code/Duo && git restore Gofrado/GofradoMac.entitlements`
> - [ ] The two keys into the iPhone's file (it prints nothing when it works):
>   ```
>   cd ~/Code/Duo && /usr/libexec/PlistBuddy -c 'Add :com.apple.developer.icloud-container-identifiers array' -c 'Add :com.apple.developer.icloud-container-identifiers:0 string iCloud.com.gofradoapp.gofrado' -c 'Add :com.apple.developer.icloud-services array' -c 'Add :com.apple.developer.icloud-services:0 string CloudKit' Gofrado/Gofrado.entitlements
>   ```
> - [ ] `cd ~/Code/Duo && git status --short`. Right: one line, ` M Gofrado/Gofrado.entitlements`
> - [ ] `cd ~/Code/Duo && git diff Gofrado/Gofrado.entitlements`. Right: the same eight added lines as in the diff you pasted. (If it is anything else: `cd ~/Code/Duo && git restore Gofrado/Gofrado.entitlements`, and paste me what it showed)
> - [ ] Open Xcode, choose your iPhone in the toolbar, and run the app onto it once. Right: it builds and Gofrado opens as before (nothing in the app uses iCloud yet). Under Signing & Capabilities, iCloud now shows with CloudKit ticked and the container. If Xcode shows a signing error that names iCloud or the container, paste me its words and do not commit
> - [ ] `cd ~/Code/Duo && git status --short` once more: still only the iPhone's file (the project file may show too; that is fine). Then the commit line above, and "iCloud step pushed"
> **Not verified by me:** that Xcode's signing accepts the keys written this way without the capability being added through its own button. The run onto the phone is the proof

> [!NOTE] Claude
> **The lead, 6 December, 10:57, on your two words of 10:51.**
> - **Your diff of `Gofrado/Gofrado.entitlements` is right:** the same eight lines, now in the iPhone's file
> - **"I don't see iCloud in capabilities after reopening Xcode":** most likely "My Mac" is still chosen at the top of Xcode's window; the list is read from the file of the chosen device, and the Mac's file rightly has none. Not confirmed: I cannot see your Xcode
> - [ ] Choose your iPhone at the top of the window, click another tab and then Signing & Capabilities again: iCloud should be listed, with CloudKit ticked and the container
> - [ ] Do not press "+ Capability" for iCloud while "My Mac" is chosen
> - [ ] If the iPhone is chosen and iCloud is still not listed, do not add it: run the app onto the phone once, then `cd ~/Code/Duo && git status --short`, and tell me whether it built, any signing error's words, and what the status shows. Do not commit in that case
> - [ ] Otherwise: run onto the phone once, the status line, the commit line above, and "iCloud step pushed"

> [!NOTE] Claude
> **The lead, 6 December, 11:00, on your word of 10:59** (iCloud not listed with the keys in the iPhone's file; added again "under the iPhone" with the container chosen; then both files modified).
> - ==**My explanation of 10:40 was wrong:**== the chosen device does not decide it. By your result, in this project Xcode's capability list shows and edits the Mac's file, `Gofrado/GofradoMac.entitlements`, whichever device is chosen. That is why iCloud was not listed although the keys stood in the iPhone's file, and why adding it wrote into the Mac's file again. Why Xcode does so I do not know
> - **The container is not bound to "My Mac".** A container belongs to your developer account; any app of yours on any platform may use it. What is bound to the Mac's file is Xcode's list
> - **So the list cannot do this step, and need not:** the iPhone build takes `Gofrado/Gofrado.entitlements` by the project's own setting (`project.xcproj` :80), whatever the list shows
> - [ ] Quit Xcode (Command-Q) first
> - [ ] `cd ~/Code/Duo && git restore Gofrado/GofradoMac.entitlements`
> - [ ] `cd ~/Code/Duo && git status --short`. Right: one line, for `Gofrado/Gofrado.entitlements`
> - [ ] `cd ~/Code/Duo && git diff Gofrado/Gofrado.entitlements`. Right: the same eight added lines as at 10:51
> - [ ] Open Xcode, add nothing (iCloud will not be listed; from now on that is expected), choose your iPhone, run the app onto it once. Tell me whether it built and opened; a signing error's words pasted, and stop there
> - [ ] If it built: `git status --short` once more (still only the iPhone's file), then:
>   ```
>   cd ~/Code/Duo && git add Gofrado/Gofrado.entitlements && git commit -m "iCloud entitlements for the iPhone: CloudKit and its container (the step for C-06)" -m "Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>" -m "Claude-Session: https://claude.ai/code/session_01AyWSDd9qcg2MvuhismCRya" && git push origin main
>   ```
> **Not verified by me:** that signing accepts the iPhone build with these keys. Adding the capability through Xcode, as you did twice, should have switched iCloud on for the app in your developer account. The run onto the phone is the proof.
> **To remember, for any later capability:** what Xcode's "+ Capability" adds lands in the Mac's file in this project; the iPhone's file is then changed by hand

> [!NOTE] Claude
> **The lead, 6 December, 11:04. ==Your iCloud step is pushed and read, and it is right.==**
> - `main` of the app went from cf4f04c to bc08f8e: one commit, one file, 8 lines added; its address is your `noreply` one (counted, not shown)
> - `Gofrado/Gofrado.entitlements` now holds the container `iCloud.com.gofradoapp.gofrado` and CloudKit, beside push and HealthKit. `Gofrado/GofradoMac.entitlements` and the project file are unchanged
> - I take from "up until after the build" that the app built and opened on the phone with no signing error. If that is not so, say so
> - **What this proves and what it does not:** signing took the keys. Whether the container answers is seen only when C-06 first runs on the phone; nothing in the app uses iCloud until then
> - **The capability and "Check what Xcode wrote" lines above are done**; I leave the ticking to you. "Your devices", "Two environments" and "The schema" come with C-06
> - **C-06 now waits only for the two mends before it** (C-10, built and being checked; C-11, being built) to pass my review

> [!NOTE] Claude
> **The lead, 6 December, 18:32, on what ChatGPT answered you** (pasted into the chat at 18:31) on why Xcode's capability list edits the Mac's file.
> - **Its likely explanation does not fit this project.** It supposes that the Mac's file is the plain value of "Code Signing Entitlements" and the others are overrides. Here it is the other way round, as I read in the project file this morning (`project.xcproj` :80 to :81): the plain value is `Gofrado/Gofrado.entitlements`, and the Mac's file is the override for a Mac build. So Xcode's list chose the override, and why is still not known. ChatGPT says itself that Apple does not document how the list chooses among several files
> - **Its conclusion is the one we reached:** with a file for each platform, the keys are put by hand into the file of each platform that needs them
> - **One thing worth taking from it, a proof I had not given you:** which file the iPhone build really used
> - [ ] In Xcode, after a build onto the phone: the Report navigator (the last icon at the top of the left pane), the newest Build, and search its log for `ProcessProductPackaging`. Right: the line names `Gofrado/Gofrado.entitlements`. Two minutes, when you next build; nothing waits for it
> **Not checked by me:** the Apple pages it cites (I opened none, to spare the allowance)

## Risks to your data, and the guard for each

- **A bad merge or a loop of changes:** every order of changes is run between two stores in the workshop before the real engine exists (C-03)
- **Before the first sync:** the app makes a whole copy of the database itself, and offers "Export everything" (question 154)
- **Deletions that travel:** a removal is a mark that the rule weighs; nothing is emptied on a device because iCloud is empty
- **A reset of your iCloud Keychain,** if things are locked with your own keys (question 152): iCloud's copy is lost and your devices send it again

> [!NOTE] Claude
> **The lead, 5 December, 09:57. What the first three pieces add to this list** (C-01 to C-03, built and passed in run 20; nothing reaches iCloud in them). Each is owed before C-06, the first piece that really sends:
> - **A newer field that an older device drops:** a device that reads a record and writes it again loses a field it does not know. The rule from now: any new field in a kind that travels raises the record's shape number, and every brief that adds one says so
> - **The log of changes lives in memory only today:** if the app stops between saving a record and noting the change, the note is lost, removal marks too, and a removed record could come back from iCloud. C-04 puts both in one step and checks a stop between them
> - **Two changes to one record in the same second** carry the same time, and the second could be dropped: C-04 gives each change a number
> - **What comes from iCloud must never be sent back as this device's own change:** a rule for C-05, with a check
> - **The reading reminder's record stays on each device** (as I told you on 4 December), with the switches and Claude's answers

## Not verified

- Whether the engine changed in iOS 27: nothing announced was found
- Whether a push from iCloud also reaches the code that checks in with your Mac at every silent push: C-06 guards it either way
- The limit of records in one request: Apple's engine page says 250, an older table 200
- Two reports of 2026 that may matter on your devices: silent pushes failed on iOS 26.4 (mended later), and changes not sent until a relaunch on iOS 26.5
- Everything on real devices: no session has an Apple Account or iCloud, and none will

## Later, not now

Sharing between people; Android; the web; your Mac's own things in iCloud; Obsidian reading your notes from iCloud Drive (your remark on answer 146).

## Sources (read by the helper on 4 December 2026)

- [CKSyncEngine (Apple)](https://developer.apple.com/documentation/cloudkit/cksyncengine-5sie5)
- [Configuring iCloud services (Apple)](https://developer.apple.com/documentation/xcode/configuring-icloud-services)
- [Enabling CloudKit in your app (Apple)](https://developer.apple.com/documentation/cloudkit/enabling-cloudkit-in-your-app)
- [Designing and creating a CloudKit database (Apple)](https://developer.apple.com/documentation/cloudkit/designing-and-creating-a-cloudkit-database)
- [Inspecting and editing a container's schema (Apple)](https://developer.apple.com/documentation/cloudkit/inspecting-and-editing-an-icloud-container-s-schema)
- [CKRecord (Apple)](https://developer.apple.com/documentation/cloudkit/ckrecord)
- [Encrypting user data (Apple)](https://developer.apple.com/documentation/cloudkit/encrypting-user-data)
- [quotaExceeded (Apple)](https://developer.apple.com/documentation/cloudkit/ckerror/quotaexceeded)
- [Apple's sample for the sync engine](https://github.com/apple/sample-cloudkit-sync-engine)
- [WWDC23 notes on CKSyncEngine](https://wwdcnotes.com/notes/wwdc23/10188)
- [TestFlight's environment (Apple forums)](https://developer.apple.com/forums/thread/842909) and [deploying the schema (Apple forums)](https://developer.apple.com/forums/thread/748719)
- [iOS 26.4's CloudKit bug (TidBITS)](https://tidbits.com/2026/04/06/ios-26-4-cloudkit-bug-disrupts-icloud-sync-fix-coming/) and [changes not sent on 26.5 (Apple forums)](https://developer.apple.com/forums/thread/829402)
- [CKSyncEngine, April 2026 (Michael Tsai)](https://mjtsai.com/blog/2026/04/01/cksyncengine/)
- [How to corrupt an SQLite database file (SQLite)](https://sqlite.org/draft/howtocorrupt.html)
- The full list, with what was taken from each, is at the end of the paper

> [!NOTE] Claude
> **The lead, 6 December, 23:14: where the iCloud pieces stand, and why the real engine is not built tonight.**
> - **Both mends of the groundwork have passed my review:** C-10 at 12:07 and C-11 at 23:12. Your step is pushed. So the two conditions I gave you for C-06 are met
> - ==**But C-06 cannot be one piece, and that is my slip:**== this paper's fifth piece, "the switch and its page, doing nothing yet", was never built. The piece that was built under the number C-05 was another one (a device's own kinds never travel). I found it at 23:13, when I came to write C-06's brief: no page of the app speaks of iCloud, so the engine would have nothing to be turned on by
> - **What I do instead:** tonight the second app room builds C-12, what my two reviews left (an older copy is never weighed beside a newer one that this Gofrado cannot read; a name iCloud no longer gives is let go of; five checks). **The next run opens with the page** (section 6's words and the off path, shown only when the build has the container), **then the engine**, each a piece of its own, the engine at level 3
> - **For the engine's brief, from the two reviews** (kept in `team/reviews/C-10.md` and `C-11.md`): who opens the table; the engine's saved state written only after the held names are saved; nothing sent after a forget until a full fetch has been weighed; one round at a time; a forget when this Gofrado's shape number rises; words for a failed start
> - **Nothing of yours is lost by the day:** your capability and container stand, and the page and the engine need them as they are
