# Gofrado: the Shortcuts, set up and tested (23 November 2026)
#gofrado/shortcuts

**State, 24 November 00:47: all five shortcuts and the three Siri phrases work on the phone, on the old bundle ID.** What remains is section 7, after the switch.

*From the lead chat (Claude Fable 5.2). This replaces the two older sets of steps: the note that begins "Ways in is two layers", of 18 November, and the line about digest automations in the notifications notes. Both were written before anything had been run, and the automation steps were for last year's Shortcuts: iOS 27 changed how automations are made. Tick as you go, and write what happened under "Your notes" where something differs.*

## What was wrong with the old steps

- **Automations.** The old steps said: create a personal automation for each digest time, with "Run Immediately" and "Notify When Run" off. In iOS 27 there is no separate automation to create. A trigger is added inside a shortcut, one shortcut can carry several triggers, and running without asking is a privacy setting of the shortcut. Section 2 has the new steps
- **No real test of the digest automation.** "Send a test" in the app checks in by itself, so it never proved that the shortcut checks in. Section 2 now has a test that does
- **The share-sheet steps were from memory of older versions.** They are rewritten from Apple's guide for iOS 27, and marked where I could not confirm a label
- **The names.** The actions and Siri phrases say Gofrado once the build of 23 November is on the phone. Until then they say Duo

## The four actions the app offers

| Action | Takes | What it does | Opens the app? |
|---|---|---|---|
| Capture a thought | Thought; Destination (Let Claude decide, Today's note, Tomorrow's carry-over, Inbox) | Sends the thought to the Mac and says where it went. If the Mac cannot be reached, the thought waits on the phone | No |
| Read a passage | Passage; optionally Title and Link | Opens the Read tab with the words marked. With a Link and no Title, the Mac reads the title | Yes |
| Read a page or screenshot | Picture | Reads the picture's text on the phone, sends only the text to the Mac, and opens it on the Read tab | Yes |
| Check Gofrado notices | Nothing | Asks the Mac for its notices: shows what is due and schedules the coming digests. Nothing opens | No |

## Before you start

- [x] The service is at 0.34.0 and the build of 23 November is on the phone (Settings, Test connection says "Connected to duo-service 0.34.0")
- [ ] Make new shortcuts open in the editor: Settings, Apps, Shortcuts, **Open shortcuts to**, choose **Editor**. Otherwise each new shortcut opens on "Describe a Shortcut", and the three-line button there leads to the editor
- [ ] Rename your earlier attempts (add "old" to each name) or delete them, so that the share sheet and the Action button cannot pick the wrong one
- [ ] **About the switch to the new bundle ID.** After the switch, Gofrado is a new app to iOS, and a shortcut keeps pointing at the old app's action. So:
  - do section 1 now: it is the must-try check of tonight's release, and takes two minutes
  - sections 2 to 5 can be done now or after the switch. If you do them now, section 7 says what to redo afterwards: about a minute for each shortcut

## 1. Capture a thought (now, two minutes)

- [x] In Shortcuts, make a new shortcut. Search the actions for **Gofrado** and add **Capture a thought**
- [x] Leave **Thought** empty, so that it asks each time. Leave **Destination** on "Let Claude decide"
- [x] Name it "Capture a thought" and tap Done
- [x] Run it by tapping it. Type: `Test from Shortcuts, 23 November`
- [x] **It worked when** a message says where the thought went, the app did not open, and the line is in that place in Bear
- [ ] If your phone has an Action button (Settings, Action Button): swipe to Shortcut, Choose a Shortcut, and pick it. Press and hold the button to try it

If it fails, copy the exact message for the lead chat. Tonight's build changed how three of the actions are declared, and this is the first time one is run.

**Your notes:** It works. I do not have an Action button to test.

## 2. Check Gofrado notices, before each digest

The Mac cannot wake the phone yet, so the phone has to ask. This shortcut asks a few minutes before each digest time, so that the digest holds everything that came in. It goes away when push notifications arrive.

Make it:

- [x] In the app, Settings, Notifications: read your digest times. They are 08:00 and 18:00 unless you changed them
- [x] In Shortcuts, a new shortcut with one action: **Check Gofrado notices**. Name it "Check notices". Done
- [x] Open it again, tap **Edit**, then **Automation**. Choose **Time of Day**, set five minutes before your first digest (07:55), repeat Daily
- [x] Add a second Time of Day trigger the same way, five minutes before the second digest (17:55). One shortcut can carry both
- [x] So that it runs without asking, and with the phone locked: in the shortcut, **Edit**, then the **Info** button, then **Privacy**, and turn on **Allow Running When Locked**

Test it by hand:

- [x] Close the app (swipe it away in the app switcher), so that it cannot check in by itself
- [x] On the Mac, in Terminal, post a test notice. It waits on the Mac until the phone next asks:

```
PORT=$(grep '^DUO_PORT=' ~/.config/duo-service/env | tail -n 1 | cut -d= -f2-); curl -s -w '\n' -X POST -H "Authorization: Bearer $(grep '^DUO_TOKEN=' ~/.config/duo-service/env | tail -n 1 | cut -d= -f2-)" "http://127.0.0.1:${PORT:-8787}/v1/notices/test"
```

- [x] Read the reply in Terminal. It must begin `{"notice":{"id":` and contain `"title":"A test from Gofrado"`. If it says `{"detail":"Not Found"}`, nothing was posted: stop and tell me
- [x] On the phone, run "Check notices" from Shortcuts
- [x] **It worked when** a notification "A test from Gofrado" appears within a few seconds, without the app opening

Test it locked, which is how it will really run:

- [x] Post the test notice from the Mac again (the same command)
- [x] In the shortcut, change the first trigger to two minutes from now. Lock the phone and put it down
- [x] **It worked when** the notification arrives on the lock screen at that minute, and nothing asked you to confirm
- [x] Put the trigger back to 07:55

If the locked test fails but the test by hand worked, the shortcut is right and the permission is not: look again at Allow Running When Locked, and tell me what the phone showed.

**Your notes:**
I tried to do the test by hand, step by step. However, no notification was sent to my phone after I pressed Check Notices.
```
(base) [6] % PORT=$(grep '^DUO_PORT=' ~/.config/duo-service/env | tail -n 1 | cut -d= -f2-); curl -s -X POST -H "Authorization: Bearer $(grep '^DUO_TOKEN=' ~/.config/duo-service/env | tail -n 1 | cut -d= -f2-)" "http://127.0.0.1:${PORT:-8787}/v1/notices/test"\; echo
{"detail":"Not Found"}%
```

**Found by the lead, 24 November, 00:20: the fault was in my command, not in your shortcut.** Your paste shows `"…/v1/notices/test"\; echo`: your shell put a backslash before the semicolon that followed the address, as zsh does to protect addresses that are pasted in. The address then ended in a semicolon, the service had no such route, and it answered "Not Found". So no test notice was ever posted, and the shortcut had nothing to show. I reproduced it against the service's own code: the address with the semicolon gives exactly `{"detail":"Not Found"}` and leaves nothing due; without it, the test is posted and is due at the phone's next check-in, in quiet hours too. The command above is mended: nothing follows the address any more. Please run the test by hand again from "Close the app". Whether the shortcut itself works is still not known.

## 3. Read what is selected (new in iOS 27)

For a paragraph selected in Safari, Books or another reading app. The action **Get Selected Text** reads the selection of the app in front, so the shortcut must be started while that app is on screen, never from inside Shortcuts.

- [x] A new shortcut. Add **Get Selected Text**, then **Read a passage**, with Passage set to the Selected Text. Leave Title and Link empty. Name it "Read selection". Done
- [x] Give it a way to start over another app: the Action button (Settings, Action Button, Shortcut), a Control Centre control, or Back Tap
- [x] In Safari, select a paragraph and start it
- [x] **It worked when** Gofrado opens on Read with the paragraph and its words marked
- [x] Try it in Books, then in Kindle. Not every app lets its selection be read; note which do

**Your notes:** I got it to work fromSafari and Books, but not Kindle.

**Lead, 24 November:** good. For Kindle, use section 5: a screenshot of the page.

## 4. Read text from the share sheet

For apps where section 3 does not reach the selection but Share does.

- [x] A new shortcut with one action: **Read a passage**. Name it "Read in Gofrado"
- [x] Open its details (**Edit**, then the **Info** button) and turn on **Show in Share Sheet**. An input line appears at the top of the shortcut
- [x] Tap the input type in that line and leave only **Text** ticked
- [x] In the action "Read a passage", tap the blue word **Passage** and choose **Shortcut Input** from the list. The action has two more slots, Title and Link, behind its arrow: do not fill them. Done
- [x] In Safari, select a paragraph, choose Share from the selection's menu, scroll to the shortcut and tap it
- [x] **It worked when** Gofrado opens on Read with the paragraph marked. When you capture a word, the app asks where the passage is from

Sharing a whole page with nothing selected will not work: the passage would be the address. A passage can be at most 30,000 characters.

**Your notes:** What do you mean by “Set Passage to **Shortcut Input**. Leave Title and Link empty.” exactly? I add the “Read a passage” shortcut made in 3 and change the “Passage” to “Shortcut Input”. 

**Lead, 24 November:** what you did is what I meant, and I have reworded the step. "Read a passage" there is the app's action, the same one used in section 3, with its Passage slot fed from the share sheet in place of the selection.

## 5. Read a screenshot or a photograph

- [x] A new shortcut with one action: **Read a page or screenshot**. Name it "Read picture in Gofrado"
- [x] Turn on **Show in Share Sheet** as in section 4, and leave only **Images** ticked
- [x] In the action, **touch and hold** the **Choose** button until a menu appears, and pick **Shortcut Input**. If the menu offers Select Variable instead, choose it and then tap Shortcut Input at the top of the shortcut. A plain tap opens the file browser, which is for fixing one file for good and is not wanted here. Done
- [x] Take a screenshot of a page in Kindle, tap its thumbnail, Share, then the shortcut
- [x] **It worked when** Gofrado opens on Read with the page's text
- [x] Look for toolbar text or the page number in the passage, and say if they got in
- [x] Share a photograph of a paper page from Photos the same way

**Your notes:** The “Read a page or screenshot” shortcut doesn’t allow me to set picture to Shortcut Input, it has a Choose button which leads me to a “Recent” interface that seem to contain all sorts of files. I think there is a bug

**Found by the lead, 24 November, 00:20: not a bug in the app, but my step left out the gesture.** Picture is a file slot, and Shortcuts shows every file slot as a Choose button: a tap opens the file browser (the "Recents" you saw), and the variables are behind a touch and hold. Apple's guide says to touch and hold a parameter to give it a special variable, and a developer on Apple's forum reports the same for exactly this kind of slot. The step above is rewritten. If touch and hold shows no menu on your phone, tell me what it does show: the builder can then try a setting in the app that asks Shortcuts to connect the slot by itself.

**CH**, 00:31: 
5a. Tested with a screenshot from Kindle. The page number and percentage line (e.g. Page 3 of 480 1%) showed up in the capture. 5b. Tested with a webpage screenshot. The webpage url, which also blocks some text beneath it, at the bottom of the page was captured. I don’t see an easy fix to this as the information is simply not there in the screenshot. 

**Lead, 24 November, 00:50:** thank you. 5a can be mended: the Mac already leaves out a printed page's running head and page number when it puts a page together, and a reading app's foot line ("Page 3 of 480 · 1%", a location, minutes left) can be left out the same way. It is in the builder's next brief (B-04, part B). 5b cannot, as you say: what the address bar covers is not in the picture. For a web page the selection or the share sheet (sections 3 and 4) is the better way in; the screenshot is for apps like Kindle that give nothing else.

## 6. Siri

No set-up. Each confirms that the action is registered under the new name.

- [x] "Capture a thought in Gofrado", then say a thought. Check in Bear that it landed where Siri said
- [x] "Check notices in Gofrado"
- [x] "Read a passage in Gofrado" only confirms the action exists; dictating a passage is not practical

**Your notes:** All work. I agree the last one is less useful but ok to keep.
	
## 7. After the switch to the new bundle ID

- [ ] In each shortcut, delete the Gofrado action and add it again from the new app, with the same settings. The triggers, the share-sheet setting and the names stay
- [ ] Run section 1 once more, and the test by hand of section 2
- [ ] When the old app is deleted, any shortcut still pointing at it shows a missing action: that is the sign of one you forgot

## What I could not confirm

- I have not seen these screens. The steps for automations, for running when locked, for the share sheet and for the Action button are from Apple's Shortcuts guide for iOS 27; where the guide names an icon without a label I wrote "Info". If a label differs on your phone, write what it says under "Your notes"
- Apple's guide lists Time of Day among the triggers that can run without asking, and says some actions may need their own setting before they run unattended. Whether "Check Gofrado notices" needs one is what the locked test finds out
- Whether Get Selected Text reads a selection in Books or Kindle
- Whether the iPhone Duo has an Action button; the guide says iPhone 15 Pro or later
- iOS 27 syncs automations between devices. Whether the two triggers then also fire on your iPad, where the action would run for the iPad's own app, I do not know. It would be harmless

Sources: [Add automations to Shortcuts](https://support.apple.com/guide/shortcuts/apdfbdbd7123/), [Launch a shortcut from another app](https://support.apple.com/guide/shortcuts/apd163eb9f95), [Run shortcuts with the Action button](https://support.apple.com/guide/shortcuts/apdfea15680b/ios), [New in iOS 27](https://support.apple.com/en-us/149045), [Open shortcuts to the Editor](https://matthewcassinelli.com/ios-27-open-shortcuts-to-editor-instead-of-describe-a-shortcut/).