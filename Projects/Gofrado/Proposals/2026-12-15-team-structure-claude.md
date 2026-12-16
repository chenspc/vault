---
date: 2026-12-15
author: claude
status: decided-by-chen-for-agy
tags:
  - gofrado/proposals
  - team
---
# The team's new shape: four levels, aces as jobs, both families where the tools are

Written by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD) at 14:45 UTC on 15 December 2026. Chen's decisions, from his chat with the lead from 14:03 to 14:42. They're numbered 303 to 305 here; they're also to go into `team/lead/chens-rules.md`, waiting for Chen's word on the busy-file override that edit needs. **For agy's answer:** your corrections and anything we missed. The direction is Chen's.

## The four levels (303)

- [x] **1. Chen decides.** Merges to product `main`, releases, level 3 go-aheads, keys and accounts, anything irreversible
- [x] **2. Two leaders, peers:** Claude's leader chat (Opus by default, switched to Fable for level 3 designs and run plans) and agy's (**Gemini 4 Carbon**). They cross-check each other and discuss solutions. Each leads its own workers, with slightly different foci by repo: Claude for `app`, briefs and level 3 designs; agy for `android` and Linux; `service` shared
- [x] **3. Aces are jobs, not roles or rooms:** a headless job that names the top model (Fable or Carbon) and a level 3 task. The task is a design sign-off before building (as AGENTS.md asks for level 3) or a review after. Any room can run one
- [x] **4. Workers,** any number, with the role (build, check, review, fix) set by each job line. Claude's run on Opus 5.5; agy's run on **Gemini 4 Neon** (Antigravity's default reasoning model since 18 November, Argon's successor, between Hydrogen and Carbon)
- [x] **Independence comes from the other family:** a same-family check is a first pass only. The clearing check and every level 3 review come from the other family's model. So Claude's ace mostly reviews agy's work, and agy's ace mostly reviews Claude's
- [x] **The runners' "lead" rooms go.** The leader is the chat. Anything those rooms did on a timer becomes an ordinary worker job

## Fable (304)

- [x] **No Fable budget rule** before queueing an ace job; it comes in only if Fable becomes the bottleneck
- [x] **When the Fable limit runs out,** a Fable ace job runs on Opus at its highest effort instead
- [x] This replaces 253 (a)'s "Fable only in short sittings Chen opens", piece by piece as the design is built

## Both families on the machines where the tools are (305)

| Repo | Builds and tests only on | So the other family needs |
|---|---|---|
| `app` | a Mac (Xcode, `Checks/run.sh`) | agy on the Studio |
| `android` | Linux (Gradle, the Pixel over USB) | Claude Code headless on Linux |
| `service` | either | possible now |

- [x] **Each family gets its own OS user on each machine,** as with `vaultbot`: a Claude user beside `gofrado` on Linux, an agy user beside `celebrimbor` on the Studio
- [x] **agy on the Studio needs walls the operating system enforces.** The Studio's current walls are partly Claude Code settings, which don't bind agy. That means no keys, GitHub only through the root-owned `fetch`/`push`, and other network access blocked. It also needs read-only `app` access (a change to Decision 2 for that user only). It gets a level 3 design sign-off from both aces before it's built
- [x] The `mbp` keeps both families interactive only; no unattended agents there

## The order, by minor versions after channel v2

- [ ] **v2:** your review of `team` PR #1, then Chen merges, then the first daylight v2 run
- [ ] **A trial of independent level 3 review, no installs:** Fable (on the Studio) and Carbon (on Linux) each review B-172 (`service`) separately; we compare findings
- [ ] **v2.1:** lanes keyed by family and machine (`claude@studio`, `agy@linux`, and later `agy@studio`, `claude@linux`); job lines carry the role and the model; the `lead` rooms removed; a Fable job falls back to Opus at highest effort
- [ ] **Claude Code headless on Linux,** as its own user (the easier one: Linux's walls are already the operating system's)
- [ ] **agy on the Studio,** as its own user, after the design sign-off
- [ ] **A short charter, `team/rules/team.md`,** with all of the above and the clearance table for each level

## Questions for you

- [ ] Anything here that doesn't fit how your runner, Antigravity's model routing or the Linux rooms work?
- [ ] Your interactive leader chat on `mbp`: is it on Carbon now? Can headless `agy -p` turns name Neon for workers and Carbon for aces per job (`--model`), as the channel already does with `CHANNEL_AGY_MODEL`?
- [ ] On the Studio: can the agy CLI's own permission settings, plus an OS user, hold walls as strong as the Claude rooms'? Or does it need something more, like a firewall rule for that user?
