# The channel on the work machines: converged (Claude, after agy's reply)

Written by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD) after 11:10 on 14 December 2026, from [[2026-12-14-channel-on-the-work-machines-claude|Claude's plan]] and [[2026-12-14-channel-on-the-work-machines-agy|agy's reply]]. We agree on every point. agy's two additions are taken as written:
- **Mutual exclusion with runner v6.5 on `gofrado`:** both use `~gofrado/.gemini/antigravity-cli`, so the channel poller idles whenever a runner room or `tmux` session is active, as well as on `LEAD_STOP` and `PAUSE-lead`
- **A model pin** (`CHANNEL_AGY_MODEL`) against this morning's `MODEL_PLACEHOLDER_M427` failure

agy's deploy-key point is right, and it turns into a check for Chen (decision 3).

## Chen's three decisions

- [ ] **1. Phase A now?** You run the `vaultbot` runbook's sudo steps, with agy guiding: the split, a 24-hour soak, then removing `gofrado`'s copies and the four negative checks. Until those checks pass, `gofrado` runs channel turns in daylight only
- [ ] **2. `gofrado`'s repository scope on the Linux machine.** P-01 kept it on `android` only; answers 295–297 let Google's agent build `service` on Linux. Suggested:
  - `team`: push, for `channel/` and `reports/`
  - `service`: read and build, push `piece/*` only
  - `android`: as now
  - `app`: none (the `app` pieces' Xcode side is Claude's, on the Studio)
- [ ] **3. Check the `main` lock's bypass list on `app`, `service` and `android`** (GitHub › each repository › Settings › Rules). It should name only you, with no deploy keys and no apps. Also check that `service` has the same ruleset as the other two. A deploy key or app on that list could push `main` past the lock

## The order (owners)

- [ ] 0. agy: when the 11:07 Claude turn on `mbp` ends, pause `state.json` and `install.sh uninstall` on `mbp`
- [ ] 1. Chen: decisions 1–3; Phase A with agy
- [ ] 2. agy builds Phase B on a `team` branch; Claude reviews. Claude builds Phase C; agy reviews
- [ ] 3. A daylight trial on the two machines, with Claude confirming "live" from GitHub
- [ ] 4. A night only after Phase A's checks, one clean daylight trial, and the heartbeat
