# Gofrado: two builders and two reviewers, the plan (2 December 2026)
#gofrado/workshop

**The chat that reads this note is the lead's: https://claude.ai/code/session_01AyWSDbMdy611Yg3YsR3utc**

Written by the lead of run 15, begun 1 December 2026, 22:37, from your question of 20:59: "if we are to try a second builder and a second review tomorrow, how should we design the split the workload". A plan, nothing built. The rules and the state: [[Gofrado - the leads handover|Gofrado: the lead's handover]]. Your one decision is question 105 in [[Gofrado - questions for you 30 November 2026|Gofrado: questions for you (30 November 2026)]]. Its row: [[Gofrado - ideas and plans the index from 30 November 2026|Gofrado: ideas and plans, the index (from 30 November 2026)]].

## The short of it

- A second builder can start as soon as its room exists: the runner already knows `builder-2`
- A second reviewer cannot: the runner knows one reviewer room. That is a change to the runner, which I write and you install
- One reviewer does not keep up with two builders: on 1 December the reviewer worked 14.5 hours against the builder's 16.4
- Two builders in the app at once would collide in six shared files that nearly every piece touches. They must be split first, by one piece that runs alone
- So: three preparations, then a first double run with the work in two lanes

## What 1 December measured

From `team/logs/runner.md`, the sessions that ended on 1 December up to 22:37.

| | Sessions | Median | Mean | Longest | Hours in all | At API prices, by Claude Code's count |
|---|---|---|---|---|---|---|
| Builder | 36 | 20 min | 27 min | 66 min | 16.4 | $151 |
| Reviewer | 34 | 23 min | 26 min | 65 min | 14.5 | $66 |

- A report waited for its review 9 minutes at the median and 21 on average; 10 of 33 waited more than 20 minutes, the longest 133
- So the reviewer is nearly as busy as the builder. With two builders and one reviewer, reviews would fall hours behind and fixes would come late, on top of pieces already built
- Not measured: how much slower a build and a set of pictures are while a second build runs on the Studio. The first double run measures it

## Where two builders collide

The files most often changed by the app's last 56 pieces (S-02 to B-110-fix-1):

| File | Pieces that changed it |
|---|---|
| `Checks/main.swift` (every check is registered here) | 49 |
| `Gofrado/Debug/ScreenShow.swift` (every picture's stand-in) | 31 |
| `Checks/screens.sh` | 19 |
| `Checks/run.sh` | 19 |
| `Gofrado/Model/MacWords.swift` | 15 |
| `Checks/words/on_purpose.tsv` | 13 |

On your Mac's side, 25 of the last 26 pieces changed `README.md`; nothing else stands out.

Two pieces built at the same time on two branches would each add lines at the same places in these files, and joining them would be handwork every time. Everything else is spread thinly: no page of the app was changed by more than 15 of the 56.

## The two lanes

- **Lane 1, `builder-1`: the Mac's mode in the app.** Capture, Library, Cards, Streaks, Settings: the S, R and B pieces of the app
- **Lane 2, `builder-2`: your Mac's service, and the phone's own space.** The service is another repository, so it never collides with lane 1. The space's pieces (N) already may not change a file of the Mac's mode, by their own rule; only the shared lists above stand between them and lane 1
- **A piece with two halves** (your Mac's and the app's, as B-114 and B-115 tonight) is two briefs. The Mac's brief fixes the shape of the answer, and both halves are built at the same time, one in each lane
- **Each lane is its own chain** in the app: a piece is built on the piece before it in its lane
- **A join piece at each cut.** Before a release, one builder session joins lane 2's last app branch into lane 1's on a branch of its own, runs every check and the whole set of pictures, and the release is cut there. Your merge stays one fast-forward
- **Reviews by lane**, once there are two reviewers: `reviewer` takes lane 1, `reviewer-2` lane 2
- **What stays single:** the lead, the release note, the question list, and you

## Before the first double run

- [ ] **A piece that splits the shared lists** (app, level 3, alone in the line, nothing else in the app while it runs): each check file registers itself; the pictures' stand-ins move out of the one `ScreenShow.swift` into a file a page; `screens.sh` and `run.sh` read their lists from a folder of small files; the Mac's words and the allowed words are kept a file an area. Nothing a reader sees changes: the whole set of pictures the same before and after
- [ ] **On your Mac's side:** the README's lines by area into files of their own, in the same way (service, level 1)
- [ ] **The runner, changed by me:** rooms `reviewer-2` to `reviewer-9`; a time limit on its own pull and fetch (the 46 minutes of standing still at 13:40 on 1 December); nothing else. Tried in the harness (`check-run.sh`) before you see it
- [ ] **A Release build in the workshop** (B-110's lesson: a fault that only a Release build shows went through two sessions): `build.sh` gains `ios release` and `mac release`, and the settings gain the rule that lets them run. A new fingerprint, which I tell you
- [ ] **Your steps at the Studio**, with the runner stopped (I write them out in full, each beginning with `cd`, once you say yes):
  - [ ] Install the new runner and the new settings with `sudo`, as before
  - [ ] Make the rooms `~/Code/builder-2` and `~/Code/reviewer-2` as `builder-1` was made: the three clones and the room's own Python environment
  - [ ] In each new room, `sh team/tools/studio-check.sh`, and paste me its lines
  - [ ] Look at how much of the week's usage the Studio's account has left: a double run uses about twice as much in the same hours. I cannot see it from here
  - [ ] Start the runner with `GOFRADO_RUN_AT_ONCE=4` beside the day's cap

## Where a session's time goes (added 2 December, 01:15, from your question of 01:13)

From the record of every call the sessions of 1 and 2 December made (`team/logs/*-calls.md`, 39 pieces). The time of a run is taken as the time to the session's next call, so it includes a little thinking; a gap over fifteen minutes is cut to fifteen.

| | Builder | Reviewer | One run takes |
|---|---|---|---|
| Pictures and lists of steps | 33% | 33% | about 2 minutes |
| The app's checks (`run.sh`) | 16% | 32% | 78 seconds, about 6 runs a session |
| Your Mac's tests (`pytest`) | 9% | 15% | about 8 minutes for the whole suite |
| The two clean builds | 3% | 2% | under 30 seconds each |
| Lint | 2% | 2% | |
| **All five** | **63%** | **83%** | |

- The builds are cheap. The cost is the suites, run before the piece, after it, and once more for every fault the reviewer plants
- A small piece on your Mac pays most: B-109 changed ten lines, and its two sessions took 18 and 20 minutes, of which the whole suite run twice was about 16 each
- **Done at 01:15, in the rooms' rules:** a count that the piece before already wrote down is not run again at the base. It saves one whole suite a session on your Mac's pieces (about 8 minutes) and one `run.sh` on the app's
- **For the next run, three small pieces:**
  - [ ] `run.sh only=<a piece's checks>`, so that a planted fault costs seconds and not 78 of them: the reviewer's largest single cost
  - [ ] Your Mac's tests run in parallel, tried on the Studio: 8 minutes may become 2 or 3 if the tests do not share files
  - [ ] The reviewer's faults on your Mac's side run the one test file that should fail, then the whole suite once at the end
- **Packing more into a piece** saves one set of these runs for each piece folded into another, about 5 minutes for an app piece and 30 for one on your Mac today. It costs three things: a session's ninety minutes are reached sooner (S-15 took 58); a fault holds everything packed with it (B-110 moved last night's cut); and the reviewer's faults and my reading grow with the piece. So I pack only small things of one page or one file, as the sweeps do, and cut the cost of the runs instead

## The first double run

- [ ] Half a day, with you awake, not a night: the queue has two chains, and the first collision should be seen by somebody
- [ ] A short line in each lane, four or five pieces, with one piece of two halves among them
- [ ] One join piece at its end, and a release cut there
- [ ] What I report after it: the minutes a piece took against tonight's; how long reports waited; what the join had to mend by hand; what the Studio's check times were with two builds at once
- [ ] If the join is handwork, or the reviews fall behind, the next run goes back to one lane and I say why

## The next batch, by lane

What is known today; the order inside a lane is by what you want first.

| Lane 1: the Mac's mode in the app | Lane 2: your Mac, and the space |
|---|---|
| A book hidden for good, the app's page (question 102) | A book hidden for good, your Mac's list (102) |
| A bookcase's removed spine in Recently Deleted, the app (103) | The same, your Mac (103) |
| A knickknack's cut-out drawn on the shelf (104) | Where the cut-out is kept on your Mac (104) |
| Correct and Sections read the Library again | The rest of your Mac's messages in the app's words |
| The bookcases' other changes in the rule of order | A page that is not HTML, or cut at its limit |
| The app's sweep (Z-03), if it falls out of run 15 | Your Mac's sweep (Z-04), if it falls out of run 15 |
| The calendar in place of the daily note (plan G2), once it is a plan | The space's next steps |

## Not sure

- The Studio's account: whether two builders and two reviewers stay inside the plan's limits for a whole day
- The Studio itself: two clean builds and two sets of simulators at once have never run there
- The lead: I read every check. Twice the checks an hour means shorter wakes, about fifteen minutes in place of twenty-five, or level 1 for more pieces
- Whether the split of the shared lists removes the collisions or only most of them: the first join shows it