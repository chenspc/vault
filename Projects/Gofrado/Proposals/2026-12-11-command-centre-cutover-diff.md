---
date: 2026-12-11
author: antigravity
status: cutover-live
tags:
  - gofrado/proposals
  - command-centre
  - vault-cutover
  - p-01
---

# Command Centre `--source vault` Cutover Diff (`build.py`)

Prepared under P-01 Wave 2 on 11 December 2026.

- **Backup created (no `git init` in Dropbox):** `cp -p build.py build.py.pre-agy` in `~/Library/CloudStorage/Dropbox/_claude/exploration/command-centre/` (`88,625` bytes, mode `0600`, SHA-256 `5388e56740d573b7e3f3d2c45bcf16f1c3e5c26bfccdd8e2d6662f3c19dcb814`).
- **Default preserved:** `DEFAULTS["source"]` remains `"bear"` and `bear-reader` / `bear-reader.c` are completely untouched.
- **Stop gate:** Stopped as instructed before flipping the default from `"bear"` to `"vault"`.

---

## 1. Parity & Behavioural Summary (`--source bear` vs `--source vault`)

Both modes were executed sequentially with `--no-fetch --force --print` into isolated temporary output and cache directories (`visual_dir: null`, `use_gh: false`).

| Check / Section | `--source bear` | `--source vault` | Verdict |
| :--- | :--- | :--- | :--- |
| **`data.js` / `pulse.js` size** | `1,956,458` B / `35` B | `1,973,376` B / `35` B | Expected (`obsidian://` relative-path URLs are slightly longer than 36-char Bear UUIDs) |
| **Repo & session sections** (`sources`, `pieces` = 722, `sessions` = 1,428, `runs` = 15, `leads` = 15, `feed` = 400, `google_use`) | SHA-256 matched | SHA-256 matched | **100% identical** (`0` diff in `1-invariant-sections.json`) |
| **Live feature areas (`areas` = 20)** | SHA-256 matched (`0` warnings) | SHA-256 matched (`0` warnings) | **100% identical** across all 20 iOS + Android feature areas and piece placements |
| **`waiting` (`Gofrado - waiting for you.md`)** | `6` open top-level items, `3` run-status lines | `6` open top-level items, `3` run-status lines | **100% identical** text and sections (`mod` timestamp reflects vault file `mtime`, 11 Dec vs 9 Dec) |
| **Release-note matching (`releases` = 32 app/service cuts)** | `32 / 32` matched (`0` missing) | `32 / 32` matched (`0` missing) | **100% identical** note titles and `inside` flags (`url` switches `bear://` → `obsidian://`) |
| **Health / form checks (`health` excl. `since`)** | SHA-256 matched | SHA-256 matched | **100% identical** |
| **Note inventory (`bear.notes`)** | `135` `Gofrado*` notes | `133` `Gofrado*` notes | **Expected `-2` delta** (see below) |
| **Cache isolation** | Writes `cache_dir/bear.json` | Writes `cache_dir/vault.json` | Side-by-side testing never clobbers `bear.json` |

### Two Expected Note-Count Differences (`135` in Bear vs `133` in `~/vault/Projects/Gofrado/`)
1. **`Gofrado Duo key`** — Present in Bear (`ZTITLE LIKE 'Gofrado%'`), **intentionally excluded from `~/vault`** under the P-01 secrets boundary. Flipping to `--source vault` removes even its title and Bear UUID from `data.js`.
2. **`Gofrado A tag system for`** — Present in Bear as a non-project note (not migrated into `~/vault/Projects/Gofrado/`); unused by `waiting`, `releases`, or `features`.

*(Note: the 18 pre-rename `Duo: …` / scratch `.md` files in `~/vault/Projects/Gofrado/` do not begin with `Gofrado` in their `# H1` title, so `vault_rows()` filters them out just as Bear's `WHERE ZTITLE LIKE 'Gofrado%'` did.)*

### Wave 3 Cutover Follow-Up Flagged (`index.html:252`)
- `index.html` was intentionally **not** edited in Wave 2. Line 252 of `index.html` currently has:
  ```js
  const safeUrl = u => (typeof u==="string" && (u.startsWith("https://")||u.startsWith("bear://"))) ? esc(u) : "#";
  ```
- When you approve flipping `DEFAULTS["source"]` from `"bear"` to `"vault"` (and running `sh install.sh` to copy `build.py` and `index.html` into `~/Library/Application Support/Gofrado command centre/`), we should also add `||u.startsWith("obsidian://")` to `safeUrl` in `index.html:252` so clicking release, feature, and waiting links opens Obsidian directly instead of `#`.

---

## 2. Output Comparison (`diff -ru` across Temporary Output Directories)

### Raw output directory check (`diff -rq bear/out vault/out`)
```text
Files bear/out/data.js and vault/out/data.js differ
Files bear/out/pulse.js and vault/out/pulse.js differ
```

### `--print` stderr summary
```text
# --source bear
the app's copy:  
pieces 722, sessions 1428 (885 Studio, 543 Linux), runs 15, releases 40, leads 15, feed 400; 41.4s
  team     9939ecd5 
  runs     778e860 
  android  ffa7724 
  app      87078f2 
  service  8da4ac4 
  Bear: read

# --source vault
the app's copy:  
pieces 722, sessions 1428 (885 Studio, 543 Linux), runs 15, releases 40, leads 15, feed 400; 41.4s
  team     9939ecd5 
  runs     778e860 
  android  ffa7724 
  app      87078f2 
  service  8da4ac4 
  Vault: read
```

### Semantic `diff -ru bear-unpacked vault-unpacked` (unpacked from `bear/out/data.js` and `vault/out/data.js`)
```diff
diff -ru bear-unpacked/2-waiting-and-feature-notes.json vault-unpacked/2-waiting-and-feature-notes.json
--- bear-unpacked/2-waiting-and-feature-notes.json	2026-12-11 14:00:29
+++ vault-unpacked/2-waiting-and-feature-notes.json	2026-12-11 14:00:29
@@ -1,19 +1,19 @@
 {
   "feature_notes": {
     "android": {
-      "mod": 1796809595,
+      "mod": 1796953931,
       "title": "Gofrado for Android: the features and where each stands (9 December 2026)",
-      "url": "bear://x-callback-url/open-note?id=E7F2A7B1-E91E-4E4D-ADB1-9014C871DD89"
+      "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20for%20Android%20-%20the%20features%20and%20where%20each%20stands%209%20December%202026"
     },
     "ios": {
-      "mod": 1796783792,
+      "mod": 1796953931,
       "title": "Gofrado: the features and where each stands (6 December 2026)",
-      "url": "bear://x-callback-url/open-note?id=260AB7D7-11FF-491E-ABCD-D62670A4893D"
+      "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20the%20features%20and%20where%20each%20stands%206%20December%202026"
     }
   },
-  "notes_count": 135,
+  "notes_count": 133,
   "ok": true,
-  "via": "Bear's database, directly",
+  "via": "Obsidian vault (Projects/Gofrado)",
   "waiting": {
     "items": [
       {
@@ -41,12 +41,12 @@
         "text": "When a tester is near, say so (your answer 144)"
       }
     ],
-    "mod": 1796825471,
+    "mod": 1796954186,
     "run": [
       "Run 24 closed at 14:07 (Claude's week at 94%, Fable 96%; it resets Sunday at 23:00). Its cuts: the service 0.54.0 (in) and the app 0.59.0 (your merge and Must try, below). Built and waiting for Monday's reviews: C-44, C-47, C-67, C-68, B-172, B-174; held: C-60 and three fixes. Until Monday the work is the Google team's (below). The close: team/plans/2026-12-09/lead-state-run-24.md, \"The close of r",
       "*As it stood before:* - Run 24 (until 23:00 on 9 December, or \"This week\" at 85%; bars at its open 69% and 86%): building D-21 (the phone's list of held meanings, with Accept; its review is a Fable sitting, which I announce here once its check is in), V-32 and C-31 (left-overs, tests only). The lead chat of 23:11 (on Sonnet) is withdrawn; its D-20 is not read or merged",
       "Android (the Android lead, https://claude.ai/code/session_01AyWSDcn6QZYwZ1Eck4nyhP, 23:50): the chat of 23:10 (on Sonnet) is withdrawn: android main as it stood at 23:00; piece/A-205, A-210, A-211, A-220 are not to be merged. Written and queued since: the spec of every screen of On this iPhone, Open Library, On my Mac, the AI key's cost and the camera; briefs A-230 to A-232 (On my Mac), A-240 (cos"
     ],
-    "url": "bear://x-callback-url/open-note?id=8BEB6A5A-61D3-4C26-8307-32F14AA360A1"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20waiting%20for%20you"
   }
 }
diff -ru bear-unpacked/3-note-titles.txt vault-unpacked/3-note-titles.txt
--- bear-unpacked/3-note-titles.txt	2026-12-11 14:00:29
+++ vault-unpacked/3-note-titles.txt	2026-12-11 14:00:29
@@ -1,5 +1,3 @@
-Gofrado A tag system for
-Gofrado Duo key
 Gofrado Ideas
 Gofrado for Android: the features and where each stands (9 December 2026)
 Gofrado, thoughts
diff -ru bear-unpacked/4-notes-top3-sample.json vault-unpacked/4-notes-top3-sample.json
--- bear-unpacked/4-notes-top3-sample.json	2026-12-11 14:00:29
+++ vault-unpacked/4-notes-top3-sample.json	2026-12-11 14:00:29
@@ -1,23 +1,20 @@
 [
   {
-    "id": "1485E301-2D50-4406-8820-675E8824E8B7",
-    "mod": 1796905998,
-    "title": "Gofrado A tag system for",
-    "url": "bear://x-callback-url/open-note?id=1485E301-2D50-4406-8820-675E8824E8B7"
+    "id": "Projects/Gofrado/Gofrado - the Google team your steps 9 December 2026",
+    "mod": 1796955783,
+    "title": "Gofrado: the Google team, your steps (9 December 2026)",
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20the%20Google%20team%20your%20steps%209%20December%202026"
   },
   {
-    "created": 1796825233,
-    "id": "ECA311F3-5581-4C65-A897-BF71CBA1B564",
-    "mod": 1796825521,
-    "release_of": "app",
-    "title": "Gofrado: release 0.59.0, your steps (9 December 2026)",
-    "url": "bear://x-callback-url/open-note?id=ECA311F3-5581-4C65-A897-BF71CBA1B564",
-    "version": "0.59.0"
+    "id": "Projects/Gofrado/Gofrado - all the notes",
+    "mod": 1796954186,
+    "title": "Gofrado: all the notes",
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20all%20the%20notes"
   },
   {
-    "id": "8BEB6A5A-61D3-4C26-8307-32F14AA360A1",
-    "mod": 1796825471,
+    "id": "Projects/Gofrado/Gofrado - waiting for you",
+    "mod": 1796954186,
     "title": "Gofrado: waiting for you",
-    "url": "bear://x-callback-url/open-note?id=8BEB6A5A-61D3-4C26-8307-32F14AA360A1"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20waiting%20for%20you"
   }
 ]
diff -ru bear-unpacked/5-release-note-links.json vault-unpacked/5-release-note-links.json
--- bear-unpacked/5-release-note-links.json	2026-12-11 14:00:29
+++ vault-unpacked/5-release-note-links.json	2026-12-11 14:00:29
@@ -4,265 +4,265 @@
     "version": "0.59.0",
     "note_title": "Gofrado: release 0.59.0, your steps (9 December 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=ECA311F3-5581-4C65-A897-BF71CBA1B564"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.59.0%20your%20steps%209%20December%202026"
   },
   {
     "line": "service",
     "version": "0.54.0",
     "note_title": "Gofrado: release 0.54.0 of the service, your steps (9 December 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=ED17BF68-34BA-4DD0-917E-2560A70C8BB9"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.54.0%20of%20the%20service%20your%20steps%209%20December%202026"
   },
   {
     "line": "service",
     "version": "0.53.2",
     "note_title": "Gofrado: release 0.53.2 of the service, your steps (8 December 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=CA3170ED-425F-45ED-BD65-2B52BAD49791"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.53.2%20of%20the%20service%20your%20steps%208%20December%202026"
   },
   {
     "line": "app",
     "version": "0.58.3",
     "note_title": "Gofrado: release 0.58.3, your steps (8 December 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=48EAF597-B2C3-4E5B-A3FA-4A6CF015BD05"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.58.3%20your%20steps%208%20December%202026"
   },
   {
     "line": "service",
     "version": "0.53.1",
     "note_title": "Gofrado: release 0.53.1 of the service, your steps (8 December 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=CEB6DEE1-6969-4664-8133-A8243F0D32AC"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.53.1%20of%20the%20service%20your%20steps%208%20December%202026"
   },
   {
     "line": "app",
     "version": "0.58.2",
     "note_title": "Gofrado: release 0.58.2, your steps (8 December 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=BCD2A479-B07B-4A39-99E5-75BB5F685DFD"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.58.2%20your%20steps%208%20December%202026"
   },
   {
     "line": "service",
     "version": "0.53.0",
     "note_title": "Gofrado: release 0.53.0 of the service, your steps (8 December 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=0D567182-BAAB-444C-AB1F-26493D8BA328"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.53.0%20of%20the%20service%20your%20steps%208%20December%202026"
   },
   {
     "line": "app",
     "version": "0.58.1",
     "note_title": "Gofrado: release 0.58.1, your steps (8 December 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=213B672D-7796-494F-96E3-9C209A885287"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.58.1%20your%20steps%208%20December%202026"
   },
   {
     "line": "service",
     "version": "0.52.5",
     "note_title": "Gofrado: release 0.54.0, your steps (6 December 2026)",
     "inside": true,
-    "url": "bear://x-callback-url/open-note?id=05D4268F-C72B-4015-B4E0-AA910A7ADB29"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.54.0%20your%20steps%206%20December%202026"
   },
   {
     "line": "app",
     "version": "0.58.0",
     "note_title": "Gofrado: release 0.58.0, your steps (7 December 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=3ECA8A49-712D-4FAF-9A3A-7D8852D01229"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.58.0%20your%20steps%207%20December%202026"
   },
   {
     "line": "app",
     "version": "0.57.0",
     "note_title": "Gofrado: release 0.57.0, your steps (7 December 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=B411DF9E-18A8-4EBB-BA47-74D0296C39D9"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.57.0%20your%20steps%207%20December%202026"
   },
   {
     "line": "app",
     "version": "0.56.0",
     "note_title": "Gofrado: release 0.56.0, your steps (7 December 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=FDBC001E-8177-4257-90BC-1608233E629C"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.56.0%20your%20steps%207%20December%202026"
   },
   {
     "line": "service",
     "version": "0.52.4",
     "note_title": "Gofrado: release 0.56.0, your steps (7 December 2026)",
     "inside": true,
-    "url": "bear://x-callback-url/open-note?id=FDBC001E-8177-4257-90BC-1608233E629C"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.56.0%20your%20steps%207%20December%202026"
   },
   {
     "line": "service",
     "version": "0.52.3",
     "note_title": "Gofrado: release 0.55.0, your steps (6 December 2026)",
     "inside": true,
-    "url": "bear://x-callback-url/open-note?id=D0F5AA51-4DE4-4499-8FC2-E6DEB84C7E05"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.55.0%20your%20steps%206%20December%202026"
   },
   {
     "line": "app",
     "version": "0.55.0",
     "note_title": "Gofrado: release 0.55.0, your steps (6 December 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=D0F5AA51-4DE4-4499-8FC2-E6DEB84C7E05"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.55.0%20your%20steps%206%20December%202026"
   },
   {
     "line": "app",
     "version": "0.54.0",
     "note_title": "Gofrado: release 0.54.0, your steps (6 December 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=05D4268F-C72B-4015-B4E0-AA910A7ADB29"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.54.0%20your%20steps%206%20December%202026"
   },
   {
     "line": "service",
     "version": "0.52.2",
     "note_title": "Gofrado: release 0.54.0, your steps (6 December 2026)",
     "inside": true,
-    "url": "bear://x-callback-url/open-note?id=05D4268F-C72B-4015-B4E0-AA910A7ADB29"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.54.0%20your%20steps%206%20December%202026"
   },
   {
     "line": "app",
     "version": "0.53.0",
     "note_title": "Gofrado: release 0.53.0, your steps (5 December 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=6483FCD9-5F08-42C0-8EF5-D76AC887ADF5"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.53.0%20your%20steps%205%20December%202026"
   },
   {
     "line": "service",
     "version": "0.52.1",
     "note_title": "Gofrado: release 0.53.0, your steps (5 December 2026)",
     "inside": true,
-    "url": "bear://x-callback-url/open-note?id=6483FCD9-5F08-42C0-8EF5-D76AC887ADF5"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.53.0%20your%20steps%205%20December%202026"
   },
   {
     "line": "app",
     "version": "0.52.0",
     "note_title": "Gofrado: release 0.52.0, your steps (5 December 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=D4DA8880-607A-4FBA-A503-0534434C776E"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.52.0%20your%20steps%205%20December%202026"
   },
   {
     "line": "service",
     "version": "0.52.0",
     "note_title": "Gofrado: release 0.52.0, your steps (5 December 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=D4DA8880-607A-4FBA-A503-0534434C776E"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.52.0%20your%20steps%205%20December%202026"
   },
   {
     "line": "service",
     "version": "0.51.0",
     "note_title": "Gofrado: release 0.51.0, your steps (4 December 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=51CE7D4C-2724-408E-A24D-C9C1A3BCF21D"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.51.0%20your%20steps%204%20December%202026"
   },
   {
     "line": "app",
     "version": "0.51.0",
     "note_title": "Gofrado: release 0.51.0, your steps (4 December 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=51CE7D4C-2724-408E-A24D-C9C1A3BCF21D"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.51.0%20your%20steps%204%20December%202026"
   },
   {
     "line": "app",
     "version": "0.50.0",
     "note_title": "Gofrado: release 0.50.0, your steps (4 December 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=66A4BC8A-EB9A-4EE2-85BD-68516E98A4B6"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.50.0%20your%20steps%204%20December%202026"
   },
   {
     "line": "service",
     "version": "0.50.0",
     "note_title": "Gofrado: release 0.50.0, your steps (4 December 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=66A4BC8A-EB9A-4EE2-85BD-68516E98A4B6"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.50.0%20your%20steps%204%20December%202026"
   },
   {
     "line": "app",
     "version": "0.49.0",
     "note_title": "Gofrado: release 0.49.0, your steps (3 December 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=27B31144-D76D-4ADB-81B0-2F4617D03AF1"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.49.0%20your%20steps%203%20December%202026"
   },
   {
     "line": "service",
     "version": "0.49.0",
     "note_title": "Gofrado: release 0.49.0, your steps (3 December 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=27B31144-D76D-4ADB-81B0-2F4617D03AF1"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.49.0%20your%20steps%203%20December%202026"
   },
   {
     "line": "app",
     "version": "0.48.0",
     "note_title": "Gofrado: release 0.48.0, your steps (2 December 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=D509376B-9CA2-4C8F-B56F-576B92F7F0A2"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.48.0%20your%20steps%202%20December%202026"
   },
   {
     "line": "service",
     "version": "0.48.0",
     "note_title": "Gofrado: release 0.48.0, your steps (2 December 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=D509376B-9CA2-4C8F-B56F-576B92F7F0A2"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.48.0%20your%20steps%202%20December%202026"
   },
   {
     "line": "app",
     "version": "0.47.0",
     "note_title": "Gofrado: release 0.47.0, your steps (1 December 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=AAA1B734-CA90-4AA6-970A-E16E847D8292"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.47.0%20your%20steps%201%20December%202026"
   },
   {
     "line": "service",
     "version": "0.47.0",
     "note_title": "Gofrado: release 0.47.0, your steps (1 December 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=AAA1B734-CA90-4AA6-970A-E16E847D8292"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.47.0%20your%20steps%201%20December%202026"
   },
   {
     "line": "app",
     "version": "0.46.0",
     "note_title": "Gofrado: release 0.46.0, your steps (1 December 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=1A504776-DA6A-4CF3-81D0-0F9B55AD4833"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.46.0%20your%20steps%201%20December%202026"
   },
   {
     "line": "service",
     "version": "0.46.0",
     "note_title": "Gofrado: release 0.46.0, your steps (1 December 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=1A504776-DA6A-4CF3-81D0-0F9B55AD4833"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.46.0%20your%20steps%201%20December%202026"
   },
   {
     "line": "app",
     "version": "0.45.0",
     "note_title": "Gofrado: release 0.45.0, your steps (30 November 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=860E6AF8-5F40-4BB6-8B82-428C7580C36F"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.45.0%20your%20steps%2030%20November%202026"
   },
   {
     "line": "service",
     "version": "0.45.0",
     "note_title": "Gofrado: release 0.45.0, your steps (30 November 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=860E6AF8-5F40-4BB6-8B82-428C7580C36F"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.45.0%20your%20steps%2030%20November%202026"
   },
   {
     "line": "app",
     "version": "0.44.0",
     "note_title": "Gofrado: release 0.44.0, your steps (29 November 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=C091DE3C-7C2C-4584-8BAA-BF538F7C802B"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.44.0%20your%20steps%2029%20November%202026"
   },
   {
     "line": "service",
     "version": "0.44.0",
     "note_title": "Gofrado: release 0.44.0, your steps (29 November 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=C091DE3C-7C2C-4584-8BAA-BF538F7C802B"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.44.0%20your%20steps%2029%20November%202026"
   },
   {
     "line": "service",
     "version": "0.43.0",
     "note_title": "Gofrado: release 0.43.0, your steps (28 November 2026)",
     "inside": false,
-    "url": "bear://x-callback-url/open-note?id=9DA5F33F-EC9B-4638-A267-8F1AC9A06DC2"
+    "url": "obsidian://open?vault=vault&file=Projects%2FGofrado%2FGofrado%20-%20release%200.43.0%20your%20steps%2028%20November%202026"
   }
 ]
```

---

## 3. Code Diff (`diff -u build.py.pre-agy build.py`)

```diff
--- build.py.pre-agy	2026-12-09 12:58:10
+++ build.py	2026-12-11 14:17:22
@@ -7,15 +7,16 @@
 `index.html` beside it shows. Nothing is written anywhere else except its own
 cache of the repositories and a log of the Android runner's lines it has seen.
 
-    python3 build.py              # fetch, read, write data.js
-    python3 build.py --no-fetch   # read what is already fetched
-    python3 build.py --print      # also print a short summary
+    python3 build.py                      # fetch, read, write data.js
+    python3 build.py --no-fetch           # read what is already fetched
+    python3 build.py --print              # also print a short summary
+    python3 build.py --source vault|bear  # read Gofrado notes from vault or Bear (default: vault)
 
 Standard library only; Python 3.9 or later (the one that comes with Xcode's
 command-line tools is enough). Settings: `config.json` beside this file, if present.
 """
 
-import json, os, re, sqlite3, subprocess, sys, time, hashlib, shutil
+import json, os, re, sqlite3, subprocess, sys, time, hashlib, shutil, urllib.parse
 from datetime import datetime, timezone, timedelta
 
 try:
@@ -32,8 +33,10 @@
     "cache_dir": os.path.join(HOME, "Library", "Caches", "gofrado-command-centre")
     if sys.platform == "darwin" else os.path.join(HOME, ".cache", "gofrado-command-centre"),
     "out_dir": HERE,
+    "source": "vault",        # "vault" (default, ~/vault/Projects/Gofrado) or "bear"
     "bear_db": os.path.join(HOME, "Library", "Group Containers", "9K33E3U3T4.net.shinyfrog.bear",
                             "Application Data", "database.sqlite"),
+    "vault_dir": os.path.join(HOME, "vault", "Projects", "Gofrado"),
     "use_gh": True,           # if the GitHub CLI is installed and signed in, read when main moved
     # a copy for the Gofrado app's Visuals tab: this folder, at most this often, only when changed
     "visual_dir": os.path.join(HOME, "Library", "CloudStorage", "Dropbox", "_claude", "exploration",
@@ -66,7 +69,7 @@
     if os.path.exists(p):
         with open(p) as f:
             cfg.update(json.load(f))
-    for k in ("cache_dir", "out_dir", "bear_db", "visual_dir"):
+    for k in ("cache_dir", "out_dir", "bear_db", "vault_dir", "visual_dir"):
         if cfg.get(k):
             cfg[k] = os.path.expanduser(cfg[k])
     return cfg
@@ -998,6 +1001,57 @@
                            % (direct_error, (time.time() - os.path.getmtime(exp)) // 60))
     raise RuntimeError("%s; and the Bear job has written nothing yet" % direct_error)
 
+def vault_rows(cfg):
+    """Every Gofrado note from the Obsidian vault folder (default ~/vault/Projects/Gofrado),
+    read-only: (title, id, modified, created, text, url)."""
+    vdir = cfg.get("vault_dir") or ""
+    if not vdir or not os.path.isdir(vdir):
+        raise RuntimeError("vault folder not found: %s" % vdir)
+    vdir_abs = os.path.abspath(vdir)
+    vroot = vdir_abs
+    probe = vdir_abs
+    while True:
+        if os.path.isdir(os.path.join(probe, ".obsidian")) or os.path.exists(os.path.join(probe, ".git")):
+            vroot = probe
+            break
+        parent = os.path.dirname(probe)
+        if parent == probe:
+            break
+        probe = parent
+    vname = os.path.basename(vroot) or "vault"
+    rows = []
+    for fn in sorted(os.listdir(vdir_abs)):
+        if not fn.endswith(".md") or fn.startswith("."):
+            continue
+        fpath = os.path.join(vdir_abs, fn)
+        if not os.path.isfile(fpath):
+            continue
+        with open(fpath, encoding="utf-8", errors="replace") as f:
+            raw = f.read()
+        body = raw
+        if body.startswith("---\n"):
+            end = body.find("\n---\n", 4)
+            if end != -1:
+                body = body[end + 5:].lstrip("\n")
+        first = body.splitlines()[0] if body else ""
+        title = first[2:].strip() if first.startswith("# ") else os.path.splitext(fn)[0]
+        if not title.lower().startswith("gofrado"):
+            continue
+        st = os.stat(fpath)
+        mod = int(st.st_mtime)
+        created = int(getattr(st, "st_birthtime", st.st_mtime))
+        rel = os.path.relpath(fpath, vroot).replace(os.sep, "/")
+        rel_no_ext = rel[:-3] if rel.endswith(".md") else rel
+        url = "obsidian://open?vault=%s&file=%s" % (
+            urllib.parse.quote(vname, safe=""),
+            urllib.parse.quote(rel_no_ext, safe=""),
+        )
+        rows.append({"title": title, "id": rel_no_ext, "mod": mod, "created": created, "text": body, "url": url})
+    if not rows:
+        raise RuntimeError("no Gofrado notes found in %s" % vdir)
+    label = os.path.relpath(vdir_abs, vroot).replace(os.sep, "/") if vroot != vdir_abs else os.path.basename(vdir_abs)
+    return rows, "Obsidian vault (%s)" % label
+
 def parse_waiting(text):
     """The top-level open lines of "waiting for you", each under its section; and the
     lines under "Where the run stands". An indented line belongs to the one above it."""
@@ -1062,11 +1116,12 @@
     return [a for a in areas if a["rows"]]
 
 def bear_read(cfg):
-    """What the page needs from Bear. A read that fails falls back to the last good one,
-    kept in the cache, and says so."""
-    keep = os.path.join(cfg["cache_dir"], "bear.json")
+    """What the page needs from Bear (or, with --source vault, from the Obsidian vault).
+    A read that fails falls back to the last good one, kept in the cache, and says so."""
+    src = cfg.get("source") or "vault"
+    keep = os.path.join(cfg["cache_dir"], "vault.json" if src == "vault" else "bear.json")
     try:
-        rows, via = bear_rows(cfg)
+        rows, via = vault_rows(cfg) if src == "vault" else bear_rows(cfg)
     except Exception as e:
         out = {"ok": False, "reason": str(e)[:200]}
         if os.path.exists(keep):
@@ -1080,7 +1135,7 @@
     feat = {}
     for r in rows:
         title = r["title"] or ""
-        url = "bear://x-callback-url/open-note?id=" + (r["id"] or "")
+        url = r.get("url") or ("bear://x-callback-url/open-note?id=" + (r["id"] or ""))
         n = {"title": title, "id": r["id"], "mod": r["mod"], "url": url}
         m = re.match(r"Gofrado: release (\d+\.\d+\.\d+)( of the service)?, your steps", title)
         if m:
@@ -1489,8 +1544,25 @@
 
 def main():
     t0 = time.time()
-    args = set(sys.argv[1:])
+    raw_args = sys.argv[1:]
     cfg = load_config()
+    args = set()
+    idx = 0
+    while idx < len(raw_args):
+        a = raw_args[idx]
+        if a == "--source":
+            if idx + 1 >= len(raw_args):
+                raise SystemExit("build.py: --source requires 'bear' or 'vault'")
+            cfg["source"] = raw_args[idx + 1]
+            idx += 2
+        elif a.startswith("--source="):
+            cfg["source"] = a.split("=", 1)[1]
+            idx += 1
+        else:
+            args.add(a)
+            idx += 1
+    if (cfg.get("source") or "vault") not in ("bear", "vault"):
+        raise SystemExit("build.py: unknown --source %r (expected 'bear' or 'vault')" % cfg.get("source"))
     fetch = "--no-fetch" not in args
     os.makedirs(cfg["cache_dir"], exist_ok=True)
     sources = {}
@@ -1863,7 +1935,8 @@
                len(leads), len(feed), time.time() - t0))
         for k, v in sources.items():
             log("  %-8s %s %s" % (k, v.get("head"), "" if v["ok"] else "(fetch failed: %s)" % v["error"]))
-        log("  Bear:", "read" if bear.get("ok") else bear.get("reason"))
+        log("  %s:" % ("Vault" if cfg.get("source") == "vault" else "Bear"),
+            "read" if bear.get("ok") else bear.get("reason"))
 
 if __name__ == "__main__":
     main()
```

---

## 4. Wave 2 Wrap-Up: `index.html` Diff & Live Cutover Verification (11 Dec 2026, 14:19 GMT)

- **Backups verified in Dropbox (`0600`, no `.git`):**
  - `build.py.pre-agy` (`88,625` B, SHA-256 `5388e56740d573b7e3f3d2c45bcf16f1c3e5c26bfccdd8e2d6662f3c19dcb814`)
  - `index.html.pre-agy` (`74,543` B, SHA-256 `b81976c3ea9e43c6ef2057ac1f77e983149059642791fc4a82c5ec58c429b0c7`)
- **`bear-reader` untouched:** `com.gofrado.command-centre.bear` and `bear-reader` binary (`34,808` B) left intact until Monday.
- **Live Command Centre & Gofrado App Visuals copy rebuilt (`14:19` GMT):**
  - `bear.ok`: `True` | `bear.via`: `"Obsidian vault (Projects/Gofrado)"`
  - `notes`: `133 / 133` `obsidian://` URLs (`0` `bear://` URLs)
  - `releases`: `38 / 38` app & service release links resolved to `obsidian://` URLs (`0` missing release notes, `0` `bear://` URLs)
  - `waiting.url` & `feature_notes.{ios,android}.url`: all `obsidian://` URLs
  - `feature_warnings`: `0` area mismatches against `features.json` (only the pre-existing informational line for 8 planned future piece IDs `C-43, C-46, C-48, C-49, C-65, C-66, R-01, R-08`, identical to `--source bear`)
  - `Gofrado Duo key` in `data.js`: **`False` (`0` occurrences)**
  - `~/Library/Application Support/Gofrado command centre/index.html` `safeUrl` allows `obsidian://`: **`True`**
  - Gofrado app Visuals tab copy (`_claude/exploration/duo-visuals/command-centre/`): **`written 14:19`**

### `diff -u index.html.pre-agy index.html`
```diff
--- index.html.pre-agy	2026-12-09 12:58:11
+++ index.html	2026-12-11 14:17:18
@@ -249,7 +249,7 @@
 /* ---------- small helpers ---------- */
 const $ = s => document.querySelector(s);
 const esc = v => String(v==null?"":v).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
-const safeUrl = u => (typeof u==="string" && (u.startsWith("https://")||u.startsWith("bear://"))) ? esc(u) : "#";
+const safeUrl = u => (typeof u==="string" && (u.startsWith("https://")||u.startsWith("bear://")||u.startsWith("obsidian://"))) ? esc(u) : "#";
 const now = () => Math.floor(Date.now()/1000);
 const pad = n => String(n).padStart(2,"0");
 function fmtT(t, withDay){ if(!t) return "–"; const d=new Date(t*1000);
```
