# Gofrado: the Google Drive client and the camera try, your steps (19 December 2026)
#gofrado/plans

**Kept by the Claude lead** (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD), for answers 398 and 399. Neither blocks anything tonight.

## 1. The Google Drive sign-in client for Android (answer 398)

**Done by you at 22:36 on 19 December**, in the Gofrado project you set up on 18 December (project, Drive API, consent screen with `drive.file`, the iPhone's client: `team/plans/2026-12-18/google-drive-design-claude.md` §5). The steps below are kept for a release key's second client.

Android has no client secret: Google recognises the app by its package name and the fingerprint of the key that signs it. Nothing is copied into the app or into a note.

**The fingerprint**, on `uranus` as `chen` (your Pixel builds are debug builds from `~/Code/android-try`, signed by your own debug key):
- [x] `keytool -list -v -keystore ~/.android/debug.keystore -alias androiddebugkey -storepass android | grep SHA1`
- [x] Keep the `SHA1:` line on screen for step 6 (it's a public fingerprint, not a secret)
```
SHA1: FA:39:84:16:AC:9D:3A:20:CC:74:52:D3:6F:B3:B1:DE:B0:16:DD:2A
```

**In the Google Cloud console** (console.cloud.google.com; Google has been renaming these menus, so the labels may differ a little):
- [ ] 1. Pick the project the iPhone's Google work lives in, if there is one, otherwise make a project "Gofrado". The same project matters: with the per-file permission, files one Gofrado app makes can be read by the others in the project
- [x] 2. APIs & Services › Library › **Google Drive API** › Enable
- [x] 3. Google Auth Platform (formerly "OAuth consent screen") › Branding: app name Gofrado, your support address
- [x] 4. Audience: **External**, status **Testing**, add your own Google account as a test user
- [x] 5. Data access › Add scope: **`.../auth/drive.file`** (Gofrado sees only the files it makes or you open with it). agy's brief will confirm the scope
- [x] 6. Clients › Create client › type **Android**: name "Gofrado Android (debug)", package name **`com.gofradoapp.gofrado`**, the SHA-1 from above › Create
- [x] 7. Tell the lead "Drive client done". No ID needs passing on

**Later:**
- [ ] When the Pixel gets a release key (or builds come from another machine), add a second Android client with that key's SHA-1; the debug one stays
- [ ] If the Pixel asks you to sign in to Google again about every 7 days, that is the Testing status: switch Audience to **In production**. `drive.file` is a non-sensitive scope, so as far as the lead knows Google asks for no review (to be checked then)

## 2. The camera try on your Pixel (answer 399)

agy, as Android lead, briefs and builds the try first; these steps are for when its report says it's ready. The try installs as **its own app beside Gofrado**, so Gofrado and its data on the phone are untouched.

**Install**, on `uranus` as `chen`, one line at a time (the try's branch name comes in agy's report):
- [x] `cd ~/Code/android-try && git fetch origin`
- [x] `cd ~/Code/android-try && git checkout <the try's branch>`
- [ ] `cd ~/Code/android-try && ./gradlew --no-daemon installDebug`
- [ ] Open "Gofrado camera try" on the Pixel on Wi-Fi: the first scan fetches Google's document scanner once

**The pages:** six, from three books:
- [ ] a cover
- [ ] a contents page
- [ ] a dense page of text
- [ ] a page with your highlighter and pencil marks
- [ ] a page near the spine, where it curves
- [ ] a page in poor light

**For each page:**
- [ ] Scan it once with each road (ML Kit with Google's scanner, then Tesseract); the try shows both texts side by side and saves them with the time each took
- [ ] Note what looks wrong; the try's own sheet counts wrong words against the text you correct once

**Decide** (in the lead's chat, or here):
- [ ] (a) ML Kit with Google's scanner; (b) Tesseract; or (c) ML Kit's text reading with a camera screen of our own
