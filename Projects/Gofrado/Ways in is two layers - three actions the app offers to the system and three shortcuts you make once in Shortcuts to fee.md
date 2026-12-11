"Ways in" is two layers: three actions the app offers to the system, and three shortcuts you make once in Shortcuts to feed those actions from a selection, the share sheet and a screenshot. None of the actions has been run yet; they have only been compiled.
**Superseded on 23 November 2026** by "Gofrado: the Shortcuts, set up and tested (23 November 2026)", which has the steps for iOS 27, the new name, the digest automation and a test for each shortcut. Use that note; this one is kept as the record.
# The three actions
| **Action** | **Takes** | **What it does** |
|:-:|:-:|:-:|
| Capture a thought | Thought, Destination | Sends the thought to the Mac without opening the app and says where it went. An unsure thought goes to the inbox. If the Mac is unreachable, it waits on the phone. |
| Read a passage | Passage, optional Title and Link | Opens the Read tab with the words marked. With a Title or Link it is treated as an article; with only a Link, the Mac reads the title. With neither, the app asks for the source at capture. |
| Read a page or screenshot | Picture | Reads the picture on the phone, sends only its text to the Mac, and opens it on the Read tab. No source is set. |
The first two are offered to Siri by name with no set-up: "Capture a thought in Duo" and "Read a passage in Duo".
# Shortcut 1: selected text
This sends whatever you have selected in another app to the Read tab. The action it rests on, Get Selected Text, arrived with iOS 27, and its reach stops at the app in front when it runs. So it must be started while the reading app is on screen, not from inside Shortcuts.
* [ ] New shortcut. A new one lands on "Describe a Shortcut" unless the "Open shortcuts to" setting is switched to the Editor.
* [ ] Add "Get Selected Text".
* [ ] Add "Read a passage" (search "Duo") and set Passage to the selected text.
* [ ] Leave Title and Link empty, and name it, say "Read selection".
* [ ] Give it a trigger that works over another app: the Action button, Control Centre or Back Tap.

⠀To test:
* [ ] In Safari, select a paragraph and trigger it. Duo should open on Read with the words marked.
* [ ] Repeat in Books, then Kindle. Whether each app lets its selection be read is not known; note which do.

## ⠀Shortcut 2: text from the share sheet
This is for a selection shared from any app that has a Share option.
* [ ] New shortcut; in its details turn on "Show in Share Sheet".
* [ ] Limit what it receives to Text, URLs and Safari web pages.
* [ ] Add "Read a passage" with Passage set to Shortcut Input, and Link set to Shortcut Input as a URL.

⠀To test:
* [ ] In Safari, select a paragraph, choose Share from the selection menu, then the shortcut. The passage should open, marked.
* [ ] Capture a word and see whether the article's title is already the source.

⠀I expect the link not to come through with a bare selection, in which case the app simply asks for the source. If so, try sharing the page itself with the text still selected, and take Page Selection, Name and Page URL from "Get Details of Safari Web Page". That recipe is from memory of earlier iOS versions, as are the share-sheet labels above.
Sharing a whole page with nothing selected will not work: the passage would be the address, and a passage is limited to 30,000 characters anyway.
## Shortcut 3: screenshots and photographs
* [ ] New shortcut; "Show in Share Sheet"; receive Images only.
* [ ] Add "Read a page or screenshot" with Picture set to Shortcut Input.

⠀To test:
* [ ] Screenshot a page in Kindle, tap the thumbnail, Share, then the shortcut. Duo should open with the page's text.
* [ ] Check whether the toolbar text or the page number has got into the passage.
* [ ] Share a photograph of a paper page from Photos the same way.
* [ ] Capture a word: the app should ask where it is from.

⠀Siri
* [ ] Say "Capture a thought in Duo", give a thought, and check in Bear that it landed where Siri said.
* [ ] Say "Read a passage in Duo". Dictating a passage is not practical; this only confirms the action is registered.

⠀Say if you want these steps put into section 5 of the Bear note.

