# Gofrado: waiting for you
#gofrado/start

**Kept by the Claude lead** (https://claude.ai/code/session_01AyWSDZnVPQVfNzDM6NvZyT). Only what is yours to do or answer. The note as it stood before this clean-up, whole: [[Gofrado - waiting for you as it stood until 23 December 2026 archive]]. The tries: [[Gofrado - Must try, still open, 23 December 2026]].

==Last brought up to date: 23 December 2026, 00:41 UTC, by the Claude lead==

## Where the run stands

- **Run 34 is open until 23:00 on 23 December.** Its main line is P6 (one queue for every worker): three of its four remaining parts are being built or are built (T-28, T-29, T-30); none is merged
- **The next release, J-32, passed its review and is held for question 1**

## Six questions, to clear the next two days

A bare "yes" takes the suggestion; "yes to all" takes all six.

**1. J-32: hold it, or release it at 07:00?** The Mac writes its reading times without an offset, and J-32's phone copies them as they are, so a piece first opened on the Mac never counts as read on the phone.
- (a) Hold J-32 until the fix is in it: the phone gives the Mac's times the Mac's offset as they arrive ("way B", signed by agy before it is built). You install once, and no phone holds a record that needs mending. The J-32 tries and U-1's phone step wait with it
- (b) Release at 07:00 knowing this; the fix follows, with a one-time mend of the records your phone made meanwhile

> [!NOTE] Claude
> My suggestion: (a). The workshop loses nothing: app pieces already build on J-32's branch (answer 510). Either way, please do not run `chen ff service C-111` until I say C-111-fix-4 has passed.

Your answer:

**2. Has any of your phones or iPads run a build newer than 0.67.0?** Only such a build can hold those reading records.

> [!NOTE] Claude
> I expect "no": 0.67.0 is the last release. If "no", the fix needs no mend for question 1 (a).

Your answer:

**3. May the run go on until 23:00 on 25 December?** Run 34 ends tonight at 23:00, and a run opens or goes on only at your word.
- (a) Yes: run 34 goes on to 23:00 on 25 December, new pieces until 22:00, with this lead chat; the channel's turn caps go from 200 in all (100 a family) to 500 (250 a family), since about half are used
- (b) It ends tonight, and the workshop rests until you open run 35

> [!NOTE] Claude
> My suggestion: (a). This is the one that stops everything if it is not answered.

Your answer:

**4. What do the workers build once P6's parts are checked?** P6 then waits for your merges and installs.
- (a) Only what you have already approved: on the Studio, the open app chains (M-202, O-706, question 1's fix), then the next pieces of your 20 December designs; on Linux, Android's Wave 2 and the website (W-101)
- (b) Something else first (say what)

> [!NOTE] Claude
> My suggestion: (a). P6's changeover day (answer 503) then waits until you have a clear hour, on 26 December or later; nothing else depends on it.

Your answer:

**5. May the lead merge Android pull requests that hold only briefs, specification and test vectors?** The next four Android pieces (A-418 to A-421) cannot start until such a pull request is on `android` `main`, and today that merge is yours.
- (a) Yes, once the other family has checked it; anything that touches the app's code stays yours
- (b) No, you merge them

> [!NOTE] Claude
> My suggestion: (a). Otherwise Android stops after A-417 until you merge.

Your answer:

**6. The hand-over between lead chats (your question of 22 December): both leads now agree. Yes to it?** One manual for both leads, a small read-only script that prints the live state, one short judgement file each, and the lead chats renewed one at a time, never both within six hours. agy adds that the old chat writes nothing more once the new one has signed. (`plans/2026-12-23/lead-handover-standard-claude.md`; `letters/2026-12-22-lead-handover-agy.md`)

> [!NOTE] Claude
> My suggestion: yes. It is the least urgent of the six.

Your answer:

## If you have ten minutes

- [ ] **Is agy still signed in on the Studio?** As your admin user on the Studio, paste the whole block. It changes nothing and prints one line, `SIGNED_IN` or `LAPSED`; send me that word. `SIGNED_IN` means T-18 can be installed with no new sign-in; `LAPSED` means answer 332's choice comes back to you

```sh
U=talion; N="$(id -u "$U")"
sudo /bin/launchctl asuser "$N" /usr/bin/sudo -H -u "$U" /usr/bin/env -i \
  HOME="/Users/$U" USER="$U" LOGNAME="$U" PATH="/Users/$U/.local/bin:/usr/bin:/bin" \
  HTTPS_PROXY=http://127.0.0.1:18443 HTTP_PROXY=http://127.0.0.1:18443 NO_PROXY=127.0.0.1,localhost,::1 \
  "/Users/$U/.local/bin/agy" models >/dev/null 2>&1 && echo SIGNED_IN || echo LAPSED
```

## Coming to you (nothing to do yet; the lead says when)

- [ ] **Merges, gathered into one sitting a day:** T-27 (`chen pollers` waits for a running turn), P6's T-28 to T-30, Z-219, and #93 (the rules in force: one small update left, then agy's look)
- [ ] **`chen ff service C-111`**, once C-111-fix-4 has passed agy's level 3 re-check
- [ ] **`chen ff app J-32`** and its tries, by your answer to question 1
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
