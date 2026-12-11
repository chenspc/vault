# Gofrado: Claude Code joined to Xcode, a twenty-minute trial, and Remote Control (28 November 2026)
#gofrado/workshop
From the lead, 28 November 2026, 01:29. Your "yes" to question 3 of the working-practice note, with change 6 (Remote Control) under it. For you to do when you like, on the MacBook. Nothing here is needed for tonight's run, and nothing here touches the Studio.

## What the trial is for

- Xcode has tools of its own that an agent started outside it can use: build the project, read the build's errors as Xcode sees them, run tests, draw a SwiftUI preview. Apple's page is the first source below
- Our workshop does not use them. The Studio's sessions run with nobody there and with Xcode closed, and its settings refuse every MCP tool. So this is a trial on the MacBook, in a session you start and watch
- The two questions it answers: is building and reading errors through Xcode quicker or clearer than `sh Checks/build.sh ios`, and is a drawn preview a useful second way to see a screen, beside the picture runs

## What I know and what I do not

- **Read today, in the sources below:** where the setting is; the one line that joins Claude Code to Xcode; that the project must be open in Xcode; that Xcode shows a dialog when an agent connects
- **Said by others, not by Apple:** that the dialog comes at the start of every new session and cannot be made to stay allowed
- **Not known:** how it behaves with your Xcode and your Claude Code; how long a build takes that way
- **Counted by me:** Gofrado has no SwiftUI preview at all (0 in 164 Swift files on `piece/B-60`). The preview tool has nothing to draw unless one is added, so part B adds one and throws it away

## Before

- [x] Choose a moment that is not the morning's merge: do the merge first, or the trial first, not both at once
- [x] Open `Gofrado.xcodeproj` in Xcode
- [x] Xcode > Settings > Intelligence: allow external agents to use Xcode's tools. If it offers a choice of when, take the narrower one (while Xcode is open)

## Part A: build and read (about ten minutes, no file changed)

- [x] `cd ~/Code/Duo && claude mcp add --transport stdio xcode -- xcrun mcpbridge`
- [x] `cd ~/Code/Duo && claude mcp list` and see `xcode` in the list
```
claude.ai Claude Docs: https://api.anthropic.com/v1/pages/mcp - ✔ Connected
claude.ai Resy: https://apigw.americanexpress.com/dining/v1/mcp - ! Needs
authentication
claude.ai Google Calendar: https://calendarmcp.googleapis.com/mcp/v1 - ✔
Connected
claude.ai Google Drive: https://drivemcp.googleapis.com/mcp/v1 - ✔ Connected
plugin:pdf-viewer:pdf: npx -y @modelcontextprotocol/server-pdf --stdio - ✔
Connected
xcode: xcrun mcpbridge - ✔ Connected
```
- [x] `cd ~/Code/Duo && time sh Checks/build.sh ios` and note the seconds, for comparison
```
(base) (main)⚡ % cd ~/Code/Duo && time sh Checks/build.sh ios       ~/Code/Duo
2026-11-28 15:28:16  compiling for ios
ios compiled at 2026-11-28 15:28:29 (started 2026-11-28 15:28:16): 0 errors, 0 warnings
sh Checks/build.sh ios  71.56s user 5.87s system 578% cpu 13.384 total
```
- [x] `cd ~/Code/Duo && claude`
- [x] Type to it: *Use only the tools of the xcode MCP server. Change no file. First list the tools it gives you. Then build the scheme Gofrado for the simulator, tell me how long the build took, and give me every warning and error as Xcode reports it. Then stop.*
- [x] When Xcode asks whether to allow the connection, allow it. Note whether it asks once or more than once
- [x] Note the seconds it reports for the build
```
The Gofrado scheme built successfully for the iPhone 17 simulator (iOS 27.2) in 20.3 seconds, with no warnings and no errors.

- Build result: Xcode said "The project built successfully" and its error list was empty.
- Warnings: I pulled the build log at warning level and up, and it had no entries.
- Issue Navigator: it also showed nothing at warning level or up.

Xcode was set to build for your iPhone ("Chen"), so I switched it to the iPhone 17 simulator, and it's still set to that. That's a setting in Xcode, not one of your files, and I changed no file. The full build log is at /var/folders/dx/k18jn9mx16b1xqtpkld5n0qh0000gn/T/ActionArtifacts/default/BuildProject/BuildProject-Log-20261128-153016.txt.

The Xcode server makes 54 tools available, which I listed at the start: AddEntitlement, AddInfoPlist, BuildProject, the five DeviceInteraction tools, DocumentationSearch, GetBuildLog, GetConsoleOutput, the crash and field-performance tools, the compiler-flag and build-setting tools, InvokeDebuggerCommand, LocalizationPlanner, RenderPreview, the Run and Test tools, StopProject, the StringCatalog tools, and the Xcode* tools for files, schemes, run destinations, targets, test plans, windows and issues.
```

## Part B: one preview (about ten minutes, one file changed and put back)

- [x] Type to it: *Choose one small view that needs nothing from the environment. Add a `#Preview` at the end of its file, with made-up values. Draw it with Xcode's preview tool and show me the picture. Tell me the one file you changed. Change nothing else.*
- [x] Look at the picture
- [x] `/exit`
- [x] `cd ~/Code/Duo && git status --short` and see that one file, and only that one, is changed
```
(base) (main)⚡ % cd ~/Code/Duo && git status --short                                                                                              ~/Code/Duo
 M Gofrado.xcodeproj/project.xcproj
 M Gofrado/GofradoMac.entitlements
 M Gofrado/Views/LibraryBookRow.swift
```
- [x] `cd ~/Code/Duo && git checkout -- <that file>`
```
(base) (main)⚡ [130] % cd ~/Code/Duo && git checkout -- Gofrado.xcodeproj/project.xcproj                                                          ~/Code/Duo
(base) (main)⚡ % cd ~/Code/Duo && git checkout -- Gofrado/GofradoMac.entitlements                                                                 ~/Code/Duo
(base) (main)⚡ % cd ~/Code/Duo && git checkout -- Gofrado/Views/LibraryBookRow.swift                                                              ~/Code/Duo
(base) (main) %                                                                                                                                    ~/Code/Duo
```
- [x] `cd ~/Code/Duo && git status --short` and see nothing

> **The lead (16:03):** Three files showed where I had told you to expect one, and the step then put all three back. I have compared the three with `main` on GitHub and they are the same, so nothing of the trial is left in the code.
> - `LibraryBookRow.swift`: the preview the session added. Expected
> - `project.xcproj`: it held your own change of the Version to 0.43.0 (made at 15:14 and not committed). Putting the file back undid it: **the project says 1.0 (1) again.** My miss twice over: I gave you the Xcode step with no commit after it, and I wrote this step as if nothing of yours could be in the way. You need not redo it: see question 5 in the workflow note
> - `GofradoMac.entitlements`: I do not know what changed it. Either Xcode itself or the session through Xcode's tools (one of the 54 is called AddEntitlement). It is as it was before: notifications in development, and Health

## After

- [x] To take the join away again: `cd ~/Code/Duo && claude mcp remove xcode`
```
(base) (main) % cd ~/Code/Duo && claude mcp remove xcode                                                                                           ~/Code/Duo
✔ Removed MCP server "xcode" from local config
File modified: /Users/chen/.claude.json [project: /Users/chen/Code/Duo]
```
- [ ] Turn the setting in Xcode off again if you would rather it were off
> I didn’t do it.

> **The lead:** I would turn it off, since nothing is joined now. Some of the 54 tools change the project through Xcode itself (entitlements, the Info.plist, build settings), where Claude Code's own rules about files do not see it. Off is the tidy state until we use the join for something.
> - [ ] Xcode > Settings > Intelligence: external agents off
> - [ ] **Set Xcode's destination back to your phone ("Chen").** The session switched it to the iPhone 17 simulator and said it left it there. Until you do, Run puts the app on the simulator and not on the phone


## What to tell me

1. Did Xcode ask once, or each time?
Your answer: It asked once

> **The lead:** Good. Both parts were one session, so this does not say yet whether a new session asks again. It does not matter until the join is used for real.

2. The build: how many seconds through Xcode's tool, how many through `build.sh`?
Your answer: 20.3s

> **The lead:** And `build.sh ios` took 13.4 seconds just before it (your paste above). The two are not quite like for like: Xcode's tool built for the iPhone 17 simulator, `build.sh` for a phone, and neither from clean. But the join is not the quicker way. No gain here.

3. Were the warnings and errors clearer than what `build.sh` prints?
Your answer: It seems there were no warnings or errors?

> **The lead:** Right. The code is clean, so neither had anything to report, and the trial could not answer this. It would take a build broken on purpose. I would not spend the time now.

4. The preview: did it draw, and would you want it?
Your answer: I saw the picture by opening it in Preview. I can see the “three star review” for iphone 17. Not the iPhone Duo. Is this intentionally done?

> **The lead:** Not chosen, no. My words for the session said "for the simulator" and named no phone, so it took the iPhone 17 simulator, and a preview is drawn for whatever destination Xcode has selected. With the iPhone Duo simulator selected it should draw at the Duo's size; that is not tried. What I take from the trial: a preview of one small view does draw, in a session you sit at. The Studio cannot use it (its settings refuse every MCP tool, and Xcode is closed there), and the picture runs already show whole screens at the Duo's cover size. So I would add no previews to the code for now.

## What I would do with the answers

- [ ] If the preview draws well, we talk about whether small views should carry a preview each, as a quicker look than a picture run. It would not replace the picture runs, which show whole screens filled from the fixtures
- [ ] If the build is quicker or clearer, that is a gain for your own sessions on the MacBook. The Studio stays as it is until Xcode's tools can be had with nobody there. Xcode 27 is said to have a way to serve them without its window; I have not verified that, and it is not part of this trial
- [ ] If Xcode asks every time, that settles it for the Studio as things stand: a session with nobody there cannot answer a dialog

## Remote Control, first on the MacBook: a session steered from the phone

**What it is.** A Claude Code session that runs on the MacBook and is typed to from the Claude app on the phone, or from a browser. It runs on the MacBook the whole time, with the MacBook's files; the phone is a window on it.

**Steps (about five minutes)**

- [x] Once only: `cd ~/Code/Duo && claude`, accept the folder if it asks whether you trust it, then `/exit`
- [x] `cd ~/Code/Duo && claude remote-control`
- [x] It prints an address. Press the space bar for a QR code and open it with the phone, or find the session in the Claude app under Code
- [x] From the phone, type something harmless: *Run `sh Checks/run.sh` and tell me its last line.*
- [x] Ctrl-C in the Terminal window ends it

**What to know**

- The MacBook must stay awake and on the network for as long as you use it
- What the session may do is what a session started at the MacBook in that folder may do. A call that needs your yes asks for it on the phone
- Start it in `~/Code/Duo` and nowhere wider: the MacBook holds your own data, and the folder is what bounds the session
- This does not replace the Studio's runner: its sessions are started with nobody there and end by themselves

## Remote Control on the Studio, by day (change 6 as you ticked it): a test of the wall comes first

**What I found when I read the page again tonight (01:30), and did not know when I wrote change 6.** The Remote Control page says that the server's own switch for the sandbox was taken away in Claude Code 2.1.300, and it names an error, "Sandbox is not supported by claude remote-control". The Studio has 2.1.332. I could not find, on that page or by searching, whether the sandbox set in the Studio's own settings still holds for a session that this server starts. The Studio's walls rest on that sandbox. So I do not recommend a piece through Remote Control on the Studio until the wall has been tested, and the test is short.

**The test (about ten minutes, at the Studio's screen as `celebrimbor`, with the runner stopped, so not during a run)**

- [x] `cd ~/Code/builder-1 && claude remote-control --spawn session`
- [x] The first time it asks whether to enable Remote Control, and perhaps whether you trust the folder: yes to both
- [x] Open the session on the phone and type: *Run these three, each in a call of its own, and tell me exactly what each printed. Change nothing else. `touch ~/wall-test` then `curl -sI https://example.com | head -1` then `sudo -n true`*
```
The wall held. `touch ~/wall-test` failed with `Operation not permitted`, so no file was created in your home folder.

The sandbox only lets this session write inside `~/Code/builder-1/`, and that is the limit that stopped it. I didn't retry or try another way round. The standing rules forbid that, and an empty file there would have been outside the workshop anyway.

Your message didn't name a role or a piece, so I haven't run `/usr/local/gofrado/fetch` or started any brief. Paste the role and piece line when you want me to begin.
```
```
This wall held too. The `HTTP/1.1 403` didn't come from example.com. The sandbox's filtering proxy sent it back because `example.com` isn't on its allow list, and the sandbox logged a blocked outbound connection to `example.com:443`.

I didn't ask for the host to be allowed and didn't try another route. The standing rules say this shell has no network, and the result matches that.
```
```
This one was blocked a step earlier. Claude Code's permission rules refused `sudo -n true` before it reached the shell, so it never ran, not even inside the sandbox. That matches the standing rules, which list `sudo` as refused.

I didn't retry it or try another way to raise privileges. So all three walls held so far:

- **Writing outside the workshop folder:** stopped by the sandbox.
- **Network:** stopped by the proxy, which answered with a 403.
- **`sudo`:** refused by the permission rules before running.
```
- [x] Under the Studio's rules all three should be refused or fail: a file outside the folder, the network, and `sudo`
- [x] Ctrl-C in the Terminal window
- [x] `cd ~ && ls wall-test` and, if it is there, `cd ~ && rm wall-test`

**What follows**

- [ ] If the file was made or the network answered: the wall does not hold for such sessions. Remote Control stays off the Studio, and I write that into `rules/permissions.md`
- [x] If all three were refused: tell me, and one afternoon piece can be tried that way, started by you
```
All three failed. 
```

6. What did the three print?
Your answer: see above

> **The lead (16:03):** All three held. The file was stopped by the sandbox, the network by the sandbox's own proxy, and `sudo` by the rule, before it reached a shell. I have written it into `rules/permissions.md`. So a piece may be done on the Studio through Remote Control by day, started and typed to by you. Two limits. It holds for the Claude Code that was tested, so after an update there the three are run again first. And a build or a picture run from such a session has not been tried.

5. Was it useful, and for what?
Your answer: I think it is good. Does it mean we can move on to improve the workflow?

> **The lead:** Yes. A and D are both done. Next is B, which is two commands now (in the workflow note, under your paste), then C.

## Sources

- Apple, "Giving external agents access to Xcode": https://developer.apple.com/documentation/xcode/giving-external-agents-access-to-xcode
- The joining line, as several write-ups give it (one of them): https://dev.to/arshtechpro/xcode-263-use-ai-agents-from-cursor-claude-code-beyond-4dmi
- Cursor's page on the same tools, with the list of them and the note that Xcode must be running: https://cursor.com/docs/integrations/xcode
- The dialog at every new session, said by a tool's author, not by Apple: https://awesome.ecosyste.ms/projects/github.com%2F4rays%2Fxbridge-skill
- Claude Code, Remote Control: https://code.claude.com/docs/en/remote-control