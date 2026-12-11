# Gofrado: plan F, other apps (30 November 2026)
#gofrado/plans

**The chat that reads this note is the lead's: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw**

From the lead, 30 November 2026, 02:17. One of seven plans made from your list of 29 November; all are listed in [[Gofrado - ideas and plans the index from 30 November 2026|Gofrado: ideas and plans, the index (from 30 November 2026)]]. Its questions live in [[Gofrado - questions for you 30 November 2026|Gofrado: questions for you (30 November 2026)]], numbers 24 to 30. Most of it leans on the store of [[Gofrado - plan E Notes as a Zettelkasten 30 November 2026|Gofrado: plan E, Notes as a Zettelkasten (30 November 2026)]].

## What it is for, in your words

- 4: "We should implement Apple Notes, Obsidian integration, and Markdown support now." With: "Use url-x-callback", "One way synchronisation", "Exported notes would be marked and dated", "Can version control be introduced and removed optionally?"
- 21: "We should build a fully-supported Obsidian import/export/management plugin." And: "pick a winner in each individual field and develop the best support for it": Anki, Obsidian, Calendar, RSS
- 22: "Develop a MCP server"

## What is there today (read in the code of 0.44.0)

- **On the phone:** four Shortcuts actions. The app registers no link scheme of its own with iOS. It opens Bear, Anki, Weather, Calendar and Stocks by their links and asks nothing back. No Share extension
- **On the Mac:** Bear through Bear's own command-line server; your vocabulary server; Anki read through AnkiConnect; Anki's deck files read; Gofrado's own decks out as a text file for Anki's Import
- **Feeds:** the papers' public feeds, fetched each hour: headlines, standfirsts and links, never the article. Books from Open Library
- **Markdown:** read from Bear by its headings, and lines written into it. No file anywhere carries a head of its own
- **MCP:** the Mac's service asks two such servers (Bear, your vocabulary server) and is none itself
- **Exchange by files exists already:** a notification may be left for the service as a file in a folder

## From outside (read by my helper on 30 November, in its own words; pages at the foot)

- **Obsidian:** a vault is an ordinary folder of Markdown files, and changes made from outside are picked up. On iOS a vault in iCloud must sit in Obsidian's own folder there. Its link can make a note with text; nothing hands a note's text back. A file's head may carry `tags` and `aliases`; other names are free
- **A plugin** is JavaScript run inside Obsidian, on the phone too. Publishing one needs a licence file, passes checks, and forbids hidden code and telemetry
- **Apple Notes** has no door for another app: no API and no link scheme, by Apple's own engineers. Shortcuts can create a note, add to one and find notes
- **x-callback-url:** one app opens another and is called back; both must be installed, and the other comes to the front. Bear has it; Obsidian in part; Apple Notes not
- **MCP:** a server offers tools, data and prompts, as a child process on the same Mac or over the network. A local one has all its user's reach, so: reading first, and the least it needs

## Two of your lines pull apart

"Now" for three apps, and "one winner in each field". My suggestion: Markdown files are the common ground, since an Obsidian vault is a folder of them. So the first piece is a one-way export, "marked and dated" as you wrote; Obsidian is the winner for small notes; Bear keeps the day; Apple Notes waits.

## Rules of yours it must not break

- The service stays inside your tailnet
- Your vocabulary server is yours. A server of Gofrado's gives nothing of your word bank and writes nothing
- No secret in an exported file, a server's answer or a log
- Finance stays out of anything that calls Claude
- Licences are for a lawyer: a published plugin, anything bundled. No other app's logo goes into Gofrado

## The pieces

None is queued; each waits for an answer.

- [ ] **F1, a thought or note shared as Markdown**, with `id`, `created`, `exported` and `source` at its head. App, small. Question 24
- [ ] **F2, an export folder on the Mac**: one file to a note, a record of what went and when, nothing read back. Mac, middling. After E3; questions 24 and 25
- [ ] **F3, "Send to Obsidian" and "Send to Bear" from the phone**, by their links. App, small to middling
- [ ] **F4, Gofrado's own link scheme**, so that other apps and shortcuts can hand it a thought and be called back. App, middling; the scheme's line in the project is yours to add
- [ ] **F5, Apple Notes through a shortcut of your own**. App, middling. Question 26
- [ ] **F6, version control as a switch on the export folder**. Mac, middling. After F2; question 27
- [ ] **F7, an MCP server beside the service**, on the Mac, reading only. Large. Question 28
- [ ] **F8, your own feeds in the day's reading**. Mac and app, middling to large. Question 30
- [ ] **F9, an Obsidian plugin**, in a repository of its own. Very large. After F2; question 29
- The calendar is in [[Gofrado - plan G time - finding it and claiming it back 30 November 2026|Gofrado: plan G, time: finding it and claiming it back (30 November 2026)]]

## What nobody knows yet

- Whether iOS lets you hand Obsidian's folder to another app: to be tried on your phone
- Whether a shortcut's Notes action runs without Notes coming to the front
- Whether a plugin can be installed by hand, unpublished: not checked

## Pages read

- https://obsidian.md/help/data-storage , https://obsidian.md/help/sync-notes , https://obsidian.md/help/uri , https://obsidian.md/help/properties
- https://docs.obsidian.md/Plugins/Releasing/Submit+your+plugin , https://docs.obsidian.md/Community+directory/Developer+policies
- https://developer.apple.com/forums/thread/813810 , https://support.apple.com/en-us/101583
- https://x-callback-url.com/specification/ , https://bear.app/faq/x-callback-url-scheme-documentation/
- https://modelcontextprotocol.io/specification/2025-06-18/server
