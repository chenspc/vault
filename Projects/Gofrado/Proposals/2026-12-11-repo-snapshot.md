---
date: 2026-12-11
author: antigravity
generated_by: Proposals/scripts/gofrado_snapshot.py
status: snapshot
tags:
  - gofrado/proposals
  - snapshot
  - p-01
---

# Gofrado Five-Repo Read-Only Snapshot (2026-12-11)

Generated strictly read-only at `2026-12-11 23:41 UTC` from `/Users/chen/Code/gofrado-transition` and `/Users/chen/vault` under [[2026-12-11-P01-peer-charter|P-01 Peer Charter]].

## 1. Baseline & Main-Branch Health

| Repo | Live Version / State | Local `HEAD` (`tag^{}`) | Tag Object SHA | Local Baseline? | `origin/main` | Working Tree | Latest `origin/main` Commit (UTC) | Unmerged Branches | Untidied Merged |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | ---: | ---: |
| **`android`** | `0.2.0` | `083762d` | `8bc4408` | yes | `426b412` (moved from `083762d`) | clean | `2026-12-11 22:31` — Merge pull request #267 from gofrado/lead/2026-12-11 | 58 | 198 |
| **`app`** | `0.59.0 (5900)` | `87078f2` | `d0d4adc` | yes | `87078f2` (untouched) | clean | `2026-12-09 13:34` — V-35: the app is 0.59.0 (5900) | 25 | 13 |
| **`runs`** | `UNTIL 2026-12-09 14:07 (no STOP)` | `778e860` | `545754a` | yes | `778e860` (untouched) | clean | `2026-12-09 14:07` — Run 24 closed at 14:07: UNTIL set to the close | 0 | 0 |
| **`service`** | `0.54.0` | `8da4ac4` | `b7cb21a` | yes | `8da4ac4` (untouched) | clean | `2026-12-09 11:38` — V-34: the service is 0.54.0 | 9 | 5 |
| **`team`** | `1801 runner log lines` | `9939ecd` | `3b62e19` | yes | `9939ecd` (untouched) | clean | `2026-12-09 14:11` — Run 24 (closed): the app's merge read, 14:11 | 2 | 0 |

## 2. Apple & Service Workshop Pipeline (`team`, `runs`, `app`, `service`)

- **Latest run marker in `runs/queue.txt`:** `# RUN 24`
- **Active lines in `runs/google-queue.txt`:** `0`
- **Pushed `team` governance branches (`2`):** `agy/forms-peer` (`059f46d`), `agy/vault-cutover` (`84b6858`)
- **Retained `app` probe branches (`7`):** `P-05` (`e3c7f5b`), `P-10` (`62bd38e`), `P-15` (`3772cad`), `P-17` (`1ac7038`), `P-20` (`3803928`), `P-21` (`3803928`), `P-27` (`9e20e16`)

### Unmerged Feature & Fix Branches (`app` & `service`)

| Repo | Piece | Tip | Brief | Report | Check | Lead / Peer Review Verdict |
| :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| `app` | **`C-37`** | `8e952bb` | yes | yes | yes | Passes with a fix, and with checks to add (level 3): not to be joined before `C-37-fix-1`. And … |
| `app` | **`C-37-fix-1`** | `ae0c81a` | yes | yes | yes | Passed. On the reviewer's check: all 15027 checks pass; the five named faults caught, and a six… |
| `app` | **`C-40`** | `252bd7b` | yes | yes | yes | Passes, with checks to add (level 3). It stands on C-39, which is level 2 and not yet reviewed:… |
| `app` | **`C-40-fix-1`** | `edf94c3` | yes | yes | yes | Passed. On the reviewer's check: 15111 checks; every planted fault caught by its own rule, the … |
| `app` | **`C-41`** | `6fa70cb` | yes | yes | yes | Held for one fix (level 3): two different articles can be given one id, and the second then rep… |
| `app` | **`C-41-fix-1`** | `1bc4e89` | yes | yes | yes | Passed. On the reviewer's check: bare run 14992, 0 failed (16 before); `kept_at` renamed `captu… |
| `app` | **`C-41-fix-2`** | `05569a9` | yes | yes | yes | Passes (level 3): with it C-41 is no longer held. The id's form stands, by my reading. Not to b… |
| `app` | **`C-44`** | `d54856e` | yes | yes | yes | — |
| `app` | **`C-47`** | `ba2d57b` | yes | yes | yes | [P-01] Complete — Passed (Level 2), ready for Monday's join. |
| `app` | **`C-47-fix-1`** | `e8705fe` | no | yes | held/no | [P-01] Built & verified (held unmerged for Monday peer review) |
| `app` | **`C-67`** | `6b033af` | yes | yes | held/no | — |
| `app` | **`C-68`** | `5b754cb` | yes | yes | held/no | — |
| `app` | **`C-71`** | `5028f85` | yes | yes | yes | Passes, with a check to add: C-71-fix-1. `app` `piece/C-71` on `piece/C-41-fix-1`: bare run 150… |
| `app` | **`C-71-fix-1`** | `eb89811` | yes | yes | yes | Passed. On the reviewer's check (`checks/C-71-fix-1.md`, tip `eb89811`): all 15028 checks pass;… |
| `app` | **`C-71-fix-2`** | `5961591` | yes | yes | held/no | [P-01] Built & verified (held unmerged for Monday peer review) |
| `app` | **`C-72`** | `fff0271` | yes | yes | yes | Passes (level 3). `app` `piece/C-72`, tip `fff0271`, on `piece/C-32-fix-1` (`0a9817c`); 4 files… |
| `app` | **`C-73`** | `aca200a` | yes | yes | yes | Passes with a fix, and with checks to add (level 3): `C-73-fix-1` before C-69 builds on the doo… |
| `app` | **`D-20`** | `8871bc6` | no | yes | held/no | — |
| `service` | **`B-172`** | `c4f91dc` | yes | yes | held/no | — |
| `service` | **`B-173`** | `c872555` | yes | yes | yes | Passes, with checks to add, and one small mend owed (level 3). `service` `piece/B-173`, tip `c8… |
| `service` | **`B-173-fix-1`** | `555619a` | yes | yes | yes | Passes with a fix (level 3): B-173 and this piece are not to be joined before `B-173-fix-2`. `s… |
| `service` | **`B-174`** | `f5b0f75` | yes | yes | yes | [P-01] Passes (Level 2), ready for Monday's join. (`Reviewed-by: agy`) |
| `service` | **`B-175`** | `65852d1` | no | yes | held/no | [P-01] Built & verified (held unmerged for Monday peer review) |
| `service` | **`B-176`** | `60c54ba` | no | yes | held/no | [P-01] Built & verified (held unmerged for Monday peer review) |
| `service` | **`B-177`** | `0fa1c7a` | no | yes | held/no | [P-01] Built & verified (held unmerged for Monday peer review) |
| `service` | **`D-24`** | `54e93ce` | yes | yes | yes | Passes, with checks to add (level 3). `service` `piece/D-24`, tip `54e93ce`, one commit on `pie… |
| `service` | **`D-24-fix-1`** | `ed6e76d` | yes | yes | yes | Passed. On the reviewer's check: 3766 passed, 1 skipped, 0 failed (3763 + 3); each fault plante… |

### Commented Held Queue Lines (`runs/queue.txt`)

- `# held 13:10 (Claude's week at 94%): C-68 reviewer after C-68`
- `# held 13:10 (Claude's week at 94%): B-172 reviewer-2 after B-172`
- `# held 13:10 (Claude's week at 94%): B-174 reviewer after B-174`
- `# held 13:10 (Claude's week at 94%): C-67 reviewer after C-67`
- `# held 13:10 (Claude's week at 94%): C-60 builder-3 after C-67`
- `# held 13:10 (Claude's week at 94%): C-60 reviewer-2 after C-60`
- `# held 13:30 (Claude's week at 94%), briefed from Fable's reviews: C-71-fix-2 (2, the Google team may take it), B-173-fix-2 (3), C-73-fix-1 (3)`
- `# held: C-71-fix-2 builder-3`
- `# held: B-173-fix-2 builder-2`
- `# held: C-73-fix-1 builder-3`

### Last 3 Studio Runner Log Entries (`team/logs/runner.md`)

- `- 2026-12-09 13:55:35  V-35 reviewer: ended after 465s, exit 0, 26 turns, $0.58 at API prices by Claude Code's own count. Nothing refused. Its last words:  note`
- `- 2026-12-09 13:55:55  no session is under way, and 1 of the queue's lines wait for a brief or a report that is not there (looked at again every 60s); the first`
- `- 2026-12-09 14:08:57  the run's end (2026-12-09 14:07) has passed: no session is started after it`

## 3. Android Workshop Pipeline (`android`)

- **Main line (`cb2230b` code / `e11c5f9` lead updates / `version.txt` = `0.2.0`):** verified at **1,767 ran, 0 failed, 0 errored, 0 skipped** across **255 test suites** (`./gradlew --no-daemon --rerun-tasks test`).
- **Wave 1 alignment audit note present:** `yes`
- **Held AI / Mac chain branches (`10`):** `A-231` (`a2c53e2`), `A-231-fix-1` (`189ad76`), `A-235` (`3c3d947`), `A-237` (`a7a059e`), `A-85` (`ef8750b`), `A-86` (`30df693`), `A-87` (`532a59d`), `A-88` (`0af8a03`), `A-88-fix-1` (`24d13dd`), `A-90` (`3ec9d25`)
- **Withdrawn / historical unmerged branches:** `46`

### Open Alignment Gates in `android/lead/questions.md`

- None unanswered (`#23`–`#27` answered on `origin/main`; `A-379` and `A-380` explicitly held for Monday).

### Gated Post-`0.2.0` Pieces (`A-379`–`A-391`)

| Piece | Branch Tip | Android Lead Review | P-01 Weekend Disposition |
| :--- | :--- | :--- | :--- |
| **`A-379`** | `42dc808` | Passed: held pending Claude's alignment gate (level 3). | Held for Monday (P-01 §2) |
| **`A-380`** | `c5ec55d` | Passed: held pending Claude's alignment gate. | Held for Monday (P-01 §2) |
| **`A-381`** | `28c1bad` | Passed: held pending Claude's alignment gate. | Merged into `origin/main` (`cb2230b`, PRs #248–#258) |
| **`A-382`** | `2fc4e51` | Passed: held pending Claude's alignment gate. | Merged into `origin/main` (`cb2230b`, PRs #248–#258) |
| **`A-383`** | `00dc5e0` | Passed: held pending Claude's alignment gate. | Merged into `origin/main` (`cb2230b`, PRs #248–#258) |
| **`A-384`** | `cbdfa3e` | Passed: held pending Claude's alignment gate. | Merged into `origin/main` (`cb2230b`, PRs #248–#258) |
| **`A-385`** | `3269164` | Passed: held pending Claude's alignment gate. | Merged into `origin/main` (`cb2230b`, PRs #248–#258) |
| **`A-386`** | `1b2ca9e` | Passed: held pending Claude's alignment gate. | Merged into `origin/main` (`cb2230b`, PRs #248–#258) |
| **`A-387`** | `8f489c0` | Passed: held pending Claude's alignment gate. | Merged into `origin/main` (`cb2230b`, PRs #248–#258) |
| **`A-388`** | `0dd1862` | Passed: held pending Claude's alignment gate. | Merged into `origin/main` (`cb2230b`, PRs #248–#258) |
| **`A-389`** | `d5f2037` | Passed: held pending Claude's alignment gate. | Merged into `origin/main` (`cb2230b`, PRs #248–#258) |
| **`A-390`** | `267cad3` | Passed: held pending Claude's alignment gate. | Merged into `origin/main` (`cb2230b`, PRs #248–#258) |
| **`A-391`** | `2e3166b` | Passed: held pending Claude's alignment gate. | Merged into `origin/main` (`cb2230b`, PRs #248–#258) |

## 4. Vault vs. Repo Drift Signals (`~/vault/Projects/Gofrado/`)

- **`Gofrado - waiting for you.md` header stamp:** `9 December 2026, 00:26, by the lead of run 24; the Android line by the Android lead at 23:50` (predates Run 24 close at `14:07` and Android PR #208 at `22:04` on 9 Dec).
- **Top-level open checkboxes in `waiting for you`:** `6` items.
- **`release 0.59.0` checkbox vs. branch state:** build/install steps `7/7` ticked, Must-try `2/9` ticked, and `piece/V-35` tidy already completed on `origin` (`0` `0.59.0` branches remaining; `13` older merged `app` branches remain).
- **`2026-12-11-baseline-manifest.md` SHA column:** records annotated tag object SHAs (`8bc4408`, `d0d4adc`, `545754a`, `b7cb21a`, `3b62e19b`); dereferenced commit SHAs are shown in Section 1.
