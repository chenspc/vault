# Duo: Apple Developer Program, names and family testers (to decide)
#gofrado/duo

*From the Duo chat of 22 November 2026, 12:00 to 13:46, written up by Claude. What is said here about Apple and Tailscale was checked against their documentation and developer forums that day (links at the end). Where something was not certain, the note says so.*

## Decisions to make

- [x] Join the Apple Developer Program: as an individual (quick) or as an organisation (needs a company and a D-U-N-S number).
- [ ] The bundle ID prefix to keep, whatever the brand becomes.
- [ ] Testers: TestFlight (easy for them, but fixes the bundle ID to this account) or ad hoc (loose, fiddlier for them).
- [ ] A family tester: Option 1, a second account on your Mac, or Option 2, their data in their own iCloud (section 6).
- [ ] If Option 1: which visuals to share and whether they may change them; whether their data goes into your nightly backups; a monthly cap on their Claude use.
- [ ] Before the first App Store sale of anything: the seller is you, or a company.

## 1. What the Developer Program gives Duo

- **No weekly reinstall.** Apps signed by the free Personal Team stop opening after 7 days; profiles for a paid team last about a year.
- **Push notifications.** Personal Teams cannot have the Push Notifications capability, which is why the Mac cannot wake the phone today.
- **iCloud.** Also unavailable to Personal Teams.
- **Putting the app on anyone else's device** (TestFlight, ad hoc, the App Store) needs membership.
- **Cost:** 99 USD a year, charged in local currency.
- For you alone, it is push, iCloud and the end of weekly reinstalls. With a family tester, it is also the only practical way to get the app onto their phone: without it, their copy would have to be reinstalled from your Mac every week.

## 2. What would change in Duo after joining (most valuable first)

### Notifications: push for "At once"; the phone still schedules digests

- Topics set to At once are pushed by the Mac when the notice is posted: "Cards made" arrives when the run ends, not at the next check-in.
- Digests are still scheduled on the phone itself. A push needs the Mac awake at that minute; a digest already scheduled on the phone fires even if the MacBook is asleep at 08:00.
- The Shortcuts automations (Check Duo notices at 07:55 and 17:55) go. Instead, the Mac sends a silent push a few minutes before each digest and the phone refreshes it. Silent pushes are not guaranteed to arrive, so the scheduled copy stays as the fallback.
- A notice's `key` becomes its push "collapse id": "12 words wait" changes to "13 words wait" in place instead of stacking.
- What stays as built (service 0.31.0, built on 22 November, not yet installed): the planner, the rules, the check-in.
- What is new:
  - The phone sends its device token at each check-in.
  - The service gets a push sender. Its key file (a .p8 from Apple) sits beside the env file: you put it there, and Claude never reads it.
  - Each token is stored with its push server: builds from Xcode use Apple's test (sandbox) server, TestFlight and App Store builds the live one.

### Keep the server awake

- On the MacBook: System Settings, Battery, Options, "Prevent automatic sleeping on power adapter when the display is off".
- Later: moving the service to the Mac Studio becomes more attractive.

### Live Activities for long jobs

- Make cards (and later scans and PDF reads) on the lock screen and in the Dynamic Island, updated by the Mac through push, instead of the Cards screen asking the Mac every 1.5 to 3 seconds. Updating a Live Activity from a server needs the Push Notifications capability.
- A job started on the Mac, such as the Friday Our Oxford sync, could start one on the phone (remote start needs iOS 17.2 or later).
- It suits using the Duo with only its outer screen, since it shows on the lock screen.
- The cost: a widget extension, the project's first new target.

### Treat the phone's data as permanent

- With installs lasting a year, "reinstall to fix it" is no longer the safety net. The phone's own stores (waiting captures, visuals kept on the phone, Our Oxford ticks not yet sent) need versioned formats and upgrade code.

### iCloud: little, and never as the master copy

- Worth doing: sync small settings across the phone, the iPads and the Mac app.
- Maybe: an iCloud outbox for captures, if they ever get stuck.
- Not doing: moving the master copy into iCloud. It would cut against the rule that data stays exportable and independent of the app, and the Python service cannot easily read a private iCloud database (my understanding; not checked).
- iCloud is the likely route for people without a Mac server: Option 2 in section 6.

### TestFlight later, not now

- Useful for the iPads and for other people. Builds last 90 days.
- This autumn, developers have reported TestFlight builds expiring early and new builds that will not install. Installing from Xcode stays the main route for your own devices.

## 3. Before switching the team in Xcode

> [!WARNING]
> The app may need a new bundle ID under the paid team: `com.chenhuangpersonalteam.Duo` was made for the Personal Team, and it is not certain it can be registered again. With a new ID, the phone treats it as a separate app. Even with the same ID, a change of signing team may mean deleting the old app first (also not certain). Either way, expect to re-enter the token: the keychain is tied to the team.

- [x] Open Capture so that waiting captures are sent.
- [x] Open Visuals so that Our Oxford's waiting ticks reach the Mac.
- [x] If "Add them to Photos" is off, copy any page photographs kept only in the app. **Done for you by the lead chat, 24 November 01:01:** the 126 photographs (194 pages) and their list are on the Mac in `~/Code/Duo/Bench/phone`, which is in neither git nor Dropbox, and nothing went into Photos. Putting them back into the new app is briefed to the builder (B-04, item 9); until then old pages show without their photograph, and nothing else is affected.
- [x] Note the settings changed on the phone (highlighter, fold, page photographs, second looks).
- [ ] Afterwards:
  - [ ] Re-enter the address and token.
  - [ ] Allow Health and notifications again.
  - [ ] Keep the visuals you want on the phone again.
  - [ ] In Settings, Notifications, under "The same device before?", tap **Take the place of iPhone** (since 0.34.0 this replaces removing the old device by hand).
  - [ ] In each of your five shortcuts, delete the app's action and add it again from the new app: section 7 of "Gofrado: the Shortcuts, set up and tested (23 November 2026)".

## 4. Team name, app name and branding: what can change later

| What | Can it change later? | How |
|---|---|---|
| Name under the icon, icon, look | Yes, any time | In the next build |
| App Store name, subtitle, screenshots, description | Yes | With each version submitted; a name cannot be in use by another of your apps |
| Seller (team) name, as an individual | No: it is your legal name | Becoming an organisation changes it |
| Seller name, as an organisation | Yes | Ask Apple, with business documents; the new name shows on all your apps |
| Individual to organisation | Yes, by request | Reported to take weeks or more; the Team ID is not guaranteed to stay; organisation back to individual appears not to be offered |
| Bundle ID | No | Fixed once the App ID exists; after a build is uploaded, only a new app record gets a new one |
| SKU | No | Internal only, never shown |

- **As an individual:** your personal legal name is listed as the seller. A brand cannot go in the name fields: enrolment is delayed if it does.
- **As an organisation:** it must be a legal entity (Apple does not accept trade names), and the entity's name is the seller. It needs a D-U-N-S number: up to 5 business days from D&B, then up to 2 for Apple.
- **EU trader information:** a trader selling in the EU has contact details verified and shown on the App Store page. For an individual: an address (a P.O. box is allowed), a phone number and an email address. For an organisation: the address on its D-U-N-S record, its registered address, which need not be your home.
- **Suggested:**
  - Enrol as an individual now. Duo is not for sale, so its seller name does not matter.
  - Choose a bundle ID prefix you would keep whatever the brand becomes.
  - Decide you or a company before the first App Store submission of anything for sale; if a company, start it and the D-U-N-S number early, and allow for the conversion being slow.

## 5. Letting people you know test, before the individual-or-company decision

Testing does not depend on that decision: builds can be shared as soon as you are enrolled as an individual.

- **TestFlight**, easy for testers: they get an email or a link and install through Apple's TestFlight app.
  - External testers, the usual way for friends and family: up to 10,000 per app. The first build added to a group goes to App Review, and a short beta description and a feedback email are needed.
  - Internal testers skip that review, but must be members of your account with a role, which is awkward for friends.
  - Builds last 90 days.
- **Ad hoc**, loose: you register each tester's device ID. No App Store Connect, no review. Up to 100 devices per product family per membership year. Fiddlier for testers: they install with Apple Configurator or Xcode's Device Hub.
- **The catch with TestFlight:** once a build is uploaded, even only for TestFlight, its bundle ID is locked to that account until the app has been released on the App Store and transferred. Converting this same account to an organisation should keep its apps and bundle IDs (the account stays the same). Opening a separate company account would mean a new bundle ID, and testers starting again in a new app, without their data. Ad hoc creates no App Store record, so nothing is fixed.
- **Suggested:** TestFlight with friends if you would convert this account; ad hoc for a few people if you might open a separate company account.

## 6. A family tester without an always-on Mac

Duo's Mac service is single-user throughout: one token, one data folder, and your Bear, knowledge base and Anki wired in. A tester without a Mac needs a server that is not theirs. The real decision is where their data lives.

| What | Option 1: a second account on your Mac | Option 2: their data in their own iCloud |
|---|---|---|
| Their data | On your Mac, kept apart by the app; you could technically read it, and it is in your backups unless excluded | In their private iCloud; you cannot read it |
| Sharing visuals | Permission records on your Mac | iCloud's own invitation step, which they accept |
| Claude and the dictionary | Through your Mac, on your key | Through your Mac, which keeps nothing of theirs |
| Depends on your Mac | For everything | Only for lookups and Claude |
| Work | Least | Each feature they use rebuilt to keep its data on the phone |
| Towards a release to others | A step (per-person data, permissions) | The likely shape of a release |

**Suggested:** Option 1 for testing, with their data laid out so that it can move to Option 2 later.

### Option 1: what changes in the service

- **People and tokens:** a list of users (you as owner, them as member), each with their own token; an invite QR code shown on your phone, which they scan; any token can be withdrawn.
- **Every route knows who is asking:** all existing routes become yours only; member routes are opened one by one; a test walks every route and fails if a member can reach one that is not on the member list, so nothing gets exposed by accident later.
- **Their own data:** a folder of their own for captures, reading, streaks, notices and library.
- **What each person can use:** the service tells the app. Yours only: Bear, the knowledge base, Anki, Make cards, your PDFs and scans.
- **Sharing visuals, with permission either way:**
  - You share a visual, as view-only or view-and-change.
  - Or they tap "Ask to see", which reaches you as a notice to approve; with push, you approve from the notification.
  - Changes keep their author, so you can both tick Our Oxford.
  - Revoking access removes it from their phone at their next check-in.
- **Claude costs:** their calls run on your key, with a monthly cap and a log per person.
- **Notices per person:** their own topics and devices.
- **Backups:** decide whether their folder goes into the nightly Dropbox archive.

### Option 1: what changes in the app

- Onboarding by the invite QR code: no address or token to type.
- What they do not have is hidden. What they do have:
  - their own Today (streaks, the day's reading, notices; no Bear);
  - Capture into an inbox in the app;
  - Read, with word lookups and Claude's explanations, and their own word list, exportable;
  - streaks, with exercise from their own Health;
  - notices;
  - the visuals shared with them.
- Visuals: "Shared with you" and "Ask to see"; for you, Share and the requests.
- What they would not have: Bear capture and the daily note, the knowledge base, Make cards and Anki, your books' PDFs and scans, the CZUR camera.

### Their set-up (no Mac, no API key, nothing to pay)

- [ ] An iPhone or iPad on iOS 27.2 or later, the app's current minimum (lowering it is possible, but may need work).
- [ ] Their own Apple Account.
- [ ] Tailscale, signed in with their own free account, accepting your share of the Mac. A shared machine is visible only to the person it is shared with, and it is quarantined: it can receive their connections but cannot start connections into their network.
- [ ] TestFlight, accepting your invitation (or, for ad hoc, they send you their device ID).
- [ ] In Duo, scan your invite QR code.
- [ ] Optional: allow notifications, and Health for the exercise streak.

### Your set-up

- [ ] Keep the Mac awake and online: their app depends on it too.
- [ ] Tailscale: share the Mac with their account, and limit shared users to the service's port (an access rule with `autogroup:shared` as the source and the Mac's port 443 as the destination). Funnel stays off.
- [ ] Check that the Mac's address answers from their phone once shared (not tried).
- [ ] In Duo: create their account, then share the visuals you choose.
- [ ] Decide on backups, and on their Claude cap.

### Option 2, for later

- Their captures, reading, streaks and notices in their own private iCloud; visuals shared through iCloud's invitation step; your Mac does only the work that keeps nothing (the dictionary, Claude).
- More private (you cannot read their data), less dependent on your Mac, and the shape a release to people without a Mac server would take.
- Each feature they use needs a version that keeps its data on the phone.

## 7. Questions to answer when deciding

- [ ] Who will test, and on which device and iOS version?
- [ ] Which visuals to share, and may they change them (Our Oxford)?
- [ ] Their data in your nightly backups: yes or no?
- [ ] A monthly cap for their Claude use?
- [ ] TestFlight or ad hoc?
- [ ] When to decide you or a company, and is a company likely at all?

## Order of work, once decided

- [ ] Enrol; switch the team and the bundle ID (section 3).
- [ ] Push: device tokens, the sender, the silent refresh before digests (the notices design is `claude/duo-notifications.md` in the Exploration project).
- [ ] If a family tester: people and tokens with the route test; their data folder; features per person; visual sharing.
- [ ] Live Activities for Make cards.

## Sources

- Personal Teams, push and iCloud: https://developer.apple.com/forums/thread/811929
- How long profiles last: https://developer.apple.com/forums/thread/712540 and https://developer.apple.com/forums/thread/786762
- The fee: https://developer.apple.com/support/enrollment/
- Distributing to others needs membership: https://developer.apple.com/wwdc19/304
- Live Activities updated by push: https://developer.apple.com/documentation/activitykit/starting-and-updating-live-activities-with-activitykit-push-notifications
- TestFlight: https://developer.apple.com/help/app-store-connect/test-a-beta-version/overview-of-testflight/ and https://developer.apple.com/testflight/
- TestFlight problems this autumn: https://developer.apple.com/forums/thread/841782
- Ad hoc and the device limit: https://developer.apple.com/help/account/devices/devices-overview
- A bundle ID locked after TestFlight: https://developer.apple.com/forums/thread/821955
- App transfer criteria: https://developer.apple.com/help/app-store-connect/transfer-an-app/app-transfer-criteria
- The seller name for individuals: https://developer.apple.com/help/account/membership/program-enrollment/
- D-U-N-S numbers: https://developer.apple.com/support/D-U-N-S/
- Changing account details, and individual to organisation: https://developer.apple.com/help/account/manage-your-team/update-your-account-information/
- Conversion delays: https://developer.apple.com/forums/thread/740208; the Team ID after conversion: https://developer.apple.com/forums/thread/852873
- The bundle ID and the SKU: https://developer.apple.com/documentation/xcode/changing-the-bundle-identifier and https://developer.apple.com/help/app-store-connect/reference/app-information/app-and-compliance-information
- EU trader information: https://developer.apple.com/help/app-store-connect/manage-compliance-information/manage-european-union-digital-services-act-compliance-information
- Tailscale sharing: https://tailscale.com/kb/1084/sharing and https://tailscale.com/docs/features/sharing