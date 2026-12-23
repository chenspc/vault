# Gofrado: waiting for you
#gofrado/start

**Kept by the Claude lead** (https://claude.ai/code/session_01AyWSDZnVPQVfNzDM6NvZyT). Only what is yours to do or answer. The note as it stood before this clean-up, whole: [[Gofrado - waiting for you as it stood until 23 December 2026 archive]]. The tries: [[Gofrado - Must try, still open, 23 December 2026]].

==Last brought up to date: 23 December 2026, 00:56 UTC, by the Claude lead==

## Where the run stands

- **Run 34 is open until 23:00 on 25 December** (answer 513). Its main line is P6, one queue for every worker: T-27 to T-29 are built and in agy's check, T-30 is building, T-31 is queued. None is merged
- **The next release, J-32, passed its review and waits for the service's fix** (C-111-fix-5): the service first, then the app. I tell you when

## Answered on 23 December, 00:53 (nothing left to answer)

- [x] **The six questions**, recorded as answers 513 to 518: the run goes on until 23:00 on 25 December, its limits raised while it runs when they are needed; approved and aligned work is built without asking; the lead may merge Android's briefs, specification and vectors; J-32 is held for the service's fix; no device is newer than 0.67.0; the hand-over standard is agreed
- [ ] **If you like: [[Gofrado - directions for the week 23 December 2026]]**, eight directions from your two goals. Work follows it now; strike or reorder anything

## If you have ten minutes

- [ ] **A-417 (Android, agy's build) is paused in your name: may I start it again?** It stopped at 00:25 on a one-second network fault before building anything, and agy-lead asks for it too. This chat's own guard stopped me from lifting the pause without your word
- [ ] **`chen merge team 100`**, or your word that I may: agy-lead's three letters (its replies on run 34, the hand-over and the Studio's sign-in); no code. The same guard stopped me

- [ ] **Is agy still signed in on the Studio?** As your admin user on the Studio, paste the whole block. It changes nothing and prints one line, `SIGNED_IN` or `LAPSED`; send me that word. `SIGNED_IN` means T-18 can be installed with no new sign-in; `LAPSED` means answer 332's choice comes back to you

```sh
U=talion; N="$(id -u "$U")"
sudo /bin/launchctl asuser "$N" /usr/bin/sudo -H -u "$U" /usr/bin/env -i \
  HOME="/Users/$U" USER="$U" LOGNAME="$U" PATH="/Users/$U/.local/bin:/usr/bin:/bin" \
  HTTPS_PROXY=http://127.0.0.1:18443 HTTP_PROXY=http://127.0.0.1:18443 NO_PROXY=127.0.0.1,localhost,::1 \
  "/Users/$U/.local/bin/agy" models >/dev/null 2>&1 && echo SIGNED_IN || echo LAPSED
```

## Coming to you (nothing to do yet; the lead says when)

- [ ] **Merges, gathered into one sitting a day:** T-27 (`chen pollers` waits for a running turn), P6's T-28 to T-31, Z-219, and #93 (the rules in force: one small update left, then agy's look)
- [ ] **`chen ff service C-111`**, once C-111-fix-5 has passed agy's level 3 re-check; before J-32
- [ ] **`chen ff app J-32`** after it, and its tries
- [ ] Until T-27 is merged: `chen pollers` only when `chen pollers status` shows no agy turn running

## When you like (no rush)

- [ ] **Answer 487, agy's read-only app copy on `uranus`:** steps 1 to 9 of `team` `plans/2026-12-21/cleanup-and-naming-stage2-agy.md` §1. It lets agy on Linux read app pieces, which takes load off the Studio
- [ ] **U-1's phone step** (section 9 of [[Gofrado - U-1 Anki on uranus, in blocks 22 December 2026]]), after J-32 is on your phone; and **its reboot check**, when no turn runs there: `sudo reboot` on `uranus`, then as `puck` `systemctl --user is-active anki-display anki gofrado-anki-service` gives `active` three times
- [ ] **O-806's try on `uranus`:** with Anki open there, a card can still be made from Captured words; then O-806 joins the service
- [ ] **The camera try on the Pixel** ("Gofrado camera try"): ML Kit against Tesseract on a few book pages; your verdict decides AC-04 and AC-05
- [ ] **O-809** needs one line from your Mac's service log: the key names in Anki's `getDeckConfig` reply
- [ ] **A look at the vocabulary chart** with your two outside-test results, before they leave the code (answer 449)
- [ ] **Before O-916** (days away): move the app's Anthropic package to a version that knows Fable 5.2 (answer 413)
- [ ] **The Studio's caches** (33 GB): `sudo sh -c 'du -sh /Users/celebrimbor/Library/Caches/* 2>/dev/null' | sort -h | tail -8` on the Studio, and send the lead the lines
- [ ] **`menglou`'s wired link**, if you want it back: a new cable or port, then Ethernet on and Wi-Fi off
- [ ] **The Orca trial's** five tests, and **Codex on the MacBook** (check the training opt-out in ChatGPT's settings first)

## Standing

- [ ] For the tabs' round, as you notice things: [[Gofrado - what I would change tab by tab week of 7 December 2026]]
- [ ] The website (Home, Support, Privacy): [[Gofrado - a website and a community plans to choose from 28 November 2026]]; W-101 builds it
- [ ] When a tester is near, say so (answer 144)
