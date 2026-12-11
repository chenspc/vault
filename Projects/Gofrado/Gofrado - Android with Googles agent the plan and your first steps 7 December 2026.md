# Gofrado: Android with Google's agent, the plan and your first steps (7 December 2026)
#gofrado/start

**From the lead** (run 22's chat: https://claude.ai/code/session_01AyWSDd9qcg2MvuhismCRya), 7 December 2026, 02:15, at your word in [[Gofrado - waiting for you|Gofrado: waiting for you]]: "I'm now subscribed to Google AI Pro (£18.99/month). Give me a plan to incorporate it into our workflow. We can start testing now." The repository is made (https://github.com/gofrado/android) and the phone is a Pixel 10. The week: [[Gofrado - the week of 7 December 2026 the plan|Gofrado: the week of 7 December 2026, the plan]]. Every note: [[Gofrado - all the notes|Gofrado: all the notes]].

==What rests on what.== The names of Google's tools and where their rules file goes are from Google's own pages, read tonight (linked at the foot). I have used none of it, so every step that touches Google's tool is "as its page says", not "as I have seen".

## In short

- Google's agent works only in the repository `android`. I write what to build and review what it built; it builds; you start it, merge, and try the result on the Pixel 10
- First one small piece, by hand and watched. A runner like the Studio's comes only after that has gone well
- Your part tonight is about 15 minutes and builds nothing

## Who does what

| Who | What | Where |
|---|---|---|
| **The lead** (Claude) | The specification; a brief for each piece; the agent's rules file; a review of every branch before you merge it | `AGENTS.md`, `spec/`, `examples/`, `briefs/`, `reviews/` in `android` |
| **Google's agent** (Antigravity, on your Google AI Pro plan) | Builds one brief on a branch `piece/<ID>`, runs the checks the brief names, writes its report, pushes its branch. Never `main` | The Android app's folder and `reports/` in `android` |
| **You** | Start the agent and answer its prompts; merge a branch I have passed; try it on the phone | The machine you choose; the Pixel 10 |

## The repository's shape (my proposal)

- `AGENTS.md`: the rules Google's agent reads at every start (its page names this file at the folder's root): only this repository; a branch for each piece, never `main`; made-up data only; no key or token in any file; the checks to run; the report's form
- `spec/`: the capabilities, numbered, each marked for the iPhone app and for Android; and the common language both apps write (names, ids, moments, the log of changes, the export file), from [[Gofrado - data that travels between devices and platforms the options 7 December 2026|Gofrado: data that travels between devices and platforms, the options (7 December 2026)]]
- `examples/`: made-up records with the results expected, shared test cases for both apps
- `briefs/`, `reports/`, `reviews/`: as in the Studio's workshop
- The Android app itself, in Kotlin with Google's own interface kit (my proposal for the trial; nothing rests on it yet)

## Your first steps (about 15 minutes; nothing is built)

- [x] Choose the machine for the Android work: your Linux machine, or the MacBook for the trial. The Studio stays the iPhone app's
> Let’s start with this MacBook. We will prepare the Linux machine as soon as we see a pile up of work on the MacBook for whatever reasons.

> [!NOTE] Claude
> **The lead, 7 December, 02:46:** Taken: the MacBook first, the Linux machine when work piles up. One thing to settle before the agent's first task: the MacBook holds what the Studio never did (your keys, the word bank, finance). That is question 222 in [[Gofrado - questions for you 30 November 2026#45. The week of 7 December: your three goals (6 December 2026)|section 45]]. 
- [x] On it, install Antigravity's command-line tool from Google's own page: https://antigravity.google/docs/install (its "CLI" part gives one line for macOS and Linux). After it, `agy --version` answers

- [x] Start `agy` once in a terminal and sign in with the Google account that holds Google AI Pro. Look for where it names your plan or your quota; I do not know where it shows them
- [x] Clone the repository there (it needs your GitHub sign-in on that machine):

```
cd ~/Code && git clone 'https://github.com/gofrado/android.git' android
```

- [x] Tell me which machine, what `agy --version` says, and whether it names your plan
> Installed. `(base) % agy --version` returns `1.5.25`

> [!NOTE] Claude
> **The lead, 7 December, 02:46:** Taken: version 1.5.25, signed in, the repository cloned. Still unknown: whether it shows your plan or its quota anywhere. Tell me if you see it.

Not tonight: Android Studio (for the emulator and for putting the app on the Pixel 10), and the phone's developer options. Both come with the trial piece.

## Then, the trial piece (after question 220)

- [x] **Mine:** the repository's first files (`AGENTS.md`, the common language, the first lines of the capability list, the brief `A-01`): on `android`'s `main` since 02:43 on 7 December, commit 833680d
- [ ] **A-01, "a thought typed, saved and listed"** (your answer 206 (b)): an Android project that builds; one screen; a thought saved in the phone's own store in the common language; tests from `examples/`; a report
- [ ] **Yours:** in the repository's folder, start `agy` and give it one sentence: to read `AGENTS.md` and build the brief `A-01`. Watched: you answer its permission prompts. Never with the option that skips every prompt
- [ ] **Its:** the branch `piece/A-01`, pushed, with its report
- [ ] **Mine:** the review. **Yours:** the merge, and one Must try line on the Pixel 10
- [ ] **Together:** how much of Pro's quota the piece took. That decides Pro or the larger plan before real nights of pieces

### A-01: your steps (7 December, 02:46)

> [!NOTE] Claude
> **The lead, 7 December, 03:18:** ==Changed by your word of 03:11:== the agent runs on your Linux machine, not on the MacBook. The steps are now a note of their own, and they replace the list below wherever the two differ (Android Studio, the clone and `agy` are set up there, under a user of the agent's own): [[Gofrado - the Linux machine for the Android work your steps 7 December 2026|Gofrado: the Linux machine for the Android work, your steps (7 December 2026)]]. Question 222 is answered by it. The one sentence for the agent, and what I do after it has pushed, are unchanged.

The first files are on `main`: `AGENTS.md`, `README.md`, `spec/format.md`, `spec/capabilities.md`, `examples/thoughts/` and `briefs/A-01-a-thought-typed-saved-and-listed.md`. For every rule of the format I read the iPhone app's own code; the examples are made and checked by a script. Two beliefs in the format are not yet proven on the iPhone and are marked so there (how a rare control character is written; one invisible character at a text's ends).

- [ ] Answer 222 (where the agent runs) before its first task, and 223 (the application id) when you pass: [[Gofrado - questions for you 30 November 2026#45. The week of 7 December: your three goals (6 December 2026)|section 45]]
- [ ] Android Studio on that machine, from Google's own page, opened once so that its first-run steps fetch the Android SDK. The agent is told to install nothing itself, and to stop and say so if the SDK or Java is missing
- [ ] Bring the clone up to date (the path is the one from the step above; in a separate user it is that user's own clone):

```
cd ~/Code/android && git pull
```

- [ ] This clone commits with your GitHub `noreply` address, as your other repositories do. I count the addresses on the branch at review and pass no branch that holds another
- [ ] Start the agent in the folder:

```
cd ~/Code/android && agy
```

- [ ] Give it this one sentence: Read AGENTS.md, then build the piece in briefs/A-01-a-thought-typed-saved-and-listed.md.
- [ ] Watch it: read each command before you allow it, and never choose the option that skips every prompt. If it asks to open anything outside `android`, to change git's settings or to install something on the machine, refuse and tell me
- [ ] When it says the branch `piece/A-01` is pushed, tell me. I review it and write `reviews/A-01.md`
- [ ] After my review: its report ends with "For the owner", the commands that put the app on the Pixel 10 (the emulator until the phone is with you) and one Must try. Then you merge
- [ ] Tell me what `agy` showed of your plan's quota before and after, if it shows it

What A-01 leaves out on purpose: the log of changes and its clock. A thought is never changed or removed, so the log would say nothing its own moment does not, and the Dropbox layout that will read the log is not designed yet. They come with the first piece that needs them.

## After the trial

- [ ] Runs with nobody watching, on the Linux machine, with a small runner as on the Studio: only if the trial shows the agent keeps to the rules. Its one-task mode with no screen has a reported fault when no terminal is attached, so that is tried first
- [ ] Gemini as the reader of a photographed page on Android (your comment in the list of what needs your Mac)
- [ ] Dropbox as the place every device reaches (your word of 02:13): the common language is written for it from its first day

## Your rules, as they apply to Google's agent

- [ ] It reads `android` and nothing else: never `app`, `service`, `team` or `runs`
- [ ] Never your env file, a key or token, your Mac's private name, your word bank, Anki data or any real card, the dictionary's entries, finance, or your day's notes. The repository holds made-up data only
- [ ] Its sign-in is yours; I never see it and never ask for it
- [ ] What Google does with what the agent sends: Android Studio's own table says a paid plan's data is not used for training. I read that for Android Studio only, not for Antigravity's own terms

## What I do not know

- [ ] Where `agy` shows the plan and the quota, and how far Pro's quota carries one piece
- [ ] Whether the reported fault of its no-screen mode is mended
- [ ] Whether your Linux machine runs the Android emulator well
- [ ] Antigravity's own terms on what it keeps of a repository

## Sources

Read on 7 December 2026.

- [Antigravity: rules (`AGENTS.md`)](https://antigravity.google/docs/rules)
- [Antigravity CLI: headless mode](https://antigravity.google/docs/cli/headless), and [the reported fault](https://github.com/google-antigravity/antigravity-cli/issues/76)
- [Android Studio: the agents](https://developer.android.com/studio/preview/gemini), and ["Choose a tier"](https://developer.android.com/studio/gemini/feature-comparison?hl=en)
- [Google's Code Assist FAQ](https://developers.google.cn/gemini-code-assist/resources/faqs?hl=en): the older Gemini CLI no longer serves personal plans
