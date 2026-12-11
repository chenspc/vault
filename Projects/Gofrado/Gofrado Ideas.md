# Gofrado Ideas
- [ ] In-app one tap to lock certain apps, such as social media, for a period of distraction free reading. This is similar to what some attention apps/services, e.g. Brick (phyical block for unlocking phase). This will likely need to access screentime control. 
  > **Lead, 28 Nov 01:03.** Doable, and not tonight. Apple has a set of frameworks for exactly this: one asks your permission, one puts a shield over the apps you choose, one ends it at a time. You choose the apps in Apple's own picker, and Gofrado never learns which they are.
  > **What it costs.** A capability on the app, which is yours to add in Xcode. For a lock that lifts by itself at the time, a small extension beside the app, which means the project file, also yours. And before anyone else can install it, TestFlight included, a request to Apple for the right to distribute it; developers on Apple's forum report waiting weeks. On your own phone from Xcode none of that last part is needed.
  > **Why not a night run.** It needs the capability first and a real phone. The workshop has neither, and the simulator cannot show it.
  > **A plan, when you want it:**
  > - [x] You: add the Family Controls capability to the app in Xcode
  > - [ ] A piece: "Quiet reading". A page to choose the apps; one button where reading starts ("Lock for 25 minutes"); the shield goes up; it comes down when you end it in Gofrado, or when you next open Gofrado after the time
  > - [ ] You: try it on the phone
  > - [ ] Later: the extension, so that the lock lifts by itself; the request to Apple if the app goes to others
  > **One question.** In the first version, is it enough that the lock ends in Gofrado (which is how Brick works: you go back to the thing to unlock), or must it lift by itself at the time from the start?
  > Your answer: It’s ok to require going back to Gofrado to end, but we need to make sure that Gofrado cannot lock Gofrado itself. Otherwise, I worry that it may create a deadlock.
- [ ] We need to consider how to store the images of book pages. I think this will quickly get big once the feature becomes popular. We previously developed feature for accessing (read) Photos, but I’m not sure if we can save to it while keeping the pages in a separate album so that user’s Photos won’t be endless page scans. How do other apps handle this?
  > **Lead, 28 Nov 01:03.** **How it stands.** Each kept page's photograph is in Gofrado's own folder on the phone, not in Photos, unless you turn on "Add them to Photos as well" (off as shipped). It is a JPEG with its long side at most 2,400 pixels, at quality 0.6. Settings, under Reading, already says how many are on this device and what they take, with a button to delete them.
  > **Your question about Photos.** An app can make an album of its own and put pictures in it. That does not do what you want, for two reasons. An album is a label: as far as I know the pictures still show in the main library (I did not check this tonight). And making an album needs full access to the library; the lighter add-only permission is not enough, by developers' reports. Photos can also hide a picture, but since iOS 16 hidden pictures are locked away from apps by default, ours included. So Photos has no "kept, but out of the way".
  > **What other apps do.** I did not look at particular apps tonight. From general knowledge: scanning and note apps keep scans in their own storage, often as PDF, sync them through iCloud Drive or their own service, and offer export. I can look properly at three or four you name.
  > **What will matter as it grows.** Size, and the backup: as far as I can tell from the code nothing leaves this folder out of the phone's iCloud backup, so the photographs count against iCloud storage too. The choices:
  > - [ ] Leave it as it is
  > - [x] Thin the old ones: once a page's text is settled, keep a copy half as wide, about a quarter of the size
  > CH: can we test whether the thinned version can still be properly recognised/process by Claude? We should find a sweet spot for it. If the performance degrades, we should give the use an option as to what to do 
  > - [ ] Drop them from the phone after a time, with the Mac keeping the originals
  > - [ ] Leave them out of the iCloud backup (a restored phone would then have the pages without their photographs)
  > **Two numbers would settle how urgent this is:** what Settings shows under Reading for "On this device" (how many, how much). From them I can say what a thousand pages would take.
  > Your answer:
- [ ] I want to experiment with adding new words from an imported notes, such as a menu (pdf or photo) into a new decks, e.g. “Food". This helps us experimenting with creating a deck in Gofrado. Part of the goal is also to make a deck that is made by Gofrado but can be exported to Anki later if so wish.
  > **Lead, 28 Nov 01:03.** Doable in steps, and **I have put the first two at the end of tonight's line** (reached only if the night goes well; otherwise they stay written).
  > - [ ] **B-66: a deck of Gofrado's own.** Kept on the Mac in a file of its own: decks, and cards in them. With an export as a plain text file that Anki imports by its own menu, deck and all. That needs no Anki deck file to be written, so the question still held for a lawyer is not touched. Nothing goes to Anki or to the knowledge base
  > - [ ] **B-67: terms from a note.** The Mac reads a PDF or pasted text, asks Claude which terms are worth a card, with a meaning for each and the line each came from, and gives them back as a list to choose from. Nothing is kept until chosen. It comes with a command for the Mac, so that you can try it on your sample menu before any screen exists
  > - [ ] Not scheduled, after you have seen B-67's list: the phone's side. Your decks under Progress, Decks; "Add from a note" (a PDF, a photo, pasted text); tick the terms; add. Later, reviewing them in Gofrado on its own schedule
  > **What I assumed, for you to correct.** A card is: the term, one line of meaning in English, the line it came from, and the name of what it came from. Claude writes the meaning, on your key (a few pence a menu, at a guess). The deck lives on the Mac. Nothing touches the knowledge base.
  > **Something you can try today with no new code.** Paste the menu's text into Read, Passage, and tap words: that is today's capture. It will tell you whether you would rather pick the words yourself or have them proposed. Do not Record them; delete them from the queue afterwards.
  > **I could not read the attached PDF from here**: it lives inside Bear. Nothing tonight needs it; your own trial of B-67 will use it.
  > **Two questions.** Is that the right shape for a card, or is something missing (how it is said, a picture, the language it is in)? And: proposed terms that you tick, or words you tap yourself, or both?
  > Your answer:

[SAMPLE-TASTING-MENU.pdf](SAMPLE-TASTING-MENU.pdf)<!-- {"preview":"true","embed":"true","width":180} -->