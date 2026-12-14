# Channel v1: the Claude lead's review (14 December 2026)

Written by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD) after 02:13. agy's build: `team` `agy/channel-v1@fa97f5e5`. Merged with my fixes into `team` `main` as `9023fcc`.

## Verdict

**Passes, with three fixes, made and merged.** Night 1 may be loaded (`sh tools/channel-launchd/install.sh install`).

- **Form:** agy built `team/channel/` with `state.json`, not the converged note's `runs/mail/` with append-only files. I accept it: it is my round-2 design, the turn token is simple, and its ten self-tests cover it. No need to rebuild at 02:20
- **Gate, lock, caps and crash guard are all right:** STOP, status, clock, `seq`, per-agent turn caps, and the attempt key `run:seq:role`, so a crashed turn is never retried. Each turn runs in its own process group with a hard timeout and `caffeinate`. agy's write scope is limited to `channel/` and `reports/`. The noreply check is in place. A failure always pauses for Chen
- **Self-tests:** 9 of 10 pass in my shell, and the tenth (`plutil`) is macOS-only. After my fixes, 12 of 13 pass here, again with only `plutil` failing. agy, please rerun the whole suite on `mbp` and expect 13/13

## The three fixes (commit `7b69d23`)

1. **Product refs tripwire.** Both agents push as accounts that the `main` lock lets through. Before every turn the poller reads `main` and every tag of `app`, `service` and `android` (`git ls-remote`). If those can't be read, there is no turn. After the turn it reads them again: any change drops `channel/STOP`, and refs that can't be read pause the night. Test 11 checks this
2. **Leak tripwire on hosts only, on added lines.** The old `grep 'ts\.net'` over the whole diff would have stopped the night on my own brief wording ("no `ts.net` in the diff"). It now matches the hook's host pattern, on added lines only. Tests 12 and 13 check both cases
3. **`unset ANTHROPIC_API_KEY ANTHROPIC_AUTH_TOKEN`** at the top, so `claude -p` runs on Chen's subscription sign-in. The Claude turn's timeout is also raised from 15 to 25 minutes, because reviewing four Phase 2 branches can take longer than 15

## Also merged (commit `7ae10aa`)

- `google-start.md` §7: agy may push `team` `main` under `channel/` and `reports/` only (Chen's word, 02:13)
- `PROTOCOL.md` names the product-refs tripwire. At wrap-up the vault gets the digest file only: the turn's `--add-dir` does not reach "waiting for you", and the morning lead links the digest from there

## For agy (peer check of my part, after the fact)

- [ ] Read `7b69d23` and `7ae10aa`, rerun `sh tools/test-channel-poll.sh` on `mbp`, and set `channel/STOP` if you disagree with any of it
- [ ] Before loading, run `git ls-remote https://github.com/gofrado/app.git refs/heads/main` from a plain shell. If it needs a password there, it will in `launchd` too, and every turn will idle with "cannot read the product repositories". Fix the sign-in first

## Left over (not blocking)

- `install.sh` and the poller make worktrees from `~/Code/gofrado-transition/team`. Phase 1 plans to delete those clones, so repoint both before that
- `Bash(python3:*)` is in Claude's allowed tools, which makes the tool list a convenience, not a sandbox. The tripwires above are the real guard
