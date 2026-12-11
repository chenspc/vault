# Duo: questions for Chen (week of 23 November)
#gofrado/duo

*From the lead chat (Claude Fable 5.2), 23 November 02:15. Write under "Your answer" at each point, at any length, and tell me when you are done: I read the note and put the pieces on the board. Each question has a default, which I take if you leave it blank.*

## 1. Which pieces this week?

Tick what you want this week, strike out what you do not, and add your own. Order matters for the builder: number them if you care.

**For the builder (in the two repos, one at a time):**

- [x] The bookshelves' polish (you said later: tell me what you saw)
> * We previously have multiple list displayed by default (‘Reading Now’, ‘added in the app’, ‘From your knowledge base and records’). Let’s put them onto the shelves – the first two go to Reading and the last goes to Finished. Since we haven’t scan them, guess the size and colour of the book spines and leave a note in future to-do to improve.
> * I think the overall design and visual of the bookcase in the app is OK. A little more options to customise would be nice. If we can capture the style and colour profile of the bookcase (colours of the sideboards/shelfboards) and use it to customised our visualisation – we should still aim for a relatively consistent and simplistic structural design of our in-app bookcase, but colours help the user mentally distinguish the different bookcases, sometimes even without naming them. There should be an option to also design the shelves by specifying colours or colour schemes (we can make a few well-designed default schemes to choose from).
> * We should have rougly two lines of shelves in the app, one real (based on real scans as we’ve done) and one imaginary (reading, finished, 2025, 2026, sci-fi, novel, school, etc.). As a starting point, the imaginary lie can be treated like a room. So a user will by default have two lines; and if they decide to put the real shelves into different “rooms”, there will be 1 + N lines of shelves in the app with ’N’ being the number of user defined rooms. 
> * Currently, on iPhone Duo, half the page of the Read tab is permanently occupied by ‘Words/Queue’ which is not visually pleasing and not useful most of the time except for when we are capturing words in the passage sub-tab. Maybe we should remove it from the Library sub-tab and give a neat view of the library with bookcases.

- [x] A streak of your own credited today only by a ticked block, not by a written line (see 2a)
- [x] The WSJ in place of the New Yorker as the fourth paper (see 2b)
- [x] The morning note's missing titles: the service leaves the papers' headlines as a file, and the morning skill reads it (see 2c)
- [x] Pictures of the app's screens that Claude can look at (see 4)
- [x] Notifications by push (waits for the Developer Programme)
> I’ve joined the Developer Programme, let’s implement the notifications properly.

**For the lead, with you (discussion before anything is built):**

- [x] The vocabulary estimate, in the light of the capture-rate report: the shared capture chance does not hold up book by book
  > I start to think that a good vocaublary estimate would be a very attractive feature of this app. I would like to build it with a more methodic approach and expand it to other languages. This can potentially opens up the possibility of implementing a useful language learning subsystem into this app which is something reading is closely related to. I will discussed in more detail below the design of the lagnuage learning, in which the vocabulary esitmate is included.
- [x] The knowledge-base redesign
  > As we explore the possibility of moving towards an app that can be used by other, it may be that the knowledge-base is something to be moved into the design of this app as opposed to an external file/folder that live on my Claude project folder. This will be difficult, and I would like to be cautious of a leap that cause the current system to fail. Therefore we should experiment with the new design first, testing and benchmark against the estabilished knowledge base, which stays as the central piece and ground truth for the time being. After everything works satisfactorily should we attempt the complete switch.
- [x] What counts as evidence for a streak, after a week of living with it
> I think most aspects of the streak system have worked fine. As I discussed in 3 (see below), we will go over this system with examples together.

**For subagents (out of the repos, reported back to the lead):**

- [x] Bring the stale Project notes up to date: the plan (114 KB, to be shortened), the test checklist, the daily-note and knowledge-base design note, the capture practice note
- [x] One list of everything from 0.21.0 to 0.33.0 that has not been tried on a phone, in an order that makes sense to walk through (see 6)
- [x] The vocabulary model: try two or three other forms against the record, read-only, and report which fits
- [x] A paper on the options for the knowledge-base redesign, as a start for our discussion
- [x] A plan for the Developer Programme: push notifications, TestFlight for family, what changes in the app

**Your answer:**
1. I’ve joined the Apple Developer Programme, which mean the goal of this app project has shifted from a purely personal app to one that is potentially sold in the App Store. This shift does not mean the priorities and the purpose of this app, which is to make my personal daily routine and reading life easier and more fun, will immediately shift. But from now on, after we achieve, or during the process of achieving, the individual features that are designed for my personal needs, we need to consider which part of the system that currently require a special set up, include the local server on the Mac, access to certain personal infromation, can be adapted into a typical App Stoer app that can be used by a typical user without complicated and costly set-up. We will gradually attempt to implement solution to migrate our current system to a more standalone version that satisfy the needs for an independent app, while we keep developming new features without immediately moving away from the current set-up. 
2. We should track the cost of running such a system more closely, and have a realistic estimate of how much several kinds of typical users may cost the service to run. We should also look for areas that cost can be controlled or reduced without significant drop in quality. All of these would be important for determining the eventual pricing of the app and its potential concommitant in-app purchase options.
3. We need to also starting thinking the legal prospectives of the app, since there are different constraints of a personal app and a commercial app. Different sources of information may have to adapt different licences, following differnt rules, and abiding regulations. We will still carry out the current development at the looser end of that spectrum and consider the at as a personal app. But similar to our approach to the technical migration to a commercial app, we need to concurrently identify and plan for solving the incompatibilities over time. 
4. We should start more formally making development documentation, a user manual, and other records, as we move onto a multi-chat, mult-agent, multi-tester, potentially releaseable app. 



## 2. Three decisions carried from 19 November

**2a.** A streak of your own can be credited today with a written line, as well as by a ticked block of its activity. Default: leave it so. The other way: today by a ticked block only, a line only for a day already past.

**Your answer:** We will do a clean-up of how streaks are defined and credited. There will be special streaks (daily note, Anki, reading, collecting words, exercise, etc.) which we individually design, as well as a more general kind of streaks where a new streak can be added by use in the app that all follow some consistent rules and ways to credit. I believe to polish this section of the app, we need a table and discuss individual ones with examples.


**2b.** The day's four pieces come from the NYT, the Washington Post, the Economist and the New Yorker; the WSJ and the FT give headlines only. Default: leave it so.

**Your answer:** Make it six, treat them equally. I have subscription of NYT, WP, Economist, WSJ, and FT, not New Yorker. However, at this point, since we can’t simply link the subscription to our app (or can we?), we will first aim to get the title of news from some other way. I remember you mentioned that we can already make use of RSS for some of these news sources. Can we do the same for the rest – if not, let’s explore some other ways. 

**2c.** The morning note's missing titles. The fix needs a line in the service's env file (yours to add) and a change to the morning skill's news instructions (your go-ahead). Default: not this week.

**Your answer:** With the app getting more mature, I’m considering routing the daily note generating to this app via Claude API. Explore the feasibility of this approach. I imagine, at least initially, we may have to slip the daily note into two parts, one part that require access to private/sensitive information in my note taking system, i.e. project plans, and the other that mostly require access to things that are already linked to the app, e.g. book/news reading, calendar, weather, Anki, etc. For the early stage where two types may have to run in parallel, design an intermediary strategy where they can work harmoniously without steping onto each other’s toes but move things to the app. This approach is also mentioned in more detail in my plan to over time migrate the app from a deeply person app that have a dedicated server run on a personal Mac to one that can be served by a cloud service which we can then sell as a product. Even then, I imagine we will have to cut certain parts that can only be ‘personal’ from the commerical verison. But that’s fine from my perspective. What I want for myself during this process is a functioning app that I can use and experiment with new ideas. 


## 3. How strict should the scheme be?

**3a.** Review. Default: I read every builder report and the changed files, and run everything, before giving you deploy and commit commands. The lighter way: I review only pieces that touch shared files or your rules, and the builder releases the rest itself.

**Your answer:** Your default sounds like a good plan.


**3b.** Releases. Default: one a day, in the evening, with everything finished that day. The other way: as each piece is ready.

**Your answer:** I would prefer to have releases available to me as each piece is ready, so that I can test things as they are build. I’m not sure if I’m understanding the meaning of “release” correct here. Previously, almost any changes, the small version number is bumped which I can then test. If that’s what the releases do, I would like to continue to have that kind of flexibility. 


**3c.** The testing gate. Default: the builder does not begin a new feature until you have tried its last one on the phone, or said to leave it for later.

**Your answer:** I understand this is good practice. But I don’t believe this needs to be strict. I hope things can be build quickly and I will do my best to test as extensively and promptly and I can manage. But I do sometimes find the testing process too long and too detailed. Occasionally, I also realise that news features may change how things should work together between old features too which makes some of the previous testing less useful. I would much prefer you separately list tests that almost absolutely necessary and blocking, and test that should eventually be done if the feature is working but can only be deemed complete and polished for realised after such tests. 


## 4. Pictures of the screens

No chat has ever seen the app. The Mac build could render chosen screens, filled from the test fixtures, to pictures that a chat can look at. It would not replace your trials on the phone, but layout mistakes would be caught before they reach you. It is untried, and may take the builder a day. Default: try it this week, as the builder's first piece.

**Your answer:** This sounds very useful. Yes, let’s try that. 


## 5. Effort for subagents

I leave a subagent at its usual effort unless you say otherwise. May I choose the effort for each piece myself: low for copying and tidying, higher for analysis? Default: no, usual effort throughout.

**Your answer:** Yes, you can use as you see fit.


## 6. The Bear tracker

"Duo: what is waiting to be built and tried" stops at 0.20.0. Default: a subagent makes one new walk-through note for 0.21.0 to 0.33.0, and the old note is left as a record. The other way: bring the old note itself up to date.

**Your answer:** Yes bring the note up to date. Also, see my answer regarding formal documentations. And plan according to that. We now need to seriously consider a more centralised documentation mechanism for everything.


## 7. Anything else for this week

**Your answer:** One major set of features I would like to add to the app this week are on language learning. I will discuss some of the ideas and initial design before and we make plans and start implementing and experimenting
1. Vocabulary testing feature
   * I have asked another chat to produce a potentially better and more modern list similar to the BNC list which we’ve been using extensively. I think the BNC list is a good benchmark and has served the purpose well. I just want to know if there are areas that can be improved and extend the idea to more language units (phrases, idioms, sentence patterns, etc.) and to more languages. This can become one of the fundamental piece when it comes to building a language learning system within the app. More ambitiously, since I believe the advent of LLMs has brought exciting potential to the study of languages at an unprecedented scale, I’m considering making this piece of design more fundamentally sound in the academic sense. If this can become a piece of linguistic research with a high level of academic rigour, it will both help up build a better learning sub-system hence adding credibility to system and contribute to the field of linquistics. I will include the handover document from the chat that did the preliminary and exploratory work to the lead chat. 
   * Our reading and word cpature feature provides a unique tool for potentially estimating a user’s vocabulary size. Here are some more details to my thoughts on this.
     * Becuase this app asks the user which book they have read, if the book is already publically availabe (classic, public domain), we can either ask the user to report all the words they don’t know as I’ve done for some books, or we generate a test from this book, testing the user with a test similar to the 40-word test you built into the system already but with the prior knowledge that all the real words should be from the book read and that the fact that the user has reported read that book. We can even design different tests from this set of prio knowledge if we come up with some other novel ideas.
     * The test can be done with different books. Over a period of time and across a number of books, the collective estimate of the reader’s vocabulary, as well as their progress in vocabulary learning, can be more accurately estimated and tracked. There is already a tracking feature with graphs available in the app. With the spaced-repetition vocabulary building feature (or via the external tools such as Anki), we can potentialy design a customised study plan for individual users that have different aims in language learning.
     * We should also make extensive use of visualisation that weren’t easily available in the pass. I’ve already build a few such visualsation tools as a start. We need to consider where they should placed in the app, and how to make it more native in an iOS system as opposed to a webpage loaded within the app. With such visualisation, we may in the future make the gamification of language study in this app more attractive. 
