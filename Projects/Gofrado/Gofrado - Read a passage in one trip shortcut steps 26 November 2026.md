# Gofrado: "Read a passage" in one trip, shortcut steps (26 November 2026)
#gofrado/shortcuts

Written by the lead, 26 November 2026, 14:33. For your answer 8 in the plan note (Safari, The Economist, The New York Times, The Washington Post, Apple News, WSJ, the FT's web page). **Nothing here has been run by me: I cannot use Shortcuts on your phone.** The two actions' names and what they give are from Apple's Shortcuts guide and a reference list of actions (sources at the foot). Where a name on your phone differs, write it under the step and I will follow.

## In short

- **Safari, and the FT's page in Safari: one trip is possible today**, with 0.41.0. A shortcut run from Safari's Share button is handed the page itself, and can take the selected words, the page's link and its name in one go (part A).
- **The five apps: not known yet.** What an app hands to a shortcut is the app's choice. A two-minute probe on each tells us (part B), and the second shortcut follows from what you find (part C).

## A. Safari and the FT's page: "Read in Gofrado"

- [ ] Shortcuts → "+" → name it **Read in Gofrado**
- [ ] Tap the "i" at the foot → turn on **Show in Share Sheet** → Done
- [ ] The first block now reads "Receive **Any** input from **Share Sheet**". Tap "Any" → clear all → leave only **Safari web pages**
- [ ] Add the action **Get Details of Safari Web Page**. Set it to: Get **Page Selection** from **Shortcut Input**
- [ ] Add the same action again: Get **Page URL** from **Shortcut Input** (if it offers the step above as its input, tap that and choose Shortcut Input)
- [ ] And once more: Get **Name** from **Shortcut Input**
- [ ] Add Gofrado's **Read a passage**. Passage: **Page Selection**. Title: **Name**. Link: **Page URL**
- [ ] Done

**To use it**

- [ ] In Safari, select the words
- [ ] Tap **Safari's own Share button** in the toolbar, not "Share…" in the bubble over the selection. The bubble shares only the words, and the shortcut is then not offered or is handed no page
- [ ] Choose **Read in Gofrado**

**Not known until you try**

- Whether Page Selection comes empty on some pages (a paper's own reader view, a page with its own selection menu). If it does on the FT, say so here:
- Whether the page's Name carries the paper's name after the title ("… | Financial Times"). Gofrado already takes a paper's name off a title read from a link; whether it does so for a title handed in by a shortcut I have not checked. If the title arrives with the tail, write it here and it goes on the list:

Your notes:

## B. The probe for the five apps: "What is shared"

- [ ] Shortcuts → "+" → name it **What is shared**
- [ ] "i" → **Show in Share Sheet** on; leave "Any"
- [ ] Add the one action **View Content Graph** (it shows what the app handed over, by kind)
- [ ] Done

In each app, on any article, try both ways and note the kinds listed (Text, Rich text, URL, Safari web page, Article, File …):

| App | Words selected, then Share in the bubble | The article's own Share button |
|---|---|---|
| The Economist | | |
| The New York Times | | |
| The Washington Post | | |
| Apple News | | |
| WSJ | | |

Two things to look for:

- **A URL beside the Text** when words are selected. Then one trip is possible for that app (part C).
- **Text that ends with a link**, as The Economist's copied text did this morning. Then one trip is possible too: the shortcut takes the link out of the words.

If an app hands over only the words and nothing else, one trip is not possible from its share sheet, and the two trips stay for that app. I would rather say so than promise it.

## C. The second shortcut, once B is known

A likely shape, to be fixed by what you find:

- [ ] Receive **Text** and **URLs** from the Share Sheet
- [ ] **Get URLs from Input** (Shortcut Input) → the link
- [ ] Gofrado's **Read a passage**. Passage: Shortcut Input. Link: the URL found. Title: left empty, so Gofrado reads it from the link

**Corrected 16:01, after B-46 was built.** The action's Link is a URL, so Shortcuts may refuse a whole shared text there: hand it the address alone, from "Get URLs from Input", as in the steps above. What 0.42.0 adds is in the app's own sheet: a whole shared text pasted into the Link field of "Add an article" leaves the link alone there and fills the title and the paper. If a shortcut does hand the action words round a link, the app takes the link out; whether Shortcuts lets it through can only be seen on your phone.

## One more route, less sure

Shortcuts has a setting **Receive What's On Screen**, for a shortcut run from the Action button, back tap or Siri: Apple names Safari among the apps that support it. It may hand over the page without the share sheet at all. Whether it carries your selection I do not know. Worth one try with "What is shared" set that way, in Safari:

Your notes:

## Sources

- Apple, Shortcuts User Guide: "Understanding share sheet types in Shortcuts" (the tip about View Content Graph; "Safari web pages" as a type, also from the Safari view inside other apps) and "Receive what's onscreen"
- matthewcassinelli.com, "Get Details of Safari Web Page": page contents, page selection, page URL and name; only when the shortcut is run from Safari's share sheet