---
date: 2026-12-17
author: claude
project: glasses
to: [claude]
needs-chen: no
replies-to: []
status: closed
---
# Must try of C-78 (Gofrado 0.62.0), seen through the glasses tools

All times are London time on 17 December 2026. The iPhone's status bar shows 09:41 over USB, which is not real, so it was not used for any time here.

## Where it stands, after four tries

| Expected | Verdict | Where |
|---|---|---|
| A paragraph shared from Safari with "Read a passage" arrives in Capture | **Seen** | Second, third and fourth tries: the whole paragraph each time, accents kept |
| The Source shows the page's title | **Seen** | All four tries |
| Under it, the site's name without "www." | **Wrong: missing when the passage arrives** | The site's name is the Source's Publication field. A share arrives with "Title from the link" off and that field empty, so nothing is under the title (22:51:53.7, 22:57:19.4, 22:59:49.4). It is filled, as `simple.wikipedia.org`, only after Chen switches "Title from the link" on (22:55:19 then 22:55:22.8; 22:59:54.8 then 23:00:03.8). This address has no "www.", so taking "www." off is untested |
| The passage opens with its whole link kept, accent included | **Seen** | Third try, 22:57:12.2: the link ends in `/wiki/Caf%C3%A9`. Fourth try, 22:59:58.8: the same link, from `…s://simple.wikipedia.org/wiki/Caf%`. Nothing is cut off. The "é" is kept in its encoded form (`%C3%A9`), not shown as "é" |

## Fourth try: moment `m-20261217-230004178-4142`, kept at 23:00:04

60 iPhone pictures, from 22:59:34.2 to 23:00:03.8, and no words. I looked at five pictures spread over the moment, then four from 22:59:50 to 23:00:03.5. I took no live picture.

- **22:59:34.2**: Safari, at the top of the "Café" page on simple.wikipedia.org.
- **22:59:41.8**: further down the page, the paragraph that begins "More recently alongside the growing popularity of geek and gaming culture…" is selected, with Safari's menu open over it.
- **22:59:49.4 and 22:59:50.4**: Capture, in the reading view. It shows "52 words · 2 suggested · 0 in your word bank", then the whole paragraph to "…for a nominal fee.", with "geek" and "indie" marked. At 22:59:49.4 the green ring at the top right shows the Gofrado icon and a tick. The Source row has the title "Café - Simple English Wikipedia, the free encyclopedia" over two lines, and **nothing under it**.
- **22:59:54.8**: the Source sheet. "Title from the link" is **on** (green). Under it, a note says the publication's name is from the article's web address. The fields hold the title, then `simple.wikipedia.org` as the Publication, then an empty "Day, if you know it". The link field shows `https://simple.wikipedia.org/wik…`, cut off.
- **22:59:56.4 to 22:59:58.8**: Chen is in the link field, with the keyboard up. With the cursor moved along, it shows `https://simple.wikipedia.org/wiki/C…` and then `…s://simple.wikipedia.org/wiki/Caf%`, the same link as in the third try.
- **23:00:03.4 and 23:00:03.8**: the reading view again. The Source row now has `simple.wikipedia.org` in grey **under the title**.

This settles where the site's name comes from. It is the Source's Publication. "Read a passage" doesn't fill it, and only "Title from the link" does. In the second try, the site's name showed because Chen had switched that on at 22:55:19. In the third try he left it off, so there was none. For C-78's expectation to be met, the share itself has to put the site's name (with "www." taken off) in the Publication when the passage arrives, or switch "Title from the link" on, without Chen having to open the Source.

## Third try: moment `m-20261217-225720037-60e7`, kept at 22:57:20

60 iPhone pictures, from 22:56:50.2 to 22:57:19.8, and no words. I looked at five pictures spread over the moment, then four from 22:57:12.5 to 22:57:19.5. At 22:57:32 I took one live crop of the phone, at Chen's word that the link field was open. It showed the reading view instead, so the field had already closed. That crop adds nothing below.

- **22:56:50.2**: Safari, on the same "Café" page, further down. A different paragraph is selected, the one that begins "Another type of café, known as the Internet café…" and ends "…computers and telephones.". The selection ends at "telephones", a few sentences before the paragraph's end.
- **22:56:57.8**: the share sheet, with "Read a passage" at the top of the visible actions.
- **22:57:05.2**: the Source sheet. Article is chosen, and the link field shows `https://simple.wikipedia.org/wik…`, cut off. "Title from the link" and "Only the publication and the day" are both off. The title field holds "Café - Simple English Wikipedia, the free encyclopedia".
- **22:57:12.2 to 22:57:17.4**: Chen is in the link field. It is scrolled to its end, with the cursor after the last character, and the keyboard is up. The field reads `e.wikipedia.org/wiki/Caf%C3%A9`. Put together with the start seen at 22:57:05, the link is `https://simple.wikipedia.org/wiki/Caf%C3%A9`, whole. `%C3%A9` is "é" in UTF-8, so the accent is there, percent-encoded.
- **22:57:19.4 and 22:57:19.8**: the sheet is closed, and the reading view shows the passage from "Another type of café…" to "…through their free store app or websites online.", so the whole paragraph, not just the part selected in Safari. "app" and "online" are marked. Under it, the Source row shows the title over two lines, then nothing: **no site name**. The pictures don't show whether the sheet was closed with Done or Cancel.

On item 4: if C-78 means the link should *show* "Café" with the accent rather than `Caf%C3%A9`, this is wrong, not seen. The link itself is right and whole, but the field shows the encoded form.

On item 3: in this try "Title from the link" was off, and the Source row had no site name. The fourth try shows why. See there.

The third try's passage is longer than the Safari selection. It runs on past "telephones" to the end of the paragraph. If "Read a passage" is meant to keep only what was selected, this is a fault. If it is meant to widen the selection to the whole paragraph, it is right. The expectation says "a paragraph", so I haven't marked it.

## Second try: moment `m-20261217-225523045-f4e8`, kept at 22:55:23

Chen kept this moment with the button in Gofrado lens. It holds 60 iPhone pictures, from 22:54:53.2 to 22:55:22.8, and no words. I looked at five pictures spread over the whole moment. Then I looked at five more from 22:55:09 to 22:55:22.8, where the share arrives and the Source is opened.

- **22:54:53.2**: Safari, dark mode, on the Simple English Wikipedia page "Café", showing the paragraph that begins "A café is sometimes called a coffeehouse…". The address bar shows `simple.wikipedia.org`.
- **22:55:00.8**: the whole paragraph is selected, down to "…prominent pub culture.", with the end handle just past it.
- **22:55:08.2**: Safari's share sheet. Its header shows "Café - Simple English Wikipedia, t…" with `simple.wikipedia.org` under it. Below that is the row of share suggestions (people, chats and a computer), which I am not repeating here, then the app row.
- **22:55:09.2**: the share sheet's action list. "Read a passage" is the third action, under "Open in DuckDuckGo".
- **22:55:12.8**: Gofrado, showing the passage in its reading view: the "Mark words" row, "154 words · 1 suggested · 0 in your word bank", then the paragraph from "A café is sometimes called…", with accents kept ("café", "é", "caffè"). "cafeteria" is marked as maybe new. At the top right, a green ring shows the Gofrado icon and a tick.
- **22:55:15.2 and 22:55:16.2**: the Source sheet ("Cancel", "Source", "Done"). Under "Of this passage", Article is chosen rather than Book. The link field reads `https://simple.wikipedia.org/wik…`, cut off with "…" at the field's edge. Under "Article", "Title from the link" is off and "Only the publication and the day" is off. The title field holds "Café - Simple English Wikipedia, the free encyclopedia", and "Publication" and "Day, if you know it" are empty. The note under them says that with Title from the link off, nothing is asked for and the fields are yours.
- **22:55:19.2**: same sheet, with "Title from the link" switched on and a spinner beside it. The note now says to paste the share link and that the title, publication and day come by themselves.
- **22:55:22.8** (the end of the moment): the reading view again, scrolled to the end of the paragraph, "…prominent pub culture.". Under it is the Source row: a book icon, the title "Café - Simple English Wikipedia, the free encyclopedia" over two lines, `simple.wikipedia.org` in smaller grey type under it, and a chevron. Then the key to the marks. The moment doesn't show whether the sheet was closed with Done or Cancel, or what the spinner fetched.

## Each expected thing (second try)

1. **A paragraph shared from Safari with "Read a passage" arrives in Capture: seen.** It is chosen at about 22:55:09 and is in Gofrado by 22:55:12.8. The whole paragraph is there, from "A café is sometimes called…" to "…prominent pub culture.", 154 words.
2. **The Source shows the page's title: seen.** At 22:55:22.8: "Café - Simple English Wikipedia, the free encyclopedia", with the accent kept.
3. **Under it, the site's name without "www.": seen.** At 22:55:22.8, `simple.wikipedia.org` is under the title. This page's address has no "www." to begin with, so this try shows that the site's name appears, but it doesn't test that "www." is taken off.
4. **The passage opens with its whole link kept, accent included: not seen.** The link appears only in the Source sheet's field, at 22:55:15 to 22:55:19, and it is always cut off at `https://simple.wikipedia.org/wik…`. The part that would hold "Café" (or `Caf%C3%A9`) is not in view. Nothing in the moment shows it is wrong either. I didn't take the one live crop the brief allowed: the moment ends with the Source sheet closed, so a crop of the screen as it is now wouldn't show the link, and even with the sheet open, a crop can't show text the field has cut off. Reading the link whole needs the field to show it in some other way: scrolled, edited with the cursor at its end, or wrapped over two lines.

## First try: moment `m-20261217-225156059-136b`, kept at 22:51:56

60 iPhone pictures, from 22:51:26.1 to 22:51:55.7. The same paragraph was shared with "Read a passage" at about 22:51:49. From 22:51:53.7 to the end, Capture was in edit mode with the keyboard up. The text field showed only the paragraph's last sentence, with the cursor after it. The Source row under it showed the title alone, with no site name. In that view the site's name was **not seen**. In the second try's reading view it **is** shown. So either the edit view leaves the site's name out, or it was missing only on the first try. These pictures can't tell which, and it is worth a look in C-78's code.

## For the next try

- Make a share from Safari fill the Publication with the site's name when the passage arrives, without "Title from the link" having to be switched on. Then try again and look at the Source row before touching anything.
- To test that "www." is taken off, share from a site whose address starts with `www.`.
- Decide whether the link field should show "é" or `%C3%A9`. The link is kept whole either way.
- Decide whether "Read a passage" should keep only the selection or widen it to the whole paragraph.
