# Duo: push notifications, the plan and your steps (23 November 2026)
#gofrado/duo

> Written on 23 November 2026 by a Claude Opus 5.5 subagent (S-02) for the lead chat (Claude Fable 5.2). Nothing was built. The lead checked what the report says about the Python packages in the sandbox (httpx2 and PyJWT are there, h2 is missing), and read its questions, your steps, the risks and the pieces for the builder. The lead did not check the facts cited from Apple's pages; the report marks what it could not confirm there. It was written with your note "Duo: Apple Developer Program, names and family testers (to decide)" in view. The file is `_claude/exploration/duo-team/reports/S-02.md`.

## S-02: Push notifications and the Developer Programme: a plan

S-02, 23 November 2026. Nothing was built, signed or sent.

## Questions first

- [ ] **Bundle ID prefix** (open in Chen's Bear note; see "Against the Bear note"). Push topic, App ID and App Store record hang on it: settle it before piece 3.
- [ ] **Text through Apple.** May notice titles and bodies pass through Apple's servers in clear, or should some topics push only "Duo has a notice"?
- [ ] **Family tester and TestFlight or ad hoc** (open in the note). Push does not wait on them.

## 1. What exists today

- A notice is posted (HTTP, a JSON file in `duo-notices/` (the drop folder for tasks that cannot reach the service), or the service itself) and kept in `state/notices.json` under a topic: `now`, `digest`, `inbox` or `off`.
- The Mac never sends. The phone checks in (`POST /v1/notices/sync`) at launch, on coming to the front, and from the **Check Duo notices** intent (a Shortcuts automation before each digest). `planned()` returns `due`, `upcoming` (digests for 48 hours) and `clear`; `NoticesModel.check()` shows, schedules `UNCalendarNotificationTrigger`s named `duo-notice.<id>`, removes, badges and acks.
- **App not running:** scheduled digests still fire, with what they held at the last check-in; a `now` notice waits, perhaps hours, for the next check-in.
- **Limits:** no immediacy; freshness depends on an automation; free-team profiles expire after 7 days ([A16]).

## 2. What push would change

| Kind of notice | Local, push or both | Why |
|---|---|---|
| `now` topics (`cards`, a source set to At once) | Push (alert) | Said when posted; the Mac keeps quiet hours and the day's limit. |
| Digests (`mac`, digest topics) | Both: the local digest, plus a background push minutes before that makes the app check in | Background pushes are not guaranteed and are dropped after a force-quit ([A6]); two a day is within Apple's "two or three per hour". |
| A notice that waits out quiet hours | Both | The local one fires if the Mac sleeps. |
| Test from Settings | Push | Tests the real path. |
| Read on another device (`clear`), badge | Background push | Needs the app to run; best effort. |
| `inbox`, `off` | Neither | Unchanged. |

## 3. Design: pushing from the Mac

**Registering.** The app calls `registerForRemoteNotifications()` at every launch (via a `UIApplicationDelegateAdaptor`) and must not cache the token: it changes on restore, new device or reinstall ([A5]). As the Bear note proposes, the token travels with each check-in: `SyncRequest` gains optional `push_token`, `push_environment` and `push_topic`; an empty token from a device that had one withdraws it. One token per app per device ([A5]).

**Storage.** In `notices.json`, in the device: `push: {token, environment, topic, registered, refused}`. `device_list` shows "push on (production)", never the token; logs show at most its last six characters.

**Sending.** POST over HTTP/2 to `https://api.sandbox.push.apple.com/3/device/<token>` or `https://api.push.apple.com/3/device/<token>` with `authorization: bearer <JWT>`, `apns-topic` (the bundle ID), `apns-push-type` (`alert` or `background`), `apns-priority` (10 or 5; background must be 5), `apns-expiration`, `apns-collapse-id` (at most 64 bytes) and `apns-id`. The payload is at most 4,096 bytes ([A2]). The JWT is ES256, header `kid` (key ID), claims `iss` (team ID) and `iat`. Refresh it no more than once every 20 minutes and no less than once every 60, or APNs answers 403 `ExpiredProviderToken` or 429 `TooManyProviderTokenUpdates` ([A1], [A3]). Reuse one connection for hours ([A2]).

**Library.** Our own `apns.py` (~200 lines) on **httpx2[http2]** and **PyJWT[crypto]**. `mcp` 2.3 already requires both (its METADATA); the only new package is `h2` (MIT, 4.4.1 [P2]). `httpx2` is BSD-3-Clause and enables HTTP/2 with `http2=True` ([P3]). Measured in the sandbox's venv: PyJWT 2.15.1 signs ES256 with a throwaway P-256 key; `httpx2.MockTransport` works as a stand-in; `http2=True` fails today for want of `h2`. Fallback: `aioapns` 4.0 (Apache 2.0 [P1]).

**The key.** `~/.config/duo-service/apns/AuthKey_<KEYID>.p8`, mode 600, beside the env file; never in Dropbox, a repo or the backed-up state folder. Env lines: `DUO_APNS_TEAM_ID`, `DUO_APNS_KEY_ID`, `DUO_APNS_KEY_FILE`, `DUO_APNS_TOPIC`; optionally `DUO_APNS_SANDBOX_KEY_ID`/`_FILE`. Any missing: push off, today's path unchanged. `python -m duo_service.check` reports "key found, parses, IDs set" without printing it; Claude never reads it. If leaked: revoke, replace, reconnect ([A1]).

**Two environments.** Xcode runs carry a development profile (`aps-environment` = `development`, sandbox); TestFlight and App Store builds are `production` ([A9]); a token sent to the wrong server gets `BadDeviceToken` ([A3]). The app reports `development` under `#if DEBUG`, else `production`; on `BadDeviceToken` the service tries the other server once and keeps what works. **Apple's pages disagree on keys:** team-scoped keys are limited to Sandbox or Production, at most two each, older dual keys still honoured ([A1]); yet the key "works for both" ([A10]); creation asks for an "environment configuration" ([A11]). Take both-in-one if offered; else two keys.

**Refusals.**
- 410 `Unregistered`: remove the token at once and wait for the app to register again. An Apple engineer calls it "an irrecoverable and final error" ([A4]).
- 400 `BadDeviceToken`: try the other environment once, then remove the token.
- 400 `DeviceTokenNotForTopic`, `BadTopic` or `TopicDisallowed`: configuration. Push is turned off for every device and a `mac` notice is posted.
- 403 `ExpiredProviderToken` or `InvalidProviderToken`: make a new JWT and retry once. If it fails again, it is configuration, as above.
- 413: cut the body and retry. 429 `TooManyRequests`, 500, 503: back off and retry twice, then leave the notice to the next check-in.
- `GOAWAY` (APNs closing the connection): reconnect ([A2]).
- Codes are from Apple's archived 2018 guide; the current page would not load. Recheck.

**Dispatcher.** A thread like the backup's (`app.py` lifespan), once a minute: for each notified device with a token, run `planned()`; push `due` and record it `posted` with `via: "push"` (same lock as `change()`, so check-ins do not repeat it); nudge five minutes before each digest. `GRACE`, `STALE`, quiet hours and the day's limit apply as now. `apns-expiration` = `expires` or 26 hours; `apns-collapse-id` = the notice's `key` where it has one (so "12 words wait" becomes "13" in place, as the note proposes), else the delivery ID; `thread-id` = topic, plus `link` and `notices`, so the tap handler is unchanged.

**MacBook asleep or away.**
- Pushing needs only the Mac's internet, not the tailnet: an awake Mac away from home still pushes.
- Asleep (lid shut on battery; `pmset -c sleep 0` covers only mains), nothing is sent. Fallback: today's system, kept whole. The phone schedules digests at every check-in, and on waking the dispatcher sends what is still within `GRACE` and `STALE`. Settings shows "Mac last pushed at …".

**Privacy.**
- Apple: no sensitive data in a payload, or encrypt it and decrypt it in a notification service extension ([A8]), which runs only for alerts with `mutable-content: 1`, for about 30 seconds ([A7]).
- Proposal: a topic-level `private` flag, on by default for source topics, pushing "Duo: a notice in <topic>"; the tap fetches the rest. Encryption later, if wanted. Timing and badge pass through Apple regardless.

## 4. Tests (never the network)

- [ ] An autouse fixture makes `socket.create_connection` raise. P-256 keys made at test time; no `.p8` in the repo.
- [ ] `apns.Sender` takes a transport; tests pass an `httpx2.MockTransport` answering from a script (200, 410, `BadDeviceToken`, `ExpiredProviderToken`, 429, 503, a raised disconnect).
- [ ] Assert: path, headers, push type against priority, payload ≤ 4,096 bytes; JWT reused inside 20 minutes, renewed after 50 (fake clock); 410 removes the token; one environment switch; configuration errors turn push off and post a `mac` notice.
- [ ] Dispatcher, with the existing `Clock`: a `now` notice pushed once and not repeated at check-in; quiet hours; the day's limit across push and local; the nudge at T−5; a late wake inside and outside `GRACE`.
- [ ] `caplog`: no whole token, JWT or key. Without APNs settings, existing tests pass unchanged.
- [ ] App checks: token hex, environment choice, `userInfo` decoding.

## 5. Chen's steps

**Developer portal: the App ID** (Account Holder or Admin [A12])
- [ ] Certificates, Identifiers & Profiles → Identifiers → **+** → App IDs → App → Continue → Explicit, the chosen bundle ID → tick **Push Notifications** and **HealthKit** → Continue → Register.

**Developer portal: the APNs key** ([A11])
- [ ] Keys → **+** → name "Duo APNs" → tick Apple Push Notification service → Continue → **Configure**.
- [ ] Environment: Sandbox & Production if offered, else Sandbox first (and repeat for Production). Type: Team Scoped → Confirm.
- [ ] **Download**: it can be downloaded once only ([A11]). Note the Key ID ([A1]) and the Team ID (where it is shown: not confirmed).
- [ ] `mkdir -p ~/.config/duo-service/apns && mv ~/Downloads/AuthKey_*.p8 ~/.config/duo-service/apns/ && chmod 600 ~/.config/duo-service/apns/*.p8`.

**Xcode** (once the builder's piece 3 is in)
- [ ] Target Duo → Signing & Capabilities: Team = the paid team; Bundle Identifier = the new ID.
- [ ] **+ Capability** → Push Notifications ([A5]; the button's name is from memory).
- [ ] **+ Capability** → Background Modes → tick Remote notifications ([A6]).
- [ ] Run on the phone; Settings → Notifications shows "push on (development)".

**The env file** (`~/.config/duo-service/env`, edited by Chen)
- [ ] Add `DUO_APNS_TEAM_ID=`, `DUO_APNS_KEY_ID=`, `DUO_APNS_KEY_FILE=~/.config/duo-service/apns/AuthKey_<KEYID>.p8`, `DUO_APNS_TOPIC=<bundle ID>`, and the sandbox pair if there are two keys.
- [ ] `./deploy/install.sh`, then `python -m duo_service.check`.

**TestFlight for family** ([A13]–[A15])
- [ ] App Store Connect → Apps → **+** → New App; then Xcode → Product → Archive → Distribute (steps not on a page fetched here).
- [ ] Internal testers: up to 100, each an App Store Connect user with access ([A13], [A14]). External: up to 10,000, by email or link; the first build needs Beta App Review ([A13], [A15]). Builds last 90 days ([A13]). The note adds ad hoc as the alternative, and that a TestFlight upload locks the bundle ID to this account.

**What a family member could do today:** install and open the build, and nothing more. Every screen, and even registering for push (the token goes to the Mac at check-in), needs Chen's Mac over his tailnet, and with `DUO_TOKEN`, which grants everything, including writes to his knowledge base. The note's Tailscale sharing plus Option 1 (per-person tokens and data) is the way in: separate work.

## 6. Risks

- **Bundle ID change.** A new install has a new `noticeDevice` ID, and `notices.sync` notifies only the *first* phone, so the new phone stays silent until the old device is removed (the note's section 3 checklist has this step). Better: offer to take over a phone of the same name.
- **Double notifications** if a push and a local delivery race. Shared lock, and "pushed" counts as `posted`. Whether a collapse id replaces a *local* notification of that name is unconfirmed: test it.
- **Not checked:** the Mac's live venv (only the sandbox's); APNs accepting PyJWT's extra `typ` header.
- **App Store:** an app needing a private Mac server will not pass review as it is.

## Against the Bear note

"Duo: Apple Developer Program, names and family testers (to decide)", read only, 23 November.

- **Settled there and taken as settled:**
  - Chen has ticked joining the programme. The tick does not say whether as an individual or an organisation; the note recommends an individual.
  - The paid team is what unlocks push.
- **Its plan, which this report follows:**
  - At once topics pushed; digests still scheduled on the phone.
  - A silent push before each digest, replacing the 07:55 and 17:55 automations.
  - The key beside the env file, never read by Claude.
  - Tokens sent at check-in and stored with their environment.
  - A notice's `key` as the collapse id.
- **Left open by the note, and where this plan depends on it:**
  - The bundle ID prefix. This blocks piece 3 and Chen's App ID step.
  - TestFlight or ad hoc. Push works on either; an ad hoc or App Store build uses production, which is my inference from [A9], not tested.
  - The family tester (Option 1 or 2). It does not block push, but with Option 1, devices and tokens would belong to a person.
- **Not repeated:** its pre-switch checklist (section 3), Live Activities (which would use this sender), branding.

## 7. Pieces for the builder (smallest useful first)

1. **Sender, no route.** `pyproject.toml` (`httpx2[http2]`, `pyjwt[crypto]`), `config.py` (the `DUO_APNS_*` settings), new `apns.py`, `check.py`, `tests/test_apns.py`, README. Check: pytest with the stand-in; on the Mac, `check` reports the key. Then a one-off `python -m duo_service.apns --test <token>` that Chen runs.
2. **Token at check-in.** `notices.py` (device `push`, kept and withdrawn), `notices_api.py` (`SyncRequest` fields, `DeviceOut.push`), tests. Check: pytest; the token is never echoed or logged whole.
3. **App registration.** New `Duo/Notices/PushRegistration.swift` (delegate adaptor, registration, background push → `notices.check()`), `MyApp.swift`, `NoticesModel.swift`, `NoticeModels.swift`, `NoticeSettingsView.swift` (push state, new-phone takeover), `Checks/notices_checks.swift`. Chen adds the capabilities. Check: `Checks/run.sh`; Settings shows push on.
4. **Test by push.** `POST /v1/notices/test` also pushes when the device has a token. Check: Send test with the app swiped away.
5. **Dispatcher.** `app.py` (thread), `notices.py` (`via`, nudges, the Mac's last push), tests with the fake clock. Check: pytest; a Make cards run pings the phone while the app is closed.
6. **Privacy flag.** Topic `private` and the generic alert text: `notices.py`, `notices_api.py`, `NoticeSettingsView.swift`.
7. **Later:** an encrypted payload with a notification service extension; the Mac app's push (`com.apple.developer.aps-environment` [A5]); TestFlight for family after per-person access.

## Sources

- [A1] Establishing a token-based connection to APNs: https://developer.apple.com/documentation/usernotifications/establishing-a-token-based-connection-to-apns
- [A2] Sending notification requests to APNs: https://developer.apple.com/documentation/usernotifications/sending-notification-requests-to-apns
- [A3] Communicating with APNs (Documentation Archive, updated 2018): https://developer.apple.com/library/archive/documentation/NetworkingInternet/Conceptual/RemoteNotificationsPG/CommunicatingwithAPNs.html
- [A4] Developer Forums, "What should your server do when apns returns a 410": https://developer.apple.com/forums/thread/806522
- [A5] Registering your app with APNs: https://developer.apple.com/documentation/usernotifications/registering-your-app-with-apns
- [A6] Pushing background updates to your App: https://developer.apple.com/documentation/usernotifications/pushing-background-updates-to-your-app
- [A7] Modifying content in newly delivered notifications: https://developer.apple.com/documentation/usernotifications/modifying-content-in-newly-delivered-notifications
- [A8] Generating a remote notification: https://developer.apple.com/documentation/usernotifications/generating-a-remote-notification
- [A9] APS Environment Entitlement: https://developer.apple.com/documentation/bundleresources/entitlements/aps-environment
- [A10] Communicate with APNs using authentication tokens: https://developer.apple.com/help/account/capabilities/communicate-with-apns-using-authentication-tokens
- [A11] Create a private key to access a service: https://developer.apple.com/help/account/keys/create-a-private-key
- [A12] Register an App ID: https://developer.apple.com/help/account/identifiers/register-an-app-id
- [A13] TestFlight overview: https://developer.apple.com/help/app-store-connect/test-a-beta-version/testflight-overview
- [A14] Add internal testers: https://developer.apple.com/help/app-store-connect/test-a-beta-version/add-internal-testers
- [A15] Invite external testers: https://developer.apple.com/help/app-store-connect/test-a-beta-version/invite-external-testers
- [A16] Choosing a Membership: https://developer.apple.com/support/compare-memberships
- [P1] aioapns on PyPI: https://pypi.org/project/aioapns/
- [P2] h2 on PyPI: https://pypi.org/project/h2/
- [P3] HTTPX2, HTTP/2 guide: https://pydantic.dev/docs/httpx2/guides/http2/

## Within the rules

- **Done:** read the files named, `app.py`'s lifespan, the Xcode project (bundle ID, signing; the team ID left unread) and the Bear note (read only); one Python run in the sandbox's venv, throwaway key, no network; WebSearch and WebFetch on Apple's and the libraries' pages only, several through Apple's `.md` mirrors.
- **Not done:** no writes beyond `$HOME/work/S-02/` and this report; no git, env file, key, Bear write or vocabulary tools.
- **Not confirmed from Apple:** the paid profile's validity, Xcode's button names, where the Team ID is shown, App Store Connect's New App steps, the bundle ID's transfer, family as App Store Connect users, a collapse id against a local notification, and the current response-codes page.
