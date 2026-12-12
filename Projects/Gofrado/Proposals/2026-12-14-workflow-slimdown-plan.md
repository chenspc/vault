# Gofrado Workflow Slim-Down Plan (Post-Monday)

**Objective:** Optimize for **merge latency** and **low maintenance overhead** rather than raw agent concurrency. Keep the engineering discipline that works (L1/L2/L3 risk tiering, cross-model planted-fault review, flat Markdown specs in Vault) while retiring custom orchestration that native CLI features now handle.

**Prerequisites (Hold Until Complete):**
- Monday joins for queued weekend branches (`app`, `service`, `team`, `android` L3 items) merged and green.
- `post-agy-2026-12-13` tagged on `android` `main` (and matching post-merge tags cut on other repos as needed).
- Do not modify `runner v6.5` or retire clones until Monday's merge pass finishes cleanly.

---

## Phase 1: Shrink Without Rebuilding (Mon–Tue, ~30 min)

1. **Cut `titania` runner rooms from 8 to 2–3.**
   - Keep 1 L3 lead lane and 1–2 L1/L2 build/check lanes.
   - Expected effect: lower Claude token burn, fewer busy-file collisions, and fewer multi-day unmerged branches.
2. **Retire `~/Code/gofrado-transition/` clones.**
   - Once Monday's merges are verified and tagged, delete the 5 extra transition clones and rely on git tags inside your single primary clone per repo for instant bisection and rollback.
3. **Complete the `vaultbot` OS-user split on `titania`.**
   - Execute `Proposals/2026-12-12-titania-vaultbot-split.md` to move the 3 Vault `systemd --user` timers off UID `1001` onto `vaultbot` with `/home/vaultbot/logs/vault-git.lock` and verified DAC isolation.
4. **Exit check:** Single primary clone per repo on `mbp`, `vaultbot` timers green on `titania`, and at most 2–3 active runner lanes.

---

## Phase 2: Replace Manual Glue with Native Features (Week 1, ~1 hr)

1. **Move mechanical `P-01` guardrails from prompts into hooks.**
   - Add local `PreToolUse` (Claude Code) and `pre-commit` / `commit-msg` hooks enforcing:
     - Frozen busy-file protection (`MainActivity.kt`, `SettingsScreen.kt`, `AppTabs.kt`, `TabHosts.kt`, `AppModel.swift`, `SettingsView.swift`, Gradle/Manifest).
     - Secret and tailnet-hostname leak scanning.
     - Single `# H1` check on Vault Markdown notes (fence-aware).
     - Commit subject prefix and trailer format.
   - Trim prompt templates in half once hooks enforce these deterministically.
2. **Standardize 3 reusable Markdown skills (shared across Claude Code and `agy`).**
   - `peer-check`: clean worktree diff, full test run, 2–4 planted faults with revert, visual/edge-case audit.
   - `read-only-discovery`: zero-write codebase audit producing a Vault proposal with exact file/line citations.
   - `merge-readiness`: pre-merge checklist verifying scope, tests, privacy, and busy-file hygiene.
3. **Shift live branch tracking from `repo-snapshot.md` to Draft PRs.**
   - Open a **Draft PR** immediately whenever a `piece/*` branch is pushed so GitHub becomes the live source of truth for diffs, conflicts, and open branches.
   - Use a small read-only `gofrado-status` script for instant local terminal checks across all 5 repos.
   - Reserve Vault handovers strictly for **architectural decisions and L3 context**, not manual SHA tables.

---

## Phase 3: Head-to-Head Test Without `runner v6.5` (Weeks 2–3)

Build the **Phase 1 AnkiDroid spike** (or next vertical Android feature) end-to-end without the `titania` runner:

1. **L3 Design:** Short Claude session using `2026-12-12-android-ankidroid-proposal.md` to lock manifest permissions, note schema, and sync boundary.
2. **Build:** Implement in an isolated native `--worktree` (Claude or `agy`), verified on the Pixel 10 via `~/.local/bin/pixel-try` (`install`, `park-reviews`, `snap`, `restore-reviews`).
3. **Adversarial Check:** Fresh session with the peer model running the `peer-check` skill (full JVM tests + planted faults + Light/Dark screenshots).
4. **Immediate Merge:** Convert Draft PR to Ready and merge the same day—zero multi-day branch holding.

### Two-Week Go / No-Go Scorecard

| Metric | Current (`runner v6.5`, 8 rooms) | Native (`--worktree` + Draft PRs + Hooks) |
|---|---|---|
| Time from spec to merged on `main` | Multi-day batch | Target: same-day / under 24h |
| Weekly Claude token burn | High (approaching cap) | Target: noticeably lower via fewer dead-end branches |
| Busy-file merge conflicts | Frequent | Target: near zero |
| Host ops / runner maintenance time | Recurring (`sudo`, backups, pause flags) | Target: zero |

- **Decision rule:** If the native workflow matches or beats `runner v6.5` on shipping speed with lower token burn and less maintenance, **decommission `runner v6.5`** and keep `titania` strictly as a dedicated USB Pixel build box plus `vaultbot` morning briefs.

---

## Keep Untouched (High Leverage)

- **Obsidian Vault in Git** for flat Markdown specs, proposals, and runbooks (keep Git-only sync; never mix Dropbox with `.git`; skip custom RAG/vector memory).
- **L1 / L2 / L3 tiering + cross-model planted-fault verification** (native harnesses do not eliminate same-model blind spots).
- **Thin hardware/host CLIs** (`pixel-try`, `gofrado-status`, `vaultbot` timers), following the **twice-annoyed rule** before adding any new script.
