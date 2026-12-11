# Gofrado: a reading day without the Mac (paper S-15, 26 November 2026)
#gofrado/papers

*From a subagent (Opus) for the lead chat, 26 November 2026. The paper is `duo-reports/2026-11-26-papers/S-15-a-reading-day-without-the-mac.md`. **Checked by the lead, 26 Nov 01:27, lightly:** the service does read fifteen feeds (counted in the code), and the app already sets notifications of its own (`Notices/SystemNotices.swift`), so my ledger's line that it "sets no notification for itself yet" was wrong, as the paper says; I will correct it. Not checked: Apple's rules on calendar access as the paper reads them, and the papers' terms, several of which the paper could not read either.*

The paper answers your answer 7 in "Gofrado: without a Mac of its own, a first map": a simpler reading day that helps find time to read, and a news feed of like quality made without the Mac. About 5,700 words; options and a design in words, nothing built. Code read 00:54 to 01:00 UTC, while the builder chat was working.

## Questions first

**1. Begin the reading day without the calendar: a reading hour you set, and a notification the phone schedules for itself at that hour?**
> Suggestion: yes. It needs only the notification permission the app already asks for, and it works with the phone asleep.

Your answer:

**2. When you want Gofrado to find time in your calendar, may it ask for full calendar access then, and only then, keeping everything it reads on the phone?**
> Suggestion: yes, as an opt-in in the Mac-less mode only. Gaps cannot be found without reading events, and write-only access cannot read any; your own calendar stays the weekly task's.

Your answer:

**3. In the Mac-less mode, should the phone fetch the same six papers' feeds for your own use, while anything for testers or buyers waits for the papers' own word and a lawyer's?**
> Suggestion: yes. The New York Times' terms limit its content to personal, non-commercial use and bar using it with AI tools without consent; the other five papers' terms could not be read.

Your answer:

**4. Who picks the day's pieces with the Mac out of reach: a plain rule first, then the phone's own model, with Claude by your key as a switch?**
> Suggestion: yes, in that order. Claude's pick costs about $0.0007 a day, so the point is working with no key and no network to Anthropic, not money.

Your answer:

**5. "Ready before you wake": a Shortcuts automation at a set hour that runs a "Prepare my reading day" action, rather than a server?**
> Suggestion: yes for you; testers get the pieces prepared when they open the app. Background refresh is not punctual; your 07:55 and 17:55 automations already work this way for notices.

Your answer:

**6. A reading slot taken or missed counts for no streak; reading still counts only by pages logged, a passage marked or a word captured?**
> Suggestion: yes. Streaks rest on evidence; a slot is a nudge, not evidence.

Your answer:

## The short of it

- **What the day does for your reading now.** Two things on the Mac: books with pages a day, and six pieces, one from each of six papers (NYT, Washington Post, Economist, New Yorker, WSJ, FT), from fifteen public feeds, picked by Claude (Haiku 5.5) the first time Today opens. Two read, by the evidence rule (opened from the app, four minutes, a line), count the day for News. The pick runs on demand, not on a clock, and needs no Bear, so the reading day can move without the day's note.
- **The calendar on iOS 27.** No access at all is needed to hand Apple's own event editor a filled-in event. Write-only access adds events but cannot read any, even its own, so it can neither move a slot later nor make a calendar of its own. Full access is the only way to read; there is no read-only level. The app chooses when the prompt appears. Rule for the design: event titles, places and attendees never leave the phone; only "busy from 10:00 to 11:30", worked out on the phone.
- **Nudges that work with the phone asleep:** notifications the phone sets for itself (at most 64 waiting; the app already does this for notices), calendar events, widgets prepared ahead, Live Activities that can be scheduled for a date (a 30-minute reading timer), a Focus filter. Time Sensitive is only for what happens within the hour.
- **What a sleeping phone truly loses** is fresh work at a fixed hour: background refresh is not punctual and may not come at all. Not lost: anything whose words are known in advance. A Shortcuts automation is the cheapest way back; whether it runs on a locked phone is not yet seen.
- **The news.** Fetching the feeds on the phone is easy. The terms decide: the NYT's (January 2026) allow personal, non-commercial use and forbid using content with AI tools, naming grounding, without consent; whether a model choosing among headlines is that is a question for a lawyer. The other five papers' terms were not found or refused the fetch; nothing was gone round. For testers and buyers: the reader's own feeds, and openly licensed sources (The Conversation, arXiv, Wikipedia's featured article).
- **Who chooses.** Every option costs under a penny a day. The phone's own model has 8,000 tokens of context, so it would pick one paper at a time.

## The three designs

- [ ] **The quiet page:** books, six pieces picked by rule or by the phone, a reading hour and its notification. Notifications only.
- [ ] **The prepared morning:** the quiet page plus a "Prepare my reading day" action run by your automation, and a widget showing the pieces before you open the app.
- [ ] **The calendar-aware page:** opt-in full access; at most two slots a day with why; a calendar of Gofrado's own, a scheduled Live Activity, a Focus filter. In your own day, with the Mac, the slots come from the timetable's reading blocks and Gofrado writes nothing to your calendar.

Recommended order: quiet page, the chooser, the prepared morning, the calendar. Each stage ends with something to try with the Mac switched off.

## Not verified

- [ ] The Washington Post's, Economist's, New Yorker's, WSJ's and FT's terms
- [ ] How long fifteen feeds take to fetch on the phone; an automation on a locked phone; whether iOS 27's new limit on the Neural Engine in the background touches Apple's own models
- [ ] Which team signs the app now: a free Personal Team's install lasts about a week, a paid team's about a year
