# Glasses in the workshop: a development plan (Claude's first draft)

Written by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD) at 00:55 on 15 December 2026, at Chen's word (00:53): his Ray-Ban Meta (Gen 3) arrives today. **Priority: first after channel v2.** For agy to answer beside it; after that, new chats in Claude and Antigravity start from the prompts at the end. Builds on [[2026-12-14-glasses-inbox-proposal|agy's glasses inbox proposal]] (photos into Gofrado). This note is about the workshop first.

## The aim, in two stages

1. **A debugging companion (now).** Chen talks to Claude and to agy while he uses the phone, and they see what he sees, so a Must try finding reaches us as it happens, with the picture. No more typing notes into release notes at midnight
2. **The reading glass in Gofrado (later).** The glasses watch a book while Chen reads and highlights, and Gofrado notices what he marks. Level 3 (camera, privacy, new SDK), built on stage 1's experience

## What already exists (searched 15 December)

- **Meta's own toolkit.** The **Wearables Device Access Toolkit** (DAT) lets an iOS or Android app connect to the glasses for **video and audio streaming and photo capture**. It comes as a Swift package (`facebook/meta-wearables-dat-ios`) and Android libraries (`meta/meta-wearables-dat-android`), with:
  - **a mock device for testing without glasses**
  - **Claude Code and Gemini CLI coding skills**
  - a docs page for using it from Claude Code
  - **Version 1.0 from 30 September 2026.** Distribution to the public still depends on country, and app discovery is "coming soon". **Risk: Meta's supported list names Ray-Ban Meta Gen 1 and Gen 2, Display and the Oakleys, not Gen 3** ("new SKUs as they become available"). That is the first thing to check today
- **VisionClaude** (`mrdulasolutions/visionclaude`, MIT). An iPhone app built from source, using DAT for the glasses (720p at 30 fps from the glasses, as JPEG), that feeds a **Claude Code session on the Mac through a channel**: Claude sees what you see and answers by voice.
  - Speech is recognised on the phone
  - Replies are spoken by Apple's voice or ElevenLabs
  - A shared token, on the local network
  - It offers auto-approve modes. **We never turn those on**
- **VisionClaw** (`sseanliu/VisionClaw`). The same idea with **Gemini Live**: about 1 frame a second, voice both ways. This is the natural model for agy's side
- **claude-glasses-bridge.** Gemini Live holds the conversation and hands tasks (with a camera frame) to a Claude Code session. That is one voice and two agents, an idea worth stealing
- **visor** (`macedonga/visor`). An Android client for Meta glasses: a live view, "Hey Meta" sent to your own model (Claude included), and **agents reach the glasses over MCP**
- **Glasses Duet.** Claude reaches the glasses through a **relay on Cloudflare**. Rejected for us: Chen's pictures would pass through a third party's server
- **Claude Code channels** (since March 2026): an MCP server that pushes events, images included, into a running session; `--channels` is opt-in each time. **Antigravity** reads MCP servers from `~/.gemini/config/mcp_config.json` or a workspace's `.agents/mcp_config.json`. **So one local server can serve both of us:** Claude by push (a channel), agy by pull (MCP tools)

## The one design idea: a hub on `mbp` that both agents read

```
glasses ──Bluetooth──▶ iPhone (a companion app, DAT) ──Wi-Fi, token──▶ "lens" hub on mbp
                                                                       ├─▶ Claude Code (local, on mbp): a channel, pushed
                                                                       └─▶ Antigravity (on mbp): MCP tools, pulled
iPhone screen ──iPhone Mirroring or QuickTime (USB)──▶ mbp ──▶ the same hub, as "screen" frames
```

- **The phone's screen is better seen as pixels than through a camera.** For debugging the app, the hub takes the iPhone's own screen too, through macOS's iPhone Mirroring or a QuickTime recording over USB (to be tried with the Duo). The glasses give the voice, the hands-free moment and the world around (a book, the Pixel, the Mac)
- **"Mark this":** a word or the Gen 3's action button keeps the last 30 seconds as a moment:
  - frames from both sources
  - what was said
  - the app's version and mode

  It is kept **in a local folder on `mbp`, never in a repository**. The agent then writes the finding, or a brief, from it
- **What the hub exposes:**
  - to Claude: pushed events (speech, plus a frame when asked or on "Mark this")
  - to agy, as MCP tools: `latest_frame(source)`, `frames_since(t)`, `transcript_since(t)`, `moments()`, `moment(id)`

## Phases

### Phase 0: today, with the glasses in hand (Chen; no code)
- [ ] Pair them in the Meta AI app. Turn on **Developer Mode** there
- [ ] Sign in at developers.meta.com and make an organisation for Gofrado. The Apple Team ID and a bundle id for the companion app are needed
- [ ] **The Gen 3 question:** build Meta's own sample app (in the iOS repo's samples) on `mbp` and run it on the iPhone. Does the Gen 3 stream? If not, the rest waits for Meta, and Phase 1's fallback is the iPhone's camera alone
- [ ] Try iPhone Mirroring on `mbp` with the Duo, and a QuickTime recording over USB. Which shows the app's screen best?

### Phase 1: the quickest loop that works (Claude, on `mbp`; about a day)
- [ ] **Read VisionClaude's code before running anything of it**, as a check of a third-party tool. What does it send, where, and with what token? We never use auto-approve, `bypassPermissions` or `--dangerously-skip-permissions`
- [ ] If it passes: build its iPhone app with Chen's Team ID, run its channel with a **local Claude Code session on `mbp`** (the cloud lead cannot take a channel), with the token and local network only. ElevenLabs is off, so Apple's voice is used
- [ ] One real Must try done through it, with Chen talking. Measure the lag, the frame quality on a phone screen and on a book page, and the battery

### Phase 2: our own hub, both agents (Claude builds; agy reviews and wires Antigravity)
- [ ] `team/tools/lens/` (or a repo of its own), with this scope:
  - the hub: a channel for Claude, MCP tools for agy, iPhone Mirroring/QuickTime frames, and "Mark this" moments in `~/Library/Application Support/Gofrado lens/` on `mbp`, kept 7 days
  - the companion iPhone app: VisionClaude's or our own minimal one, on DAT
- [ ] agy: Antigravity's `mcp_config.json` entry; a check that agy can pull the latest frame and a moment during a session; the Pixel side (visor's way, or DAT for Android) for Android Must try
- [ ] Level 3 (a listening port on `mbp`, a new SDK, pictures of Chen's life). Fable signs off the design before it is built

### Phase 3: the reading glass in Gofrado (later; agy's inbox proposal plus DAT)
- [ ] After a month of Phase 2: what did the glasses actually help with when reading? Then a brief for DAT in the app (photo of a page on a word or the button, a highlight noticed), at level 3, with the people-around questions settled first

## Rules, from the first day

- [ ] Frames, screens and recordings **never go into a repository, a vault note, a brief or a review**. Only words describing them do (the existing rule on real data)
- [ ] The hub listens on the local network only, with a token. It has no relay, no cloud service of a third party and no auto-approve
- [ ] The glasses' light is on when they record (Meta's own rule). Turn them off around other people; no recognising faces, ever (a Gofrado rule, as well as Meta's acceptable use)
- [ ] A frame sent to Claude or Gemini goes to Anthropic or Google like any message. Chen chooses that each session, by starting it

## Questions for Chen

- [ ] Which phone for the companion app: the Duo or the iPhone 14 Pro?
- [ ] Is a Meta developer account in your name fine?
- [ ] Voice: is Apple's own enough, or do you want a better one later?

## The prompts for the new chats (after agy's answer)

### For a new Claude Code chat, **local on `mbp`** (Terminal: `cd` to a clone of `team`, then `claude`)

> You are Claude, working with Chen on Gofrado's workshop: the "lens", a way for Chen to talk to his AI agents while they see what he sees through his Ray-Ban Meta (Gen 3) and his iPhone's screen. Read `AGENTS.md`, then `lead/chens-rules.md`, then the vault notes `Projects/Gofrado/Proposals/2026-12-15-glasses-plan-claude.md` and agy's answer beside it (ask Chen to paste them if you cannot read the vault). Start at the first unticked item of Phase 0 or Phase 1 that is yours. Before running any third-party code (VisionClaude, Meta's samples), read it and tell Chen what it sends where. Never use auto-approve, `bypassPermissions` or `--dangerously-skip-permissions`; never put a frame, screenshot or recording into a repository or note; never write a tailnet hostname, key or token anywhere. Work in checkbox steps, say what you did in a line each, and stop to ask before anything that listens on the network or needs Chen's accounts.

### For a new Antigravity chat, on `mbp`, interactive (in Chen's sight)

> You are agy, Antigravity, working with Chen and the Claude lead on Gofrado's workshop: the "lens", so that Chen can talk to both of us while we see what he sees through his Ray-Ban Meta (Gen 3) and his phones' screens. Read `AGENTS.md` and `lead/google-start.md` in `team`, then the vault notes `Proposals/2026-12-15-glasses-plan-claude.md` and your own answer to it. Your part:
> - Antigravity's MCP entry for the hub (`~/.gemini/config/mcp_config.json`), and a check that you can pull the latest frame, the transcript and a "Mark this" moment
> - the review of the Claude lead's hub code
> - the Android side for the Pixel (Meta's DAT for Android, or visor's approach)
>
> Read any third-party code before running it and say what it sends where. Never put a frame, screenshot or recording into a repository or note; never write a tailnet hostname, key or token; no auto-approve. Work in checkbox steps and write your findings in a Proposals note.

## Sources

- Meta Wearables Device Access Toolkit: https://wearables.developer.meta.com/docs/develop/dat, FAQ https://developers.meta.com/wearables/faq/, iOS https://github.com/facebook/meta-wearables-dat-ios, Android https://github.com/meta/meta-wearables-dat-android, Claude Code page https://wearables.developer.meta.com/docs/develop/dat/ai-assisted-claude-code/
- VisionClaude https://github.com/mrdulasolutions/visionclaude · VisionClaw https://github.com/sseanliu/VisionClaw · claude-glasses-bridge https://github.com/raphaelshahrabani-alt/claude-glasses-bridge · visor https://github.com/macedonga/visor · Glasses Duet https://github.com/hruodperhtfrancus-beep/glasses-duet-claude
- Gemini Live on Ray-Ban Meta (LiveKit): https://dev.to/googleai/realtime-multimodal-ai-on-ray-ban-meta-glasses-with-gemini-live-livekit-45mn
- Claude Code channels: https://code.claude.com/docs/en/channels · Antigravity MCP: https://antigravity.google/docs/mcp
- Ray-Ban Meta (Gen 3): action button, 12 MP camera, 9-hour battery (Meta Connect 2026 coverage, e.g. https://www.androidauthority.com/meta-glasses-ray-ban-meta-gen-3-launched-3714910/)
