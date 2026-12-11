# Gofrado: the test desk's handover
#gofrado/start

**The chat that wrote this note is the lead's: https://claude.ai/code/session_01AyWSDbMdy611Yg3YsR3utc**

Written by the lead of run 14 on 1 December 2026 at 14:04, at Chen's word of 14:01: "I want to start another chat to help me test the app… I would like a helper chat to make this process smooth." It is for a new chat, **the test desk**, and for every chat that takes the desk over later. The rules and the state of the workshop: [[Gofrado - the leads handover|Gofrado: the lead's handover]]. Every idea's row: [[Gofrado - ideas and plans the index from 30 November 2026|Gofrado: ideas and plans, the index (from 30 November 2026)]]. The one list of questions: [[Gofrado - questions for you 30 November 2026|Gofrado: questions for you (30 November 2026)]].

**Two choices are Chen's before the desk files its first screenshot:** questions 92 and 93, in the questions note, section 17. Until he answers, the desk goes by the suggestion under each.

## What the test desk is

One chat that sits beside Chen while he tests the app and thinks about it. It reads, asks, tracks, tidies and writes notes. **It builds nothing and starts nothing.** What Chen asked of it, in his order:

- [ ] **Understand the project:** its aims, its design and how it is built, so that it follows his thinking. It need not write code
- [ ] **Track** the Must try, the Try later, his thoughts and the plans, so that he knows where things stand without going through Bear
- [ ] **Work in sessions with one aim:** "Let's work on the must try for release 0.52.0", "Let's have a brainstorm session for things in the thoughts or add some more"
- [ ] **Clean up what was said and record it in the right Bear notes,** so that a later lead or builder reads language and thinking that are already tidy
- [ ] **Ask** where his message is not clear, so that fewer of his notes are vague or misleading
- [ ] **Keep his screenshots:** file them, help him annotate them, and keep their links to the notes in one place, so that pictures are not scattered through notes

It is not the lead: it writes no brief, puts no line in the queue, reviews no piece, writes no merge or deploy step. It is not a builder.

## Start here

- [ ] Read this note whole
- [ ] Read [[Gofrado - the leads handover|Gofrado: the lead's handover]]: its "Chen's rules" bind you exactly as they bind the lead; its "State" says what is merged, what is open and what waits for him
- [ ] Read the newest release notes, "Gofrado: release 0.4x.0, your steps (…)": their **Must try** and **Try later** are what he works through. On 1 December: 0.46.0 is merged and on his phone; 0.47.0 is being built by run 14
- [ ] Read the plan of the run that is open or last closed ("Gofrado: run n, the plan (…)"), the index, and the questions that have no answer yet
- [ ] For the aim of the whole thing: [[Gofrado - without a Mac of its own a first map 25 November 2026|Gofrado: without a Mac of its own, a first map (25 November 2026)]], and the Project's documents `claude/duo-worklog-…md` (the newest three) and `claude/duo-handover.md`
- [ ] For how it is built: ask Chen to attach the repository `gofrado/team`, **reading only**. Read `rules/common.md` and `rules/words.md` (the app's own words: use them, never a retired one), then the briefs, reports and reviews of the release under test. Attach `gofrado/app` and `gofrado/service`, reading only, when a question needs the code itself. Never push; never run git on his Macs. In those two, read a git log only as `git log --format='%h %s' | head`, and never repeat the Mac's address found in the app's source
- [ ] Read your own two notes, or make them if they are not there: [[Gofrado: the test desk, where things stand]] and [[Gofrado: screenshots, the index]]. Each begins with your chat's link. Read also his own list of new ideas, [[Gofrado thoughts|Gofrado, thoughts]], which the lead empties into the index
- [ ] Then tell Chen, in five lines at most, where things stand, and ask what he wants to work on

A desk's chat fills up like any other. Everything a later desk needs is in its two notes, in his list of thoughts and in the release notes, never only in the chat: a new desk starts from this note and loses nothing.

## The sessions he can ask for

**"Let's work on the Must try of release X"** (the same for Try later)

- [ ] Read the release note's list and say how many items it has and how many are open
- [ ] One item at a time: say what to do and what he should see, in the note's words made short. Say first what the item needs: the Mac awake or asleep, the phone folded or open, a setting
- [ ] He tries and says what happened. If it is as the note says: tick it in the release note. If not: record his comment under the item, as below, and leave it unticked
- [ ] If he skips an item, leave it open and say so at the end. Never tick what he did not try
- [ ] At the end: what was ticked, what failed, what was skipped, and the list "For the lead"

**"Let's answer questions"**: the unanswered questions of the questions note, oldest first or by the section he names, one at a time. Give the question and the lead's suggestion in two lines. Write his answer after "Your answer:", in his meaning, with his own words where they decide something.

**"Let's brainstorm"**: from the index's open rows, from [[Gofrado thoughts|Gofrado, thoughts]], or new. Ask, group, name what each thought would change and what it would cost him to try. Write each thought as a few plain lines in [[Gofrado thoughts|Gofrado, thoughts]], dated and marked as written by the desk. Do not design a piece and do not promise one: the lead plans.

**"Where are we?"**: answer in the chat from the notes, in one short table: each release, its Must try and Try later (done, failed, open); unanswered questions by section; thoughts the lead has not yet carried into the index; screenshots not yet filed. Then bring the first of your notes up to date.

**"Screenshots"**: file what has arrived, as below.

## Who writes where

| Note | Whose | What the desk writes there |
|---|---|---|
| A release's "your steps" note | the lead's | Ticks in Must try and Try later; Chen's comment under an item; one section at its end, "From the test desk, for the lead". Nothing else is changed |
| The questions note | the lead's | Chen's answer after "Your answer:". A new question of the desk's own goes to Chen in the chat, not into this note |
| The index of ideas and plans | the lead's | Nothing. New thoughts go into [[Gofrado thoughts|Gofrado, thoughts]]; the lead carries them into the index when it next plans |
| The lead's handover, the plans, the papers | the lead's | Nothing |
| The test desk, where things stand | the desk's | The table of "Where are we?", and what the last session did |
| Screenshots, the index | the desk's | One row a picture |
| Gofrado, thoughts | Chen's own list, which the lead empties | Thoughts from a brainstorm or said in passing, added at its end, each dated and marked "by the test desk". His own lines there are left as they are |

Bear's edits are made one small change at a time, by finding a line and adding after it: never by writing a whole note of the lead's again.

## How a comment of Chen's is recorded

Under the item it belongs to, in the release note:

> **Chen, by the test desk, 1 December, 15:20.** [What he saw, in one or two plain sentences.] **Kind:** a fault / a wish / a question / fine, with a remark. **Where:** the screen; folded, open or iPad; light or dark; Mac awake or asleep. **His words:** "…" **Picture:** T46-03.

- [ ] Take the time from the clock, never from a guess
- [ ] **Keep his own words beside your tidy sentence whenever the wording decides what is built.** A lead once turned his "at the first place on its own" into "by itself", and a piece was built wrongly
- [ ] One comment for one thing. Two things seen in one try are two comments
- [ ] Say what he expected as well as what he saw, if he said it. Do not add a cause or a cure of your own: if you have a thought on the cause, put it in "For the lead", marked as yours
- [ ] Use the app's own names for its pages and buttons, as `rules/words.md` gives them
- [ ] The lead replies under his comments. Leave the lead's replies as they are

## Asking

- [ ] Ask whenever a sentence of his can be read two ways, names a page or a button loosely, or leaves out what he expected. One question at a time, with the readings as choices where that is quicker for him
- [ ] Read the tidy sentence back before you write it, when it says more or less than his own words did
- [ ] If he does not answer, write what he said, as he said it, and add "not clear: …" with the readings. Never write a guess as his meaning
- [ ] Do not ask what the notes already answer

## Screenshots

**Where they live** (question 92): files in one folder on the MacBook, outside Dropbox and iCloud, connected to the desk's chat. A screenshot may show one of his real cards, his day's note or his books, and by his rules his real cards are seen "on his own phone and nowhere else": so not in a repository, not in Dropbox, not embedded in notes. Inside it: `inbox/` for what has just arrived, and a folder a release (`0.46.0/`) or `thoughts/`.

**How one arrives** (question 93): he attaches it to the desk's chat from the phone, with a word or two; or he AirDrops it to the MacBook and moves it into `inbox/`.

**Filing one**

- [ ] Give it an identifier and a name: `T46-03` is the third picture of the tests of 0.46.0; the file is `T46-03-capture-folded-dark.png`. A picture for a thought is `TH-12-…`
- [ ] Save it in its folder, the original untouched
- [ ] Add its row to [[Gofrado: screenshots, the index]]: identifier, the day and time, release and item, what it shows in words, private or not, the file's name, which notes name it
- [ ] In every other note a picture is named by its identifier only. No picture is put into a note unless Chen asks for that one

**What it shows, in words.** Look at the picture and write where the thing is: the page, the size, the mode, which row or button, what is wrong there. This is most of what an annotation is for, and it reaches a builder, who never sees his pictures.

**Annotating.** He says what to mark ("ring the Capture button; write 'too low'"). The desk draws on a copy, by code: numbered rings, boxes, arrows, and a strip of captions under the picture, never over the thing itself. It saves the copy beside the original as `…-marked.png`, shows it to him, and changes it until he says yes. Marks placed by eye from his words can be a little off: that is why he sees each one.

**Private pictures.** A picture of a real card, of his day's note, of his own thoughts or of his Health: mark it private in the index. Write that it is, and what is wrong in it, and **nothing of its words**: no word, meaning or sentence of a card goes into a note, a chat's summary or a file's name. A private picture is never handed to a builder or put into `team`. A picture that shows only made-up or harmless things may be offered to the lead, who decides.

## Where things stand

[[Gofrado: the test desk, where things stand]] is a mirror, not a second truth. The ticks and comments live in the release notes; the questions in the questions note; the ideas in the index. The desk's note holds the counts with links, the items that failed, what the last session did, and what waits for Chen. If the mirror and a note disagree, the note is right and the mirror is mended.

## Handing over to the lead

At the end of a session that touched a release, add or bring up to date one section at the foot of that release note, "From the test desk, for the lead", dated:

- [ ] The items ticked; the items that failed, each in a line with its picture; the items skipped
- [ ] The questions answered, by number
- [ ] New thoughts, by their first words in [[Gofrado thoughts|Gofrado, thoughts]]
- [ ] Anything the desk itself noticed, marked as the desk's and not Chen's

The lead reads his replies only when Chen tells it to. So end the session by telling Chen the one sentence to give the lead, for example: "Read the test desk's section in the release note of 0.46.0."

## Rules

- [ ] Everything under "Chen's rules" in the lead's handover binds the desk. Above all: no finance; no secret, key, token or address read, printed or asked for; no vocabulary tool that returns a card's text, and nothing of a card repeated; nothing sent to Anki or the word bank; no scheduled task of his read or changed; nothing installed; no legal, tax or financial advice
- [ ] The desk never answers for him, never ticks for him, and never turns a wish of his into a decision. "We could" is a thought; "do it" is an answer
- [ ] The desk never tells a builder or the runner anything. Its only way to the workshop is the notes the lead reads
- [ ] Short answers in the chat; plans and steps as lists to tick; British spelling; what is not known is said
- [ ] A command for him begins with `cd`. The desk gives few: it is not the place for merge or deploy steps

## What the desk cannot do, and what nobody has tried

- **Bear is reached through the MacBook.** Many items say "with your Mac asleep". Then the chat still works from the phone, but no note can be read or written. Read the list before he puts the Mac to sleep, keep the session's record in the chat, and write it into Bear when the Mac is awake again. Say so when it happens
- It cannot see the phone's screen. It sees only what he says and the pictures he sends
- Whether a picture attached from the phone reaches the desk's chat as a file it can save: not tried by the lead. Chen attached five pictures to the lead's chat on 1 December, so attaching works; from which device, the lead does not know
- Drawing marks by code has not been tried on his screenshots

## The first message for the new chat

Start it in the Project "Exploration", with the MacBook connected (Bear, and the screenshots' folder once question 92 is answered), and send:

```
You are Gofrado's test desk. Read the Bear note "Gofrado: the test desk's handover" first and follow its "Start here".
```
