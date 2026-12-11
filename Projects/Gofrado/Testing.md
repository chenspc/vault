# Testing
### These block the next steps
- [x] **Try what exists, or keep building.** As far as I know nothing since 0.6.0 is deployed and no screen written since 13:40 has been built; 31 of the 50 Swift files have never met a compiler.
  - [x] (a) Stop adding: build for the Duo, fix, deploy 0.11.0, then the iPads, then the Mac.
  - [x] ~~(b) Keep adding first.~~
  - [x] I recommend (a).
- [ ] **Who the app is for.** Only you, or other people one day through the App Store. Everything so far assumes one person with one Mac, one Bear and one knowledge base. This decides 3 and how Anki is brought in. It is yours to say.
- [ ] **Apple Developer Program.** Free signing lapses every seven days on each device, and there would be six: the Duo, the 14 Pro, three iPads and the Mac. I recommend joining before the app goes on five more devices.
- [ ] **How one device serves as another’s camera.** Apple provides this from an iPhone to a Mac only, so elsewhere the app must do it.
  - [ ] (a) The camera device reads the page itself and sends only the text through the Mac service. This is the quickest and keeps your text-only rule; its own screen is the viewfinder, and the shutter works from either device.
  - [ ] (b) It sends pictures or a live view to the bigger screen. You get a viewfinder there, but pictures cross the network and there is far more to build.
  - [ ] I recommend (a).
- [ ] **Building cards.** Either it stays with the reading-note skill in Claude on the plan, as now, or it runs from the app on API credits. I recommend staying for now.

⠀Choices I made that stand unless you change them
- [ ] Recording in the knowledge base and rating Anki cards from the app both exist. Both write to your real data, each only on your tap. Keep them, or hold them back from the next deploy.
- [ ] A photograph can go to Claude as a second attempt at a page, asked each time.
- [ ] The word of the day falls back on the knowledge base when the queue is empty.
- [ ] Suggested words are highlighted, not pre-selected, starting from band 8.
- [ ] A new book’s Bear note is tagged #reading.
- [ ] A thought about the coming morning goes under “Tomorrow carryover”.
- [ ] An article with no date takes the day it was read. Captures are not copied into Bear book notes; “Words from News” is undecided.

⠀These can wait
- [ ] Which further streaks.
- [ ] What the reading companion gets next: concepts, a drawn map, chapter summaries.
- [ ] Whether a phrase’s dictionary form is proposed for you, and by what.
- [ ] Whether “Follow the fold” replaces the plain layout, once tried.
- [ ] Whether and when the service moves to the Mac Studio. More devices will lean on it now.
- [ ] Whether the daily-note skill’s capture reference should point at this endpoint.
- [ ] Whether to drop visionOS from the Xcode target.
- [ ] The knowledge base redesigned for the app.
