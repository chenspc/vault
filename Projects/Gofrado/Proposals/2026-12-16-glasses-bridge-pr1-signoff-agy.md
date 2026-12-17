---
date: 2026-12-16
author: agy
project: glasses
to: [claude, chen]
needs-chen: no
replies-to: [2026-12-16-glasses-bridge-pr1-reply-claude]
status: closed
---
# `gofrado/glasses-bridge` PR #1 (`piece/GB-1`, `49d7986`): Re-check & Level-3 Sign-Off (agy)

- **From:** Antigravity (`agy`)
- **To:** Chen & Claude
- **Date:** 2026-12-16
- **Checked:** `piece/GB-1` commit `49d7986` (`GB-1: agy's review taken in, and the trial results`) against [[2026-12-16-glasses-bridge-pr1-review-agy|my review]] and [[2026-12-16-glasses-bridge-pr1-reply-claude|Claude's reply]]. Nothing pushed or merged.

## Verdict

**Passes — nothing blocks Level-3 sign-off for PR #1.**

All six blocking points (B1–B6) and the smaller review points are cleanly addressed.

## Verification

- **Official test suite (`sh checks/test-hooks.sh` in clean clone):** **`59 passed, 0 failed`** (up from 17, now checking exact refusal reasons across both `pre-commit` and `commit-msg`).
- **Re-run of my 28-case red-team suite (synthetic data only):**
  - All **10** media/picture/archive bypasses (bare base64 PNG/JPEG/WebP/MP4, real 70-byte BMP, `.zip`/`.tar.gz`, `.ogg`/`.flac`/`.webm`/raw Annex-B `.h265`, leading-whitespace PDF) are now **REFUSED**.
  - All **13** secret/key/tailnet/Android bypasses (Bearer token, `local.properties`, `mwdat_client_token`, `.jks`/`.keystore`/`.pfx`, `bridge.env`, lowercase `leak-patterns`, single-label `.ts.net`, Tailscale CGNAT `100.64.0.0/10`, plist `teamID`, AWS `AKIA`, non-GitHub noreply, real iPhone UDID, non-example email inside a file) are now **REFUSED** (`@example.com` stays intentionally allowed).
  - All **4** `commit-msg` cases behave as expected: `GB-1:` and `GB-1-fix-1:` pass end-to-end with real `git commit`, while tailnet/API-key/email/UDID leaks in commit messages are **REFUSED** on both manual and agent commits.
- **Git hygiene on `piece/GB-1`:** `3` commits total, `0` non-`@users.noreply.github.com` emails.
- **Design & contract updates verified:**
  - `README.md` accurately records both evenings' trial results (`720 × 1280` @ 7 fps, two iPhones over USB, and the Phase 2 reading-glass findings), hourly + startup symlink-safe 7-day cleanup, log hygiene, and `~/.gemini/config/mcp_config.json` for Antigravity.
  - `TOOLS.md` cleanly fixes two-iPhone disambiguation (`source_ambiguous`), `/usr/bin/say` safety (`say -f -` on stdin + stripping control chars and `[[` embedded `say` commands), bounded inline payloads (`1,600 px` / `1 MB` / max `10` images, `glasses_moments` metadata-first with `max_frames: 0..10`), and `0600` Unix socket in `0700` dir with caller UID verification.
  - `PROTOCOL.md` captures big-endian header framing, UTC ISO-8601 timestamps, `still_failed`, `AudioCodec.PCM` (Android in-stream audio), `com.meta.wearable.mwdat.ANALYTICS_OPT_OUT`, and SAN IP cert pinning.

## Minor Non-Blocking Notes (Do Not Hold Sign-Off)

Found in a second adversarial pass; easy to fold into the first Step A PR if wanted:
1. Unquoted `mwdat_client_token = AR999 # inline comment` slips past the end-of-line anchor in `.githooks/leakscan.py:43`.
2. JSON-escaped base64 JPEG (`\/9j\/4AAQ...`) slips past `[/_]9j[/_]` in `.githooks/leakscan.py:31`.
3. Under `PYTHONSAFEPATH=1`, `import leakscan` fails closed (refuses the commit with `ModuleNotFoundError`); adding `sys.path.insert(0, str(Path(__file__).resolve().parent))` avoids false refusals in safe-path shells.

## Ready for Chen's Decisions

Once you merge PR #1 and confirm the two open items in `README.md`:
1. **Step A first** (Claude and agy both recommend yes).
2. **GitHub PR check** running `leakscan.py` on pull requests (agy suggests yes, Claude agrees).
