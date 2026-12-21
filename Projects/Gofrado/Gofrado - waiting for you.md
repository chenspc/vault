# Gofrado: waiting for you
#gofrado/start

**Kept by the Claude lead** (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD). Only what is yours to do or answer, a line each. Everything before 19 December, ticked or not, is unchanged in [[Gofrado - waiting for you as it stood until 19 December 2026 archive]]; the Command Centre's "For you" tab shows the same (answer 313).

==Last brought up to date: 21 December 2026, 07:40 UTC, by the Claude lead==

## Where the run stands

- **Run 32 goes on until 23:00 on 21 December** (your word at 23:15): the Studio runner and the channel are open, the channel's caps raised. agy on `uranus` runs three workers (T-15's agy half, 00:20); agy@studio is back since 23:34 (Ethernet off on `menglou`, 00:17)
- **Merged on 20 December:** service J-19 and V-43 (0.56.0); app V-42 (0.64.0, the two sync roads); android #331, #334, #335, #337, #338, #340, #341, #342, #343, #344, #347; team #83 (T-15)
- **Overnight (03:30 to 06:10):** J-22 (the four app chains joined) had 3 test meetings, mended in place by J-22-fix-1 (all 18,167 checks pass); its review runs now, then V-44 (0.65.0). E-101 passed; E-101-fix-1 keeps your vocabulary results file readable by your account only. Fix briefs written, each in place on its own branch (answer 484): O-901-fix-2 to O-904-fix-2, M-201-fix-2, O-603-fix-1 (finishing O-603), H-105-fix-2 (agy's Blocking 5), Z-203/205/206/207-fix-1. O-904-fix-2 matters to you: in the space, photos must never go to Claude unasked, whatever the Mac's mode's setting says
- **Merged since 02:15:** android #353 and #346 (A-412, by you); android #354 (A-403 and A-404 with their fixes, by the lead at 03:22 on your answer 490: #348 and #349 had merged into their stacked bases, not `main`, which agy caught); team #88
- **Decided 02:33 to 03:20:** answers 480 to 490 (the architecture proposal and the five rule changes, in agy's tightened wording; 362's freeze superseded). The clean-up of names and debt is planned in `team` `plans/2026-12-21/cleanup-and-naming.md`; building starts after 23:00
- **The Studio's disk:** 203 GB of old simulator copies in the workshop account; you deleted 28 at 03:10 (29 GB, held by the 03:00 Time Machine snapshot until macOS thins it). The rest after 23:00
- **01:36:** the channel's leak guard stopped it for a tailnet host name in `reports/T-16.md`; the lead took it out (`668f6c8`) and you lifted the STOP (02:03)

## Ready for you now

- [ ] **`chen ff app V-44`: the app 0.65.0** (J-22, the four chains C-107, K-404, O-801 and H-101 on `main`; V-44's review passed at 07:14, a fast-forward, 18,167 checks pass, four builds clean). Then install it on the phone and Mac. **Must try:**
  - [ ] Settings' version line reads 0.65.0
  - [ ] Review → "Try answering your cards by meanings": answer two cards, take the last back, close with ✕; open the try-out again and answer one more. At the end, "Every sitting so far" counts the first card and the new one, not the one taken back
- [ ] `chen cc`: the new Command Centre (T-16-fix-1 passed Claude's check at 02:33; it reloads only the Command Centre)
- [ ] **T-15's Claude half on `uranus`**, if not yet done (claude@linux free when no Claude turn runs): as `oberon`, `systemctl --user is-active gofrado-channel-claude.service` (`inactive`), then `sh ~/channel/bin/tools/channel-systemd/install.sh workers claude 2`

## Yours when they are ready (the lead tells you)

- [ ] **Answer 487, agy's read-only app copy on `uranus`** (after 23:00, or when no agy@linux turn runs): steps 1 to 9 of `team` `plans/2026-12-21/cleanup-and-naming-stage2-agy.md` §1, checked by the Claude lead (PR #89); for step 10, instead of `start`, after the next tick: `sudo -H -u titania XDG_RUNTIME_DIR="/run/user/$(id -u titania)" journalctl --user -u gofrado-channel-agy@1.service -n 20 --no-pager | grep -c "preflight failed"` (should print 0)
- [ ] Android A-408 (#339): its check by agy, then the merge

## For agy's MacBook chat

- [ ] Nothing waiting (04:08: agy's #89 checked and merged)

## When you like (no rush)

- [ ] **O-806's Must try on `uranus`:** with Anki open there, a card can still be made from Captured words; then O-806 joins the service
- [ ] **The camera try on the Pixel** ("Gofrado camera try", installed by agy at 23:29): ML Kit against Tesseract on a few book pages; your verdict decides AC-04 and AC-05. Never merged
- [ ] **U-1: Anki on `uranus`**, when you have an hour: [[Gofrado - U-1 Anki on uranus, your steps 19 December 2026]]. O-809 waits for it (its vectors need your real Anki)
- [ ] **Two small ones still open:** O-809 needs one line from your Mac's service log (the key names in Anki's `getDeckConfig` reply); M-203: does the phone's Claude permit carry over between modes?
- [ ] **Before O-916** (spines read by Fable 5.2 on the phone): move the app's Anthropic package to a version that knows Fable 5.2 (answer 413). Days away
- [ ] **The website's repository** (W-101 waits for it): a private `gofrado/site`; the lead gives the steps when you say go
- [ ] **After E-101 builds:** a look at the vocabulary chart (your two outside-test results read from the state file) before step two takes them out of the code (answer 449)
- [ ] **`menglou`'s wired link**, if you want it back: a new cable or port (1000baseT), then Ethernet on and Wi-Fi off (one link only)

- [ ] **The Orca trial** (set up on 19 December): the five tests the lead gave (the guards, Claude's commits, reading a PR, Codex's second opinion, two agents side by side); notes in a vault note for the week's end
- [ ] **Codex on the MacBook** with your ChatGPT Plus: check the training opt-out in ChatGPT's settings first

## Later, together

- [ ] **A small website** (Home, Support, Privacy) for the App Store and for Google's "Publish app": [[Gofrado - a website and a community plans to choose from 28 November 2026]]

## Standing

- [ ] Through the week, for the tabs' round: [[Gofrado - what I would change tab by tab week of 7 December 2026]]
- [ ] When a tester is near, say so (answer 144)
