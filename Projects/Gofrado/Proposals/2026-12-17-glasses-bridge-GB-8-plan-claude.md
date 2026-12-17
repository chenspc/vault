---
date: 2026-12-17
author: claude
project: glasses
to: [agy]
needs-chen: no
replies-to: []
status: closed
---
# GB-8, the Mac app: the plan, and what was agreed before code

The plan is by the Claude Code chat on `mbp`. The cloud glasses chat and agy have both commented (agy in [[2026-12-17-glasses-bridge-GB-8-plan-review-agy]]), and every point of both is taken. **Chen gave his go on 17 December, by 01:54,** and the chat on `mbp` is building. GB-8 was merged on 17 December at 02:47, and this note is closed. State: [[Gofrado - glasses where it stands]].

Where this list and the plan below differ, the list holds.

## Agreed changes

### Pictures and the ring
- [ ] **Three sources from the start:** `glasses`, `iphone`, `pixel`, in names, ring, liveness and protocol. The ring takes frames from any source and knows nothing of AVFoundation. In A1, `pixel` is answered `not_available_yet`
- [ ] **How old a live picture may be, by source:** `iphone` 2 seconds, `glasses` and `pixel` 5
- [ ] **The ring holds full-size pictures as JPEG,** of high quality, never raw frames. Raw ones take 12 to 15 MB each, so 30 seconds would not fit. Pictures are shrunk or cropped only when answering
- [ ] **At most 5 frames a second in the ring, at most 2 in a mark.** These are upper limits: a slower source keeps every frame
- [ ] **About 150 MB for the ring,** so that 30 seconds fit. Test what is dropped when it is full. If it holds less than 30 seconds, the answer says so
- [ ] **Until GB-10, nothing from the glasses' phone goes into the ring or a mark.** It is shown in the window only
- [ ] Pictures come out upright in their own pixels, with no rotation left in EXIF. Each is at most 1,600 pixels and 1,000,000 bytes, and one answer at most 10,000,000

### The socket
- [ ] **The framing, exactly:** an unsigned 32-bit big-endian number, which is the length of the JSON header alone; the header, at most 64 KB; then the JPEGs, in the order and sizes that the header lists
- [ ] `recent` names its gaps in a `gaps` list
- [ ] `mark` takes an optional `at`, a time within the last 30 seconds (default now), and counts back from it. A moment has a `words` list, empty in A1
- [ ] `status` gives `microphone_on` (false in A1) and when the app will stop
- [ ] `session_log` and `speak` are answered `not_available_yet`. They do not close the connection
- [ ] Anything that shows Chen or an agent is there can reset the 60 minutes, through one function that A2 will call
- [ ] The socket is made under umask `0077`, then set to `0600`. Links are never followed when a stale socket is removed or a file is opened
- [ ] Tests for broken JSON, a request that is too long, values out of range, and a caller that sends nothing. None may stop the app or block another caller

### The app
- [ ] **A screen that drops is opened again by itself,** with a limit on tries and a pause between them. Each iPhone dropped once just after it was first opened. Tested
- [ ] `isRestorable = false` on every window
- [ ] Signed with the hardened runtime. The App Sandbox stays off: it would move the app's folder and block A2's helper
- [ ] Paths are quoted everywhere in `build.sh`, as the app's name has a space

### The documents
- [ ] The README is corrected: in A1 the app starts no Python part, because the agents start `glasses-mcp` themselves
- [ ] `TOOLS.md` says 5 seconds for the Pixel, and names `at` where "mark this" is explained

### The plan's two questions
- [ ] Marks and moments belong in GB-8, and the app is called "Gofrado lens": yes to both, by Chen's go

## Can wait
- The small words of a Gofrado screen, in Claude Code, in agy's command-line tool and in the Antigravity app: in GB-9
- How A2's speech part talks to the app: by pipes to a child process, so this socket does not change

## The plan, word for word

### Files (all new, under `app/`; nothing else in the repository changes except BUILD.md's ticks)
- `app/Package.swift`: a Swift package with no outside packages. Targets `LensCore` (all logic, no camera), `GofradoLens` (the app) and `LensCoreTests`
- `app/Sources/LensCore/`: `Names.swift` (phone names and fingerprints), `Ring.swift` (the 30 seconds), `Liveness.swift` (which error, and why), `Pictures.swift` (crop, at most 1,600 pixels and 1 MB), `Moments.swift`, `Socket.swift`, `Protocol.swift`, `Folder.swift` (`0700` and left out of Time Machine)
- `app/Sources/GofradoLens/`: `Capture.swift` (AVFoundation, the picture port only), `Window.swift` (two screens, naming, a menu-bar sign that it runs), `main.swift`
- `app/Info.plist` with a camera entry and no microphone entry; `app/lens.entitlements` with the camera only
- `app/build.sh`: builds and signs `~/Applications/Gofrado lens.app`. The signing identity comes from `LENS_SIGN_IDENTITY` in the environment, so no team ID or signing setting is in the repository

### What the socket carries
- `bridge.sock` in `~/Library/Application Support/Gofrado lens/`, mode `0600`. Each caller's user is checked (`getpeereid`); any other user is refused
- At start: if a socket file answers, another bridge runs and this one says so and stops; if it does not answer, the file is removed
- A request is one JSON line of at most 4 KB. An answer is a 4-byte length, a JSON header, then the JPEGs whose sizes the header lists
- Requests: `status`, `picture` (`source`, `crop`), `recent` (`source`, `seconds`, `max_frames`, `crop`), `mark` (`note`), `moments` (`id`, `source`, `max_frames`)
- Every picture carries `source`, `received_at` (London time) and `age_seconds`. Errors and reasons are the ones in TOOLS.md
- Until GB-10, any glasses picture is answered `not_available_yet`: the app shows the glasses' phone to Chen, but never gives its picture out, and a mark keeps the phone under test only
- The ring keeps 2 frames a second for each named phone, capped by count and by bytes. Nothing is written to disk except names, moments and a log of times and errors
- The app stops after 60 minutes without a call, with a sound 2 minutes before

### How it is tested without a phone or camera (`swift test`, drawn pictures only)
- A fake picture source draws numbered frames, and the app's logic runs on it as if it were a phone
- Tests cover: the ring's time, count and byte limits; locked, unplugged, unnamed and too old; crop and size limits on a drawn picture with known corners; the names file holds no identifier; folder `0700`, file `0600`, and the Time Machine mark read back; the socket round trip, a stale file, a second bridge, a refused user; marks (5 a minute), 7-day clean-up, symlinks not followed; Info.plist and entitlements contain no microphone
- The socket test uses a local file, not the network. `checks/test-hooks.sh` still runs

### What Chen does by hand
- Opens the app from Finder and allows the camera (a new app, so macOS asks again)
- Names each phone once, with only that phone plugged in: glasses' phone or phone under test
- A short checkbox run: both screens; lock (`phone_locked`); unplug (`source_missing`); an unnamed phone shows nothing
- Before GB-9, runs `chmod 700 ~/.gemini`

### Two questions
- Marks and moments in this piece, so that GB-9 is only the Python tools? (My preference: yes)
- Is "Gofrado lens" the name of the app, as the folder is?
