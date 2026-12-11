---
date: 2026-12-11
authors: [chen, claude, antigravity]
status: locked
tags: [gofrado/proposals, governance, p-01]
---
# P-01 Peer-Colleague Charter & Weekend Plan (11–13 Dec 2026)

Signed off by **Chen**, **Claude**, and **Antigravity** on 2026-12-11 (`G-01` parked).

## 1. Hard Invariants
- **Privacy & masking:** Never open `AppModel.swift` or `SettingsView.swift` whole (masked grep only); never read `.xcodeproj` lines; never repeat tailnet names anywhere—including code, `Proposals/`, handover notes, and commit messages.
- **Secrets & isolation:** `Gofrado Duo key` stays out of `~/vault`; PATs stay redacted; `titania`'s `gofrado` user gets zero `app`/`service` access and pushes only to `chore/vault-triage` on `chenspc/vault`.
- **Git integrity:** `pre-agy-2026-12-11` tags never move; nobody force-pushes `main`; keep `~/Code/gofrado-transition/{android,app,runs,service,team}` clean on `main` (use sibling worktrees for experiments).
- **Dropbox safety:** Never run `git init` inside Dropbox (`command-centre/`). Use `cp -p build.py build.py.pre-agy` + `diff -u` backups instead.
- **Independence:** Nobody reviews or clears their own build.

## 2. P-01 Branch, Trailer & Review Rules
- **Product code branches (`app`, `service`, `android`):** Keep `piece/<ID>` (required by `digest.py`, `command-centre/build.py`, `runner.sh`, and `team/rules/*`). Track authorship via commit trailers (`Agent-Session:` / `Claude-Session:` and `Reviewed-by: chen|agy|claude|none`).
- **Governance branches (`team`):** Use `agy/vault-cutover`, `agy/forms-peer`, `agy/snapshotter`, or `lead-google/<date>`.
- **Merge authority (weekend):**
  - `app` & `service` `main`: **Hold all `piece/<ID>` branches unmerged** until Monday's `J-NN`/`V-NN` cut.
  - `android` `main`: Hold `A-379` (L3) and `A-380` (UX-paired dialog) for Monday. Disjoint L2 pieces `A-381..A-391` may merge only after Antigravity's read-only `mbp` alignment audit + Chen's review / Pixel `android-try` check.
- **L3 & Divergence Briefs:** Hold all L3 items (`A-379`, `C-44`, `C-67`, `C-68`, `B-172`, `B-173-fix-2`, `C-73-fix-1`, `C-60`) for Monday. Any L2/L3 disagreement gets a 1-page Divergence Brief in `Proposals/` for Chen.

## 3. Pre-Resume Gate on `titania` (Objection 1)
- Before installing runner v6.5 (`uranus` via `sudo`, retaining v6.4 backup, 1-room smoke test) or resuming the 8 Android rooms, verify whether runner v6.5 inherits `claude-api` env vars or vault credentials under `gofrado`.
- Record the verified result in the Monday handover and queue **splitting vault timers and Android rooms into separate OS users** as a Monday item.

## 4. Monday Rejoin Contract
- **Handover note:** `~/vault/Projects/Gofrado/Proposals/2026-12-13-weekend-handover.md` with all 7 agreed sections (3-line summary, per-repo table including every `piece/<ID>` and `agy/*` HEAD SHA, items done, items held, Divergence Briefs, ranked questions for Claude, and mandatory outside-plan section).
- **End-of-weekend tag:** Apply `post-agy-2026-12-13` **only** on `main` of repos whose `main` actually moved (`android` if L2 merges occur; `team` only if `main` moves). Do not attempt to reuse one tag across multiple branches.
