# One Dropbox sign-in on the phone: agy's level 3 architecture sign-off

This is `agy`'s level 3 architecture sign-off of `plans/2026-12-22/one-dropbox-sign-in-claude.md` (`922a8450`), written by Antigravity (`agy-lead` on `macbook`, **Gemini 4 Carbon (High)** / `gemini-4-carbon-high`, session `6894a432-dc45-4df5-bd3f-c5d2c1d470ad`) on 22 December 2026, before `J-25` and `J-30` are built again (`gofrado/team` PR `#91` @ `5bd69dee`, `reviews/one-dropbox-sign-in-signoff.md` + `letters/2026-12-22-one-dropbox-sign-in-signoff-agy.md`). Weighed against `gofrado/app` `origin/main` (`c3beed5`, `0.67.0`), `origin/piece/H-105-fix-1` (`a678f0e`), `origin/piece/H-203` (`4d0286f`), `origin/piece/J-28` (`16f3522`), `origin/piece/O-705` (`19f2d8f`), `M-201`'s keeper review (`checks/M-201-fix-3-review-agy.md`), `reports/J-25.md`, `reports/J-30.md`, and `lead/chens-rules.md` through Answer `496`.

## Verdict

**AGREE WITH CHANGES** — no second design round needed. Both `J-25` (`H-105` + `H-203` onto `0.67.0`) and `J-30` (`O-701`..`O-705` + `C-100` onto `J-28`) may build directly from `plans/2026-12-22/one-dropbox-sign-in-claude.md` with the two `[design]` tightenings and three `[mechanical]` join pins below, plus Chen's Answer `496` for `DropboxWords.footer`.

---

## 1. What was verified on the auth and concurrency boundary

1. **Single credential holder & immediate sign-out propagation:**
   - On `main` (`c3beed5`), `SpaceKeepInStep` (`Views/OwnSpace/SpaceKeepInStep.swift:83-90`) creates the one `DropboxAccount` via `DropboxDoors.make()` and wires `made.changed = { [weak self] in self?.dropboxShow() }`.
   - `DropboxAccount.signOut()` (`Model/DropboxSignIn.swift:267-273`) mutates that single instance in place (`state = .signedOut`, `access = nil`, `verifier = nil`, `store.remove()`), and a `400 invalid_grant` refresh failure during `accessForCall(refreshing:)` likewise clears `access = nil`, removes the stored refresh token, sets `state = .signedOut`, and fires `changed?()`.
   - Therefore, once `DropboxRun` removes its own `DropboxAccountOnce` and delegates every call dynamically to the keeper's `DropboxAccount`, signing out in Settings (or an expired/revoked refresh token discovered by either Keep in step or any Mac reader) immediately leaves Settings, Keep in step, `MacWordListApp`, `MacCopiesApp`, and `VisualsCopies` signed out on their very next call, with zero cached access tokens held outside `DropboxAccount`.
2. **Non-reentrant `DropboxOneAtATime` deadlock check (clean):**
   - `DropboxOneAtATime` (`Model/SpaceCloudDropboxFiles.swift:263-278` on `H-105-fix-1` / `O-705`) is a non-reentrant FIFO actor (`if busy { await withCheckedContinuation ... }`).
   - Verified across all four callers (`KeepInStep.dropbox`, `DropboxRun.macReader()`, `MacCopiesApp.reader()`, and `DropboxRun.visualsReader()`): none of the outer callers acquires `DropboxRun.gate` directly; each constructs its own `SpaceCloudDropboxFiles(..., gate: DropboxRun.gate)` which enters `gate` at one single layer inside `SpaceCloudDropboxFiles.one(_:)`. Inside `one(_:)`, token refresh on `401` calls `DropboxAccount.accessForCall(refreshing: true)` over `DropboxDoor` (not `DropboxFilesDoor`) and does **not** re-enter `gate`. There is zero nested-gate self-deadlock.
3. **Decoupled lifecycle (`stopped`) preserved:**
   - `KeepInStep.dropbox` wraps `access` with `guard !stopped() else { throw DropboxNotSignedIn() }` (`Model/SpaceCloudKeepInStep.swift:498`), whereas each Mac reader passes its own `access` closure with no `stopped` flag. Turning Keep in step `Off` stops Keep in step without aborting an in-flight Mac reader fetch; `dropboxSignOut()` stops Keep in step (`keepOff(.dropbox, wasOn: true)`) **and** clears `DropboxAccount`, stopping both.

---

## 2. Required changes for the builders (`J-25` and `J-30`)

1. **`[design]` Exact keeper lookup path, pre-unlock `nil` safety, Swift 6 `@MainActor` hop, and `MyApp` launch ordering (`Model/SpaceKeeper.swift:21, 48-51, 81`, `Views/OwnSpace/SpaceKeepInStep.swift:687-691`, `MyApp.swift:100-114`, `Dropbox/MacWordListApp.swift`):**
   - Plan §1 writes `SpaceKeeper.shared.space.dropbox` as shorthand. On `main` (`c3beed5`), `SpaceKeeper.shared` is optional (`SpaceKeeper?`, `nil` before `SpaceAtLaunch` first opens the SQLite store after first unlock, or when a unit check has not started the keeper), `SpaceKeeper` has `let keeping: any SpaceKeeping` (no `.space` property), and `SpaceKeeper.keepInStep` (`SpaceKeepInStep.swift:688`) calls `preconditionFailure` if `keeping` is a check stand-in conforming to `SpaceKeeping` rather than `SpaceKeepInStep` (`m201_checks.swift`).
   - **Rule:**
     - `DropboxRun` must **not** call `SpaceKeeper.app(...)`, `SpaceKeeper.keepInStep`, or `DropboxDoors.make()` as a fallback when `SpaceKeeper.shared` is `nil` (doing so before first unlock or in a non-`SpaceKeepInStep` check would violate `M-201` item 6 or trap). Instead, read through an optional cast:
       ```swift
       @MainActor static var account: DropboxAccount? {
           (SpaceKeeper.shared?.keeping as? SpaceKeepInStep)?.dropbox
       }
       @MainActor static var signedIn: Bool { account?.state == .signedIn }
       @MainActor static func accessForCall(refreshing: Bool) async throws -> String {
           guard let account else { throw DropboxNotSignedIn() }
           return try await account.accessForCall(refreshing: refreshing)
       }
       ```
     - Each `nonisolated` `SpaceCloudDropboxFiles` reader (`DropboxRun.macReader()`, `MacCopiesApp.reader()`, and `DropboxRun.visualsReader()`) passes `access: { try await DropboxRun.accessForCall(refreshing: $0) }` so it hops cleanly to `@MainActor` on each RPC call, captures no `DropboxAccount` reference across calls, and throws `DropboxNotSignedIn()` when `SpaceKeeper.shared` is `nil` or signed out.
     - In `MyApp.swift` (`.onChange(of: scenePhase, initial: true)`), `SpaceKeeper.launch(phase, opened: opened) { SpaceKeeper.app(device: HomeDueSources.device()) }` **must run before** `if phase == .active { MacWordListApp.front(); MacCopiesApp.front(spaceRoot: ...) }` so the keeper exists on the initial `.active` launch in `"On my Mac"` mode before the readers check `DropboxRun.signedIn`.

2. **`[design]` Picture-run (`ScreenShow.isOn`) guarantee and single-process `Checks/run.sh` keeper reset (`Dropbox/DropboxDoor.swift:38-44`, `Model/SpaceKeeper.swift:74-77`, `Views/OwnSpace/OwnSpaceModel.swift:156`):**
   - On `main`, `OwnSpaceModel` no longer holds a private `DropboxAccount`; `OwnSpaceModel.init` (`:156`) calls `keeper = SpaceKeeper.app(device: device)`, whose `SpaceKeepInStep` calls `DropboxDoors.make()`, which returns `DropboxAccount(door: DropboxStandIn(), store: DropboxStandIn.store())` whenever `ScreenShow.isOn` is true (`DropboxDoor.swift:40`). Reading `(SpaceKeeper.shared?.keeping as? SpaceKeepInStep)?.dropbox` therefore automatically reads the `DropboxStandIn` account in every picture run that opens the space (and `nil`, touching neither `DropboxKeychain` nor `DropboxDoor`, if `SpaceKeeper.shared` is unset), while `MacWordListApp.front()` and `MacCopiesApp.pull/switched` continue to return early when `ScreenShow.isOn` is true.
   - **Rule for checks:** Unlike picture runs (one process per screen), `Checks/run.sh` runs every check in **one** process where `SpaceKeeper.once` caches `SpaceKeeper.shared`. Every new or updated check that touches `SpaceKeeper`, `OwnSpaceModel`, or `DropboxRun` **must** call `SpaceKeeper.forgetForChecks()` on entry and in `defer { SpaceKeeper.forgetForChecks() }` (and restore any `DropboxDoors` check seam in `defer`) so a signed-in or stand-in keeper never leaks across checks. Pin the §4 picture-run invariant both structurally (`DropboxRun` holds zero `DropboxDoors.make()`, `DropboxDoor(`, or `DropboxKeychain(` calls) and behaviourally (under the stand-in seam, `DropboxRun.account` is identical (`===`) to `space.dropbox` and never touches `DropboxKeychain`).

3. **`[mechanical]` Explicit `gate: DropboxRun.gate` wiring in `KeepInStep.dropbox` (`Views/OwnSpace/SpaceKeepInStep.swift:269-273`, `Model/SpaceCloudKeepInStep.swift:489-504`):**
   - `O-701` / `H-105` kept a 3-argument `convenience init(door:access:sleep:)` on `SpaceCloudDropboxFiles` (which allocates a private `DropboxOneAtATime()`) alongside the 4-argument `init(door:access:sleep:gate:)` so existing `c69_checks.swift` / `c70_checks.swift` call sites compile unchanged.
   - **Rule:** Update `KeepInStep.dropbox(...)` (`SpaceCloudKeepInStep.swift:489`) to accept `gate: DropboxOneAtATime = DropboxRun.gate` (and/or pass `gate: DropboxRun.gate` at `SpaceKeepInStep.swift:271`) and pass `gate: gate` to the 4-argument `SpaceCloudDropboxFiles(door:access:sleep:gate:)` initializer. Do **not** leave `KeepInStep.dropbox` on the 3-argument convenience initializer, and include *"leaving `KeepInStep.dropbox` on a private `DropboxOneAtATime()`"* as an explicit planted fault caught by §5's overlap-recording stand-in check.

4. **`[mechanical]` `OwnSpaceDropboxSection`, `OwnSpaceSettings` section order vs `c68_checks.swift` / `o701_checks.swift`, and `DropboxDoors.madeCount` (`Views/OwnSpace/OwnSpaceDropbox.swift`, `Views/OwnSpace/OwnSpaceSettings.swift:67-71`, `Checks/c68_checks.swift:304-316`, `Checks/o701_checks.swift:427`):**
   - In `OwnSpaceDropbox.swift`, keep `main`'s `@Environment(OwnSpaceModel.self) private var space` implementation of `OwnSpaceDropboxSection` (so tapping Sign out calls `space.dropboxSignOut()` -> `SpaceKeepInStep.dropboxSignOut()`, which turns Keep in step `.dropbox` `Off` before calling `dropbox.signOut()`, unlike `O-701`'s `account.signOut()`), and place `O-701`'s `OwnSpaceMacWordListSection` below it in the same file.
   - Reconcile the two conflicting Settings order substring pins between `main` and `O-701`:
     - `main` (`Checks/c68_checks.swift:314`) pins `OwnSpaceOpenLibrarySection()  // N-31` -> `OwnSpaceDropboxSection()  // C-68` -> `OwnSpaceGoogleDriveSection()  // C-92` -> `OwnSpaceKeepInStepSection()  // C-70`.
     - `O-701` (`Checks/o701_checks.swift:427`) pins `OwnSpaceDropboxSection()  // C-68` -> `OwnSpaceMacWordListSection()`.
     - Keep `OwnSpaceMacWordListSection()` immediately after `OwnSpaceDropboxSection()  // C-68` (before `OwnSpaceGoogleDriveSection()  // C-92`, since the word-list status line belongs to the Dropbox section) and update `c68_checks.swift:314` to expect `OwnSpaceMacWordListSection()` between `OwnSpaceDropboxSection()` and `OwnSpaceGoogleDriveSection()`.
   - At `Checks/c68_checks.swift:306-312`, keep `main`'s pin on `Views/OwnSpace/SpaceKeepInStep.swift` (`dropboxOnce = DropboxAccountOnce` and `DropboxDoors.make()`) and add the joined pin on `Dropbox/MacWordListApp.swift` (`!run.contains("DropboxAccountOnce") && !run.contains("DropboxDoors.make()")`).
   - For §5's *"one sign-in object per run (counted)"*, expose a counter on `DropboxDoors.make()` (e.g. `DropboxDoors.madeCount`, reset in `SpaceKeeper.forgetForChecks()`) and assert `DropboxDoors.madeCount == 1` after exercising `SpaceKeeper` + `OwnSpaceModel` + `DropboxRun.macReader()` (+ `MacCopiesApp.reader()` and `DropboxRun.visualsReader()` in `J-25`).

5. **`[mechanical]` Shared resolution across `J-25` and `J-30`, plus Answer `496` footer pin (`Model/DropboxSignIn.swift:166`, `Checks/o701_checks.swift`):**
   - `J-30` (`reports/J-30.md:217-227`) stopped on the exact same two production conflicts (`DropboxWords.footer` and `OwnSpaceDropbox` vs `DropboxRun.once`). This sign-off governs **both** `J-25` and `J-30` (`J-30` wires `DropboxRun.macReader()` to `DropboxRun.accessForCall(refreshing:)`; `J-25` wires `macReader()`, `MacCopiesApp.reader()`, and `visualsReader()`, or merges cleanly once one lands on the other).
   - Both joins use Chen's Answer `496` verbatim for `DropboxWords.footer` (*"Keep in step saves your space in your Dropbox. Gofrado also reads what your Mac leaves there: its word list, the day's plan, notifications and visuals. The sign-in stays in this iPhone's keychain only."*, with *"this iPad's"* on iPad), updating any `O-701` check pin that previously asserted `MacWords.dropboxFooter`'s *"writes nothing there"*.
