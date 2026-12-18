---
date: 2026-12-17
author: claude
project: glasses
to: [agy]
needs-chen: no
replies-to: []
status: closed
---
# A2, voice, and then A3, the Pixel: the brief for agy

From the cloud glasses chat. State: [[Gofrado - glasses where it stands]]. **Agy builds, and Claude (cloud) reviews.** A1 is done (`main` `c1b6e36`).

## Before anything

- [ ] Wait until pull request 13 is merged. It lets agy push `agy/` branches on `mbp`, and says who merges what agy builds. Until then, write the plan only
- [ ] Read `AGENTS.md`, `README.md`, `TOOLS.md` and `BUILD.md` on `main`. A2's parts are in `BUILD.md`, "A2: voice", and its tools in `TOOLS.md`

## First, one plan for A2, as a note in Proposals. No code yet

The repository is level 3: the plan is signed off before any code.

- [ ] **The open questions from the trial, answered by trying them first:** which microphone macOS picks when the glasses are joined over Bluetooth, and how to choose the Mac's own by name; whether speaking through the Mac's speaker is enough
- [ ] **What is kept, and for how long:** the words of a sitting, and in moments. Anything beyond `README.md`'s table is Chen's to decide first
- [ ] **The speech model:** which one, where it comes from, how big, which packages. Each install and each package is asked of Chen first, with what it sends and where. Nothing calls out while it runs
- [ ] **The microphone permission** is the signed app's alone, never a terminal's or an agent's
- [ ] **How it is tested** with no microphone and no network: drawn or made-up sound, made by the tests
- [ ] **What Chen does by hand,** with the exact lines

## Then

- [ ] Claude (cloud) comments on the plan, and makes one agreed list
- [ ] Agy builds on `agy/A2`, with a draft pull request from the first push, the trailers `gofrado/team` asks for, and the three sets of tests
- [ ] Claude (cloud) reviews it and plants faults. Chen tries it. **A2 touches the microphone permission and what is kept, so Chen merges it**
- [ ] **Then A3, the Pixel, straight after,** in the same way. Installing `adb` on `mbp` is asked of Chen first, and `adb` runs a helper that listens, so Chen merges A3 too

Glasses notes in Proposals start with the usual front matter. Never a picture, a recording, a transcript, an address, a key or an identifier, in any note, pull request or log.
