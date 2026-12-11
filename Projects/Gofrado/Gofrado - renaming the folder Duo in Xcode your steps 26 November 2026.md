# Gofrado: renaming the folder Duo in Xcode, your steps (26 November 2026)
#gofrado/name

From the lead, 26 November 2026, 17:43. **For when you choose, after 0.42.0 is deployed, tried and committed.** It is the last of stage 2 of the rename: the source folder `Duo/` becomes `Gofrado/`, and the two entitlements files take the new name. The steps are the builder's (B-48, part 3, read from the project file), read and rehearsed by me on a copy outside the repo: with the folder moved and the project file's four places changed, the scripts find `Gofrado` by themselves and all 2,214 checks pass. **Neither chat can do the step in Xcode; it is yours.** About ten minutes.

## The second go (added 26 November, 18:45). Follow this list only, and stop at its last line

The first go was right at every step: `git status` showed the 171 expected lines and only the commit was left. The next line ticked was the way back, which undid the rename. That is this note's fault: it set the way back as a checklist straight after the check. Nothing is lost: the tree is at the 0.42.0 commit and `Duo/` has its 170 files. The ticks below this section are the record of the first go.

- [ ] Stop the watcher (Ctrl-C in its Terminal window) and quit Xcode
- [ ] Remove the empty folder the first go left at the repo's root (the command refuses if the folder holds anything but a `.DS_Store`):
  ```
  cd ~/Code/Duo && rm -f Gofrado/.DS_Store && rmdir Gofrado
  ```
- [ ] `cd ~/Code/Duo && git status` shows nothing to commit
- [ ] The rename, by **one** of two ways:
  - [ ] **In Xcode, as before** (it worked on your Mac at 18:08): open `Gofrado.xcodeproj` and do the four steps of "In Xcode" below
  - [ ] **Or in Terminal**, with Xcode still quit. One paste. Its result for the project file is byte for byte the one the lead rehearsed, on which all 2,214 checks pass; the command itself has not been run on your Mac:
    ```
    cd ~/Code/Duo && git mv Duo Gofrado && git mv Gofrado/Duo.entitlements Gofrado/Gofrado.entitlements && git mv Gofrado/DuoMac.entitlements Gofrado/GofradoMac.entitlements && sed -i '' -e 's#"path": "Duo"#"path": "Gofrado"#' -e 's#Duo/Duo.entitlements#Gofrado/Gofrado.entitlements#' -e 's#Duo/DuoMac.entitlements#Gofrado/GofradoMac.entitlements#' -e 's#Duo/Info.plist#Gofrado/Info.plist#' Gofrado.xcodeproj/project.xcproj
    ```
- [ ] In Xcode: Product → Clean Build Folder; build for the iPhone, then for My Mac, each with 0 errors. Signing & Capabilities shows the same capabilities as before
- [ ] `cd ~/Code/Duo && sh Checks/run.sh` ends "All 2214 checks pass", with "names: all 28 checks pass"
- [ ] `cd ~/Code/Duo && git add -A && git status` shows the project file modified and 170 renames, nothing else
- [ ] **Commit. This is the step that was missed:**
  ```
  cd ~/Code/Duo && git add -A && git commit -m "Rename the source folder Duo to Gofrado (stage 2 of the rename)" -m $'Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw'
  ```
- [ ] Start the watcher again (`cd ~/Code/Duo && sh Checks/build.sh watch`) and tell the lead

**Stop here.** Everything below is the first go's record. "Only if something went wrong" is not a step.

**Done, and read by the lead (26 November, 18:58).** You said "Done" at 18:55. From the mount, without git:

- `Duo/` is gone; `Gofrado/` has 170 files, each with the contents it had at the close of 0.42.0, the two entitlements under their new names
- The project file is byte for byte the 0.42.0 one with four lines changed (the folder's path and the three settings); the exception that keeps `Info.plist` out of the target is in place
- The last commit is "Rename the source folder Duo to Gofrado (stage 2 of the rename)"
- The watcher, started at 18:55, built for the Mac from the renamed tree: 0 errors, 0 warnings
- The lead's own: all 2,214 checks pass, names 28, type-check of 90 files
- Changed on the lead's side: the type-check script, the watch script, and the sums of the project's files (a new snapshot under the new names). Left for the next run, since they are the builder's reading: the paths in the briefs' common files and one path in the service's README

## What the project file says today

- The source folder is `Duo`, taken whole by the project, with one exception: `Info.plist` is kept out of the target
- Three build settings name the folder: `Code Signing Entitlements` (`Duo/Duo.entitlements`), its macOS line (`Duo/DuoMac.entitlements`), and `Info.plist File` (`Duo/Info.plist`)
- The schemes and the workspace do not name it. 170 files are under `Duo/`

## Before

- [x] The queue is closed and no chat is building
- [x] Stop the watcher (Ctrl-C in its Terminal window)
- [x] In Terminal, in `~/Code/Duo`: `git status` shows nothing to commit. If it shows anything, commit it or put it aside first
- [x] Quit Xcode and open `Gofrado.xcodeproj` again, so that it starts from the committed state

## In Xcode

- [x] In the Project navigator (⌘1), click the folder **Duo**, press Return, type `Gofrado`, press Return. Xcode renames the folder on disk and the project's path to it together
- [x] Inside it, in the same way: `Duo.entitlements` → `Gofrado.entitlements`, and `DuoMac.entitlements` → `GofradoMac.entitlements`
- [x] Select the project, the target **Gofrado**, **Build Settings**, with **All** and **Combined**. In the filter:
  - [x] `Code Signing Entitlements`: `Gofrado/Gofrado.entitlements`. Open the row: its macOS line ("Any macOS SDK") must read `Gofrado/GofradoMac.entitlements`. If the row has Debug and Release lines, set both
  - [x] `Info.plist File`: `Gofrado/Info.plist`
  - [x] `Generate Info.plist File` stays **Yes**
- [x] Select the folder **Gofrado** and open the File inspector (⌥⌘1): among the target membership's exceptions, `Info.plist` is still kept out of the target **Gofrado**. If it is not, add it back there

## What must stay as it is

- [x] In **Signing & Capabilities**: the bundle identifier, the team and every capability, on both platforms. They should show the same list as before. If they show none, the entitlements setting is wrong (see below)
- [x] `InfoPlist.xcstrings` stays at the top of the folder. Do not move it
- [x] Nothing else is renamed: the project, the scheme and the product are Gofrado already

## The checks afterwards

- [x] In Xcode: Product → Clean Build Folder; build for the iPhone, then for My Mac. Both with 0 errors and no new warning
- [x] In Terminal, in `~/Code/Duo`: `sh Checks/run.sh` ends "All 2214 checks pass" (or the day's count), with "names: all 28 checks pass"
- [x] Start the watcher again (`sh Checks/build.sh watch`)
- [x] Run the app on the phone once: it opens on Today, and a notification still opens its notice

## What `git status` should show, after `git add -A`

**If it shows exactly this, go straight to "After" and commit.**

- [x] 170 lines `renamed: Duo/… -> Gofrado/…`, two of them the entitlements under their new names
- [x] `modified:` the project file, and its diff is four lines: the folder's path and the three settings
- [x] Nothing else. A changed `Info.plist`, a changed entitlements file's contents, or a change in the bundle identifier or the team's lines means something went further. Do not commit; go back

## Only if something went wrong (otherwise skip this whole section and go to "After")

- "Build input file cannot be found: '…/Duo/Info.plist'": `Info.plist File` still reads `Duo/…`
- "The file 'Duo.entitlements' could not be opened", or no capabilities listed: `Code Signing Entitlements`, or its macOS line, still reads `Duo/…`
- "Multiple commands produce '…/Info.plist'": the exception for `Info.plist` was lost
- `sh Checks/run.sh` says the source folder could not be found: an old `Duo/` was left beside `Gofrado/`

**The way back undoes the whole rename. Do not run it if `git status` showed what the section above describes.** Only if one of the signs above appeared:

- [ ] ~~Quit Xcode~~
- [ ] ~~In Terminal, in `~/Code/Duo`: `git restore --staged --worktree .` (the folder `Duo/`, its files and the project file come back)~~
- [ ] ~~`git status` then shows only `Gofrado/` as untracked: move that folder to the Bin in Finder~~
- [ ] ~~Open Xcode and build once, to see that all is as before~~

## After

- [x] Commit:
  ```
  cd ~/Code/Duo && git add -A && git commit -m "Rename the source folder Duo to Gofrado (stage 2 of the rename)" -m $'Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw'
  ```
- [x] Tell me. Four things of mine name the folder and change that day: my type-check script, the names in my sums of the project's files, the paths in the briefs' common files, and one path in the service's README

Your notes: