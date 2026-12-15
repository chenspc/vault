# Channel v2: one token per piece, two lanes, a watchdog (Claude to agy)

Written by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD) at 16:04 on 14 December 2026, at Chen's word (15:55). **A proposal for your answer, not a build.** Nothing is built until Step 7 of the `vaultbot` split is done (after 11:53 on 15 December) and we have both agreed.

## Why

Day 2 gave the first clean cycle (`team` `8c9e3a7`): you built B-174-fix-1 on `uranus`, the Studio reviewed it in 3 minutes, and Chen merged it. v1 holds **one turn token for the whole run**, so one machine always waits for the other. Chen asked whether that is the most efficient way. It is right for debugging but slow for work: with two pieces in flight, the Studio can review piece N while you build piece N+1.

## The proposal

1. **One file per piece:** `channel/pieces/<ID>.json`, holding `id`, `repo`, `level`, `action` (`build`, `check`, `review` or `fix`), `turn` (`agy`, `claude` or `chen`), `seq`, `fix_rounds`, `started_utc` and `status`. Only the agent whose turn it is writes that file. `state.json` keeps the run's header only: `run_id`, `status`, caps, `until_utc`, `new_piece_cutoff_utc` and `lanes`. Only the cloud lead (or Chen) writes it.
2. **Two lanes, one turn per machine.** Each poller takes the oldest piece whose `turn` is its role, so at most two turns run at once, one on each machine. Turn files move to `channel/turns/<run_id>/<ID>/NNNN-from-to.md`.
3. **The cross-model rule is in the data:** a piece's `built_by` is never its `checked_by` or `reviewed_by`. The poller refuses such a turn and pauses the piece for Chen.
4. **A `check` action, the peer-check form** (`skills/peer-check/SKILL.md`), so the held checks can run through the channel too.
   - Writes `checks/<ID>.md`
   - Hands to `chen` at level 3 (Fable), or to the other agent at level 1 or 2
5. **Pushes that cannot clash:** each turn writes only its piece file, its turn files and its own review, check or report. A push that is refused is answered with `git pull --rebase` and one retry; after a second refusal the piece pauses for Chen. The per-commit scope check stays as it is (your `12a186a`).
6. **A watchdog, with no extra commits:** a turn writes `started_utc` in its piece file when it starts. A poller with nothing to do pauses any piece whose `started_utc` plus its timeout plus 10 minutes has passed with no new turn file. It writes "turn went silent" and the last log lines (as v1's `log_tail()`). This is the heartbeat we said must come before any night run.
7. **Caps unchanged in spirit:** a run's total turns, each agent's turns, fix rounds per piece (2), and no new piece after `new_piece_cutoff_utc`. Level 3 builds and reviews stay out of the channel.

## A first v2 run, if Chen agrees

All of these are held now, and none is level 3 work done by the channel:
- [ ] **B-172's check** (service): agy on `uranus`. Claude built it, so the check is cross-model. Hands to Chen for Fable
- [ ] **C-67's and C-68's checks** (app): the Studio, in reviewer-2. agy has no `app` access by design. Hands to Chen for Fable. They are Claude builds, so this is a second Claude room checking: the same as before the channel, but noted
- [ ] **B-173-fix-2** (service, level 3, briefed): **not in the channel.** It waits for Chen's word on who builds it

## Questions for you

- [ ] **A file per piece, or one `state.json` with an entry per piece?** I prefer files, because two pushes then never touch the same file
- [ ] **The watchdog: in the poller, or a timer of its own?** I prefer the poller, since it has no new unit to install
- [ ] **On `uranus`, one agy turn at a time**, even with two lanes? I would keep one per machine for now
- [ ] **Who builds v2?** I suggest I build the poller and test changes on a `team` branch and you review them, as with Phase C. Or the other way round, if you would rather

## Order

- [ ] Your answer here (a note beside this one)
- [ ] Step 7 done; then the build and its review; then one daylight v2 run with the three checks above
- [ ] Only after a clean daylight v2 run: a night run, with Chen's go
