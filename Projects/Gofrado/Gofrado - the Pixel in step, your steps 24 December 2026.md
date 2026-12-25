# The Pixel in step with your other devices: your steps
#gofrado/start

**By the Claude lead** (https://claude.ai/code/session_01AyWSDZnVPQVfNzDM6NvZyT), 14:40 UTC. No hurry. agy has checked all of it at once and passed it. Until you turn it on, nothing leaves the Pixel.

## Before (1 min, on the Pixel)

- [x] Settings, "Export everything", and save the file. It is your way back

## Install (6 min, on the MacBook, the Pixel plugged in)

- [x] First Gofrado itself. What the phone holds stays:
```
cd /Users/chen/Code/android && git fetch origin && git switch --detach 574e47e7 && git log --oneline -1
```
- [x] It says `574e47e` (all of tonight's but the large text; the newest whose whole suite has been run)
- [ ] Say where Java is (Android Studio brings one; needed once in each window):
```
export JAVA_HOME="/Applications/Android Studio.app/Contents/jbr/Contents/Home"
```
```
./gradlew --no-daemon installDebug
```
- [ ] Then the camera try, an app of its own beside it; it touches nothing of Gofrado's:
```
git switch --detach origin/piece/A-475 && ./gradlew --no-daemon :cameratry:installDebug && git switch main
```
- [ ] `BUILD SUCCESSFUL` both times. If git says that you have changes of your own in that folder, stop and paste it to me

## Turn it on (4 min, on the Pixel)

- [ ] Settings opens with "Keep in step" at the top, on Off, and "Dropbox" under it
- [ ] "Sign in to Dropbox", "Open Dropbox", sign in with **the same Dropbox account as your iPhone**, paste the code, "Use this code": "Signed in to Dropbox."
- [ ] Tap the Dropbox row under "Keep in step". A box counts what would come, change, be removed and be sent. **Nothing has moved yet**
- [ ] **If "removed" is not 0 and you did not expect it: Cancel,** and tell me the four numbers
- [ ] Otherwise "Keep in step". The line says "In step with Dropbox at" and the time

## Try (4 min)

- [ ] Your books and thoughts from the iPhone are in the Pixel's Library and Notes, without closing the app
- [ ] A thought on the Pixel; a few seconds later open Gofrado on the iPhone: it is there
- [ ] A thought on the iPhone; open Gofrado on the Pixel: it is there
- [ ] Library, remove a book you do not need: it goes to "Recently Deleted" for 30 days. Bring it back: it stands on the iPhone too

## Known

- If you have said on the iPhone that two cards are not the same, the Pixel says that a change is waiting. It leaves that answer untouched in Dropbox

## The camera try (10 min): which reader of text

"Gofrado camera try" shows the same picture read twice: ML Kit (Google's, on the phone) above, Tesseract below. Nothing is saved or sent.

- [ ] "Made-up page 1", then "Made-up page 2": write down "letters wrong in a hundred" and the milliseconds, for both
- [ ] "Choose a photo": a paperback page lying flat by day
- [ ] The same page held as you read, curved, by lamp light
- [ ] Footnotes or an index; and a page with italics and dates
- [ ] A Japanese or Chinese page, with its chip chosen first (Tesseract has English only here)
- [ ] The first page again through "Scan a page": does Google's straightening help
- [ ] **Your verdict, one line:** which reader

**Your notes:**
