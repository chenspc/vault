# Gofrado: stage 1 of the rename in Xcode, your steps (26 November 2026)
#gofrado/name

*From the lead chat (Claude Fable 5.2), 26 November, 13:06. Now is a safe moment: the queue is closed and both repos of 0.41.0 are committed (I read the two commit subjects at 12:56). Stage 1 changes two names in Xcode, the project's and the target's, from "Duo" to "Gofrado". Nothing a person sees changes, and no folder or file inside the repo moves. About ten minutes. The steps are the builder's (its report on B-30), checked against the project file as it is today. Tick as you go.*

**What must not change:** the folder `Duo/`, the bundle identifier, the team, the capabilities. If any of them does, stop and tell me.

## 1. Before

- [x] On the phone, on today's build: run one saved shortcut that uses Gofrado ("Capture a thought", say), and run the "Check Gofrado notices" automation by hand from Shortcuts. Both work. This is the "before" to compare with
> Capture a though worked. Check Gofrado notices didn’t return anything but I’m not sure if it’s supposed to.
- [x] Stop the watcher: Ctrl+C in its Terminal window
- [x] Check that nothing is open in the app's repo:
  ```
  cd ~/Code/Duo && git status --short
  ```
  Expect nothing listed
- [x] In Xcode, open the target's Signing & Capabilities and note what is there (the team, automatic signing, each capability), to compare afterwards

Your notes:

## 2. The rename

- [x] In Xcode's Project navigator (the left column), click the project at the very top ("Duo") once to select it. Click its name again (or press Return), type **Gofrado**, press Return
- [x] Xcode offers **"Rename project content items"** with a list of ticks
  - **Keep ticked:** the project, and the target "Duo" → "Gofrado"
  - **Untick anything that renames the folder "Duo", a file in it, or the paths of `Duo.entitlements`, `DuoMac.entitlements` or `Info.plist`.** The source folder stays `Duo/` until stage 2
  - Click Rename. If Xcode offers a snapshot, either answer is fine
- [x] If the target was not renamed with it: select the project, then under TARGETS select "Duo", click its name, type **Gofrado**
- [x] The scheme: Product → Scheme → Manage Schemes…
  - If "Gofrado" is there, select it and remove any "Duo" left
  - If only "Duo" is there, rename it to **Gofrado** (or remove it and press "Autocreate Schemes Now")

Your notes:

## 3. Check in Xcode

In the target's Build Settings (All, Combined):

- [x] Product Name: **Gofrado**. Product Module Name: **Gofrado**
- [x] Code Signing Entitlements: still `Duo/Duo.entitlements`, and for macOS `Duo/DuoMac.entitlements`
- [x] Info.plist File: still `Duo/Info.plist`
- [x] Product Bundle Identifier: still `com.gofradoapp.gofrado`
- [x] Signing & Capabilities: the team, automatic signing and every capability as you noted them
- [x] Build for the phone (⌘B with the Duo chosen), then for "My Mac". Both build
- [x] Run on the phone once. It is the same app, with its icon, name and data: not a second one beside it

Your notes:

## 4. Check in Terminal

- [x] What changed:
  ```
  cd ~/Code/Duo && git status --short
  ```
  Expect only this: `Duo.xcodeproj/…` gone and `Gofrado.xcodeproj/…` new (git may show them as renames), and **nothing under `Duo/`**
> CH: Here’s the terminal output of the two runs (before and after)
```
(duo-service) (base) (main) % cd ~/Code/Duo && git status --short                                                                      ~/Code/Duo
(duo-service) (base) (main) % cd ~/Code/Duo && git status --short                                                                      ~/Code/Duo
RM Duo.xcodeproj/project.xcproj -> Gofrado.xcodeproj/project.xcproj
R  Duo.xcodeproj/project.xcworkspace/contents.xcworkspacedata -> Gofrado.xcodeproj/project.xcworkspace/contents.xcworkspacedata
```
- [x] On the phone: the same shortcut and the same automation as in step 1. Both still work

Your notes:

## 5. If something is not as above

- [ ] **Files under `Duo/` show as renamed or moved**, or an entitlements file is renamed: the folder was renamed. In Xcode, Edit → Undo; or close Xcode and tell me before doing anything else
- [ ] **A build error that the entitlements or `Info.plist` cannot be found:** their paths changed. Set them back to the values in step 3
- [ ] **A second Gofrado on the phone:** the bundle identifier changed. Stop and tell me
- [ ] **A capability is gone:** stop and tell me
- [ ] **The shortcut or the automation says the action is missing:** tell me. The five actions' identities were pinned for this, so it should not happen

## 6. After

- [x] Commit:
  ```
  cd ~/Code/Duo && git add -A && git commit -m "The project and the target renamed Gofrado in Xcode (stage 1 of renaming the inside)" -m $'Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw'
  ```
- [x] Start the watcher again, in a Terminal window you leave open:
  ```
  ¡
  ```
  It finds `Gofrado.xcodeproj` and the scheme "Gofrado" by itself. A watcher left running from before would still ask for `Duo.xcodeproj`
- [x] Tell me it is done. I then ask the watcher for one clean build of each kind and one picture, to see that the chats' tools still work, before any run opens

Your notes:
