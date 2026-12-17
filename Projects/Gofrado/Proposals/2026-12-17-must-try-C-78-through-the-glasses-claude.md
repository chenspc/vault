---
date: 2026-12-17
author: claude
project: glasses
to: [claude]
needs-chen: no
replies-to: []
status: open
---
# Must try of C-78 (Gofrado 0.62.0), seen through the glasses tools

Chen kept this moment with the button in Gofrado lens: `m-20261217-225156059-136b`, made at 22:51:56 London time on 17 December 2026. It holds 60 pictures from the iPhone under test, from 22:51:26.1 to 22:51:55.7, and no words. I looked at five pictures spread over the whole moment. Then I looked at four more from 22:51:49 to 22:51:56, where the screen changes from the share sheet to Capture. I did not take a live picture of the phone. The Source line could be read easily in the moment, and no link appeared anywhere in it, so a crop of the live screen would have read nothing more. The status bar's 09:41 is not real and was not used for any time here.

## What the pictures show, in order

- **22:51:26.1**: Safari, dark mode, at the Simple English Wikipedia page "Café". The address bar shows `simple.wikipedia.org`. The top of the article is in view.
- **22:51:33.7**: lower down the page, the paragraph that begins "A café is sometimes called a coffeehouse…" is being selected. The selection handles are at its first word.
- **22:51:41.1**: the whole paragraph is highlighted, down to "…prominent pub culture.", and Safari's menu is open (Show Reader, Ask Siri, Summarise, Translate, Share, …).
- **22:51:48.2 and 22:51:49.2**: the share sheet. Its header shows the page's title, cut short as "Café - Simple English Wikipedia, t…", with `simple.wikipedia.org` under it. "Read a passage" is the second action in the list, under "Open in DuckDuckGo" and above "Read in Gofrado".
- **22:51:51.2**: the app switcher, part way through the change to Gofrado. The Capture card is in the middle. It shows a reading view: the "Mark words" row, then "154 words · 1 suggested · 0 in your word bank", then the paragraph from "A café is sometimes called…" onwards, in a serif face, with "cafeteria" marked. No link or Source line is at the top of that view. From the pictures I can't tell whether this card shows the new passage or one left from Chen's earlier tries at 22:50:14 and 22:50:54.
- **22:51:53.7 to 22:51:55.7** (the end of the moment): Capture, in edit mode, with the keyboard up. The text field shows three lines: the paragraph's last sentence, "Most British cafés however, do not sell alcohol likely due to the prominent pub culture.", with the cursor after the full stop. Under the field is one Source row: a book icon, the title "Café - Simple English Wikipedia, the free encyclopedia" over two lines, and a chevron on the right. Nothing is under the title. The screen does not change in the last two seconds.

## Each expected thing

1. **A paragraph shared from Safari with "Read a passage" arrives in Capture: seen.** The share is made at about 22:51:49 and Capture holds the text at 22:51:53.7. Only the paragraph's last sentence is in view, with the cursor at its end. The field seems scrolled to the end, so I could not see whether the whole paragraph arrived. The reading view at 22:51:51 has the paragraph's start, with a count of 154 words. If that view comes from this share, the whole paragraph arrived, but these pictures can't show which share it comes from.
2. **The Source shows the page's title: seen.** "Café - Simple English Wikipedia, the free encyclopedia" is shown whole, with the accent on "Café" kept.
3. **Under the title, the site's name without "www.": not seen.** At 22:51:53.7 and 22:51:55.7, nothing is under the title in the Source row: no `simple.wikipedia.org`, and no other site name. It is not hidden or cut off: the next thing under the row is the line about the photo being read on the phone. If this row should show the site, this is a fault, not a gap in the pictures. Note: Safari's share sheet showed `simple.wikipedia.org` under its own title, but that is Safari's, not Gofrado's.
4. **The passage opens with its whole link kept, accent included: not seen.** The moment ends in Capture's edit view, before the passage is opened. No link is in view at any point after the share. The reading view in the switcher at 22:51:51 has no link at its top either, but this doesn't count against the expectation, because it may be an older passage and may not be the "opened" view that is meant. To check this, the passage needs a new moment kept after it is opened, or a live look at the phone while it is open.

## For the next try

The site-name line (item 3) is the one plain miss. It is worth checking against C-78's code: is the site's name worked out for a share from Safari but not passed to the Source row, or does the row only show it for some other kind of source? Item 4 needs one more moment, kept with the passage opened.
