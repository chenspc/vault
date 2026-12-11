# Gofrado: plan G, time: finding it and claiming it back (30 November 2026)
#gofrado/plans

**The chat that reads this note is the lead's: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw**

From the lead, 30 November 2026, 02:17. One of seven plans made from your list of 29 November; all are listed in [[Gofrado - ideas and plans the index from 30 November 2026|Gofrado: ideas and plans, the index (from 30 November 2026)]]. Its questions live in [[Gofrado - questions for you 30 November 2026|Gofrado: questions for you (30 November 2026)]], numbers 31 to 34. It has the most unknowns of the seven.

## What it is for, in your words

- 6: "Integration with calendar": "We don't mess with your calendar, we just let you know when you may have time to read."
- 9: "Automated suggestions when Card review is not finished for a day or a week": "Use Claude to generate a list of scenarios."
- 10: "Help people find the free time and wasted time": "Use some method (streak) to claim it back", "Use the claimed back time to do reading and learning"

## What is there today (read in the code of 0.44.0)

- **Streaks:** six built in, and up to twenty of your own. **A day can already hold an amount, a goal and a unit** for any streak that is not fixed; only Exercise (minutes) and Anki (cards) use it. Reading counts pages, not minutes
- **The Mac already has the day's events and timetable**, from your daily note
- **Notifications:** the Mac plans and the phone schedules. At each check-in the phone is told what is due and the summaries for two days ahead. The Mac has no timer, so nothing arrives between check-ins. A check-in happens when the app comes to the front, when the Shortcuts action runs, or on a silent push (only the test is pushed so far)
- **Cards:** Home's Anki card shows what is due and what you did today, when Anki is open on the Mac. No notification speaks of cards
- **The Exercise ring** is the pattern: the phone reads Health, and only the day, the minutes and the goal leave it
- **The app reads neither the calendar nor Screen Time**

## From outside (read by my helper on 30 November, on Apple's pages, in its own words)

- **The calendar:** reading events needs full access and a sentence that says why. The gaps can then be worked out on the phone itself (my helper's inference; Apple does not say it so)
- **Screen Time:** an app may show the figures inside a view that iOS draws, and may not read them. An Apple engineer on the developer forum says they cannot be moved out of that view. So "wasted time" can be shown on the phone and never known to the app, the Mac or Claude
- **Giving such an app to anyone else** needs Apple's permission for the Screen Time capability, for the app and each extension
- **Notifications set on the phone:** an app may hold 64 waiting, by an Apple engineer on the forum
- Sources: https://developer.apple.com/videos/play/wwdc2023/10052/ , https://developer.apple.com/forums/thread/727958 , https://developer.apple.com/documentation/xcode/configuring-family-controls , https://developer.apple.com/forums/thread/811171

## Rules of yours it must not break

- The ring's principle: free time is worked out where the calendar is. Only when a gap starts and how long it is may leave; no title, person, place or note
- Only the test notification is pushed through Apple until you decide whether a notification's own words may pass through Apple in clear
- What counts as evidence for a streak is kept for discussion with you
- A capability or a usage sentence in Xcode is yours to add
- Whether gap times sent to the Mac or to Claude need a disclosure is a question for a lawyer

## The pieces

None is queued; each waits for an answer.

- [ ] **G1, the list of situations** (9). Drafted below; yours to cut. Nothing is built from it
- [ ] **G2, a notification when cards are left** (9). Mac, middling: one notification with the counts after a set hour, withdrawn when the cards are done. It leans on Anki being open on the Mac, and on check-ins. Question 34
- [ ] **G3, a streak of reading minutes** (10). Mac small, app middling: through the amounts a day can already hold; a timer or a typed number. Question 33
- [ ] **G4, gaps from the daily note** (6). Mac middling, app small. Questions 31 and 32
- [ ] **G5, the phone's own calendar** (6). App large, Mac small. Question 31
- [ ] **G6, a Screen Time view inside the app** (10). Very large, and Apple's permission. My suggestion is not to: question 33

## G1: situations, a first draft (your "Use Claude to generate a list of scenarios")

The numbers are examples. One message a day at most; never in quiet hours.

| Situation | How the Mac would know | What it could say |
|---|---|---|
| Cards left this evening | cards still due at 18:00 | "34 cards left today. Ten take about two minutes." |
| Yesterday missed | no card answered yesterday | "Yesterday's cards wait with today's: 71 in all. Begin with one handful." |
| Three days missed | none for three days | "160 cards after three days. Two handfuls a day clear them by Friday." |
| A week missed | none for seven days | "A week away from the cards. Begin with ten; the rest keep." |
| The pile grows though you review | more due on each of three days | "More cards due three days running. Fewer new cards a day in Anki would stop it." |
| The streak ends tonight | no card today, after 20:00 | "One card keeps the Anki streak: 41 days." |
| Only short steps left | nothing due but learning cards | "3 cards come back within ten minutes." |
| All done | nothing due | Nothing |
| Anki cannot be asked | Anki closed, or the Mac away | Nothing: never a guess |
| You are away | a pause you set | Nothing, for the days you chose |

My view of which would only nag: the week's message more than once, and anything on a day you have paused.

## What should not be promised

- That the app knows where time was wasted, or counts Screen Time in a streak
- A notification at the right minute, while only check-ins deliver

## What nobody knows yet

- How the daily note's calendar is filled each morning: it is not in the app's or the service's code
- Whether an extension may itself post a notification: not checked
- How long Apple takes to grant the Screen Time capability: not found
