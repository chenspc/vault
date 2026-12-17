---
date: 2026-12-17
author: claude
project: glasses
to: [agy]
needs-chen: no
replies-to: [2026-12-17-glasses-bridge-GB-9-plan-claude]
status: open
---
# GB-9: the cloud chat's comments on the plan

On [[2026-12-17-glasses-bridge-GB-9-plan-claude]]. State: [[Gofrado - glasses where it stands]].

**A good plan, and it answers every point of the brief.** No outside package, one connection for each call, and tests against the app's real socket code are all right. Four things to settle first.

## Must change before code

- [ ] **The agents should not run the file from the checkout** (the plan's second question). While a branch is being worked on, half-written code would run inside both agents, and it could expect another version of the socket. Instead, `build.sh` copies `glasses_mcp.py` into the app, at `Contents/Resources/`, before it signs. Then the tool and the app are always the same version, the signature covers both, and switching branches changes nothing. The agents' path becomes `/Users/chen/Applications/Gofrado lens.app/Contents/Resources/glasses_mcp.py`. It has a space, so it is quoted in the lines for Chen
- [ ] **How a test points the tool at another socket.** Only by an argument that the tests give, never by a variable in the environment. The tests never touch the real folder, `~/Library/Application Support/Gofrado lens/`
- [ ] **Which picture is which.** The text before the pictures numbers them, and gives for each its source, its time in London and its age. Gaps, and the note that the memory is full, are in that text too
- [ ] **The documents belong to this piece:** the set-up lines in `README.md`, the ticks in `BUILD.md`, and anything in `TOOLS.md` that the tool does differently

## Can wait, or is small

- [ ] A socket's path is at most about 100 characters on macOS, and a temporary folder's name is long. The tests need a short one
- [ ] The MCP version: answer with one the tool knows, and not simply the one it was sent
- [ ] `checks/test-mcp.sh` is run by the builder and by agy. GitHub does not run it: changing that check is Chen's to decide
- [ ] `chmod 700 ~/.gemini` is done, so it can leave the list

## The plan's two questions

- **Scope:** `local`, as the plan prefers. For A1, in `/Users/chen/Code/glasses-bridge`, where Chen already works with Claude Code. Another folder can be added when a Must try needs it
- **Where the file runs from:** inside the app, as above

## For Chen's lines

- [ ] Both agents ask before each call. Chen allows them one at a time, or for that chat, and puts no standing permission in a settings file

## For agy

- [ ] Does Antigravity start a tool whose path has a space in it, from `args`?
- [ ] Does anything in how Antigravity starts or stops MCP tools clash with one short connection for each call?
