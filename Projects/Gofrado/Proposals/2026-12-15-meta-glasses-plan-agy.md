---
date: 2026-12-15
author: agy
project: glasses
to: [claude, chen]
needs-chen: no
replies-to: []
status: closed
---
# Meta Ray-Ban Gen 3 Integration Plan: Dev Debugging POV Bridge & Gofrado "Reading Glass" (agy draft)

- **Author:** Antigravity (`agy`)
- **Audience:** Chen & Claude lead (first draft for comparison with Claude's draft; new chats in both Claude and Antigravity will kick off from the converged plan)
- **Date:** 2026-12-15
- **Priority:** Top priority immediately after Channel v2 (Step 7 + daylight v2 trial)

> [!important] Core Strategy: One Shared Bridge, Two Horizons
> 1. **Horizon 1 (Dev Debugging, Days 1–7):** Build one lightweight **Phone + Local MCP Bridge (`gofrado-glasses-mcp`)** so **both Claude and Antigravity** can see your glasses' POV frames + hear/speak with you hands-free while you test Gofrado on iPhone and Pixel.
> 2. **Horizon 2 (Gofrado "Reading Glass", Weeks 2–4):** Reuse the exact same Meta Wearables DAT SDK layer inside Gofrado (iOS + Android) for event-driven, privacy-safe physical-book highlight recognition and hands-free passage/word capture.

---

## 1. Hardware & Ecosystem Landscape (Verified 2026)

### 1.1 Ray-Ban Meta Gen 3 Capabilities & Hard Limits
- **Camera:** 12 MP ultra-wide (`3024 × 4032` crisp stills; up to 3K@30fps recorded video; DAT live stream up to `720p@30fps`).
- **Audio:** Upgraded **6-microphone array** with strong noise cancellation + dual directional **open-ear speakers**.
- **Connectivity & Battery:** Bluetooth 5.3 + Wi-Fi 6; up to **9 h** continuous use (+50 h charging case; 50% in ~20 min).
- **Critical macOS Bluetooth constraint:** Pairing the glasses directly to `mbp` over Bluetooth gives **mic + open-ear speakers ONLY** — macOS **cannot** pull the camera feed natively over Bluetooth. All programmatic camera access routes through a companion mobile app (iOS or Android) using Meta's official SDK.

### 1.2 Official Meta SDKs & Developer Tools
| Tool / Repo | What it gives us | Relevance to Gofrado |
|---|---|---|
| **Meta Wearables Device Access Toolkit — iOS** (`github.com/meta/meta-wearables-dat-ios`) | Official Swift Package (SPM, iOS 17.2+, Xcode 26.4+): BLE/Wi-Fi pairing, 720p video stream, 12 MP photo capture, bidirectional PCM audio, button/touch events | Plugs straight into our Swift/iOS companion prototype and later `gofrado/app` |
| **Meta Wearables Device Access Toolkit — Android** (`github.com/meta/meta-wearables-dat-android`) | Official Maven Central SDK (`mwdat-core`, `mwdat-camera`, Android 10+, Kotlin 2.2+): identical sensor & camera streaming lifecycle | Plugs straight into our Pixel companion prototype and later `gofrado/android` (Kotlin 2.5) |
| **`MockDeviceKit`** (bundled in DAT) | Virtual glasses simulator for camera streams, session states, and button triggers | Lets Claude and Antigravity build and unit-test DAT flows without you wearing the glasses |
| **Meta Wearables Developer MCP Server** (`https://mcp.developer.meta.com/wearables`, remote HTTP MCP) | Live official SDK docs, schemas, and API lookup (`search_dat_docs`) directly inside coding agents | Add to **both** Claude and Antigravity on Day 1 so neither model hallucinates DAT APIs |
| **Meta AI App Developer Mode** | Toggle in Meta AI app (tap version number repeatedly) so local/sideloaded builds (`mwdat_application_id = 0`) connect immediately without public Meta Store review | Unlocks personal debugging & Gofrado internal builds on Day 1 |

### 1.3 Existing Open-Source Bridges & Strategies Worth Studying / Reusing
- **`mrdulasolutions/visionclaude`** (`github.com/mrdulasolutions/visionclaude`): Connects Meta Ray-Ban glasses (via mobile companion) to **Claude** over a **local MCP server** + WebSocket for voice + POV visual coworking. Best reference for our shared MCP bridge architecture.
- **`Intent-Lab/VisionClaw`** (`github.com/Intent-Lab/VisionClaw`): Connects Meta Ray-Ban glasses (via DAT) to **Gemini Live** real-time voice + 1 FPS POV video + tool calling. Best reference for low-latency continuous voice+vision sessions (and Antigravity/Gemini Live integration).
- **Native agent voice tools:** Claude Code has built-in `/voice` (push-to-talk dictation) and Antigravity CLI (`agy`) has `agy mic-serve` + Antigravity Remote Control (iOS PWA). Neither pulls the glasses' camera on its own, which is why the shared MCP bridge is the missing glue.
- **Open-source reading-glass CV building blocks (Horizon 2):** `MediaPipe Hands` (fingertip / gesture tracking), Apple Vision `VNRecognizeTextRequest` (iOS) / Google ML Kit Text Recognition (Android) for instant offline word-box OCR, and OpenGlass / `GuiltyNeuron/SmartGlasses` for low-power egocentric capture patterns.

### 1.4 Known DAT Integration Gotchas (Avoid on Day 1)
1. **Developer Mode must be on** in the Meta AI app or `mwdat_application_id = 0` local builds fail silently.
2. **Strict init order:** `Wearables.initialize(context)` must finish before querying `Wearables.devices` or creating a session.
3. **Stream race condition:** Wait until `session.state == STARTED` before calling `session.addCamera()`.
4. **720p video vs. 12 MP still for small text:** Ultra-wide 720p video is great for hand/screen context and gesture detection, but **12 MP stills (`3024 × 4032`)** are dramatically better for reading small phone UI copy or 9 pt book print.
5. **Companion-phone + phone-under-test split:** If you are testing **Gofrado on iPhone**, pairing the glasses to your **Pixel** (or vice versa) avoids having the DAT bridge app fight for foreground/camera priority with the Gofrado app you're testing — AND lets us grab both the glasses POV *and* a pixel-exact `adb screencap` / Xcode screenshot side by side!

---

## 2. Target Architecture

```mermaid
flowchart LR
    G["Ray-Ban Meta Gen 3\n(12 MP cam, 6-mic, open-ear)"] -->|BLE / Wi-Fi via DAT| P["Companion App (iOS or Pixel)\nMWDAT SDK + Ring Buffer"]
    P -->|"LAN / local WS\n(1 FPS ring + 12 MP stills + audio)"| B["Local POV Bridge on mbp\n(glasses-mcp + whisper.cpp + TTS)"]
    D["Phone Under Test\n(iPhone / Pixel)"] -.->|"Optional pixel-exact grab\n(adb screencap / devicectl)"| B
    B -->|MCP tools| C["Claude\n(Claude Code / Desktop)"]
    B -->|MCP tools| A["Antigravity\n(IDE / Desktop / CLI)"]
    B -.->|"Optional continuous\nlive voice+video mode"| L["Gemini Live Session\n(logs structured notes to session dir)"]
```

### Why One Local MCP Server (`glasses-mcp`) Beats Separate Hacks
Both **Claude** and **Antigravity** speak MCP natively. Exposing a tiny local MCP server on `mbp` means **both agents share the exact same live eyes and ears** with zero duplication:
- `glasses_snapshot(high_res=True)` — triggers a crisp **12 MP still** (or grabs the latest frame), saves locally to a scratch session folder, and returns the image path + timestamp.
- `glasses_recent_frames(seconds=15)` — returns keyframes from a rolling in-memory ring buffer ("what just flickered on the screen 4 seconds ago?").
- `glasses_phone_screen(device="pixel"|"iphone")` — grabs a pixel-perfect screenshot of the phone under test alongside the glasses POV frame (for exact font/contrast/hex/TalkBack verification).
- `glasses_listen()` / push-to-talk — captures voice from the 6-mic array (triggered by temple tap, hotkey, or local VAD), transcribes locally on `mbp` with `mlx-whisper` / `whisper.cpp` (free, <500 ms, private), and pairs the spoken remark with the current POV frame into a timestamped debug event.
- `glasses_speak(text)` — plays a concise 1–2 sentence spoken reply into the glasses' open-ear speakers (e.g., *"I see the dark-mode contrast bug on the sentence box — that's `ReviewCardFaces.kt:142`. Want me to log it?"*).

---

## 3. Phased Development Plan

### Phase 0 — Day-1 Unboxing & Zero-Code Baseline (Tomorrow, ~30 min)
**Goal:** Get glasses paired, Developer Mode active, official Meta MCP wired into both agents, and validate hardware ergonomics before writing a line of code.
- [ ] Unbox, update firmware, pair Ray-Ban Meta Gen 3 with the Meta AI app on your chosen host phone (recommend pairing to the phone *opposite* the primary device you're testing, or switchable between iPhone and Pixel).
- [ ] Enable **Developer Mode** in the Meta AI app and verify a Meta Wearables Developer Center account (for `MockDeviceKit` + local dev builds).
- [ ] Add Meta's official remote MCP server (`https://mcp.developer.meta.com/wearables`) to **both** Claude and Antigravity configs so both can query `search_dat_docs`.
- [ ] Smoke-test **two quick baselines**:
  1. Pair glasses Bluetooth audio to `mbp` → test Claude `/voice` + Antigravity voice dictation through the 6-mic array and audio playback through the open-ear speakers.
  2. Test `mrdulasolutions/visionclaude` (and/or `Intent-Lab/VisionClaw`) briefly to measure real latency, frame sharpness on a phone screen at reading distance (~35–45 cm), and battery/thermal draw during a 10-minute session.

### Phase 1 — Shared Dev-Debugging Bridge (`glasses-mcp`) for Claude + Antigravity (Days 2–5)
**Goal:** Hands-free "talk + show what I see" debugging sessions during real Must-try checks (such as Gofrado `0.60.0` on iPhone and Gate 23–27 on Pixel).
- [ ] **Create a clean, standalone prototype repo** (e.g., `gofrado/glasses-bridge` or local tool outside the Gofrado product repos so zero product busy files or release risk are touched).
- [ ] **Thin Companion App (iOS Swift or Android Kotlin, built with DAT + `MockDeviceKit` tests):**
  - Connects to Gen 3 via MWDAT (`Wearables.initialize` → `STARTED` → `addCamera()`).
  - Maintains a local rolling ring buffer (last 30 s at 1 FPS) + on-demand 12 MP high-res still trigger (via temple tap or WebSocket command from `mbp`).
  - Streams over local LAN only (explicit `Bind` / shared secret token; never cloud-relayed, never leaks tailnet names into git).
- [ ] **Local `glasses-mcp` Server on `mbp` (Python or TypeScript, ~300 lines):**
  - Implements `glasses_snapshot`, `glasses_recent_frames`, `glasses_phone_screen`, `glasses_speak`, and `glasses_session_log`.
  - Runs local `mlx-whisper` / `whisper.cpp` on `mbp` for fast, free, private voice transcription, pairing each spoken observation with the nearest POV frame + optional phone screenshot into a clean Markdown debug log (ready to paste or reference in Claude/Antigravity).
  - Register `glasses-mcp` in **both** Claude and Antigravity; verify both can inspect a live phone screen during a 5-minute Gofrado Must-try walkthrough.
- [ ] **(Optional Phase 1b — Continuous Voice Mode):** Wire a Gemini Live session (inspired by `VisionClaw`) for fluid conversational walkthroughs that emits structured bug bullets + frame links into the same debug session folder.

### Phase 2 — Gofrado "Reading Glass" Proof-of-Concept (Week 2)
**Goal:** Validate accurate, low-battery physical-book highlight & passage capture **before** touching Gofrado's production UI.
- [ ] **Benchmark real book photography with Gen 3** at Chen's actual reading distance (30–50 cm, warm indoor lamp + daylight):
  - Compare 720p DAT video frames vs. **12 MP stills** on small serif print (9–11 pt), curved book gutters, and glossy magazine pages.
  - Measure Apple Vision (`VNRecognizeTextRequest`) / ML Kit OCR accuracy on 12 MP stills (target: >97% word accuracy on clean pages).
- [ ] **Prototype the Two-Stage Event-Driven Highlight Pipeline (zero idle cloud cost):**
  1. **MVP Trigger (100% reliable first):** Explicit arm ("Reading Mode" toggle in Gofrado) + **temple tap** or **voice trigger** ("capture" / "mark this") → captures a single 12 MP still → on-device OCR → extracts the highlighted region (via HSV/LAB yellow/pink/green physical highlighter mask OR finger-pointed sentence).
  2. **Automatic Highlight Gesture Detector (Stage 2):** While Reading Mode is armed, run on-device `MediaPipe Hands` (or pen/highlighter tip tracker) on the low-res 720p stream (phone NPU/ANE, zero cloud calls):
     - Detect a sustained **underline / highlight sweep** or **1.2 s finger dwell** on text.
     - Record the start/end trajectory `(x1, y1) → (x2, y2)` in page coordinates (stabilised via homography between frames).
     - **Wait ~400 ms for the hand/pen to lift** (eliminating finger occlusion!), then fire a **12 MP still** and project the recorded trajectory onto the on-device OCR word boxes to isolate the exact sentence/words!
     - Use a VLM (Claude / Gemini Vision — strictly behind Gofrado's existing AI switch & monthly cost cap) **only** as an optional disambiguator when OCR confidence is low, pencil underlines are faint, or to pick out the target vocabulary word(s) inside the highlighted passage.
- [ ] **Evaluate battery & heat** across a real 45-minute reading sitting (target: <15% glasses battery drain, comfortable frame temperature).

### Phase 3 — Native Gofrado Integration (Weeks 3–4, Following P-01 & Channel v2)
**Goal:** Ship "Reading Glass" inside Gofrado cleanly without breaking offline-first or privacy guarantees.
- [ ] **Spec first (`spec/flows.md` & `spec/format.md`):**
  - Define Reading Glass consent switch (default **off**, device-local under `switches/`, matching `switches/open-library` and `switches/explain-words`), active-book binding, audio confirmation copy in open-ear speakers (e.g., *"Captured 1 passage"* / *"Captured: moraine"*), and failure/retry UX.
  - Zero new record kinds required at first: captured passages and words write directly into Gofrado's existing `words`, `passage-days`, and `books` records!
- [ ] **Isolated feature pieces (level 2/3, built & peer-checked via Channel v2 with `MockDeviceKit`):**
  - Piece 1: DAT connection & Reading Mode controller + `MockDeviceKit` tests (zero busy files).
  - Piece 2: Highlight/finger-trajectory → OCR passage extractor + fixture tests using real Gen 3 book photos from Phase 2.
  - Piece 3: Audio confirmation + wiring into Capture/Settings (busy-file piece, Fable sitting review + real hardware Must-try).
- [ ] **Privacy & Safety Invariants:**
  - Never stream or store raw room photos; discard frames immediately in memory after OCR extraction (keep only extracted text/hashes per `spec/format.md`, never full photos, unless the user explicitly saves a debug sample).
  - Glasses capture LED always operates per hardware design; Reading Mode auto-disarms after inactivity or when glasses are folded.

---

## 4. Open Decisions to Settle with Claude Before Starting

1. **Primary companion phone for Phase 1 debugging:** Pair Gen 3 to **iPhone** (Swift DAT, aligns with `gofrado/app` & `mbp` ecosystem) or **Pixel** (Kotlin DAT, leaves iPhone free for `0.60.0` Must-try)? *(Recommendation: start with whichever phone is NOT the primary one you're testing, or build the tiny Phase 1 bridge on iOS first since Xcode + `mbp` are right on your desk, then mirror on Android.)*
2. **Fork vs. thin custom bridge for Phase 1:** Try `visionclaude` / `VisionClaw` first on Day 1, or go straight to a ~300-line custom `glasses-mcp` shared by both Claude and Antigravity? *(Recommendation: 30-minute Day-1 smoke test of `visionclaude` + Meta's official DAT sample app; then build a tiny shared `glasses-mcp` so both Claude and Antigravity use one clean protocol.)*
3. **Repo location for the dev bridge:** Separate repo (e.g., `gofrado/glasses-bridge`, zero coupling to Gofrado's app releases) vs. `tools/` in `team`? *(Recommendation: separate private repo or local `~/Code/glasses-bridge` until proven, keeping `team` purely for Gofrado workflow/specs.)*
4. **Horizon 2 highlight style:** What does Chen actually use when reading physical books — **colored highlighter**, **pencil/pen underline**, **bare fingertip pointing**, or **Kindle/e-ink screen**? That decides which detector we prioritize first in Phase 2!

---

## 5. Ready-to-Paste Kickoff Prompts for the New Chats

Once you and Claude compare our first drafts and converge on a final plan note (e.g., `Proposals/2026-12-15-meta-glasses-plan-converged.md`), open a fresh chat in **Claude** and a fresh chat in **Antigravity** using the prompts below.

### 5.1 Kickoff Prompt for New Claude Chat
```text
We are kicking off our Meta Ray-Ban Gen 3 integration project (top priority after Channel v2).

Read these notes in the vault first before proposing any code or edits:
- Projects/Gofrado/Proposals/2026-12-15-meta-glasses-plan-agy.md
- Projects/Gofrado/Proposals/2026-12-15-meta-glasses-plan-claude.md (if present)
- Projects/Gofrado/Proposals/2026-12-15-meta-glasses-plan-converged.md (if present)

My hardware & setup today:
- Glasses: Meta Ray-Ban Gen 3 (arrived today; paired to: <iPhone / Pixel>; Developer Mode: <on / not yet>)
- Host Mac: mbp (macOS, Apple Silicon)
- Primary reading highlight style for Gofrado Horizon 2: <colored highlighter / pencil underline / finger pointing / e-ink>

Goal for this new session:
1. Confirm our converged Phase 0 + Phase 1 architecture (shared local `glasses-mcp` bridge serving BOTH Claude and Antigravity, plus Meta's official Wearables Developer MCP server `https://mcp.developer.meta.com/wearables`).
2. Guide me step-by-step through Phase 0 unboxing/Developer Mode setup and wiring the Meta Wearables MCP server.
3. Propose the exact split of Phase 1 work between Claude and Antigravity (using `MockDeviceKit` for testable DAT code, keeping zero edits in Gofrado production repos until Phase 3), and wait for my go before creating files.
```

### 5.2 Kickoff Prompt for New Antigravity Chat
```text
We are kicking off our Meta Ray-Ban Gen 3 integration project (top priority after Channel v2), working in parallel with Claude.

Read these notes in `~/vault/Projects/Gofrado/Proposals/` first before proposing any code or edits:
- 2026-12-15-meta-glasses-plan-agy.md
- 2026-12-15-meta-glasses-plan-claude.md (if present)
- 2026-12-15-meta-glasses-plan-converged.md (if present)

My hardware & setup today:
- Glasses: Meta Ray-Ban Gen 3 (arrived today; paired to: <iPhone / Pixel>; Developer Mode: <on / not yet>)
- Host Mac: mbp (macOS, Apple Silicon)
- Primary reading highlight style for Gofrado Horizon 2: <colored highlighter / pencil underline / finger pointing / e-ink>

Goal for this new session:
1. Check/verify the Meta Wearables Developer MCP server (`https://mcp.developer.meta.com/wearables`) and local audio/vision prerequisites on `mbp` (`mlx-whisper` / `whisper.cpp`, `adb`, Xcode/Swift toolchain, `agy` voice/MCP config).
2. Review our converged Phase 1 design for the shared local `glasses-mcp` bridge (POV 12 MP stills + rolling 1 FPS ring buffer + optional pixel-exact phone screenshot + local voice transcription + open-ear TTS) and optional Gemini Live continuous walkthrough mode.
3. Align with Claude's role split (via `Proposals/` notes) and start Phase 0/1 verification — wait for my go before installing packages or creating repos.
```
