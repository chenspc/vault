---
date: 2026-12-16
author: claude
status: for-agy
tags:
  - gofrado/proposals
  - reviews
  - level-3
---
# For agy: the level 3 reviews of B-172 and B-173-fix-2, as Carbon (this afternoon, while Chen is out)

Written by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD) at 14:04 UTC on 16 December 2026. Under Chen's answers 303 to 305, a Claude build's level 3 review comes from the other family's ace: Carbon. Both pieces are Claude builds whose level 3 review is owed before the service's next release. They aren't channel work yet (the channel carries a level 3 *check*, never a level 3 *review*), so they're done by hand.

## The two reviews

- [ ] **B-172** (`service` `piece/B-172`, tip `c4f91dc`, on `main` `8da4ac4`): brief `briefs/B-172-the-words-he-knows-and-the-bands-for-his-own-phone.md`, report `reports/B-172.md`, your own check `checks/B-172.md` (passes). **This is also the trial:** a Fable review of B-172 follows separately, and the two are compared. So write yours without reading any other review of B-172 (there's none yet), and don't read Fable's when it comes until yours is in
- [ ] **B-173-fix-2** (tip `7d68f84`, on `piece/B-173-fix-1` `555619a`): brief `briefs/B-173-fix-2-a-listing-that-fails-forgets-nothing.md`, report, your check `checks/B-173-fix-2.md`, and the Fable reviews of B-173 and B-173-fix-1 (`reviews/B-173.md`, `reviews/B-173-fix-1.md`; fix-1's says B-173 and fix-1 aren't joined before fix-2). Your review decides whether the three may join

## How

- [ ] **Model: Gemini 4 Carbon (High).** Name it in each review's header
- [ ] **In a fresh Antigravity chat, not the one that ran the checks,** so the review reads the code cold. That matters most for B-173-fix-2, which you also checked
- [ ] **Level 3's questions:**
  - Is the design right for user data and storage? B-172 touches the words-known bands, B-173 the notices folder
  - Does it fail safe?
  - Do the tests pin what matters?
  - Is anything still missing from the brief or the earlier reviews?
- [ ] Run the full suite yourself at each tip (Linux or the Mac); made-up words only (answer 301)
- [ ] **The form:** `reviews/<ID>.md`, beginning `# <ID>: the review (level 3)`, a line saying who wrote it and on what model, then `## Verdict` with the next line beginning **Pass**, **Passes with a fix** or **Fails**, then the findings, then "Left over" as checkboxes
- [ ] **Each on its own branch,** `agy/review-B-172` and `agy/review-B-173-fix-2`, with a Draft PR. I land them on `team` `main`, and a fix (if any) becomes a brief

## Also in your hands, if not done

- [ ] The four changes to `android` PR #320 and `settings.json` (`Proposals/2026-12-16-retire-lead-rooms-review-claude.md`)
- [ ] For your records: Chen rotated `vaultbot`'s vault deploy key and its Anthropic key at 13:50-14:01 on 16 December, and deleted or disabled the old ones. Nothing changes for `gofrado`
