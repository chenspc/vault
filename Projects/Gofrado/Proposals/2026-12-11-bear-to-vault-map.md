---
date: 2026-12-11
author: antigravity
status: ready-for-review
tags:
  - gofrado/proposals
  - vault-cutover
  - p-01
---

# Bear → Obsidian Vault Cutover Inventory & Monday Lead Dry-Run (`agy/vault-cutover`)

Compiled under P-01 Wave 2 on 11 December 2026. Since `2026-12-11 03:00` GMT, all 150 migrated Gofrado project notes in Bear carry `#migrated/obsidian` and are **frozen**; `~/vault/Projects/Gofrado/` on branch `main` (`chenspc/vault`) is the sole editable source of truth. Leads **never** read from or write to `chore/vault-triage` (unreviewed headless timer output from `titania`).

---

## 1. Inventory of Bear References in `team/lead/*.md`

| Source File & Lines (at `pre-agy-2026-12-11`) | Bear Identifier / Call / Title | Cutover Target on `~/vault` (`main`) | Status on `~/vault` `main` |
| :--- | :--- | :--- | :--- |
| `lead/start.md:42, 99`<br>`lead/android-start.md:16` | UUID `8BEB6A5A-61D3-4C26-8307-32F14AA360A1`<br>`"Gofrado: waiting for you"` (`search_in_note`, `edit_note`) | `~/vault/Projects/Gofrado/Gofrado - waiting for you.md` | **EXISTS** (rewritten in `start.md` & `android-start.md`) |
| `lead/start.md:43, 101`<br>`lead/android-start.md:16` | UUID `06686626-2F92-4217-825D-1FA2DE047F38`<br>The hub (`"Gofrado: all the notes"`) | `~/vault/Projects/Gofrado/Gofrado - all the notes.md` | **EXISTS** (rewritten in `start.md` & `android-start.md`) |
| `lead/start.md:74, 100`<br>`lead/android-start.md:30` | UUID `997FE2EA-C678-481A-B5A2-864C88C3AB47`<br>`"Gofrado: questions for you (30 November 2026)"` | `~/vault/Projects/Gofrado/Gofrado - questions for you 30 November 2026.md` | **EXISTS** (rewritten in `start.md` & `android-start.md`) |
| `lead/start.md:100`<br>`lead/chens-rules.md:98` | UUID `33BCCCCD-9C1A-424F-AE69-1A489D685ADA`<br>`"Gofrado: questions for you, November 2026 (archive)"` | `~/vault/Projects/Gofrado/Gofrado - questions for you November 2026 archive.md` | **EXISTS** (rewritten in `start.md`) |
| `lead/start.md:100`<br>`lead/chens-rules.md:98, 110` | UUID `55CF20ED-60A7-4C1B-8ED8-5C8CF85B9CC6`<br>`"Gofrado: standing decisions, by question number"` | `~/vault/Projects/Gofrado/Gofrado - standing decisions by question number.md` | **EXISTS** (rewritten in `start.md`) |
| `lead/start.md:100`<br>`lead/chens-rules.md:90` | UUID `5EFB2642-FEBB-4C60-8BFA-85353048F364`<br>`"Gofrado: a second seat for the machines, why, and your steps (7 December 2026)"` | `~/vault/Projects/Gofrado/Gofrado - a second seat for the machines why and your steps 7 December 2026.md` | **EXISTS** (rewritten in `start.md`) |
| `lead/start.md:102` | UUID `3ECA8A49-712D-4FAF-9A3A-7D8852D01229`<br>`"Gofrado: release 0.58.0, your steps (7 December 2026)"` | `~/vault/Projects/Gofrado/Gofrado - release 0.58.0 your steps 7 December 2026.md` | **EXISTS** (rewritten in `start.md`) |
| `lead/start.md:102` | UUID `B411DF9E-18A8-4EBB-BA47-74D0296C39D9`<br>`"Gofrado: release 0.57.0, your steps (7 December 2026)"` | `~/vault/Projects/Gofrado/Gofrado - release 0.57.0 your steps 7 December 2026.md` | **EXISTS** (rewritten in `start.md`) |
| `lead/start.md:102` | UUID `05D4268F-C72B-4015-B4E0-AA910A7ADB29`<br>`"Gofrado: release 0.54.0, your steps (6 December 2026)"` (dictionary trial) | `~/vault/Projects/Gofrado/Gofrado - release 0.54.0 your steps 6 December 2026.md` | **EXISTS** (rewritten in `start.md`; `0.59.0` & service `0.54.0` added) |
| `lead/start.md:102` | By title: Release `0.56.0` & `"what I would change, tab by tab"` | `~/vault/Projects/Gofrado/Gofrado - release 0.56.0 your steps 7 December 2026.md`<br>`~/vault/Projects/Gofrado/Gofrado - what I would change tab by tab week of 7 December 2026.md` | **EXISTS** (rewritten in `start.md`) |
| `lead/start.md:103` | UUID `2CA1CCB5-7F1A-4F00-8A33-77F272D15A4F`<br>`"Gofrado: the Linux machine for the Android work, your steps (7 December 2026)"` | `~/vault/Projects/Gofrado/Gofrado - the Linux machine for the Android work your steps 7 December 2026.md` | **EXISTS** (rewritten in `start.md`) |
| `lead/start.md:104` | UUID `66CC4E13-FAB5-4DE4-AEA6-57DDD94EC5C8`<br>`"Gofrado: an entry in a file, the export read back, and the Dropbox folder, a design (7 December 2026)"` | `~/vault/Projects/Gofrado/Gofrado - an entry in a file the export read back and the Dropbox folder a design 7 December 2026.md` | **EXISTS** (rewritten in `start.md`) |
| `lead/start.md:104` | UUID `A3D63B8E-D5DD-42C9-8701-5371353E12A9`<br>`"Gofrado: how we keep notes, what it costs and what I would change (7 December 2026)"` | `~/vault/Projects/Gofrado/Gofrado - how we keep notes what it costs and what I would change 7 December 2026.md` | **EXISTS** (rewritten in `start.md`) |
| `lead/start.md:105`<br>`lead/chens-rules.md:3` | UUID `993F0A1A-4C5D-4DB8-B0F7-A119CED33219`<br>Old handover (`"Gofrado: the lead's handover"`) | `~/vault/Projects/Gofrado/Gofrado - the leads handover.md` | **EXISTS** (rewritten in `start.md`) |
| `lead/start.md:70`<br>`lead/android-start.md:35` | By title: `"Gofrado: the command centre's sources, for the leads to keep (9 December 2026)"` | `~/vault/Projects/Gofrado/Gofrado - the command centres sources for the leads to keep 9 December 2026.md` | **EXISTS** (rewritten in `start.md` & `android-start.md`) |
| `lead/chens-rules.md:77` | By title: `"Gofrado: what app and service hold that your rule forbids for other AI products"` | `~/vault/Projects/Gofrado/Gofrado - what app and service hold that your rule forbids for other AI products 7 December 2026.md` | **EXISTS** (`chens-rules.md` left untouched as historical rules record) |
| `lead/start.md:22, 34, 52, 57, 72, 74`<br>`lead/google-start.md:3, 37` | Bear MCP workflow (`create_note`, `edit_note`, `append_to_note`, `search_in_note`, helper Bear hash-check exception, Google-team `"never Bear"`) | Rewritten to target Markdown notes in `~/vault/Projects/Gofrado/` on vault `main` (never `chore/vault-triage`; Bear `#migrated/obsidian` notes frozen) | **UPDATED** across `start.md`, `android-start.md`, `google-start.md` |
| `lead/start.md:106`<br>`lead/chens-rules.md:50` | `"Gofrado Duo key"` (`"Never open the note 'Gofrado Duo key'"`) | **EXCLUDED FROM VAULT (Secrets Boundary)** — remains unopened in Bear; must never be exported or recreated in `~/vault` | **GUARD PRESERVED** (`start.md:106`) |
| `lead/chens-rules.md:13, 18` | `duo-service` product integration with Chen's daily notes / hubs in Bear (and test stand-ins) | **PRODUCT RUNTIME (Not Gofrado project docs)** — `duo-service` daily-note/capture routes remain untouched | **NO CHANGE NEEDED** |

---

## 2. Inventory of Bear References in `command-centre/` (`build.py` & `index.html`)

| File & Lines | Bear Mechanism / Identifier | Vault Equivalent (`--source vault`) | Wave 2 Status |
| :--- | :--- | :--- | :--- |
| `build.py:35, 69, 960-999` | `cfg["bear_db"]` (`.../9K33E3U3T4.net.shinyfrog.bear/.../database.sqlite`), `bear_standin`, and `bear-reader` (`bear-notes.json` via Full Disk Access) querying `ZTITLE LIKE 'Gofrado%'` | `cfg["vault_dir"]` (`~/vault/Projects/Gofrado/*.md`): reads `.md` notes, strips optional YAML frontmatter, extracts `# <H1>` as `title` (matching Bear's `ZTITLE` verbatim) and `mtime`/`birthtime` as `mod`/`created` | **IMPLEMENTED** behind `--source vault` (default remains `bear`; `bear-reader` untouched) |
| `build.py:949-951, 1093-1098` | `WAITING_TITLE = "Gofrado: waiting for you"`<br>`FEATURE_NOTES["ios"] = "Gofrado: the features and where each stands"`<br>`FEATURE_NOTES["android"] = "Gofrado for Android: the features and where each stands"` | Matched identically via first-line `# H1` in:<br>- `Gofrado - waiting for you.md`<br>- `Gofrado - the features and where each stands 6 December 2026.md`<br>- `Gofrado for Android - the features and where each stands 9 December 2026.md` | **VERIFIED MATCH** (150 `Projects/Gofrado/*.md` notes scanned) |
| `build.py:1085-1092, 1108-1122` | Release note regex `r"Gofrado: release (\d+\.\d+\.\d+)( of the service)?, your steps"` matched against `title` | Matched identically via first-line `# H1` across all 37 `Gofrado - release *.md` files in `~/vault/Projects/Gofrado/` | **VERIFIED MATCH** (`37/37` release notes matched) |
| `build.py:953-958, 1050-1062` | `bear_link_text()` (`[[target|alias]] -> alias`) and `parse_feature_note()` (`\|` table pipe handling) | Works seamlessly on Obsidian wikilinks (`[[File Stem|Original Title]]` and `[[File Stem\|Alias]]` in tables) | **COMPATIBLE AS-IS** |
| `build.py:1083`<br>`index.html:252` | `url = "bear://x-callback-url/open-note?id=" + r["id"]`<br>`index.html:252`: `safeUrl` allows only `https://` and `bear://` | Under `--source vault`, `build.py` emits `obsidian://open?vault=vault&file=Projects/Gofrado/<encoded>`. **Follow-up note for Wave 3 / cutover:** `index.html:252` `safeUrl` currently maps `obsidian://` URLs to `"#"` until `\|\|u.startsWith("obsidian://")` is added to `index.html` | **FLAGGED FOR CUTOVER** (`index.html` intentionally untouched in Wave 2) |

---

## 3. Monday Lead-Start Dry-Run Against `~/vault` `main` & `team`

Automated path verification across rewritten `team/lead/{start,android-start,google-start}.md`:

1. **Residual Bear UUIDs or Bear MCP calls (`search_in_note`, `edit_note`, `append_to_note`, `create_note`) in `start.md`, `android-start.md`, `google-start.md`:** **`0` remaining.**
2. **Existing Gofrado project notes in `~/vault/Projects/Gofrado/` on vault `main`:** **`18 / 18` verified `EXISTS`** (zero broken note paths).
3. **Referenced files in `team` (`plans/2026-12-09/lead-state-run-24.md`, `the-rest-of-the-week.md`, `plans/google/{log,state,requests}.md`, `plans/leftovers.md`, `lead/chens-rules.md`, `tools/{digest,state,forms}.sh`):** **`15 / 15` verified `EXISTS`** (plus `android/lead/{orders,questions,state}.md` all `EXISTS` in `android`).
4. **Expected future / historical missing paths documented for Monday's lead:**
   - `~/vault/Projects/Gofrado/Proposals/2026-12-13-weekend-handover.md` — **Not yet created** (scheduled Sunday 13 December deliverable under P-01 §4; guarded by *"if present on vault `main`"* in `lead/start.md:5`).
   - `team/lead/handover-week-50.md` — Mentioned as a tentative item in `team/plans/2026-12-09/the-rest-of-the-week.md:14`, never written before Run 24 closed early at `14:07` (superseded by `lead-state-run-24.md`'s *"The close of run 24"* block and P-01's `2026-12-13-weekend-handover.md`).
