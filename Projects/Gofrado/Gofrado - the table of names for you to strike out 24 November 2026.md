# Gofrado: the table of names, for you to strike out (24 November 2026)
#gofrado/name

*From the lead chat (Claude Fable 5.2). Stage 0 of "Gofrado: renaming the inside, the plan". A subagent (S-07) read both repos, the install script and the folders beside them between 01:50 and 01:55 on 24 November, and sorted every "Duo" into the app or the phone. This note is my digest of its table. The full table, with a file and line or a repeatable command for every row, is on the Mac: `_claude/exploration/duo-reports/2026-11-24-table-of-names/table.md` (383 lines). Nothing has been renamed.*

*How to use it: strike out any row you want left alone, and answer the points at the end. Each has my proposal, so "as proposed" is an answer.*

## What I checked myself

- The counts repeat: 189 lines say "duo" in the app repo and 545 in the service; 44 settings begin `DUO_`; 216 lines name the package
- The five risks below are in the code as described: I read each place
- No setting stored on the phone carries the old name. My plan said some did; that was wrong, and stage 2 is simpler for it

Not checked by me: the rest of the table's rows, line by line.

## The five things most likely to go wrong

Each is already answered in the plan; they are here so that you know where the care goes.

1. **The data folder.** `~/.local/share/duo-service` holds the installed copy and also all the service's data. If the path changes and the data does not move with it, the service starts empty and says nothing
2. **Two start-up entries.** The install script stops only the entry it is about to write. Under a new name, the old service would keep running on the same port
3. **The env file.** A service that reads only the new setting names will not start until the file is changed. The install script reads two of the settings from that file too
4. **Links, on both sides.** Today the service refuses a notice whose link is not `duo://`, and the phone sends any other link to the inbox. So the phone must read both forms first, then the service accept both, and only then anything write the new form
5. **Names inside data that look like code.** Three of them, listed under "Stays" below

## What changes, by stage

### Stage 1. What Xcode shows (23 lines)

| Old | New |
|---|---|
| `Duo.xcodeproj` | `Gofrado.xcodeproj` |
| The target, the scheme, the product `Duo.app`, the module | `Gofrado` |
| "the Duo target" in two Health messages you see | "the Gofrado target" |
| The scripts' and the watcher's use of those names | follow |

- [ ] First, each of the four actions and the destination list gets a fixed identifier equal to its present name (four or five lines). Apple's documentation does not say whether the module's name is part of an action's identity in Shortcuts; with the identifiers fixed it cannot matter

### Stage 2. The app repo's insides

| Old | New |
|---|---|
| The source folder `Duo/` | `Gofrado/` |
| `DuoIntents.swift`, `Duo.entitlements`, `DuoMac.entitlements` | `GofradoIntents.swift`, `Gofrado.entitlements`, `GofradoMac.entitlements` |
| The type `DuoShortcuts` (the only type with the name) | `GofradoShortcuts` |
| 13 debug settings of the picture scripts (`DUO_SCREENS_…`) | `GOFRADO_SCREENS_…` |
| Made on the fly, stored nowhere: `duo-visual://`, `duo-word://`, the camera's queue names, the test host | renamed freely |
| Notification identifiers on the phone, `duo-notice.…` | `gofrado-notice.…`; both treated as ours for a few weeks, so that old pending ones can still be cancelled |
| The repo folder `~/Code/Duo` | `~/Code/Gofrado` |

### Stage 3. The service's settings (44 names)

- [ ] Every `DUO_X` becomes `GOFRADO_X`. All 44 are read in one place, which reads the new name first and the old one if the new is missing
- [ ] The install script does the same for the two it reads (the port and the token), and looks for the env file in the new folder first, then the old
- [ ] Three of the names are shown to you in the app's help texts (the token, the scans folder, the visuals folder): they change with this stage

### Stage 4. The service itself

| Old | New |
|---|---|
| The package `duo_service` (216 lines), the project `duo-service` | `gofrado_service`, `gofrado-service` |
| `~/.config/duo-service/env` | `~/.config/gofrado-service/env` |
| `~/.local/share/duo-service` (the installed copy, `state`, `bookcase-photos`) | `~/.local/share/gofrado-service`, moved once with the service stopped, after a backup |
| The start-up entry `local.duo-service` | `local.gofrado-service`; the old one is stopped and removed by the same script |
| The log `duo-service.log` | `gofrado-service.log` from then on; the old log stays as it is |
| The Python environment `~/.venvs/duo-service` | `~/.venvs/gofrado-service` |
| Dropbox: `duo-service`, `duo-backups`, `duo-notices`, `duo-visuals` | `gofrado-…` |
| New backups `duo-state-<date>` | `gofrado-state-<date>`; both names are counted and pruned |

### Stage 5. Links (nine forms)

`duo://cards`, `notices`, `settings`, `today`, `capture`, `read`, `progress`, `streaks`, `visuals/<id>` become `gofrado://…`. They are not registered with iOS: they are only read by the app inside a notice. Old ones sit in the service's kept notices and in notifications already on the phone, so `duo://` is read for good.

### Stage 6. The words around it

| Old | New |
|---|---|
| Dropbox: `duo-team`, `duo-reports` | `gofrado-team`, `gofrado-reports`; the dated reports inside keep their names |
| Living Project notes | new names at their next rewrite |

## Stays "Duo"

- **The phone.** 21 lines in the app repo and 4 in the service mean the iPhone Duo: the layout code for its two screens, the device type in the picture script, a device called "Duo" in two tests. They are listed in section 3 of the full table so that nobody renames them
- **History.** Commit messages, dated reports, archived worklogs, old notes, the daily notes' old closing lines, the old log, backups already made, copies of the knowledge base already made, the copy of the phone's old container in `Bench/`
- **Your own words.** Two quotations of you that say "the Duo app"
- **Three names inside data:**
  - Our Oxford's entries carry ids `duo-<number>` in the live database. A new form would make duplicates of entries already added
  - The file `duo-oxford.js` and the mark it leaves in the page
  - The reader of old links, `duo://`

## Outside the two repos: needs your go-ahead

These name the service's paths and are not ours to change without you.

- **The morning skill** (`daily_note`): six lines in `SKILL.md` and `references/capture.md`, one of which reads a file inside the service's data folder. When stage 4 moves that folder, those lines must change on the same day, or the 06:15 note loses what it reads there
- **The Friday task for Our Oxford**: it opens `duo-visuals` by path, and its checklist and its copy of the sync script live there
- **Any scheduled task that leaves notices** in `duo-notices`, or writes `duo://` links in its prompt. Their prompts are not visible to me

## For you to decide

**All eight: "as proposed"** (said to the lead on 24 November at 02:15; written here by the lead). Nothing was struck out.

**1. The morning skill's six lines, at stage 4.** Proposal: I prepare the exact changes, you read them, and they go in on the day of stage 4, with the 06:15 note checked the next morning.

**Your answer:**

**2. The scheduled tasks' prompts (Our Oxford on Fridays, anything that posts notices).** Proposal: you paste me their prompts when stage 4 is near; I return each with its paths changed, and you save them.

**Your answer:**

**3. The Anki tag `duo-cards` on cards that Make cards writes.** Proposal: new cards get `gofrado-cards`, and you rename the old tag once yourself in Anki's browser (one action), so that no chat writes to your old notes.

**Your answer:**

**4. Names written into the language folder from now on: the knowledge base's safety copies (`…bak-pre-duo-<date>`), the authoring files (`authoring_duo-…`), the review log's session name (`duo-app`).** Proposal: the new name from the day of the change; everything already written keeps its name. Nothing reads them back by name.

**Your answer:**

**5. The pages' bridge.** The visual pages call the app by the name `duo`. Proposal: the app answers to both `duo` and `gofrado`; pages already kept on your devices go on working, and new pages use the new name.

**Your answer:**

**6. The simulators "Duo screens folded" and "Duo screens open".** The subagent took "Duo" there for the phone; I read it as the app's pictures, since the open one is an iPad. Proposal: "Gofrado screens …", and the script removes the two old ones.

**Your answer:**

**7. The description "the iPhone Duo app" in the service's own first lines.** Proposal: "the Gofrado app".

**Your answer:**

**8. Anything struck out above, or anything else to leave alone.**

**Your answer:**

## One thing that is not about names

The subagent asked whether the "Check notices" automation was made again after the change of bundle ID. It is section 7 of "Gofrado: the Shortcuts, set up and tested": until the app's action is picked again in each shortcut, the two daily triggers still point at the old app.
