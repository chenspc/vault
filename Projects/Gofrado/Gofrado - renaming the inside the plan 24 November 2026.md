# Gofrado: renaming the inside, the plan (24 November 2026)
#gofrado/name

*From the lead chat (Claude Fable 5.2). On 24 November you asked for the inside to say Gofrado too, all the way down to the service, "when appropriate", with no hurry: "I hope things look clean and consistent throughout regardless whether user sees it or not." This is the plan. Nothing in it starts before you have read it; tonight's switch of the bundle ID is not affected. It replaces the rule "Gofrado outside, Duo inside" of the first renaming plan.*

## Is there a reason not to do it?

No reason against it. There are five conditions, and the plan is built round them.

- **"Duo" is also your phone.** About 22 lines in the app repo mean the iPhone Duo ("the Duo's cover screen", the simulators called "Duo screens folded"). Those stay. So nothing is replaced by a search: every line is read
- **The service holds your data and runs all day.** Its settings, its data folder and its start-up entry carry the old name. They move with the service stopped, after a backup, with a way back, and never together with a feature
- **Names that are stored must not be orphaned.** Links (`duo://cards`) sit inside notices already sent; settings sit on the phone under old keys. The old form goes on being read; only the new form is written
- **History stays history.** Commit messages, archived worklogs, old Bear notes and old day notes ("Closed out in Duo") keep what they said. Rewriting them would lose the record, and would not make anything cleaner
- **One thing at a time.** Each stage is a piece of its own with its own release and trials, at a moment when no feature piece is open

One point of timing matters: the push sender will add new settings to your env file. If the settings are renamed first, the new ones are born with the right name. So stage 3 comes before the push pieces.

## What it covers (counted on 24 November)

| Where | What carries the old name |
|---|---|
| Xcode | The project file (`Duo.xcodeproj`), the target, the scheme, the product (`Duo.app`), the Swift module |
| The app repo | The folder `~/Code/Duo` and the source folder `Duo/`; 3 files (`DuoIntents.swift`, the two entitlements files); a few type names (`DuoShortcuts`); 34 lines in the scripts; 11 lines with `duo://`; names of stored settings and queues |
| The service's code | The package `duo_service` (216 lines in 155 files name it), the project name `duo-service`, the README (72 lines) |
| The service on your Mac | 44 settings beginning `DUO_`; the env file's folder `~/.config/duo-service`; the installed copy and its data in `~/.local/share/duo-service`; the start-up entry `local.duo-service`; the log `duo-service.log`; the Python environment `~/.venvs/duo-service` |
| Dropbox | `_claude/exploration/duo-service`, `duo-backups`, `duo-visuals`, `duo-notices`, `duo-team`, `duo-reports` |
| Links | `duo://today`, `duo://cards` and the rest: 16 lines in the service, 11 in the app, and an unknown number inside notices already stored |
| The chats | Three chats' connected folders and sandboxes; the build watcher; 25 Project notes named `claude/duo-…`; the Bear notes titled "Duo: …" |

## The new names

| Kind | Old | New |
|---|---|---|
| Xcode names and Swift types | `Duo`, `DuoShortcuts` | `Gofrado`, `GofradoShortcuts` |
| Folders, the package, the project | `duo-service`, `duo_service` | `gofrado-service`, `gofrado_service` |
| Settings | `DUO_TOKEN` | `GOFRADO_TOKEN` |
| Links | `duo://cards` | `gofrado://cards` |
| The start-up entry | `local.duo-service` | `local.gofrado-service` |

**Stays "Duo" on purpose:** the iPhone Duo wherever the phone is meant; everything that is history; the reading of old `duo://` links.

## The stages

Each is one brief, one release, and a short must-try list. Sizes are rough.

### Stage 0. The table of names (the lead; before anything is built)

- [x] Done 24 November, 01:58: the table is in "Gofrado: the table of names, for you to strike out (24 November 2026)", with eight points for you. The lead writes the full table, old name to new, from a reading of both repos, the install script and the chats' set-up: every file, type, setting, folder, link and stored key
- [ ] It marks each stored name (a setting on the phone, a key, a link) with how the old form goes on being read
- [ ] It lists what else on your Mac names these paths and is not ours to change without your go-ahead: the morning skill, scheduled tasks, the vocabulary tools, anything that writes into `duo-notices`
- [ ] You read it and strike out anything you want left alone

### Stage 1. What Xcode shows (the builder; small)

- [ ] The project file, the target, the scheme, the product and the module become Gofrado; the scripts and the watcher follow
- [ ] The Dock then says Gofrado without the string catalog's help
- [ ] Checked first: whether renaming the module or the intent types changes how Shortcuts identifies the app's actions. If it does, your five shortcuts need their actions picked again, once, and this stage is timed to share that with stage 2
- [ ] You: open the renamed project in Xcode, restart the watcher

### Stage 2. The app repo's insides (the builder; medium)

- [ ] The source folder, the three files, the type names, the comments and the fixtures; the test host `duo-screens.invalid`
- [ ] Stored on the phone: only the notification identifiers carry the old name (`duo-notice.…`); both forms are treated as ours for a few weeks. No setting on the phone carries it (found by stage 0; my first version of this line was wrong)
- [ ] The repo folder becomes `~/Code/Gofrado`
- [ ] You: one `mv` in Terminal, connect the folder again in the three chats, restart the watcher

### Stage 3. The service's settings (the builder; small; before the push pieces)

- [ ] The service reads `GOFRADO_…` first and still accepts `DUO_…`, saying once in its log which old names it met
- [ ] `.env.example`, the README and the install script use the new names
- [ ] You: one command that renames the settings in your env file without showing their values. Nothing breaks if you do it a week later
- [ ] The push sender's settings are then written as `GOFRADO_APNS_…` from the start

### Stage 4. The service itself (the builder; large; at a quiet moment)

- [ ] The package becomes `gofrado_service`, the project `gofrado-service`; tests and tools follow
- [ ] The install script, with the service stopped: makes a backup; moves the installed copy and its data folder; moves the env file's folder; removes the old start-up entry and installs the new one; starts the service and checks that it answers and can reach Bear, as now
- [ ] A way back is written into the same script: one command that puts everything where it was
- [ ] The Dropbox folders `duo-backups`, `duo-visuals` and `duo-notices` are renamed, after checking what else writes into them
- [ ] The repo folder becomes `_claude/exploration/gofrado-service`
- [ ] You: run the install, connect the folder again in the three chats, and the must-try list: Today loads, a capture lands, a test notice arrives, a backup is made

### Stage 5. Links (the builder; small)

- [ ] In this order, because today each side refuses the other form: the app reads both `duo://` and `gofrado://`; then the service accepts both; only then does anything write `gofrado://`
- [ ] The app and the service go on reading `duo://` for good, so that every notice and note already made still opens

### Stage 6. The words around it (the lead)

- [ ] `duo-team` and `duo-reports` in Dropbox become `gofrado-team` and `gofrado-reports`
- [ ] Project notes: the living ones get new names at their next rewrite (`claude/gofrado-team.md`, `claude/gofrado-handover.md`, the next week's worklog); the archives and feature notes of past work keep theirs, with one note saying where things went
- [ ] Bear: new notes are titled "Gofrado: …"; old notes keep their titles
- [ ] The chats' own set-up: sandboxes, paths in the builder's and the lead's standing instructions

### Stage 7. Taking the scaffolding away (the builder; small; some weeks later)

- [ ] The service stops accepting `DUO_…` settings, once its log has shown none in use for a few weeks
- [ ] A last reading of both repos: "Duo" appears only for the phone, in history, and in the reader of old links

## The order I propose

- [ ] Now: nothing. Finish the switch of the bundle ID; the builder finishes B-04
- [ ] Next: stage 0, then stage 3, so that push starts with the new setting names
- [ ] Stage 1 whenever the builder is free between pieces
- [ ] Stages 2, 4 and 5 one at a time, each at a quiet moment, never beside a feature piece
- [ ] Stage 6 at a week's boundary, when a new worklog starts anyway
- [ ] Stage 7 some weeks after stage 4

## For you to decide

**1. The order above, with the settings before push.**

**Your answer:** as proposed. ("Follow your suggestions", said to the lead on 24 November at 01:48, for all four points; written here by the lead.)

**2. Stored links: read `duo://` for good, as proposed, or rewrite the stored notices once and drop the old form later?** Reading for good costs a few lines and can never lose a link.

**Your answer:** as proposed: `duo://` is read for good.

**3. Project notes: rename only the living ones, as proposed, or all 25?** Renaming all means rewriting each archive once, and every chat reading them all again.

**Your answer:** as proposed: only the living ones.

**4. Anything to leave alone.**

**Your answer:** nothing beyond what the plan already keeps (the phone's name, history, the reading of old links). You can still strike things out of the table of stage 0.

## What I have not checked

- Whether renaming the module or the intent types changes the actions' identity in Shortcuts (stage 1 checks it before anything is renamed)
- What else on your Mac names these paths: the morning skill, scheduled tasks, the vocabulary tools. Stage 0 lists them; none is touched without your go-ahead
- How many stored notices carry a `duo://` link: the service's data folder is not connected to this chat
