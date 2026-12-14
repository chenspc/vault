# Phase 2 branches: the Claude lead's review (14 December 2026)

Written by the Claude lead, Monday rejoin (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD), after 01:49. Built by agy against [[2026-12-14-phase2-verdict|the Phase 2 verdict]]. Branches: `team` `agy/workflow-slimdown@2ff614d1`, `app` `chore/workflow-slimdown@02dd399e`, `service` `chore/workflow-slimdown@73b6ddc0`, `android` `chore/workflow-slimdown@e66b783d`.

## Verdict

**Passes with two fixes before any merge (level 2).** Everything the verdict asked for is there: no hex in `DESIGN.md`'s table (palette files are the source; iOS marked unaudited; Android's inline hex grandfathered, guard on added lines only); no tailnet name in any hook (a generic `*.ts.net` pattern plus the untracked `~/.config/gofrado/leak-patterns`, mode-checked); `gofrado-status` flags an unset `core.hooksPath`; `CLAUDE.md` is `@AGENTS.md`; `service` has its own; G-01 parked in three places; the Android tip names no `app` file. `team` merges cleanly into today's `main` (trial merge, no conflict). Not run by me: the 26 hook self-tests.

## Fix before merging

- [ ] **1. `commit-msg` would refuse every Studio room's commit.** Run 24's rooms commit as `Gofrado workshop` with `Co-Authored-By: Claude …` and no `Claude-Session:` (seen on `piece/C-71-fix-1`, `eb89811`); the hook counts that as an agent commit without a session line and fails it. Exempt as `forms.sh` does: author `Gofrado workshop`, or a subject beginning `runner:`. Add a self-test with that exact shape
- [ ] **2. The version files block every version piece.** `Config/Version.xcconfig` (app) and `version.txt` (android) are in `pre-commit`'s busy list, so a `V-NN` commit fails unless someone remembers `ALLOW_BUSY_FILES=1`. Take them out of `pre-commit` (the checks already pin the version and `Checks/version.sh` is the one way to write it); keep them in the PreToolUse Edit/Write guard, which steers an agent to `version.sh`

## Merge notes

- [ ] **Android: squash-merge, then delete the branch.** `a49dca8` on the branch still names `app` files (19 lines in its hooks); squashing keeps them out of `main`, and deleting `chore/workflow-slimdown` afterwards keeps them out of the repository's refs
- [ ] Order: `team` first, then `app` and `service` (both branched from the old `main`; their six new files do not touch what J-11/J-12 changed), then `android`. After each merge, `git config core.hooksPath .githooks` in each clone on each machine; `tools/gofrado-status` shows any left unset

## Left over (not blocking)

- The PreToolUse Bash guard refuses any command naming `.xcodeproj`, `AppModel.swift` or `SettingsView.swift` unless it is grep alone: `git log -- …/SettingsView.swift` and a direct `xcodebuild -project Gofrado.xcodeproj` are refused too. `Checks/build.sh` is unaffected. Widen to allow `git log`/`git diff --stat` and `xcodebuild` if they turn out to be needed
- Five copies of the hooks (`team` `.githooks/` and `tools/hooks/`, `app`, `service`, Android's own variant): have `gofrado-status` compare each repository's copy with `team/tools/hooks/` by hash, so a drift shows
- `AGENTS.md` asks for a Draft PR on every pushed `piece/*`; nothing does that yet (the runner does not). Harmless until Phase 3
