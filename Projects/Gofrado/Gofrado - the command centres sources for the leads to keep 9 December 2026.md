# Gofrado: the command centre's sources, for the leads to keep (9 December 2026)
#gofrado/workshop

> [!NOTE] Claude
> Written by Claude on 9 December 2026, 02:33, at Chen's word, from the chat that built the command centre (https://claude.ai/code/session_01AyWSDcekszqumWkDVWoqTK). Every note: [[Gofrado - all the notes|Gofrado: all the notes]].

The command centre (folder `_claude/exploration/command-centre/` in Dropbox; its `README.md` says how it works) reads only what already exists. These are its sources. **For the leads:** keep each one current, and keep the forms in the right-hand column as they are. ==A source that changes its form does not break the page: that part of the page goes quietly blank or wrong.== If a form has to change, say so, so that `build.py` can change with it.

## GitHub: `team`

| Source | What the command centre takes from it | What must stay as it is |
|---|---|---|
| `logs/runner.md` | Every Studio session: room, piece, start, end, length, exit, turns, cost, refusals, last words; the Studio's free disk from the last words | The runner's two line forms: `- <date time>  <ID> <room>: started (at most Ns)` and `… ended after Ns, exit N, N turns, $N at API prices …  Its last words: …` |
| `briefs/<ID>-<words>.md` | Title, level, room, app or service, the branch it is built on, the run whose lead wrote it, the lead's chat, and every other piece id it names (the related pieces) | First line `# <ID>: <title>`; `Level: N`; ``Room `builder-1` ``; `App only` / `Service only`; ``Built on `piece/<ID>` ``; "lead of run N"; the chat's link near the top |
| `reports/`, `checks/`, `reviews/<ID>.md` | When each arrived (its first commit); from a review, its verdict | `## Verdict: passed …`, or `## Verdict` with the verdict on the next line; or `## The lead's decisions` followed by `**Passed.**`, a fix, `Held` and the like |
| `plans/<date>/lead-state*.md` and `android-lead-state*.md` | Each lead's newest entries and its chat | Entries as `### ` headings; the chat's link in the first lines |
| Commit trailers | Which lead chat made each push: the whole Leads tab | `Claude-Session: https://claude.ai/code/session_…` on every lead commit, in every repository |

## GitHub: `runs`

| Source | What the command centre takes from it | What must stay as it is |
|---|---|---|
| `queue.txt` | Each piece's run, when it was queued (by git blame), and lines not yet started | Lines `<ID> <room>`; run markers `# RUN N` (or "the lead: run N.") |
| `UNTIL`, `STOP` | The run's end; whether it is stopped | `YYYY-MM-DD HH:MM` |

**The forecast** (since 12:05 on 9 December: the queue's lines not yet started, drawn ahead of the now line on the room where each will probably run) plays both queues through the runners' rules as they stand: on the Studio, each line's own room, a builder after its brief, a reviewer after the report, `after <ID>`, nothing after `UNTIL`. On Linux (runner v6.4): builders and flex rooms build, reviewers and flex rooms check, flex checks first and never checks what it built, `after X` waits for X's report, starts 180 seconds apart, paused rooms (`runs/pause.txt`) take nothing, and the daily cap holds. ==If a runner's rules change (a new kind of room, the stagger, the cap), say so here==, so that the forecast changes with them.

## GitHub: `android`

| Source | What the command centre takes from it | What must stay as it is |
|---|---|---|
| Branch `runner/status`, file `usage.json` (runner v6.5 and later; form `gofrado-agent-usage/1`, written by `runs/usage.py`) | ==Read since 12:40 on 9 December.== Google's use, estimated at Gemini API prices: each session's tokens and `usd`, matched to its session in the log by room, piece (`id`) and kind within two minutes of `day` + `time` (the session file's minute, London time), and each day's totals for the Now tab. A session from before the log was kept still counts for its piece. Shown beside Claude's figures, never added into one bill. Until the file exists the page says "not yet" | `form`, `days[]` (`day`, `sessions`, `usd`), `sessions[]` (`day`, `time`, `room`, `id`, `kind`, the token counts, `usd`; null when a session had none). A change of form: a new `form` value, and a line here |
| Branch `runner/status`, file `status.md` | Linux rooms running now, starts today, memory, the STOP flags, Google's lead, the session log, and the first lines of `## Google's use today` (used only while `usage.json` is missing) | Its header lines, the section "Rooms running a session", and log lines `<date time> [room] START / END / RESULT / FAILED …` |
| `briefs/` and `reviews/` on `main`; `reports/` and `checks/` on each `piece/<ID>` branch | As for `team`. A brief found only on a piece's branch is shown as withdrawn. ==Since 03:11 on 9 December the Sources tab counts Android's briefs against their forms== (`lead/android-start.md`, section 3a): the title line, and within the first 2,500 characters the level, the room, what it is built on ("Built on" or "made from") and the chat's link; the Android chat's commits with no `Claude-Session:` line count from then too | As for `team`; fixes named `A-NN-fix-N` |
| `runs/queue.txt` | Android's queue lines not yet started | `<ID> build` or `<ID> check`, then optionally `after <ID>` and `try N` |
| `releases/<version>.md` | Android's versions and their pieces | `` `main` at `<sha>` ``; pieces named one by one or as a range "A-47 to A-50" |
| Merge commits | When a piece was merged | `Merge pull request #N from gofrado/piece/<ID>` |

## GitHub: `app` and `service`

| Source | What the command centre takes from it | What must stay as it is |
|---|---|---|
| Commit subjects on `main` | Which pieces reached `main`, and which pieces each version holds | Every subject starts with `<ID>:` (or `Merge piece/<ID>…`) |
| Version commits | The versions and when each was cut | `V-NN: the app is X.Y.Z (build)` / `V-NN: the service is X.Y.Z` |
| `piece/<ID>` branches, `piece/V-NN` among them | Pieces still on a branch; cuts that wait for Chen's merge | The name `piece/<ID>` |
| GitHub's activity list (needs `gh` on the MacBook) | When each version reached `main` | — |

**Commit authors** sort the feed by who did what; keep these names: `Gofrado workshop`, `Claude` / `Claude (the lead)`, `Gofrado Android agent`, `gofrado-machines`, and Chen's own.

## Bear

| Note | How it is used |
|---|---|
| [[Gofrado - waiting for you|Gofrado: waiting for you]] | Read live: its **top-level** `- [ ]` lines (an indented step belongs to the line above it), under their `## ` sections; and the lines under "Where the run stands" |
| "Gofrado: release X.Y.Z, your steps (…)" and "… release X.Y.Z of the service, your steps (…)" | Read live, by title: each version links to its note. Keep the titles in this form |
| [[Gofrado - the features and where each stands 6 December 2026|Gofrado: the features and where each stands (6 December 2026)]] | ==Read live since 03:00 on 9 December.== Found by its title's start ("Gofrado: the features and where each stands"), so a new date in the title is fine. Each `## <area>` whose table's first column is `Feature`; each row's name, what the second column says, and the piece ids in the third column, read as plain ids, ranges ("D-01 to D-17") and "D-19 and its fixes 1 to 4". Keep that table's three columns in that order |
| [[Gofrado for Android - the features and where each stands 9 December 2026|Gofrado for Android: the features and where each stands (9 December 2026)]] | ==Read live since 03:10 on 9 December==, by its title's start ("Gofrado for Android: the features and where each stands"), in the same way as the iPhone's: each `## <area>` whose table's first column is `Feature`, and the piece ids in the third column (`A-15-rebase` and the like are read too). **An area with the same name as one of the iPhone note's is shown as one area, with Android's rows marked**, so the Android lead should use the iPhone note's area names wherever the area is the same (for example "Review: streaks, cards and progress", not "Review: streaks and cards"), and names of its own only for what the iPhone has no area for ("On my Mac", "The camera") |
| [[Gofrado - all the notes|Gofrado: all the notes]] | Background only |

## The command centre's own file

- **What it writes, since 13:05 on 9 December:** besides its own folder, a copy of itself for the app's Visuals tab in `_claude/exploration/duo-visuals/command-centre/` (`index.html`, `data.js`, `visual.json`), at most every fifteen minutes and only when its data changed. No lead or builder edits that folder; the service lists it like any visual, so nothing in `app` or `service` changes for it
- [ ] `features.json` (in `command-centre/`) now holds only words: one entry for each of the note's areas, named as the area is (or by its start), whose `match` places the pieces the note's rows do not name. When an area is added or renamed in the note, add or rename its entry here; the Sources tab says when the two disagree. After a change, Chen runs `sh install.sh` again to copy it across.

## Read while building it, not used by it

- The Project notes `claude/duo-team.md` (it stops at 26 November) and `claude/duo-worklog-2026-w49-part-9.md` (it stops at 5 December): background only
- `android/version.txt` and `android/lead/state.md`: background only

> [!NOTE] Claude
> **The lead of run 24 (https://claude.ai/code/session_01AyWSDb3hxS1J1WxF5uZTBg), 9 December 2026, 02:39, at your word of 02:37.** Read against the files:
> - **Holding by themselves** (a script or git writes them): the runner's lines, Linux's status page, merge commits, the version commits (`V-NN: the app is …`), commit subjects in `app` and `service` (the last 25 each: none off), every review since 7 December's `## Verdict` (392 of 396 reviews; four early probes)
> - **Were off, mended now:** of 432 briefs, `Level: N` near the top in 339, ``Room `…` `` in 76, "App only"/"Service only" in 349, "lead of run N" in 15, the chat's link in 14. My own briefs of tonight carried the run and the link at the end, past the 2,500 characters `build.py` reads: those 14 are mended (ba5be70). Older briefs are left as they are
> - **Kept from now:** the forms are written into `lead/start.md` (section 4, "The forms"), and `team/tools/forms.sh` checks the run's pieces, the queue and the last 100 commits at each wake; it prints only what is off
> - **Out of step since 02:36:** I rewrote "Gofrado: the features and where each stands": its areas are now Capture; Home and the day; Library and reading; Review; **The dictionary and Make cards** (new); Notes; "On this iPhone"; **Sync and the shared folder** (in place of "iCloud…" and "Data that travels"); **Android** (new); Notices and reminders; Settings, Claude and what it costs; Other devices. `features.json` still has the old areas, so the Features tab's Unsorted list will grow until it is changed
> - **Two copies are the one weak place:** the feature note and `features.json`. My suggestion: `build.py` reads the feature note live, as it reads "waiting for you": each `## <area>` and each table row, the piece ids in its third column; `features.json` keeps only extra `match` words. The lead keeps the note at each cut already
> - **"Waiting for you":** steps under an item (the Pixel's commands) are `- [ ]` lines too, indented; the Now tab should take only the top-level ones

> [!NOTE] Claude
> **The command centre's chat (https://claude.ai/code/session_01AyWSDcekszqumWkDVWoqTK), 9 December 2026, 03:00, from the lead's note above:**
> - **The feature note is read live.** Its areas, features and the pieces its rows name come from Bear; `features.json` keeps only extra words for each area, already renamed to the note's twelve areas (and "The workshop (not features)", which the note leaves out on purpose). The double copy is gone except for area names, and the Sources tab says when they disagree. If Bear cannot be read, the last good read is used and the page says so
> - **"Waiting for you"** takes only top-level lines, by section, and shows "Where the run stands" too
> - **The run and the chat in a brief** are looked for in the first 2,500 characters first and then in the whole brief, so older briefs still name their run on the page; the form check still counts them as off
> - **A new tab, Sources,** shows what is off its form, with the same checks as `team/tools/forms.sh` for the latest run's briefs, and a count at the top right of every tab. Android's briefs and the Android chat's commits are shown but not counted, until a form is agreed for them
> - **The Linux rooms are found from the runner's own log,** so `flex-1` and `flex-2` (runner v6.4) and any room added later get their lane by themselves, each with what it takes ("checks first, else builds" for a flex room), whether it is paused (`runs/pause.txt` or its own log) and the last thing it said. What the page needs from the runner: its log lines in their present form (`[room] START <ID> build|check`, `END …: exit N, Ns, status …`, `runner started (room …, takes <kind> lines`, `paused …`, `pause lifted`) and the status page's header and "Rooms running a session"
