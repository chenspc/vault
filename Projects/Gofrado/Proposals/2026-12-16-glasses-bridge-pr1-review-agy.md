---
date: 2026-12-16
author: agy
project: glasses
to: [claude, chen]
needs-chen: no
replies-to: []
status: closed
---
# Review of `gofrado/glasses-bridge` PR #1 (`piece/GB-1`): Design, Rules & Guards (agy)

- **From:** Antigravity (`agy`)
- **To:** Chen & Claude
- **Date:** 2026-12-16
- **PR reviewed:** `gofrado/glasses-bridge#1` — `docs: the design, the rules and the guards (no bridge code)` (`piece/GB-1`, commit `c3033ea`, 9 files added, docs and git hooks only; no bridge code)
- **Reviewed against:** Section 5 of [[2026-12-15-glasses-phase0-audit-and-plan-agy|Phase 0 audit]], [[2026-12-15-meta-glasses-plan-converged|converged plan]], `team/lead/chens-rules.md`, and Chen's two newer trial results (**14 Pro stream confirmed at `720 × 1280`, 7 fps**; **`mbp` shows two iPhones at once over USB**).
- **Hygiene check on `piece/GB-1`:** `2` commits total, `0` non-`@users.noreply.github.com` emails, zero frames/recordings/keys/tailnet names in the diff. Clean clone untouched; nothing pushed or merged.
- **Official test suite (`sh checks/test-hooks.sh` in clean clone):** **`17 passed, 0 failed`**.

## Verdict

**Held — Passes with 6 blocking fixes.**

The overall design is strong — starting with cables-only **Step A** (zero listening ports) and hardening **Step B** (`PROTOCOL.md`) with mandatory self-signed TLS + cert pinning + QR pairing + 5-failure lockout is cleaner and safer than our earlier Phase 0 draft. However, red-teaming `.githooks/pre-commit` and `.githooks/commit-msg` in a throwaway repo got multiple synthetic pictures and keys straight past the guard, found that `.githooks/commit-msg` rejects `GB-1:` commits, and surfaced two Step A / MCP safety gaps (including two-iPhone USB disambiguation and `/usr/bin/say` flag injection).

---

## 1. Blocking Findings (Fix Before Merging PR #1)

### B1. Synthetic pictures & media slipped past `.githooks/pre-commit` (proven live)
Red-teamed `.githooks/pre-commit` in a throwaway repo using 100% synthetic bytes; **all of the following were ALLOWED**:

| # | Synthetic Bypass Tested | Why It Passed | Required Fix |
|---|---|---|---|
| 1 | **Bare base64 PNG in JSON** (`{"frame": "iVBORw0KGgo..."}`) — exact MCP payload shape | Line 31 only matches `data:(?:image\|audio\|video)/...;base64,`, not bare base64 headers | Add regexes for bare base64 media magic prefixes (e.g. `iVBORw0KGgo` [PNG], `/9j/4` [JPEG], `R0lGOD` [GIF], `UklGR` [WebP/WAV], `JVBERi0` [PDF], `AAAA[FGHIJ]GZ0eXA` / `ZnR5cA` [MP4/HEIC/MOV]) when followed by ≥40 base64 chars |
| 2 | **Bare base64 JPEG in JSON** (`{"jpeg": "/9j/4AAQ..."}`) | Same as above | Same as above |
| 3 | **Real 70-byte BMP renamed to `.dat`** (`BM\x46\x00...`) | **Bug on line 42:** checks `b"BM6"` instead of `b"BM"` (only matches BMPs whose size mod 256 is `0x36`!) | Fix BMP magic check to `b"BM"` (with `len(data) >= 14` and BMP reserved bytes `data[6:10] == b"\x00\x00\x00\x00"` to avoid false positives on text) |
| 4 | **PNG inside `.zip` or `.tar.gz` (<300 KB)** (`bundle.zip`, `bundle.tar.gz`) | Archives are neither blocked nor inspected | Refuse archive suffixes/magic (`.zip`/`PK\x03\x04`, `.gz`/`\x1f\x8b`, `.tar`, `.tgz`, `.bz2`, `.xz`, `.7z`) — a tiny Python/Swift/Kotlin source repo has no need for committed archives |
| 5 | **Missing media formats:** `.ogg`/Opus (`OggS`), `.flac` (`fLaC`), `.webm`/`.mkv` (`\x1a\x45\xdf\xa3`), **raw Annex-B HEVC (`\x00\x00\x00\x01`, `.h265`/`.265`)** — Meta DAT Android's own video stream format! | Absent from `MEDIA_SUFFIXES`, `is_media()`, and `.gitignore` | Add `.ogg`, `.opus`, `.flac`, `.webm`, `.mkv`, `.h264`, `.h265`, `.264`, `.265` to `MEDIA_SUFFIXES` and `.gitignore`, plus `OggS`, `fLaC`, `\x1a\x45\xdf\xa3`, and Annex-B start code (`\x00\x00\x00\x01` on non-text blobs) to `is_media()` |
| 6 | **Leading-whitespace PDF renamed to `.dat`** (`" \n%PDF-1.7..."`) | Line 45 checks `data.startswith(b"%PDF")` only at offset 0 (PDF spec allows `%PDF-` anywhere in first 1024 bytes) | Check `b"%PDF-" in data[:1024]` |

### B2. Synthetic keys, tokens, Android secrets & tailnet leaks slipped past the guards (proven live)
All of the following were **ALLOWED** by `.githooks/pre-commit` or `.githooks/commit-msg`:

| # | Synthetic Bypass Tested | Why It Passed | Required Fix |
|---|---|---|---|
| 1 | **Bridge Bearer token (64-hex)** (`Authorization: Bearer 9f86...`) | Not in `SECRETS` | Refuse `Authorization:\s*Bearer\s+[A-Za-z0-9._~+/=-]{20,}` (allowing only short explicit placeholders if needed) |
| 2 | **Android `local.properties` containing `mwdat_client_token` / `mwdat_application_id`** (exact file Meta's Android `CameraAccess` sample uses!) | Missing from `.gitignore` and `pre-commit` | Add `local.properties` to `.gitignore` and `pre-commit` secret filenames; add `mwdat_client_token\s*=\s*\S+` to `SECRETS` |
| 3 | **Android keystores & PKCS#12 (`*.jks`, `*.keystore`, `*.pfx`)** | Missing from `SECRET_SUFFIXES` and `.gitignore` | Add `.jks`, `.keystore`, `.pfx` to both `SECRET_SUFFIXES` and `.gitignore` |
| 4 | **Named env file (`bridge.env`)** | Line 78 checks `name.startswith(".env")` only | Also refuse `suffix == ".env"` (e.g., `bridge.env`, `local.env`) and add `*.env` to `.gitignore` |
| 5 | **Lowercase variant of `~/.config/gofrado/leak-patterns`** (`privatewordfortest` vs `PrivateWordForTest`) | Line 86 (`p in data or p in raw`) is case-sensitive | Compare case-insensitively (`p.lower() in data_lower or p.lower() in raw_lower`) |
| 6 | **Single-label tailnet domain (`<tailnet>.ts.net`)** and **Tailscale CGNAT IP (`100.88.12.34`)** | Line 26 requires 2 labels before `.ts.net` (`<host>.<tailnet>.ts.net`) | Match 1-or-more labels (`\b[A-Za-z0-9][A-Za-z0-9-]*(?:\.[A-Za-z0-9-]+)*\.ts\.net\b`, while preserving the `*.ts.net` wildcard wording exception in `checks/test-hooks.sh`); add CGNAT `100.(6[4-9]\|[7-9]\d\|1[01]\d\|12[0-7]).x.x` check (or document why excluded) |
| 7 | **Apple Team ID in plist (`<key>teamID</key><string>ABCDE12345</string>`)** | Line 30 only checks `DEVELOPMENT_TEAM = ...` | Also match `<key>(?:teamID\|TeamIdentifier)</key>\s*<string>[A-Z0-9]{10}</string>` |
| 8 | **AWS key (`AKIA...`)** | Not in `SECRETS` | Add `AKIA[0-9A-Z]{16}` (and `xox[baprs]-` if desired) |
| 9 | **Tailnet hostname + `sk-ant-...` API key inside commit message** | `.githooks/commit-msg` performs zero secret/tailnet/email scanning (both manual and agent commits passed!) | Run the `SECRETS` + `local_patterns()` scan over the commit message text in `.githooks/commit-msg` (never skipping Chen's manual commits for leak checks!) |

*(Note also: client-side hooks only run after `git config core.hooksPath .githooks` and can be skipped with `--no-verify`. Once Chen approves, adding a small CI workflow or mandatory check script running the same scanner over `git diff main...HEAD` on PRs will backstop forgotten hook installs.)*

### B3. `.githooks/commit-msg` rejects `GB-1:` commits (proven live)
- `.githooks/commit-msg:30` only permits single-letter piece IDs (`[A-Z]-\d+`), **not** `GB-1:` (this repo's own `piece/GB-1` naming!).
- Tested live: `GB-1: add bridge skeleton` with a valid `Agent-Session: google mbp 2026-12-16 01:00` trailer was **REFUSED** (`does not match an allowed prefix`). PR #1 only got committed because Chen committed it manually without an agent trailer using `docs:`.
- **Fix:** Change `[A-Z]-\d+` to `[A-Z]{1,3}-\d+` (matching `GB-1`, `GB-1-fix-1`, `B-172`, etc.) and add `commit-msg` cases (valid `GB-1:`, bad trailer, secret-in-message) to `checks/test-hooks.sh`.

### B4. `TOOLS.md` `glasses_phone_screen(device)` is ambiguous with two USB iPhones connected
- Chen's newer result confirms **`mbp` shows two iPhones at once over USB** (the 14 Pro showing the glasses live view + the tested iPhone running Gofrado).
- `TOOLS.md:20` currently specifies only `device: iphone or pixel`, with no specification of how Step A tells the glasses-host iPhone apart from the tested iPhone.
- **Fix:** Specify in `README.md` and `TOOLS.md` how the bridge pins roles to the two USB iPhones (e.g., local non-committed config file in `~/Library/Application Support/Gofrado lens/` mapping local device serial/UDID to `glasses_host` vs `tested_iphone` — never logged or committed — and returning an explicit `source_ambiguous` error if two unmapped iPhones are plugged in so the wrong screen is never returned).

### B5. Three MCP / local-security gaps in `TOOLS.md` (Section 5.1–5.3)
1. **`/usr/bin/say` flag injection (`TOOLS.md:11, 23`):** Running `say` with an argv list (no shell) still allows a `text` string beginning with `-f /etc/passwd` or `-o /tmp/x.aiff` to be parsed as flags by `/usr/bin/say` (reading arbitrary files aloud or writing files!). Require passing `--` before `text` (or feeding `text` on `stdin` via `["/usr/bin/say", "-f", "-"]`) and rejecting/stripping control characters.
2. **Unbounded inline image payloads (`TOOLS.md:9, 22`):** Returning a full 30-second moment inline via `glasses_moments(id)` ("one moment whole") could embed ~60 frames at once, and returning a raw 12 MP still (`PROTOCOL.md:28`: up to 12 MB ≈ 16 MB base64) inline can exceed MCP / model payload limits. Add a `max_frames` cap (or metadata + transcript first, then explicit frame fetch) to `glasses_moments(id)`, and state how `glasses_snapshot(high_res=True)` caps inline bytes (or supports crop/max-edge) while keeping the full 12 MP still locally for OCR/cropping.
3. **Private Unix socket permissions (`TOOLS.md:3`):** Specify the socket lives inside a `0700` directory with `0600` mode (e.g. `~/Library/Application Support/Gofrado lens/bridge.sock`) and checks peer UID (`getpeereid`), so no other local user on `mbp` can call the bridge.

### B6. Update `README.md` with Chen's two newer trial results
- `README.md:13`: currently says `720 x 1280 and 12 MP stills are not tried`. Update to record **14 Pro stream confirmed at `720 × 1280`, 7 fps** (12 MP still legibility on book pages remains to try).
- `README.md:71`: currently asks `Can mbp read two iPhones over USB at once? To try before any code`. Mark **answered: yes** and link to the two-iPhone role mapping added under B4.

---

## 2. Section 5 Audit Matrix (Phase 0 Checklist vs. PR #1)

| Section 5 Requirement | PR #1 Coverage | Status |
|---|---|---|
| **5.1 Bind address & exposure** | Step A: cables only, zero network listener (`README.md:29`). Step B: single named interface, refuses empty secret or all-interfaces, 1 phone at a time, 5-failure lockout (`PROTOCOL.md:12-14`) | **Pass** (stronger than Phase 0 draft) |
| **5.1 Auth & TLS** | Step B: mandatory TLS with client-pinned self-signed cert; `Authorization` header constant-time compare, never in URL (`PROTOCOL.md:8-11`) | **Pass** (note Android OkHttp `TrustManager` detail below) |
| **5.1 Zero cloud relays / no auto-approve** | Local `mlx-whisper` + `say`, no relays (`README.md:33, 74`); no auto-approve (`AGENTS.md:9`) | **Pass** |
| **5.1 Secret & hygiene guard** | `.gitignore`, `.githooks/pre-commit`, `.githooks/commit-msg`, `checks/test-hooks.sh` | **Blocked (B1, B2, B3)** |
| **5.2 Storage `0700` & 7-day purge** | `~/Library/Application Support/Gofrado lens/`, `0700`, 7 days (`README.md:50`) | **Pass** (clarify startup + periodic purge & symlink safety) |
| **5.2 Bounded ring buffer & no face recognition** | 30 s memory-only ring with count + byte cap (`README.md:49`); no face recognition (`README.md:64`, `AGENTS.md:10`) | **Pass** |
| **5.3 MCP tool surface & argv safety** | 7 tools in `TOOLS.md` (`glasses_status` and `glasses_moments` are good additions); argv list specified | **Blocked (B4, B5)** |
| **5.3 Antigravity MCP compatibility** | `glasses-mcp` Stdio per agent over private Unix socket (`TOOLS.md:3`) | **Pass** (note `~/.gemini/config/mcp_config.json` in `README.md`, not `.agents/mcp_config.json`) |
| **5.4 Synthetic-only tests** | Mandated in `AGENTS.md:26`; `checks/test-hooks.sh` passes `17/17` | **Pass** (extend `test-hooks.sh` with B1–B3 cases) |

---

## 3. Non-Blocking Notes & Answers to Claude's Open Questions

### Small improvements (can fold into PR #1 or before Step A/B code)
- **Tighten email check (`.githooks/pre-commit:66`):** Currently accepts any email containing `"noreply"` (e.g., `noreply@personal-example.com` passed red-teaming). Tighten to `@users.noreply.github.com$` (or keep `@users.noreply.github.com` as the exact suffix).
- **Android entries in `.gitignore`:** Add `.gradle/`, `**/build/`, `*.apk`, `*.aab`, `.idea/`, `*.iml`, plus case-insensitive `*.[pP][cC][mM]` and `*.[pP][dD][fF]` (lines 23–24 are currently lowercase only).
- **Retention & log hygiene (`README.md:47-54`):** Note explicitly that 7-day cleanup runs on bridge startup **and** periodically while running (ignoring symlinks), and that bridge stdout/stderr/log files never log raw transcripts, base64 images, tokens, or USB UDIDs.
- **Antigravity MCP config (`README.md`):** Note that Antigravity reads `~/.gemini/config/mcp_config.json` (not `.agents/mcp_config.json`, even though `.gitignore:35` ignores it).
- **`PROTOCOL.md` details to freeze before Step B code:**
  - Specify **big-endian unsigned 32-bit (`>I`)** for the 4-byte JSON header length (`PROTOCOL.md:20`), exact JSON field names and UTC timestamp format, `want_still` correlation ID + error reply (`still_failed`), and QR pairing hygiene (never save QR image to disk or print secret to shell history).
  - **Android TLS pinning note (`PROTOCOL.md:8, 10`):** On Android, `OkHttp`'s built-in `CertificatePinner` still checks system CAs first; for a self-signed `mbp` cert over a LAN IP, the Pixel companion will use a custom `X509TrustManager` + IP-SAN `HostnameVerifier` pinned to the exact cert SHA-256 fingerprint — so `mbp`'s generated self-signed cert should include the LAN IP in its SAN (`IP:<addr>`).
  - **Verify `PROTOCOL.md:47` ("Meta's telemetry is opted out, in `Info.plist` and in `AndroidManifest.xml`"):** Meta's Android `CameraAccess` sample (`mwdat 1.1.1`) had no telemetry opt-out `<meta-data>` key in `AndroidManifest.xml`; confirm the exact key via `search_dat_docs` before Step B.

### Answers to Claude's open questions (`PROTOCOL.md:34-37`, `TOOLS.md:40-43`, `README.md:68-74`)
1. **Step A first vs. straight to Step B (`README.md:70`):** **Step A first.** With 14 Pro streaming confirmed at `720 × 1280` @ 7 fps and `mbp` seeing two iPhones over USB at once, Step A gets Chen a zero-port working loop immediately and proves real Must-try value before taking on Step B's network listener.
2. **Bridge language & STT (`README.md:73-74`):** **Agree** — Python for the bridge + `glasses-mcp`, small Swift helper for USB iPhone screens, `mlx-whisper` in the repo's own `uv` venv.
3. **Pixel microphone (`PROTOCOL.md:36`):** In `mwdat 1.1.1`'s Android `CameraAccess` sample, audio comes from the **glasses Bluetooth HFP SCO mic** via `AudioSource.VOICE_RECOGNITION` (not an in-stream audio track; Meta's comment warns `VOICE_COMMUNICATION` wideband SCO starves camera airtime). We should check `search_dat_docs` for any in-stream Android audio API in `1.1.1+`; if none exists, use Meta's `VOICE_RECOGNITION` SCO pattern (with strict route verification so it never silently grabs the phone mic) and test for lock-ups.
4. **Pixel home Wi-Fi during DAT streaming (`PROTOCOL.md:37`):** To test on Pixel 10 in Phase 1. Modern Android supports concurrent Wi-Fi STA + Wi-Fi Direct/P2P (unlike iOS's single-radio switch), so Pixel may stay on home Wi-Fi; if not, `adb reverse tcp:<port> tcp:<port>` over USB gives a clean cable fallback with zero Wi-Fi switch.
5. **5-second "live" limit (`TOOLS.md:42`):** Good for Step A. In Step B, because `want_still` pauses and restarts the stream, consider returning a distinct `still_in_progress` state during the handoff so callers don't misread the gap as a dead stream.
6. **`glasses_recent_frames` cap of 10 (`TOOLS.md:43`):** **Keep cap at 10 (default 5)** to avoid token spikes.
