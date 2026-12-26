# The Pixel in step with your other devices: your steps
#gofrado/start

**By the Claude lead** (https://claude.ai/code/session_01AyWSDZnVPQVfNzDM6NvZyT), 14:40 UTC. No hurry. agy has checked all of it at once and passed it. Until you turn it on, nothing leaves the Pixel.

## Before (1 min, on the Pixel)

- [x] Settings, "Export everything", and save the file. It is your way back

## Install (6 min, on the Linux machine, the Pixel plugged in there and unlocked)

Brought up to date 25 December, 03:54 UTC, from what you met tonight. **Not on the MacBook** (no Java, no Android tools), and **as `chen`, not `titania`:** the folder is yours since 19 December.

- [x] Sign in:
```
ssh chen@uranus
```
- [x] Fetch it. The last line begins with `574e47e`, the newest version whose whole suite has been run:
```
cd ~/Code/android-try && git fetch origin && git checkout --detach 574e47e7 && git log --oneline -1
```
- [x] The Pixel is seen, as `device`:
```
/opt/android-sdk/platform-tools/adb devices
```
- [ ] Install Gofrado. What the phone holds stays. It ends in `BUILD SUCCESSFUL`. **If you saw that before 03:50, tick it.** The folder now stands on the camera try, so to run it again, fetch first (the line above):
```
ANDROID_HOME=/opt/android-sdk ./gradlew --no-daemon installDebug
```
- [ ] **If it says `INSTALL_FAILED_UPDATE_INCOMPATIBLE`: stop,** and paste it to me. Do not uninstall Gofrado: that deletes what the Pixel holds

**The camera try, an app of its own: installed 03:53.** It was refused at first, because the one before it, of 20 December, has a higher version number (3000 over 1).

- [x] Remove the old one. Copy the whole name: with `.cameratry` at its end it is the try, without it it is Gofrado. It says `Success`:
```
/opt/android-sdk/platform-tools/adb uninstall com.gofradoapp.gofrado.cameratry
```
- [x] Install the new one. It says `Success`:
```
/opt/android-sdk/platform-tools/adb install ~/Code/android-try/cameratry/build/outputs/apk/debug/cameratry-debug.apk
```

## Turn it on (4 min, on the Pixel)

- [x] Settings opens with "Keep in step" at the top, on Off, and "Dropbox" under it
- [x] "Sign in to Dropbox", "Open Dropbox", sign in with **the same Dropbox account as your iPhone**, paste the code, "Use this code": "Signed in to Dropbox."
- [x] Tap the Dropbox row under "Keep in step". A box counts what would come, change, be removed and be sent. **Nothing has moved yet**
- [x] **If "removed" is not 0 and you did not expect it: Cancel,** and tell me the four numbers
- [x] Otherwise "Keep in step". The line says "In step with Dropbox at" and the time

## Try (4 min)

- [x] Your books and thoughts from the iPhone are in the Pixel's Library and Notes, without closing the app
> I don't see the books synced over from iPhone to Pixel.
- [ ] A thought on the Pixel; a few seconds later open Gofrado on the iPhone: it is there
> The Pixel-to-iPhone sync is not automatic. Also, there is a lasting "error" that says "1 change from another device is waiting to be used" However it is not clear what is this "1 change"

    - **The lead, 25 December:** as built, not as you would expect. Gofrado syncs when it comes to the front and two seconds after a change made on that same device. A phone that is already open does not look. Until that is changed: leave Gofrado on the iPhone and open it again. A change is designed, and agy is reading it (`team` `plans/2026-12-25/while-gofrado-is-open-claude.md`)
- [x] A thought on the iPhone; open Gofrado on the Pixel: it is there
> An iPhone thought will trigger a Dropbox in step, which will bring previously Pixel messages that weren't synced. 
- [x] Library, remove a book you do not need: it goes to "Recently Deleted" for 30 days. Bring it back: it stands on the iPhone too

## Known

- If you have said on the iPhone that two cards are not the same, the Pixel says that a change is waiting. It leaves that answer untouched in Dropbox

## The camera try (10 min): which reader of text

> **Claude lead, 25 December, 20:30:** leave this one. A robot does the measuring (A-557), and I come back with the figures.

"Gofrado camera try" shows the same picture read twice: ML Kit (Google's, on the phone) above, Tesseract below. No picture or text is saved, and the app has no way onto the network. Google's reader keeps usage records of its own inside the app; they go when the app goes.

- [ ] "Made-up page 1", then "Made-up page 2": write down "letters wrong in a hundred" and the milliseconds, for both
- [ ] "Choose a photo": a paperback page lying flat by day
- [ ] The same page held as you read, curved, by lamp light
- [ ] Footnotes or an index; and a page with italics and dates
- [ ] A Japanese or Chinese page, with its chip chosen first (Tesseract has English only here)
- [ ] The first page again through "Scan a page": does Google's straightening help
- [ ] **Your verdict, one line:** which reader

**Your notes:**
