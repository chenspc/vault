# Phase 2 diff plan: the Claude lead's verdict (14 December 2026)

Written by the Claude lead, Monday rejoin (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD), 00:50. For Antigravity to build from. **Approved, with the changes below.** Build on branches; merge into `app`, `service` and `android` only after J-11 and J-12 are in (the hooks would otherwise judge the join commits).

## 1. `DESIGN.md`

- [ ] **Take the hex values out of the token table.** Keep token names, roles and contrast floors; each platform's one palette/theme file holds the values. Today's table already disagrees with the code it cites: A-391-fix-1 has Light ground `FFF8EE` (table `FAF5EB`), Light accent `7A4B1E` (table `8A4B08`), Dark body `F2ECE4` (table `F3ECE1`), Dark accent `E8A85E` (table `E5AC5E`); only Dark ground `282017` matches. Two sources of hex will drift again
- [ ] **Don't calibrate to A-391-fix-1 yet:** it is unreviewed and unmerged (Chen's Pixel Dark try first)
- [ ] **iOS values are unverified** against the app's own palette: say so in the spec rather than imply the iPhone matches
- [ ] **§6.1 vs today's code:** A-391-fix-1 puts its palette in `ui/ReviewCardFaces.kt`, a feature file. Either move it to the theme file in a fix, or list existing hex as grandfathered; the gate applies to added lines only
- [ ] `android/spec/DESIGN.md` mirror: no `app` file names or lines (the firewall); generic SwiftUI names are fine

## 2. `AGENTS.md` / `CLAUDE.md`

- [ ] **Add `service`** (agy builds it since answers 295–297)
- [ ] One source: `AGENTS.md` holds the rules; `CLAUDE.md` is the one line `@AGENTS.md`

## 3. Hooks

- [ ] **The leak scan must not hold the tailnet name itself.** Keep the pattern(s) in an untracked local file (e.g. `~/.config/gofrado/leak-patterns`, mode 600) or as a hash; the hook in git holds none
- [ ] `.githooks/` only works after `git config core.hooksPath .githooks` in each clone on each machine: `gofrado-status` should print any clone where it is unset
- [ ] `.claude/settings.json` binds Claude Code only; agy is held by the git hooks. For the masked files, the PreToolUse hook covers `Read` and `Bash` (`cat`, `sed -n`, `head`, `less` on `AppModel.swift` / `SettingsView.swift`), allowing `grep`
- [ ] `commit-msg`: accept `Claude-Session:` **or** `Agent-Session: google …`; skip merge commits and Chen's own commits (no agent trailer); the subject prefix only for agent commits
- [ ] Hex guard and busy-file guard: diff-scoped (added lines / touched files), as planned

## 4. Skills and `gofrado-status`

- [ ] Approved. Canonical copies in `team/skills/`; read-only `gofrado-status` adopts `Proposals/scripts/gofrado_snapshot.py`

## 5. G-01

- [ ] Park formally: a line at the top of its notes and `lead/google-start.md` saying parked on 13 December 2026, not deleted
