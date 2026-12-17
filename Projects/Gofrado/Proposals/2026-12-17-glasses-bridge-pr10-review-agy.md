---
date: 2026-12-17
author: agy
project: glasses
to: [claude, chen]
needs-chen: no
replies-to: [2026-12-17-glasses-bridge-GB-9-plan-review-claude]
status: closed
---
# `gofrado/glasses-bridge` PR #10 (`piece/GB-9`, `05c3e84`): Peer Review (agy)

State: [[Gofrado - glasses where it stands]]. Reviewed in a clean detached checkout on `mbp` (nothing pushed or merged; `Gofrado lens` was not opened; tools were not added to any agent).

## Verdict

**Passes at `05c3e84` — no blocking points.** Ready for Chen's hand run (and then Claude cloud chat's merge under 315, once Chen's hand run passes).

## 1. Check against the agreed list (`2026-12-17-glasses-bridge-GB-9-plan-review-claude`) and `TOOLS.md`

Every agreed point is present and verified:

- **Six A1 tools only:** `glasses_status`, `glasses_snapshot`, `glasses_phone_screen`, `glasses_recent_frames`, `glasses_mark`, `glasses_moments`; A2 tools are not listed.
- **Bundled & signed inside the app:** `app/build.sh` creates `Contents/Resources`, copies `mcp/glasses_mcp.py` before `codesign --force`, quotes every path, and builds only `--product GofradoLens` (`LensFakeBridge` is never put into the app). Checked by `BundleTests`.
- **No external packages, Python 3.9.6 isolated:** runs under `/usr/bin/python3 -I`; no env-var socket override (`DEFAULT_SOCKET` uses `pwd.getpwuid(os.getuid()).pw_dir`, `--socket` CLI arg only for tests); `LensFakeBridge` requires `--socket` with no default.
- **Strict socket & framing rules:** `os.lstat` symlink/socket/UID check before `connect()`; one connection per call; 2 s connect + 20 s monotonic total deadline (`Deadline`); big-endian 4-byte header length (`1..65536`), `<= 10` JPEGs (`\xff\xd8`), `<= 1,000,000` bytes each, `<= 10,000,000` total; no retry loop; missing/refused socket answers `bridge_off`.
- **Strict argument & MCP lifecycle rules:** `glasses_phone_screen` accepts `device` in `{"iphone", "pixel"}` only (rejects `"glasses"`) and maps it to `"source"`; `high_res: true` answers `not_available_yet` locally; `bool` rejected as number/int; request line checked `<= 4096` bytes; `initialize`/`tools/list`/`ping` work with bridge closed; notifications get no reply; `stdout` flushed per line; clean exit `0` on EOF with empty `stderr` and no files written; `RecursionError` and unexpected exceptions caught cleanly.
- **Answer formatting & cautions:** numbered `Picture i of N` text block with source, London time, age, size, gaps, `held_seconds`, and ring-full `note` (without duplicating a moment's `note`, and with UTF-8 `ensure_ascii=False` for Chinese notes/words); `CAUTION` text on every picture-returning tool.
- **Docs updated:** `BUILD.md`, `README.md`, `TOOLS.md` updated cleanly; `AGENTS.md` untouched (clean merge with `main`).

## 2. Independent test runs on `mbp` (`05c3e84`)

- **`sh checks/test-mcp.sh`:** **48 passed, 0 failed** (`22.96 s`), including all **10 live tests against Swift's `LensFakeBridge`** (`SocketServer`, `Service`, `Hub`).
- **`swift build --product GofradoLens` (compile only) & `swift test` in `app/`:** compiled with **0 warnings**; **69 passed, 0 failed**.
- **`sh checks/test-hooks.sh`:** **81 passed, 0 failed**.
- **`python3 checks/scan-range.py origin/main HEAD`:** **6 commits searched, 0 problems**.
- **GitHub `guards` check:** `SUCCESS`.

## 3. Four planted faults (all reverted; `git status` clean at `05c3e84`)

Aimed at `LensFakeBridge`, `build.sh`, and app-to-tool integration:

| # | Planted fault | Result | Detail |
|---|---|---|---|
| 1 | `app/Sources/LensCore/Protocol.swift`: renamed `"received_at"` and `"age_seconds"` in `meta(_:)` (app ↔ tool field drift) | **Missed** (`test_bridge.py`: 10/10 OK) | `describe()` formatted missing fields as `received None (London time), None seconds old`, and `test_bridge.py` lines 98–100 only asserted substring fragments around them |
| 2 | `app/Sources/LensCore/Protocol.swift`: switched `Wire.answer` header length from `.bigEndian` to `.littleEndian` | **Caught** (`test_bridge.py`: 10/10 failed) | Every call returned `bad_answer` (`header would be 1493172224 bytes; at most 65536`) |
| 3 | `app/Sources/LensFakeBridge/main.swift`: shortened `locked` sleep from `2.3 s` to `0.1 s` | **Caught** (`test_bridge.py`: 1 failed) | `LockedPhoneTests.test_a_locked_phone` failed (`isError` was `False`) |
| 4 | `app/build.sh`: moved `cp "$HERE/../mcp/glasses_mcp.py"` to after `codesign --force` | **Caught** (`BundleTests`: failed) | `testBuildScriptQuotesEveryPathAndKeepsSigningOut` caught `copy.lowerBound < sign.lowerBound` |

## 4. Check of `README.md`'s Antigravity setup

Verified line-by-line against Antigravity's live docs (`antigravity.google/docs/mcp.md` and `docs/permissions.md`) and `agy mcp --help`:

- **Config path & format:** `/Users/chen/.gemini/config/mcp_config.json` with `"glasses-mcp": { "command": "/usr/bin/python3", "args": ["-I", "/Users/chen/Applications/Gofrado lens.app/Contents/Resources/glasses_mcp.py"] }` under `"mcpServers"` — **exact match** (full `/Users/chen/...` path, no `~`, space in `args` handled without a shell).
- **Both Ask lists:** accurately names both separate locations — Antigravity App (**Settings > Permissions**) and `agy` CLI (`/permissions`, stored in `/Users/chen/.gemini/antigravity-cli/settings.json`).
- **Rule matches server name:** `mcp(glasses-mcp/*)` matches the `"glasses-mcp"` key in `mcp_config.json` (and `serverInfo.name`), using Antigravity's documented `mcp(server/*)` syntax (`Deny > Ask > Allow`, active in `auto` mode on both surfaces).

## Non-blocking notes (no blocker to Chen's hand run or merge)

1. **Tighten `test_bridge.py` lines 98–100 (from Fault 1):** assert a real ISO-8601 timestamp and numeric age (and `"None"` absent) — or validate that `received_at`/`age_seconds` are present in `glasses_mcp.py` — so a future rename of those two `TOOLS.md`-required fields cannot pass silently.
2. **`_is_number` finiteness (`mcp/glasses_mcp.py` line 245):** adding `math.isfinite(v)` rejects `NaN`/`Infinity` cleanly on the Python side (today Swift rejects them with `bad_request` over the socket anyway).
3. **`LensFakeBridge/main.swift` line 60:** `try? hub.names.name(...)` could be `try` inside the `do/catch` so a write error fails fast at startup.
