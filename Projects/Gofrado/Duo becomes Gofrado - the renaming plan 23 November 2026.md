# Duo becomes Gofrado: the renaming plan (23 November 2026)
#gofrado/name

*From the lead chat (Claude Fable 5.2). You chose the name on 23 November. This plan changes what people see and the identifiers Apple fixes for good, and leaves the inside alone. Tick as you go. Your steps in the developer portal and in Xcode are in section 5 of "Duo: push notifications, the plan and your steps"; this note says what to enter there, and in what order.*

## The principle: Gofrado outside, Duo inside

**Changed on 24 November:** you decided that the inside is to say Gofrado too, in time and with no hurry. The plan for that is "Gofrado: renaming the inside, the plan (24 November 2026)". Until its stages are done, the table below describes how things are.

| Layer | Examples | Now |
|---|---|---|
| What people see | The name under the icon and in the Mac's menu bar, the App Store name, the words on screens and in notifications, the permission texts, the Shortcuts actions | Becomes Gofrado |
| What Apple fixes for good | The bundle ID, the App ID, the app record | Chosen once, now |
| The inside | `~/Code/Duo`, the Xcode target and scheme, `duo-service`, the `DUO_` settings and the env file, the service's data folder, `duo://` links, the Project notes and Bear notes named "Duo" | Stays Duo, as the project's working name |

Why the inside stays: renaming it would touch the build watcher, the deploy script, the env file that only you edit, the sandboxes of three chats and every note they read, in a week when two chats are building. Nothing a user sees depends on it. It can be done later, one piece at a time, or never.

## Stage 0. Make sure of the name (you, about half an hour)

Before anything is changed.

- [x] Search the trade mark registers for GOFRADO in classes 9 (software), 41 (education) and 42 (online services). Done by the lead on 23 November: the name is free in those classes; two marks one letter away (GO-FREDO in the EU and the UK, GOfredo in Italy) cover "computer software" and are worth a lawyer's hour before you apply to register. Details: "Gofrado: the trade mark register search (23 November 2026)"
- [x] Domains. Asked of the registries themselves on 23 November (not of a registrar's search box): gofrado.com is taken (registered in 2016 through Squarespace, paid to July 2027). No registration exists for gofrado.app, .dev, .page, .net, .org, .co.uk, .uk, .press, .ink, .pub, .studio or .fr, nor for gofradoapp.com or getgofrado.com. Not checked: prices, and whether a registry holds any of these back as reserved or premium
  - [x] Open gofrado.com to see who uses it
  - [x] Registered on 23 November: gofrado.app and gofradoapp.com
  - [x] Forward gofradoapp.com to gofrado.app, and turn on auto-renew and two-step sign-in at the registrar
- [x] Handle: @gofradoapp taken on X on 23 November, matching gofradoapp.com
- [x] Look once at the profile of @gofrado on X, which someone else holds: is it active, and in what field?
  > it is used by some random person. So it is not available. I registered @gofradoapp instead.
- [x] Decide the bundle ID: `com.gofradoapp.gofrado` (decided 23 November)

**The bundle ID.** It can never change, and no user ever sees it. Your present one, `com.chenhuangpersonalteam.Duo`, was made for the free team, and your own note says it may not register under the paid one.

- My suggestion, now that you own the domains: `com.gofradoapp.gofrado`, which is gofradoapp.com reversed plus the app's name. It follows the usual rule and keeps your own name out of the ID. If the brand changed again it would be a harmless leftover.
- The other way: `com.chenhuang.gofrado`, which depends on no domain.

Earlier I said to keep the name out of the bundle ID. That was while the name was undecided. With the name chosen and checked, using it is tidy and costs nothing.

**Your decision:** `com.gofradoapp.gofrado`, 23 November.

## Stage 1. Apple's side (you)

In the order of section 5 of the push note, with these entries:

- [x] **App ID:** description "Gofrado"; an explicit bundle ID, as decided; capabilities Push Notifications and HealthKit
- [x] **APNs key** (done 23 November, as you told the lead at 18:45; it does not depend on the Business section or on the app record):
  - [x] developer.apple.com, your account, Certificates, Identifiers & Profiles, **Keys**, then **+**
  - [x] Key Name: `Gofrado APNs`
  - [x] Tick **Apple Push Notifications service (APNs)** and click **Configure**
  - [x] Environment: **Sandbox & Production**. Key Restriction: **Team Scoped (All Topics)**. Save
  - [x] **Continue**, then **Register**
  - [x] **Download** the file `AuthKey_XXXXXXXXXX.p8`. It can be downloaded once only
  - [x] Note the **Key ID** (10 characters, also in the file's name) and your **Team ID** (under Membership details)
  - [x] In Terminal: `mkdir -p ~/.config/duo-service/apns && mv ~/Downloads/AuthKey_*.p8 ~/.config/duo-service/apns/ && chmod 700 ~/.config/duo-service/apns && chmod 600 ~/.config/duo-service/apns/AuthKey_*.p8`
  - [x] Keep a second copy of the file in your password manager. Never in Dropbox, a repo or a chat
  - [x] Nothing goes into the env file yet: the lines come with the release of the push sender
- [x] **App Store Connect, a new app record** (done 24 November, 01:19: "Gofrado" is listed under Apps as "1.0 Prepare for Submission", so the name is reserved. No current Apple page gives a time limit; older sources speak of 90 to 180 days, so upload a first build, a TestFlight one is enough, by about the end of February 2027): name "Gofrado"; the bundle ID above; SKU `gofrado-1` (never shown). This is the real test of whether the name is free, and it reserves it. If the name is refused, stop and tell me before anything else changes
  - **The trader question in the Business section (EU Digital Services Act), looked up on 24 November.** It is your own assessment under EU law; this is not legal advice
    - Declaring yourself a trader does not need a company or a D-U-N-S number. As an individual you would give an address or PO box, a phone number and an email address, verified by Apple and then shown on your product pages in the 27 EU stores. Apple's steps also ask for a document that shows the business name and address
    - Apple's own examples: income from the app (paid, in-app purchases, advertising), promoting it to consumers, VAT registration, or making it as part of your trade all point to trader; a hobby app with no intention of selling does not. Apple also says that with TestFlight only, or with no app on the App Store in the EU, you are not acting as a trader there, though a status must still be declared
    - The status can be changed later, for the account (Business, Agreements, Compliance, Digital Services Act) and for each app
    - As things stand (nothing on the App Store, no income), "This is not a trader account" describes the present. It must change before the app is sold or earns anything in the EU
    - When that time comes, start early: developers on Apple's forum report the trader check staying "In Review" for weeks, with the app missing from the EU stores meanwhile. Have ready an address that is not your home, a phone number and an address at gofrado.app
    - Sources: [Apple, DSA trader requirements](https://developer.apple.com/help/app-store-connect/manage-compliance-information/manage-european-union-digital-services-act-compliance-information), [Apple forum, changing the status](https://developer.apple.com/forums/thread/748744)
- [x] Leave Xcode alone for now. The team, the bundle ID and the capabilities change in stage 3, in one go

About the app record: no build is uploaded, so the choice between TestFlight and ad hoc stays open. It does put a record for this bundle ID on this account, which matters only if you later open a separate company account (section 5 of your Developer Program note).

## Stage 2. The app says Gofrado (the builder, after the screen pictures are released)

**Done: reviewed and released by the lead on 23 November at 23:00, as service 0.34.0 and the app.** The builder's report is `_claude/exploration/duo-team/reports/B-05.md`. The brief (`duo-team/briefs/B-05-the-name-gofrado.md`) covered:

- [x] The name under the icon and in the Mac's menu bar, without renaming the target or the Swift module
- [x] The words on screens: 21 lines in 13 files, among them the camera, Health, Photos and notification messages
- [x] The three permission texts ("Duo uses the camera ...")
- [x] The Shortcuts action "Check Duo notices". The spoken phrases already take the app's name by themselves
- [x] The service's words that reach you: the test notice, the camera messages, the content-filter messages, and "Closed out in Duo at ..." in the daily note. Nothing reads that line back, so old notes simply keep the old wording
- [x] One place for the name in the app and one in the service, so that a later change is one line
- [x] The bundle ID no longer written into the code: the Keychain's service name and the two scripts that carry it (`pull_photos.sh`, `screens.sh`) take it from one place
- [x] The offer to take over a phone of the same name, from the push plan: with a new bundle ID the phone is a new device to the service, and only the first phone is notified
- [x] Checked with every suite, and with pictures of the screens

## Stage 3. The switch on your devices (you, about 45 minutes, once)

Three changes land together, so that the phone is set up again once and not three times: the paid team, the new bundle ID and the new name.

- [x] First, with the old bundle ID still in place: deploy service 0.34.0, commit, run the app once from Xcode, and do the three checks of the release of 23 November 23:00 (the icon says Gofrado and Today loads; "Capture a thought" runs from Shortcuts; a test notice arrives as "A test from Gofrado"). The new app needs the new service, so the service comes first
- [x] Before: the four steps under "Before switching the team in Xcode" in "Duo: Apple Developer Program, names and family testers" (send waiting captures, send Our Oxford's ticks, copy page photographs kept only in the app, note your settings)
- [ ] In Xcode, the Duo target, Signing & Capabilities: team, the paid team; bundle identifier, the new one; add Push Notifications; add Background Modes with Remote notifications; check that HealthKit is still there
- [x] **"Automatic signing failed" after adding Push Notifications (24 November, 01:39), mended by the lead at your request (01:43).** Push has one key on iOS and visionOS (`aps-environment`) and another on the Mac (`com.apple.developer.aps-environment`). Xcode wrote both into the one entitlements file, and each platform's profile refused the other's key. Now there are two files: `Duo/Duo.entitlements` for iOS and visionOS, and `Duo/DuoMac.entitlements` for the Mac, chosen by one build setting (`CODE_SIGN_ENTITLEMENTS[sdk=macosx*]`). In Signing & Capabilities, click **Try Again** under each platform
- [ ] Run it on the phone. It arrives as a new app called Gofrado, beside the old Duo
- [ ] After: the "Afterwards" steps of the same section (address and token, Health and notifications, the visuals, rebuild the automations). In place of removing the old device by hand: Settings, Notifications, **The same device before?**, then **Take the place of iPhone**, choosing the entry that was last seen just before the switch
- [ ] The builder's must-try list for the new app, at the end of `duo-team/reports/B-05.md`: the icon, the address and token, taking the old phone's place, a test notice, the camera prompt
- [ ] Delete the old Duo from the phone once Gofrado has everything
- [ ] The same on the iPads and for the Mac app
- [ ] Add the APNs lines to the env file when the push sender is released (push note, section 5)

## Stage 4. The words around it (the lead, no hurry)

- [ ] The handover and the team note say "Gofrado (working name Duo)"
- [ ] New notes for you are titled "Gofrado: ..."; the old ones keep their names
- [ ] The first line of the service's README
- [ ] A support page and a privacy policy at gofrado.app, which the App Store page will ask for
- [ ] Later, as pieces of their own: an icon, the App Store texts, and whether the inside is ever renamed

## What I have not checked

- The registers and App Store Connect, which need you or a browser session
- Whether Apple releases a reserved name after a time if no build is uploaded
- Whether the old bundle ID could have been kept under the paid team. Your note says it is uncertain; this plan assumes a new one
