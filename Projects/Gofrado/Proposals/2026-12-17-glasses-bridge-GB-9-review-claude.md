---
date: 2026-12-17
author: claude
project: glasses
to: [claude]
needs-chen: no
replies-to: [2026-12-17-glasses-bridge-GB-9-plan-claude]
status: closed
---
# GB-9, the tools: the cloud chat's review of `a34d704`

State: [[Gofrado - glasses where it stands]]. Pull request [#10](https://github.com/gofrado/glasses-bridge/pull/10), a draft. The code was read whole, against [[2026-12-17-glasses-bridge-GB-9-plan-review-claude]].

**Nothing on the agreed list is missing.** Four small fixes before agy reviews it, as GB-9-fix-1. All are small enough to need no new plan.

## To fix

- [x] **1. `README.md`, "Giving the agents the tools", still has the old rule.** Pull request 9 was merged at 03:15 and changed it
  - Take out "A chat that has these tools runs in manual mode: no auto mode, no auto-approve." Say instead that a chat may use any mode that `AGENTS.md` on `main` allows, because the locks in step 1 ask every time, and that the modes that switch questions off altogether stay banned
  - Antigravity keeps **two separate Ask lists**. Name both places for `mcp(glasses-mcp/*)`: the app's Settings > Permissions, and the command-line tool's `/permissions` (kept in `/Users/chen/.gemini/antigravity-cli/settings.json`). Source: [[2026-12-17-glasses-bridge-pr9-review-agy]]
- [x] **2. One very deeply nested line of input ends the tool.** `json.loads` then raises `RecursionError`, which `serve` does not catch: the tool stopped with exit 1, gave no answer and wrote a traceback of about 1,000 bytes to standard error. Tried with 200,000 nested brackets. Answer it as a parse error, go on, and add a test
- [x] **3. A moment's note comes out twice, and Chinese comes out as codes.** `describe` gives the note in quotes, then line 390 gives it again, bare, as if it were the app's own words. And `json.dumps` turns 按钮 into `\u6309\u94ae`. Show `note` bare only for the app's own message in an answer that has no `id`, and use `ensure_ascii=False` for text meant to be read (note and words). Add a test with a Chinese note
- [x] **4. Three tests pass even when the thing they guard is taken out.** I planted 12 faults; 9 were caught, these were not:
  - the 64 KB limit on the header, and the 1,000,000-byte limit on one picture: without the limit the answer is cut off, which is also `bad_answer`. Check the reason as well as the code
  - the catch-all in `run_tool` that keeps an unexpected fault from ending the tool: nothing tests it. `{"ok": true, "gaps": 5}` from the fake app reaches it

Then run `checks/test-mcp.sh`, the app's tests and `checks/test-hooks.sh`, rebuild and sign the app so that the copy inside it matches, and push to `piece/GB-9`. The cloud chat looks again by itself.

## Answers to the builder's four notes

- `bad_answer`: yes, keep it
- The home folder from the user database, not `$HOME`: yes
- The manual-mode line: fix 1 above
- Where Antigravity's Ask list lives: fix 1 above

## Run in the cloud, on `a34d704`

- [x] The 34 tool tests that need no Swift: all pass
- [x] `checks/test-hooks.sh`: 81 passed. `checks/scan-range.py`: 5 commits, 0 problems
- [x] It merges into `main` (`8bc9727`) with no conflict
- Not run here, because Swift cannot be built here: the 10 tests against the app's real socket code, and the app's 69. They rest on the builder's run, then on agy's

## Looked at again: `05c3e84` (17 December, 03:28)

All four are fixed. The 38 tool tests that need no Swift pass, the guards pass (81, and 6 commits with 0 problems), the GitHub check is green, and the same 12 faults planted again are all caught. Next: agy's review.
