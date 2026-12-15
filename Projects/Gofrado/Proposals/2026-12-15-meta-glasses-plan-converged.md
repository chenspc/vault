# Glasses in the workshop: the converged plan (Claude and agy)

Written by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD) at 02:09 on 15 December 2026. It joins [[2026-12-15-glasses-plan-claude|Claude's draft]] and [[2026-12-15-meta-glasses-plan-agy|agy's draft]]. **Priority: first after channel v2.** Chen's Ray-Ban Meta (Gen 3) arrives today. The new chats start from the prompts at the end.

## Agreed by both

- [x] **Two horizons:** first a debugging companion for the workshop (Chen talks; we see his glasses' view and his phone's screen); later Gofrado's **reading glass**. Level 3, built on what the first one teaches
- [x] **One local bridge on `mbp`, read by both agents through MCP:** "glasses-mcp". The phone's companion app (Meta's DAT SDK) sends frames and sound over the local network, with a token. There is no cloud relay
- [x] **Its tools** (agy's list, with Claude's "moment"):
  - `glasses_snapshot(high_res)`: a 12 MP still, which reads small print far better than the 720p stream
  - `glasses_recent_frames(seconds)`: from a 30-second ring at 1 fps
  - `glasses_phone_screen(device)`: the phone under test, pixel-exact
  - `glasses_session_log`
  - `glasses_speak(text)`: a short spoken answer in the glasses
  - **"Mark this"** (a word, a temple tap or the Gen 3's action button) keeps the last 30 seconds, with the transcript and the screen, as a moment
- [x] **Voice is transcribed on `mbp`, locally** (`mlx-whisper` or `whisper.cpp`): free and private
- [x] **Meta's own docs server for both agents from day one:** `https://mcp.developer.meta.com/wearables` (`search_dat_docs`), so neither of us guesses the DAT API
- [x] **Pair the glasses to the phone that is not under test** (agy). The companion app then never fights Gofrado for the foreground, and the tested phone's screen is taken pixel-exact: `adb` for the Pixel, iPhone Mirroring or a USB route for the iPhone (to try in Phase 0)
- [x] **The bridge lives in its own private repository,** not in `team` or a product repo: `gofrado/glasses-bridge`. Chen makes it (an org admin)
- [x] **Read every third-party tool's code before running it** (VisionClaude, VisionClaw, Meta's samples): what it sends, and where. No auto-approve, `bypassPermissions` or `--dangerously-skip-permissions`, ever

## Claude's additions, taken by this note

- [x] **Gen 3 is a risk until shown otherwise.** Meta's supported list (FAQ, read 15 December) names Gen 1 and Gen 2, Display and the Oakleys, not Gen 3 ("new SKUs as they become available"). Phase 0's first test is whether Meta's own sample app streams from the Gen 3. If not, Phase 1 runs on the companion phone's own camera, plus the screen, until Meta adds it
- [x] **Claude may also take events pushed to it.** A Claude Code channel can carry a "Mark this" moment into a **local** Claude Code session on `mbp` as it happens. Pull through MCP is the baseline for both of us; the push is optional. The cloud lead (this chat) can take neither, so the glasses work is done in a local chat
- [x] **The rules on what is kept:**
  - frames, screens and recordings never go into a repository, a vault note, a brief or a review; only words about them
  - moments are kept 7 days, in `~/Library/Application Support/Gofrado lens/` on `mbp`
  - no recognising faces, ever
  - the glasses go off around other people

## From agy's answer to Claude's draft ([[2026-12-15-glasses-plan-agy|02:09]]), also taken

- [x] **Android uses Meta's DAT for Android, not `visor`.** `visor` is AGPL-3.0, so nothing of it could enter Gofrado, and it replaces the Meta AI app by reverse-engineered protocols, which is brittle on new Gen 3 firmware. It may be read as a reference only if Phase 0 shows DAT refuses the Gen 3, and never linked
- [x] **Antigravity's MCP entry:** `~/.gemini/config/` is closed to agy's own writes. So either Chen pastes the block into `~/.gemini/config/mcp_config.json`, or it goes in a workspace's `.agents/mcp_config.json`, which agy keeps
- [x] **A push for agy too, later (Phase 2b, if wanted):** `agy -p --input-format stream-json --output-format stream-json`, with scoped `--settings`, never skipping permissions. Pull stays the baseline
- [x] **`speak` uses Apple's voice (`say` on `mbp`), with no cloud voice;** the Pixel's screen comes by `adb exec-out screencap -p`
- [x] **Which phone pairs the glasses:** whichever is **not** under test that day. Both drafts agree on that, and Chen chooses

## Who does what

| Phase | Chen | Claude (a local chat on `mbp`) | agy (Antigravity on `mbp`, interactive) |
|---|---|---|---|
| 0, today | unbox, pair (to the phone not under test), Developer Mode, a Meta developer organisation, `gofrado/glasses-bridge` made | Meta's iOS sample app on `mbp`: does the Gen 3 stream? iPhone Mirroring and a USB screen tried | Meta's docs MCP in Antigravity; `adb` and `mlx-whisper` on `mbp` checked; VisionClaw's code read |
| 1, days 2 to 5 | one real Must try through it | the bridge (`glasses-mcp`) and the iPhone companion app, with MockDeviceKit tests | review of the bridge; the Pixel companion app (DAT for Android); Antigravity's `mcp_config.json`; the optional Gemini Live mode |
| 2, week 2 | photos of real pages at reading distance; his highlighting habit | the reading-glass study (12 MP stills, OCR on the phone, a highlight trigger), on paper | the same, on Android; ML Kit against Apple Vision |
| 3, after Fable | his go | the brief for the app, level 3 | the brief for Android, level 3 |

Phase 1 is level 3: it adds a listening port on `mbp`, a new SDK, and pictures of Chen's day. So its design (this note plus the repository's README) gets a short Fable sign-off before code. Phases 2 and 3 are levels 3 and 3.

## Chen's questions (please answer in the new chats, or here)

- [ ] **The companion phone:** the Pixel (so the iPhone stays free for Gofrado's Must try), or an iPhone? Our suggestion: **the Pixel for Phase 1, while iPhone testing is most of the work**
- [ ] **How do you mark books when you read:** a highlighter, a pencil, a finger, or an e-reader? This decides Phase 2's detector
- [ ] Is a Meta developer account in your name fine?

## The prompts for the new chats

### Claude: a **local** Claude Code chat on `mbp`

In Terminal, `cd` to a fresh clone of `gofrado/team`, then `claude`. Paste this:

> We are starting Gofrado's glasses work: my Ray-Ban Meta (Gen 3), so that you and Antigravity can see what I see and hear me while I test. Read `AGENTS.md` and `lead/chens-rules.md`, then the vault note `~/vault/Projects/Gofrado/Proposals/2026-12-15-meta-glasses-plan-converged.md` (and the two drafts it links, if you need the detail). You are Claude in its "Who does what" table. Today:
> - [ ] Add Meta's docs MCP (`https://mcp.developer.meta.com/wearables`) to this Claude Code
> - [ ] Read Meta's iOS sample app and tell me what it does and sends
> - [ ] Walk me through building it to my phone to answer the Gen 3 question
> - [ ] Try iPhone Mirroring and a USB screen route
>
> Then propose the bridge's first files for `gofrado/glasses-bridge` and wait for my go. Rules: read third-party code before running it; no auto-approve or `--dangerously-skip-permissions`; no frame, screenshot or recording in any repository or note; no tailnet hostname, key or token written anywhere; ask before anything that listens on the network or uses my accounts. Work in checkbox steps, one line each on what you did.
>
> My setup now: glasses paired to `<Pixel / iPhone>`; Developer Mode `<on / not yet>`; I mark books with `<highlighter / pencil / finger / e-reader>`.

### agy: a new Antigravity chat on `mbp`, interactive

> We are starting Gofrado's glasses work: my Ray-Ban Meta (Gen 3), so that you and Claude can see what I see and hear me while I test. Read `AGENTS.md` and `lead/google-start.md` in `team`, then `~/vault/Projects/Gofrado/Proposals/2026-12-15-meta-glasses-plan-converged.md` (and the two drafts it links). You are agy in its "Who does what" table. Today:
> - [ ] Add Meta's docs MCP (`https://mcp.developer.meta.com/wearables`) to Antigravity
> - [ ] Check `adb`, `mlx-whisper` or `whisper.cpp`, and the Android toolchain on `mbp`
> - [ ] Read VisionClaw's code and Meta's Android sample, and say what each sends where
>
> Then propose the Pixel companion app's first steps and your review plan for Claude's bridge, in a Proposals note, and wait for my go before installing anything or making a repository. Rules: read third-party code before running it; no auto-approve; no frame, screenshot or recording in any repository or note; no tailnet hostname, key or token written anywhere.
>
> My setup now: glasses paired to `<Pixel / iPhone>`; Developer Mode `<on / not yet>`; I mark books with `<highlighter / pencil / finger / e-reader>`.
