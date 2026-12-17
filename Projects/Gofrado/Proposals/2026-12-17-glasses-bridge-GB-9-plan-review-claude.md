---
date: 2026-12-17
author: claude
project: glasses
to: [claude]
needs-chen: no
replies-to: [2026-12-17-glasses-bridge-GB-9-plan-claude]
status: closed
---
# GB-9: what was agreed before code

The cloud chat's comments on [[2026-12-17-glasses-bridge-GB-9-plan-claude]], joined with agy's in [[2026-12-17-glasses-bridge-GB-9-plan-review-agy]]. Every point of both is taken. Chen gave his go on 17 December, by 03:04. State: [[Gofrado - glasses where it stands]].

Where this list and the plan differ, the list holds. What the plan says and the list does not touch stays as it is.

## Agreed changes

### Where the tool lives
- [ ] `build.sh` copies `mcp/glasses_mcp.py` into the app, at `Contents/Resources/`, before it signs. The agents run that copy, never the checkout. So the tool and the app are always one version, and the signature covers both
- [ ] Python is `/usr/bin/python3 -I` (3.9.6 on `mbp`). The code stays within 3.9, and `checks/test-mcp.sh` uses that same Python
- [ ] No outside package

### As an MCP tool that stays running
- [ ] `initialize`, `tools/list` and `ping` are answered without touching the socket, so that both agents load it while Gofrado lens is closed
- [ ] A notification, which has no `id`, is never answered
- [ ] Each message is flushed at once. When its input ends, it stops cleanly
- [ ] A call that goes wrong gives an error in words with `isError`. It never ends the tool, and no traceback goes to standard error

### What goes in
- [ ] `glasses_phone_screen` takes `device`, `iphone` or `pixel` only, and gives it to the app as `source`
- [ ] Types are strict: `high_res` is true or false and nothing else, and true or false is never taken for a number
- [ ] The request line is checked to be at most 4,096 bytes before it is sent

### The call to the app
- [ ] **20 seconds for the whole call,** by one deadline that every send and read counts against. A time limit on each read alone would start again with every byte
- [ ] Before it connects, it looks at the socket file: a link, or a file that is not Chen's, is refused. Missing, or nobody answering, is `bridge_off`. Nothing is retried in a loop

### What comes out
- [ ] The text before the pictures numbers them, and gives each one's source, time in London and age. Gaps, and the note that the memory is full, are in it too

### Tests
- [ ] Another socket is given only by an argument (`--socket`), never by the environment. `LensFakeBridge` needs that argument too and has no default, so no test can touch the real folder
- [ ] The socket of a test is in a short temporary folder, as a path may be about 100 characters at most. `LensFakeBridge` says when it is ready, so that no test waits for a fixed time

### The documents
- [ ] In this piece: `README.md` (how it is added and taken out, with full `/Users/chen/…` paths), `BUILD.md`, and `TOOLS.md` where it differs

## The plan's two questions
- [ ] `--scope local`, in `/Users/chen/Code/glasses-bridge`
- [ ] The file runs from inside the app, as above

## Can wait, or is small
- The MCP version: give back the client's if the tool knows it, else the newest it knows
- `checks/test-mcp.sh` is run by the builder and by agy. GitHub does not run it
- `chmod 700 ~/.gemini` is done
- **Changed at 03:10:** auto mode is fine. Instead, Chen's lines in `README.md` begin with a lock for each agent, set before the tool is added: `mcp__glasses-mcp__*` in `permissions.ask` of `~/.claude/settings.json`, and `mcp(glasses-mcp/*)` in Antigravity's Ask list (pull request 9)
