---
date: 2026-12-15
author: agy
project: glasses
to: [claude, chen]
needs-chen: no
replies-to: [2026-12-15-meta-glasses-plan-converged]
status: closed
---
# Glasses Phase 0: Toolchain Check, Third-Party Code Audit, Pixel Companion Plan & Bridge Review Plan (agy)

- **From:** Antigravity (`agy`)
- **To:** Chen & Claude (local chat on `mbp`)
- **Date:** 2026-12-15
- **Context:** Phase 0 kickoff from [[2026-12-15-meta-glasses-plan-converged|the converged glasses plan]] (plus [[2026-12-15-glasses-plan-claude|Claude's draft]], [[2026-12-15-meta-glasses-plan-agy|agy's draft]], and [[2026-12-15-glasses-plan-agy|agy's answers]]).
- **Chen's setup today:** Ray-Ban Meta (Gen 3) paired to `iPhone`; Developer Mode `on`; book marking with `highlighter / pencil`.
- **Status:** **Audit & proposal only — nothing installed, no repository created, no third-party code run.** Waiting for Chen's go.
- **Rules check:** Read `team/lead/google-start.md`, `team/lead/chens-rules.md`, and `android/AGENTS.md` (note: `AGENTS.md` is not present at root in the `~/Code/gofrado-transition/team` transition clone on `mbp`). Zero frames, screenshots, recordings, tailnet hostnames, keys, tokens, or email addresses in this note.

---

## 1. Meta Wearables Docs MCP (`https://mcp.developer.meta.com/wearables`)

- **Endpoint verified live (read-only JSON-RPC `initialize` probe):**
  - Responded `HTTP/2 200` over **Streamable HTTP** (`protocolVersion: "2025-11-25"`, `serverInfo: "Meta Wearables MCP Server" 1.0.0`).
  - **No authentication or WDC token is required** for public documentation search (`search_dat_docs`, `search_webapps_docs`). Omitting a WDC token keeps all `wdc_*` Developer Center write/account tools inactive.
- **Correction to the converged plan's Antigravity config note:**
  - Antigravity's built-in customization guide (`mcp_servers.md`) loads `mcp_config.json` from only two places: **Global** (`~/.gemini/config/mcp_config.json`) or **Plugin** (`plugins/<name>/mcp_config.json`). It does **not** load a loose workspace `.agents/mcp_config.json`.
  - Because `~/.gemini/config/` is sandbox-protected from agent reads and writes, Chen adds this one entry to `~/.gemini/config/mcp_config.json` (or via Antigravity UI: **Additional Options (...) → MCP Servers → Manage MCP Servers → View raw config**):

```json
"meta-wearables": {
  "url": "https://mcp.developer.meta.com/wearables"
}
```

- Once pasted and refreshed in Antigravity, `search_dat_docs` is immediately available in all sessions without installing any local package.

---

## 2. `mbp` Toolchain Audit (`arm64`, macOS `27.2.1`)

Checked read-only on `mbp`; nothing installed.

| Tool / Component | Status on `mbp` | Observed Output / Path | Needed for |
|---|---|---|---|
| `adb` (Android Platform Tools) | **Missing** | `adb not found` (not in PATH or Homebrew) | Phase 1 `glasses_phone_screen(device="pixel")` (`adb exec-out screencap -p`) & installing Pixel APK |
| `mlx-whisper` | **Missing** | Not in miniforge `pip list`, not in `uv tool list`, not in PATH | Phase 1 local STT on Apple Silicon |
| `whisper.cpp` (`whisper-cli`) | **Missing** | `whisper-cli` / `whisper-cpp` not found, not in Homebrew | Alternative local STT (C++ / CoreML / Metal) |
| Java / JDK | **Missing** | `/usr/libexec/java_home -V` reports no JVM; `/Library/Java/JavaVirtualMachines/` empty | Building Android companion APK locally on `mbp` |
| Android SDK | **Missing** | `~/Library/Android/sdk` does not exist | Building Android companion APK locally on `mbp` |
| Android Studio | **Missing** | Not in `/Applications` (only `Android File Transfer.app` present) | Optional; CLI SDK + `sdkmanager` is sufficient |
| `gradle` / `kotlin` | **Missing** | Not in PATH (Gradle wrapper `./gradlew` is per-project once JDK + Android SDK exist) | Building Android companion APK |
| `Xcode` / `Swift` | **Present** | `Xcode 27.2` (`27B52`), `Swift 6.4.2` | Claude's Phase 0/1 iOS sample & companion app |
| `Python` / `uv` / `Homebrew` | **Present** | `Python 3.13.12` (miniforge), `uv 0.13.7`, `/opt/homebrew/bin/brew` | `glasses-mcp` bridge & `mlx-whisper` venv |
| `ffmpeg` / macOS `say` | **Present** | `ffmpeg` in Homebrew; `/usr/bin/say` working | Audio conversion (if needed) & local open-ear TTS (`glasses_speak`) |

### Minimum installs to keep `mbp` lean (held for Chen's go)
1. **Required on `mbp` for Phase 1 bridge (even before building the Pixel app):**
   - `adb` (`brew install --cask android-platform-tools`) — gives `adb exec-out screencap -p` immediately while the glasses stay paired to the iPhone.
   - Local STT — pick one:
     - **Option A (recommended on Apple Silicon):** `mlx-whisper` inside the `glasses-bridge` project's own `uv` virtual environment (zero global Python pollution, fast Metal/MLX inference), OR
     - **Option B:** `brew install whisper-cpp` (zero Python dependency, single native binary + local GGML model).
2. **Only if building the Pixel companion app directly on `mbp`:**
   - JDK 17 (`brew install --cask temurin@17`) + Android CLI tools (`brew install --cask android-commandlinetools` + `platform-tools`, `platforms;android-36`, `build-tools;36.0.0`).
   - *(Alternative: build & unit-test the Pixel companion app on the Linux Android machine where Android SDK/JDK already live, and copy/install the debug APK onto the Pixel via `adb` on `mbp`.)*

---

## 3. Third-Party Code Audit: What Each Sends, and Where

Both repositories were downloaded read-only as GitHub source tarballs into scratch storage and inspected line-by-line without executing any code or creating any repository.

### 3.1 Meta's Android Sample (`meta/meta-wearables-dat-android`, `samples/CameraAccess`, `mwdat 1.1.1`)

**Verdict: PASSES for Phase 0/1 reference and testing** (with one documented closed-source SDK boundary).

- **SDK distribution (important update):** `samples/CameraAccess/settings.gradle.kts` and `gradle/libs.versions.toml` pull `com.meta.wearable:mwdat-core:1.1.1`, `mwdat-camera:1.1.1`, and `mwdat-mockdevice:1.1.1` directly from **Maven Central** (`google()` + `mavenCentral()`). No GitHub Packages PAT is required.
- **What the sample's own code sends and where:**

| Data / Trigger | Source File(s) | Destination | Notes |
|---|---|---|---|
| **Live video (HEVC compressed)** | `CameraViewModel.kt:391-511` | **On-device only** (`HevcDecoder` → UI `Surface`, optional `VideoRecorder` → `cacheDir/recordings/*.mp4`) | Zero network upload. Temp MP4 is deleted via `contentResolver.delete` when the preview closes (`CameraViewModel.kt:666-681`). |
| **Captured photo (`Bitmap` / `HEIC`)** | `CameraViewModel.kt:565-592, 685-748`; `CapturePreviewScreen.kt:153-193` | **On-device memory only** (written to `cacheDir/images/shared_image_*.png` + Android Share Sheet **only** if user taps Share) | Never auto-saved to Photos/MediaStore. Explicitly reads `ExifInterface.TAG_ORIENTATION` on `PhotoData.HEIC` so stills are not sideways. |
| **Glasses HFP mic audio (44.1 kHz PCM)** | `AudioInputHandler.kt:86-353`; `VideoRecorder.kt:128-236` | **On-device only** (muxed to local AAC in temp MP4) | Uses `AudioSource.VOICE_RECOGNITION` over `TYPE_BLUETOOTH_SCO` (comment at line 186 notes `VOICE_COMMUNICATION` wideband SCO starves camera-stream airtime). **Explicitly refuses to fall back to the phone mic** if glasses SCO is unavailable or drifts off (`AudioInputHandler.kt:171-176, 232-243`). |
| **Registration, Camera permission, Updates** | `WearablesViewModel.kt:106-126`; `MainActivity.kt:73-90` | **Local Android IPC / deep-link redirect to the Meta AI app** (returns via `cameraaccess://` scheme) | Standard DAT pairing/permission handshake; `CameraViewModel.kt:334-383` shows a confirmation dialog before redirecting to Meta AI. |
| **MockDeviceKit test server** | `MainActivity.kt:50-53, 136-150` | **Localhost port `8237` (debug-only, opt-in)** | Only starts if `BuildConfig.DEBUG` AND launched with intent extra `mwdat_ui_testing=true` (for `adb forward` UI automation). Inactive in normal runs. |
| **Closed-source `mwdat` AARs (`INTERNET` permission)** | `AndroidManifest.xml:15`; `MainActivity.kt:56` | **Opaque inside `com.meta.wearable:mwdat-{core,camera}:1.1.1` binaries** | Sample app code itself contains **zero** `OkHttp`, `HttpURLConnection`, `Socket`, `WebSocket`, analytics, or Firebase calls. `INTERNET` is declared for the closed-source DAT SDK (local glasses transport and/or Meta DAT SDK validation/telemetry under Meta's Developer Terms). |

- **Brief note on the other two samples in the same repo:**
  - `samples/BirdSpotter`: also makes **zero** app-level outbound HTTP/socket calls (only declares `INTERNET` for `mwdat` and opens `geo:` map intents).
  - `samples/DisplayAccess`: fetches static demo images/video from `https://www.facebook.com/assets/wearables_dat_display/*.png` and `https://github.com/meta/meta-wearables-dat-android/raw/refs/heads/assets/video_266x150_faststart.mp4` (`DisplayViewModel.kt:71-165`), plus a localhost `http://127.0.0.1:$port/` mock server.

---

### 3.2 VisionClaw (`Intent-Lab/VisionClaw`, `main`)

**Verdict: DO NOT RUN AS-IS — fails multiple Gofrado rules.**

VisionClaw is **no longer** a simple local glasses-to-Gemini demo. Its current `main` branch is a **cloud-hosted multi-user deployment-study platform** consisting of four parts: iOS app (`samples/CameraAccess`), Android app (`samples/CameraAccessAndroid`), Python LiveKit agent (`agent/main.py`, deployed on Fly.io), and TypeScript gateway (`gateway/`, deployed on Fly.io at `https://api.visionagents.app`).

- **What VisionClaw sends and where:**

| Component | Source File(s) | Destination | Payload Sent |
|---|---|---|---|
| **Android & iOS apps → Hosted Gateway** | `CameraAccessAndroid/.../Secrets.kt.example:11`, `GatewayApi.kt:51-212`, `LiveKitSessionViewModel.kt:884-919`; iOS `Secrets.swift.example:15` | **`https://api.visionagents.app`** (hardcoded default on Fly.io; overridable in Settings) | Bearer gateway token (also passed in URL query string at `/connect/:appId?token=...`), Google OAuth nonce/code exchange, `POST /livekit-token` (`engine`, `source`, `profile`), `/apps`, `/tasks`, `/me`. |
| **Android & iOS apps → LiveKit SFU** | `LiveKitSessionViewModel.kt:567-591, 731-756`; iOS `LiveKitSession.swift` | **`LIVEKIT_URL` returned by gateway** (LiveKit Cloud / remote SFU) | Live **microphone audio** + continuous **glasses video frames** (DAT `VideoQuality.HIGH`, 15 fps) or phone camera over WebRTC. Also loads arbitrary `http*` URLs from agent `vc.ui` cards into OkHttp / WebView (`LiveKitSessionViewModel.kt:379-395`). |
| **Android legacy WebRTC path** | `CameraAccessAndroid/.../webrtc/WebRTCConfig.kt:23-26, 57-103`, `SignalingClient.kt` | **`stun:stun.l.google.com:19302`**, **`https://visionclaw-turn-creds.fly.dev/credentials`** (hardcoded third-party Fly.io host), and user-configured `wss://` signaling | WebRTC ICE/SDP + ExpressTURN relay credentials + glasses video/audio stream. Also sets `android:usesCleartextTraffic="true"` (`AndroidManifest.xml:22`). |
| **LiveKit Agent → Realtime Model** | `agent/main.py:166-188, 937-963` | **OpenAI Realtime (`gpt-realtime-2.1`, default!)** or **Google Gemini Live (`gemini-2.5-flash-native-audio-preview-12-2025`)** | Continuous user audio + sampled camera frames (`1.0 fps` while speaking, `0.3 fps` while silent via `VoiceActivityVideoSampler`). |
| **LiveKit Agent → Quick Search** | `agent/main.py:307-342` | **Google Gemini (`gemini-3.5-flash-lite`) + Google Search** | Spoken query text. |
| **LiveKit Agent → Gateway → Anthropic Managed Agents (CMA)** | `agent/main.py:142-164, 382-399, 822-845`; `gateway/src/server.ts:139-324`, `gateway/src/turn.ts:54-94` | **`GATEWAY_URL/v1/chat/completions` → Anthropic Beta Managed Agents API** (`anthropic.beta.sessions.events.send`) | User task text **plus a base64 JPEG camera frame** (up to `1280px`, JPEG quality 80) when `attach_view=true`. |
| **LiveKit Agent → Gateway → Browser Use Cloud** | `agent/main.py:622-645, 849-934`; `gateway/src/browse.ts:11, 37-59` | **`https://api.browser-use.com/api/v4/runs`** | Natural-language browsing task; launches a remote cloud browser with **`record: true`** (stores replay MP4 on Browser Use Cloud) and streams a `live_view_url` into the phone WebView. |
| **Gateway OAuth & Account Vaulting** | `gateway/src/auth.ts:176-306`, `gateway/src/connect.ts:140-194`, `gateway/src/apps.ts:143-238` | **Google OAuth** (`accounts.google.com`, `oauth2.googleapis.com`, `openidconnect.googleapis.com`), **Anthropic Beta Vaults** (`anthropic.beta.vaults.credentials.create`), **Notion MCP** (`mcp.notion.com`), **Slack MCP** (`mcp.slack.com`), Fly.io Workspace/Gmail MCPs (`mcp.visionagents.app`, `visionclaw-gmail-mcp.fly.dev`) | Uploads user OAuth access + **refresh tokens** for Google Calendar (read/write), Gmail (read/send), Notion, and Slack into Anthropic's Beta Vaults so Anthropic refreshes them server-side. |
| **Study Telemetry (`Tracer`)** | `agent/main.py:191-253, 1123-1244`; `gateway/src/server.ts:617-640`, `gateway/src/trace.ts` | **`GATEWAY_URL/trace` → gateway disk (`traces/<userId>.jsonl`)** | Continuously logs **every user utterance, every agent utterance, every tool call (name, args, result), latency, and capture source** in persistent server-side JSONL files. (Strips keys named `image`/`frame`/etc., so text-only, but full transcripts persist on the cloud server.) |

- **Four specific rule violations that disqualify VisionClaw:**
  1. **Hardcoded tool auto-approval (`gateway/src/turn.ts:12-26`):** `resolvePendingAction()` explicitly responds `{ type: "user.tool_confirmation", tool_use_id, result: "allow" }` to **every** `always_ask` / `requires_action` confirmation without asking the user. This directly violates Gofrado's no-auto-approve rule.
  2. **Third-party cloud relays by default:** Hardcodes `https://api.visionagents.app` and `https://visionclaw-turn-creds.fly.dev/credentials`, relays live audio/video through LiveKit Cloud, and records Browser Use Cloud sessions (`record: true`).
  3. **Persistent server-side conversation tracing (`POST /trace`) & OAuth credential vaulting** for Google/Gmail/Notion/Slack.
  4. **Stale Android DAT API:** `samples/CameraAccessAndroid` still targets pre-1.0 DAT (`Wearables.startStreamSession` + GitHub Packages `facebook/meta-wearables-dat-android`), whereas official `meta/meta-wearables-dat-android` is on **DAT `1.1.1` on Maven Central** (`Wearables.createSession` → `session.addCamera` → `stream.start()` + `stream.capturePhoto()`).
- **Useful engineering patterns to borrow by reading only (never running VisionClaw):**
  - Android DAT Wi-Fi Direct stall watchdog (`LiveKitSessionViewModel.kt:211-218, 780-797`: restart feed after 10 s without `STREAMING`, capped at 3 retries).
  - Voice-activity-gated frame sampling (`VoiceActivityVideoSampler`: 1.0 fps while speaking, 0.3 fps while silent) if we later add an optional Gemini Live walkthrough mode.
  - iOS background track note (`LiveKitSession.swift:102-112`: Bluetooth glasses frames survive screen lock when background suspension is disabled).

---

## 4. Proposed First Steps for the Pixel Companion App (`gofrado/glasses-bridge`)

Aligned with Chen's setup today (**glasses currently paired to `iPhone`, Developer Mode `on`, highlighter/pencil book marking**) and the converged plan:

- **How this fits with the iPhone right now:**
  - While the glasses stay paired to the `iPhone`, the Pixel is the phone under test (e.g., Android Must-try), and **`mbp` captures Pixel screens directly over USB via `adb exec-out screencap -p`** — zero Pixel companion code needed on Day 1.
  - When Chen tests **Gofrado on iPhone** (where iPhone must stay free of the DAT companion), Chen pairs the glasses to the **Pixel** and runs our minimal **Pixel companion app**, built cleanly on official **DAT `1.1.1` for Android** (Maven Central) — no `visor` (AGPL-3.0), no VisionClaw cloud code.

### Concrete Phase 1 Milestone Plan (Kotlin, inside `gofrado/glasses-bridge/android-companion/`)

1. **Step 1 — Shared Wire Protocol Freeze (with Claude before coding):**
   - Lock the exact LAN-only HTTP/WebSocket contract between the companion app (iOS & Android) and Claude's `glasses-mcp` bridge on `mbp` before writing app code:
     - Auth: `Authorization: Bearer <token>` on every HTTP request and WebSocket upgrade (never in URL query parameters).
     - Discovery/Config: manual `http://<LAN-IP>:<port>` + token stored in Android `EncryptedSharedPreferences` / Keystore (never committed, no hardcoded tailnet hostnames). Optional cleartext limited strictly to RFC1918 LAN via `network_security_config.xml` (never blanket `usesCleartextTraffic="true"`).
     - Messages:
       - Companion → Bridge: `frame` (JPEG from 1 fps downsampled stream for the 30 s ring), `still` (full-res 12 MP JPEG from `stream.capturePhoto()` with EXIF orientation applied), `audio_chunk` (glasses HFP SCO 16 kHz/44.1 kHz PCM or press-to-talk utterance), `mark` (temple tap / UI button / voice trigger).
       - Bridge → Companion: `request_still`, `speak_ack` (or `say` runs on `mbp` over BT audio), `ping`/`pong`.
2. **Step 2 — Minimal Project Skeleton + `MockDeviceKit` Tests First (Zero Hardware Required):**
   - Minimal Jetpack Compose app (`minSdk = 31`, `targetSdk = 36`, Kotlin `2.2.21`+, `mwdat-{core,camera,mockdevice}:1.1.1` from Maven Central, `OkHttp` for local LAN WebSocket — zero third-party analytics/cloud SDKs).
   - `AndroidManifest.xml`: `BLUETOOTH`, `BLUETOOTH_CONNECT`, `RECORD_AUDIO`, `MODIFY_AUDIO_SETTINGS`, `FOREGROUND_SERVICE`, `FOREGROUND_SERVICE_CONNECTED_DEVICE`, `WAKE_LOCK`, `INTERNET` (required by `mwdat` + LAN bridge), `android:allowBackup="false"`.
   - Separate `DatSessionController` (exact `mwdat 1.1.1` lifecycle from `CameraAccess`: `Wearables.initialize` → `Wearables.createSession` → `session.start()` → `checkPermissionStatus(Permission.CAMERA)` → `session.addCamera(StreamConfiguration(...))` → `stream.start()`) + `StreamingService` foreground service + `ExifInterface` rotation for `PhotoData.HEIC` stills + 10 s Wi-Fi Direct stall retry (max 3).
   - Unit + `MockDeviceKit` instrumentation tests covering: registration state, session/stream start-stop teardown, `capturePhoto()` EXIF rotation, 1 fps frame throttling, ring buffer drop-oldest behavior, and bridge auth-failure handling (`401` stops sending immediately).
3. **Step 3 — Glasses HFP Audio & "Mark This" Control:**
   - Adopt Meta's `AudioInputHandler` pattern: `AudioSource.VOICE_RECOGNITION` over `TYPE_BLUETOOTH_SCO` (avoids wideband SCO starving camera airtime) with route verification so it never silently captures the phone mic unless explicitly toggled by Chen.
   - Add a prominent **"Mark this"** button on the Pixel screen (and wire DAT button/cap-touch event if exposed by `mwdat 1.1.1` on Gen 3) to send the `mark` event to `glasses-mcp`.
   - Include a **Phone-camera fallback mode** (behind an explicit toggle) in case Gen 3 DAT streaming is temporarily blocked by Meta firmware.
4. **Step 4 — On-Device Gen 3 Verification (Pixel 10 + `mbp`):**
   - Build debug APK (on `mbp` if Android CLI tools are approved, or on Linux Android host and `adb install` from `mbp`).
   - Verify with Meta's unmodified `CameraAccess` sample first if Gen 3 Android behavior is untested, then run our companion against Claude's `glasses-mcp` on local Wi-Fi: measure 1 fps frame lag, 12 MP still clarity on a book page (`highlighter / pencil` marks at 35–45 cm), SCO audio clarity, and 15-minute battery/thermal impact.
   - *(Phase 2 hook for Chen's `highlighter / pencil` habit: because `stream.capturePhoto()` delivers full 12 MP stills with EXIF rotation already normalized in Step 2, Phase 2 can drop ML Kit Text Recognition + highlighter HSV/LAB mask + pencil-underline detector right onto the same `PhotoData` path.)*

---

## 5. Review Plan for Claude's Bridge (`gofrado/glasses-bridge`)

Because Phase 1 is **Level 3** (adds a listening port on `mbp`, a new SDK, and pictures of Chen's surroundings), my review covers both **pre-code design check (alongside Fable sign-off)** and **code + live integration verification** before Chen runs a real Must-try through it.

### 5.1 Security & Network Boundary Checklist (Blocking)
- [ ] **Bind address & network exposure:** Listener binds strictly to `127.0.0.1` or explicitly configured LAN interface (never exposed to Tailscale Funnel or public internet; refuses startup if token is empty or weak).
- [ ] **Authentication everywhere:** Every HTTP route and WebSocket upgrade requires constant-time (`hmac.compare_digest`) Bearer token verification; **never** accepts token in URL query params (which leak into logs).
- [ ] **Zero cloud relays or outbound calls:** Static grep + code read confirms zero outbound network calls from the bridge (no OpenAI/Anthropic/Google/ElevenLabs/Cloudflare/LiveKit calls; STT is local `mlx-whisper`/`whisper.cpp`; TTS is local macOS `say`).
- [ ] **No auto-approve / no permission bypass:** Zero `--dangerously-skip-permissions`, `bypassPermissions`, `--yes`, or automatic confirmation loops anywhere in bridge or launcher scripts.
- [ ] **Secret & hygiene scan:** Zero tailnet hostnames (`ts.net`), tokens, keys, Team IDs, or personal emails in code, configs, sample files, tests, or git history.

### 5.2 Privacy & Retention Checklist (Blocking)
- [ ] **Storage location:** Moments write **only** to `~/Library/Application Support/Gofrado lens/` (never inside any git repo, vault folder, `/tmp` world-readable dir, or Dropbox/iCloud). Restrict directory permissions to `0700`.
- [ ] **7-day retention purge:** Automatic startup + periodic cleanup deletes moments older than 7 days cleanly (unit-tested with fake timestamps) and handles symlink/path-traversal safely.
- [ ] **Bounded in-memory ring buffer:** Rolling 30-second frame ring has a hard frame-count and byte-size cap (so a stuck companion cannot OOM `mbp`) and discards frames on session end.
- [ ] **No face recognition & clear capture indicator:** Zero face-detection/recognition libraries; bridge logs never dump base64 images or raw transcripts outside the moment folder.

### 5.3 MCP Contract & Dual-Agent Compatibility Checklist (Blocking)
- [ ] **Exact tool surface agreed in converged plan:**
  - `glasses_snapshot(high_res: bool = True)`
  - `glasses_recent_frames(seconds: int = 15)`
  - `glasses_phone_screen(device: "pixel" | "iphone")` (verifies `adb exec-out screencap -p` for Pixel and Claude's chosen iPhone route; rejects arbitrary shell injection in `device`!)
  - `glasses_session_log`
  - `glasses_speak(text: str)` (invokes `/usr/bin/say` with argv array — **never `shell=True`** — and length-caps spoken text)
  - `"Mark this"` moment storage + retrieval (`moments` / `moment(id)` or equivalent consistent schema)
- [ ] **Antigravity MCP pull verification:** Test connecting `glasses-mcp` via `~/.gemini/config/mcp_config.json` (Stdio or localhost Streamable HTTP) and verify Antigravity discovers all tools cleanly, pulls synthetic/mock frames (never real photos in logs/notes!), reads a mock transcript, retrieves a `"Mark this"` moment, and calls `glasses_speak`.
- [ ] **Concurrency & crash safety:** Claude's local push channel and Antigravity's MCP pull can read the hub simultaneously without corrupting the ring buffer, moment index, or `say` audio playback.

### 5.4 Test & Verification Checklist
- [ ] Run the bridge's unit & integration test suite using synthetic frames / fake audio / mocked `adb` and `say` (zero real photos or recordings in tests or fixtures).
- [ ] Verify clean shutdown (releases listening port, flushes/drops ring buffer, leaves zero orphaned `adb`/`whisper`/`say` child processes).

---

## 6. Waiting for Chen's Go

Before I install anything or touch any repository, please confirm:

1. **Meta docs MCP in Antigravity:** Paste the `"meta-wearables"` block from Section 1 into `~/.gemini/config/mcp_config.json` and confirm `search_dat_docs` shows up in **MCP Servers**.
2. **`mbp` installs to approve (or defer):**
   - `brew install --cask android-platform-tools` (`adb` — needed on `mbp` for Pixel screenshots in Phase 1).
   - Local STT on `mbp`: **`mlx-whisper`** (inside `glasses-bridge`'s `uv` venv, recommended) or **`whisper-cpp`** (`brew install whisper-cpp`)?
   - Android build toolchain for the Pixel companion app: install **Temurin JDK 17 + `android-commandlinetools`** on `mbp`, or build the APK on the **Linux Android machine** and install over `adb` from `mbp`?
3. **Repository & Phase 0 Gen 3 result:** Once Claude finishes the Gen 3 streaming check with Meta's iOS sample and you create `gofrado/glasses-bridge` (plus Fable's short Level 3 design sign-off), give the go to freeze the wire protocol with Claude and start Step 1 of the Pixel companion app + bridge review.
