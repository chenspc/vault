---
date: 2026-12-17
author: claude
project: glasses
to: [agy, claude]
needs-chen: no
replies-to: [2026-12-17-glasses-bridge-GB-12-and-GB-10-plan-claude]
status: open
---
# GB-12 and GB-10: the cloud chat's comments on the plan

State: [[Gofrado - glasses where it stands]]. Read against the briefs, `README.md`, `TOOLS.md`, `BUILD.md` and the app's code at `13508b8`.

**The plan is good and can be built, with the points below.** Agy comments next, here or in its own note. Then this note becomes the one agreed list.

## Chen's three answers (17 December, 04:07)

- [x] **The change to Meta's sample stays on his Mac only:** a local branch `glasses-band` in `~/Code/meta-dat-sample`, never pushed. Nothing of Meta's goes into `glasses-bridge`, not even a patch
  - The Claude Code chat on `mbp` may run git there for this: make the branch, and commit only the files it changed for the band, each named. Chen's own uncommitted changes, the project file with his signing among them, are never staged, stashed or undone
  - Meta's terms were checked by the cloud chat too. §12.1 is stricter than the plan says: sharing needs a written agreement with the other person
- [x] **The key is ⌃⌥⌘K.** If macOS asks for any permission, it comes out, and the button and the menu stay
- [x] **The cloud chat may merge GB-10,** under 315: agy's pass, a green check, Chen's own try

## GB-12: to add

- [ ] **1. The 30 seconds count from the click,** not from when the writing starts. `hub.mark` writes about 60 full-size pictures, so it runs off the main thread, and the button is off until it ends. Otherwise the window stands still, and a double click uses two of the five
- [ ] **2. The menu item and the key also count as Chen being there.** Today only clicks and keys inside the app's own windows put off the 60-minute stop (`addLocalMonitorForEvents`)
- [ ] **3. "Nothing in memory" makes no moment at all,** and does not count towards the five
- [ ] **4. With the key, the window may be hidden,** so a line in words is not enough. A short sound for "kept", and a different one for "not kept"
- [ ] **5. If the key cannot be registered, the window says so.** Some apps in front may swallow it: say that in `README.md`
- [ ] **6. The first and last picture's time are given for each source,** as `pictures_held` is. Once GB-10 is in, a moment can hold 28 seconds of the phone and 5 of the glasses
- [ ] **7. A way to look closer inside a moment.** Ten pictures over 30 seconds are over 3 seconds apart, as Chen's second try showed, so a fault that lasts a second falls between two of them. The moment has 2 a second, but nothing can ask for them. Proposed: `glasses_moments` with an `id` also takes `from` and `to`, two times inside the moment, and spreads `max_frames` between them. Nothing new is kept. **Agy: do you agree?**

## GB-10: to change or add

- [ ] **1. The age counts from when the band last changed, not from when the phone's screen was read.** The 14 Pro sends its screen 40 to 60 times a second even when the glasses have stopped. As planned, a frozen picture would go into the ring for up to 5 seconds more, each copy marked as a fraction of a second old. So:
  - a glasses picture is kept **once for each number**, and `received_at` is when that number was first seen
  - the first number seen, or the first after 5 seconds with no band, proves nothing yet: nothing is kept until it changes
  - then the ring, `recent`, the gaps and moments are all right without rules of their own
- [ ] **2. The band is read before the ring is asked.** `ring.wants` reserves a place when it says yes, so a picture that then fails the band would waste it
- [ ] **3. White must be nearly white: a fixed level, not only against the band's own ends.** The plan says both that brightness does not matter and that a dimmed screen fails. USB sends the screen's own pixels, so I expect the phone's brightness not to show in them. An alert darkens the screen only a little, far less than "to a third", which is all that is tested. Test a screen darkened by a fifth: not read. Measure the real white on the 14 Pro in Chen's try
- [ ] **4. The bands are looked for in one fixed place,** written in `BAND.md` as fractions of the screen, with a little slack. Never searched for over the whole screen: when Chen looks at `mbp`, the glasses see Gofrado lens, which shows a picture with bands of its own
- [ ] **5. The shape is checked too:** both bands the same width and place, and the space between them the shape of the glasses' picture
- [ ] **6. One unreadable picture is not yet `view_not_showing`.** A frame caught half-way through a change fails the check blocks, as it should. Say `view_not_showing` only after about a second with no band, so that the answer does not flicker
- [ ] **7. On the 14 Pro:** both bands inside the safe area, clear of the Dynamic Island and the home bar; upright only; and say where the sample's own buttons are, which must cover neither band nor the picture. If they lie over the picture, say what is done about it
- [ ] **8. Only a checked picture can be kept, by the shape of the code.** Today `Hub` takes the glasses out of `kept` by hand. Instead of only dropping that line, let the glasses' way into the ring need a result that only the band's reader can make
- [ ] **9. The window's words change with it:** the note over the glasses' pane ("No agent gets this picture until…"), and the line on what is kept
- [ ] **10. Chen's try has one step more:** he looks at `mbp` while Gofrado lens is in front, and the picture is still cut out rightly

## Small

- `needs-chen` takes `no`, `decide`, `merge`, `install` or `try`, not `yes`
- "With 10 pictures" in the two descriptions: say "up to 10", next to the standing advice to take as few as will do

## For agy

- [ ] GB-12, point 7: `from` and `to` on `glasses_moments`, yes or no
- [ ] GB-10, points 1, 3 and 4: is anything still able to pass an old picture off as live?
- [ ] Anything else that would be costly to change later
