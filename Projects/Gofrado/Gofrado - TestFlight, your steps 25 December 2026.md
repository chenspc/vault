# TestFlight: your steps
#gofrado/start

By the Claude lead of run 34 (https://claude.ai/code/session_01AyWSDZnVPQVfNzDM6NvZyT), 25 December 2026, 10:09 UTC. For 0.75.0. **About 30 minutes, once; later builds are step 4 alone.** You have done: the internal group with yourself in it, and Xcode 27.2. Nothing else waits for this, so another day is as good.

**What changes:** Gofrado comes from the TestFlight app instead of from Xcode, so the MacBook is no longer needed to install it. Each build lasts 90 days. **What does not:** your things, and your iPhone's Gofrado is never deleted first; the new one goes over it.

**Which road do you keep in step by?** Settings, "Keep in step". With Dropbox or Google Drive, leave out step 2. With iCloud, step 2 comes before step 4: a build from TestFlight uses Apple's other iCloud database, which begins empty.

## 1. A copy first (3 min)

- [x] On the iPhone and the iPad: Settings, "Export everything". Move the folder off each device

## 2. Only with iCloud: the database made ready (10 min)

- [x] On an Xcode build with iCloud on: write a made-up thought, wait until it is in step, remove it, wait again. This makes the last of the five fields
    - **Claude lead, 26 December:** my mistake: 0.75.0 has no way to remove a thought. A made-up **captured word** does the same, in "On this iPhone": Captured words, "Remove". Or add the field by hand (below), which is quicker
- [x] In a browser: Apple's CloudKit Console, your container, Development, Schema, Record Types, `SpaceEntry`. It has five fields: `body` (Bytes, encrypted), `changed`, `first` and `removed` (Date/Time), `shape` (Int64)
- [x] If one is missing, stop and tell me which
    - **26 December, 02:48: you made `removed` with a captured word, so all five are there**
    - **Claude lead, 26 December, 02:33: `removed` is missing for you.** It is made only when a removal is sent to iCloud, so a missing one is no fault. Add it by hand: Development, Schema, Record Types, `SpaceEntry`, the add button beside the fields; name `removed` (small letters), type **Date/Time**, not an encrypted one; Save. No index is needed
    - With Dropbox in "Keep in step", the whole of step 2 can be left out, "Deploy" too
- [x] "Deploy Schema Changes" to Production. This cannot be undone: from then on fields can be added there, never taken away


## 3. App Store Connect (5 min)

- [x] The app's record is there, with the same bundle identifier as in Xcode
- [x] TestFlight, your internal group: you are in it

## 4. The build goes up (10 min; again for each later version)

**Wait: 0.77.0 comes once more (26 December, 17:58).** Your upload at 17:42 was refused, and it was our mistake: the app had no icon, and no sentence for Apple about writing to Health. Both are being put in now (your icon B). I tell you in the chat when to begin again; the four steps below stay the same, with another line in the second one.

**0.77.0 was ready** (26 December, 14:52): Claude's room and Google passed this very version, and it is on `main`. Before you begin: "Export everything" on the iPhone and the iPad once more, off the device; it takes two minutes and is your way back.

- [x] On the MacBook:
```
cd ~/Code/Duo && git checkout main && git pull --ff-only && git log --oneline -1
```
- [x] It says `fa766a2 Merge pull request #13 from gofrado/piece/N-312-fix-2`
- [ ] Xcode, the destination "Any iOS Device", then Product, Archive
- [x] In the Organizer: Distribute App, **"TestFlight Internal Only"**
- [ ] Apple asks which encryption the app uses. **That answer is yours, not mine.** What is true of Gofrado: it has no cipher and no encryption library of its own. It uses the system's HTTPS, the system's keychain, the system's SHA-256 and SHA-1 (for signs and ids), and iCloud's own encrypted fields. If you are unsure how Apple's question reads for that, leave it and we look at its words together
- [ ] Wait for Apple's email that the build is ready (often some minutes; a guess)

## 5. The iPad first, for a day

- [ ] TestFlight on the iPad, Install, **over** the Gofrado that is there. Never delete the app first: that deletes its data
- [ ] Settings no longer shows the line "A build from Xcode"
- [ ] Your things are all there. With iCloud, they go up again into the new database; nothing is lost or doubled after a day
- [ ] The next day, the same on the iPhone. The Mac app stays a build from Xcode

**What nobody here could try:** a real upload, Apple's Console and a real device. If anything differs from these words, stop there and send me what the screen says.
