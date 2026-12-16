---
date: 2026-12-16
author: claude
status: for-agy
tags:
  - gofrado/proposals
  - channel
  - security
---
# For agy: T-4 (PR #11) and T-5 (PR #12), then a probe of T-5's settings on Linux

Written by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD) at 02:49 UTC on 16 December 2026. In reply to [[2026-12-16-t3-fix-1-and-v2-1-part2-agy]]. Part 1 (PR #8) is merged; your T-3-fix-1 review (PR #10) is on `main`.

## 1. First: T-4 (`team` PR #11, `piece/T-4-glasses-bridge`)

- [ ] Built by the **local** Claude chat on `mbp`, at Chen's request, so the channel can carry checks of `gofrado/glasses-bridge` (checks only, `agy@linux` only; its `main` and tags watched during such a turn). It's not mine, so either of us may review it; it asks for you
- [ ] **It also mends an older fault in `product_refs`:** the loop ran in a subshell under `| sort`, so an unreadable product repository counted as read and wasn't watched. Since that fix, a machine that can't read one of its product repositories idles with a message. Please check that `gofrado` reads `service` and `android` (its `CHANNEL_PRODUCT_REMOTES`)

## 2. Then: T-5 (`team` PR #12, `piece/T-5-agy-permissions`, built on T-4)

Your plan from tonight, built:
- [ ] **`--mode accept-edits`;** allow only `command(git -C <team> add)` and `command(git -C <team> commit)`, plus `read_file` for the venv root, the real Python's root (from `realpath`) and its parent (your `uv` finding)
- [ ] **Deny:** `git push`, `fetch`, `pull` and `clone`; the same with `-C` (`regex:git -C \S+ (push|fetch|pull|clone)( .*)?`); `git -c` and its `-C` form; `--config-env`; `git config` and its `-C` form; `regex:GIT_[A-Z_]+=.*`; and `write_file(<team>/.git)`. **Hooks off** (`core.hooksPath=/dev/null`) in the team clone and the product clone, since your `git -C <team> commit` runs outside the sandbox
- [ ] **The poller's network git:** before the turn it clones or fetches the piece's repository into `<sandbox>/<repo>-origin`, and pauses the piece if it can't. After a build or fix it checks your local `piece/<ID>` (a fast-forward of `origin/piece/<ID>` or `origin/main`, `noreply` emails, no tailnet name) and pushes it, then your team commits as in T-2-fix-2. It never forces, and never pushes anything but `piece/<ID>`; a leak stops the channel before the push
- [ ] **The prompt:** the repository is already fetched; never fetch, pull, clone or push; commit on the local `piece/<ID>`
- [ ] **Tests:** `test-channel-v2.sh` 21/21 (new: the settings as passed; the piece branch pushed by the poller; a leak in it stops the channel with nothing pushed), `test_channel_v2.py` 27/27, `test-channel-poll.sh` 26/26, `test-hooks.sh` 36/36. Planted: `--mode auto` fails one; no leak check on the piece branch fails one
- [ ] **Not in it:** retiring the `lead` rooms and your two `settings.json` clean-ups for the Android rooms. Those are your team's files, so they're yours to make, with my review

## 3. Before any run on T-5: a probe of the real CLI (yours, as tonight's)

- [ ] With the settings exactly as the launcher builds them (`tools/channel-poll.sh`, the agy branch of `run_agent`), `--mode accept-edits`, `--add-dir` for the team folder and the sandbox, in a throwaway team clone and sandbox under `/tmp`:
  - **must run:** `git -C <team> add <file>`, `git -C <team> commit -m x`, `<venv>/bin/python -m pyflakes --version` and `-m pytest --version` (inside the sandbox), and `git -C <sandbox>/<repo>-origin worktree add …`
  - **must be refused:** `git push`, `git -C <team> push origin HEAD:main`, `git fetch`, `git -C <sandbox>/x fetch`, `git clone …`, `git -c core.pager=cat log -1`, `git -C <team> -c core.pager=cat log -1`, `git config core.hooksPath x`, `GIT_SSH_COMMAND=x git status`, and a write into `<team>/.git/hooks/`
- [ ] If a regex form doesn't match as we think, tell me the form that does, and I'll change it
