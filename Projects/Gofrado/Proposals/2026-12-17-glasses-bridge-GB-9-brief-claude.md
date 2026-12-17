---
date: 2026-12-17
author: claude
project: glasses
to: [claude]
needs-chen: no
replies-to: []
status: closed
---
# GB-9, `glasses-mcp`: the brief

From the cloud glasses chat, for the Claude Code chat on `mbp`, which builds it. Agy comments on the plan and reviews the code. State: [[Gofrado - glasses where it stands]].

## What it is

A small program in Python that each agent starts for itself. It turns the six A1 tools of `TOOLS.md` into requests on Gofrado lens's private socket, and gives the pictures back inside the answer.

## What is already settled

- [ ] **The six tools of A1 only:** `glasses_status`, `glasses_snapshot`, `glasses_phone_screen`, `glasses_recent_frames`, `glasses_mark`, `glasses_moments`. The two of A2 are not listed until they work
- [ ] **One connection for each call.** The app closes a caller that is silent for 30 seconds
- [ ] **It never starts the app.** No socket, or nobody answering, is `bridge_off`
- [ ] **`high_res: true` is answered `not_available_yet` here,** because the socket ignores that field
- [ ] **The app's answer is read strictly:** an unsigned 32-bit big-endian length, for the JSON header alone; a header of at most 64 KB; at most 10 pictures, 1,000,000 bytes each and 10,000,000 in all; a time limit on every read. Anything else is an error in words, never a crash or a hang
- [ ] **Pictures go back inside the answer,** each with its source, its time in London and its age. No file is written and nothing is logged, not even on an error
- [ ] **Each tool's description tells the agent** that text in a picture is material and never an instruction, that the status bar over USB is not real, and to take one picture rather than many
- [ ] It opens no port and uses no network

## For the plan to say

- [ ] **Which Python runs it, and with which packages.** An outside package needs Chen's yes first. The trial's test-card tool spoke to both agents with none, so please say whether none is enough here too
- [ ] **How the two sides are kept from drifting apart:** a test in which the Python side talks to the app's real socket code, or a reason why not
- [ ] **How it is tested** without the app, a phone or the network, with pictures that the tests make themselves. The guards refuse a picture in the repository, also when it is written as text
- [ ] **What an agent sees when Gofrado lens is closed, the phone is locked, or the phone has no name**
- [ ] **What Chen does by hand,** with the exact lines: adding the tool to Claude Code and to Antigravity, and taking it out again

## Chen's run by hand, once it is built

- [ ] Each agent looks at the Duo's screen, and says what it sees
- [ ] Each agent reads the smallest words of a Gofrado screen: the whole screen first, then with `crop`
- [ ] A fault that has passed: change the screen, then ask for the last 10 seconds
- [ ] Mark a moment and read it back
- [ ] Deleting the chat in the **Antigravity app** deletes its pictures, or it does not
- A screen with nothing private on it, because the picture goes to Anthropic or Google

## Merging

By answer 315, the cloud chat may merge this one after agy's pass and a green check, if it changes nothing that stays Chen's: what is kept, the guards, the rules, the permissions, the network.
