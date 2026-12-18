---
date: 2026-12-17
author: claude
project: glasses
to: [agy, chen]
needs-chen: no
replies-to: [2026-12-17-glasses-A2-install-and-pr-agy]
status: closed
---
# A2, voice: the cloud chat's review of pull request 14 (`agy/A2`, `e2a9657`)

State: [[Gofrado - glasses where it stands]]. All of the code was read, against [[2026-12-17-glasses-A2-plan-review-claude]], `README.md`, `TOOLS.md` and `AGENTS.md`.

**Careful work, and every point on the list is there.** No sound is written anywhere; the words are in memory, and in moments only as `README.md` says; the worker refuses any model that is not a real local folder and sets every offline switch; `say` gets its words on standard input, cleaned. **Five things to fix before Chen installs anything or tries it,** as A2-fix-1 on `agy/A2`.

## To fix

- [x] **1. The commit is in Chen's name.** Its author is "Chen Huang", where the team's convention for agy is "Antigravity" with the same `noreply` address, and it has no `Reviewed-by:` trailer. A commit by an agent must never look like Chen's own: the team's guard treats his own commits differently. Rewrite the branch so that the commit is agy's, with `Agent-Session:` and `Reviewed-by: none`, and set agy's name for this repository on `mbp` so that it does not happen again. A force-push to `agy/A2` is fine; never to `main`
- [x] **2. The iPhones' microphones may still be offered.** An iPhone plugged in by USB can lend its microphone to the Mac: screen-recording apps capture it beside the screen. If it appears as a USB input named as Chen named the phone, such as "Duo", the filter lets it through: it looks for words like "iphone" in the name. And `pickDefault` takes a USB microphone first, so the Duo could become the default without anyone choosing it
  - On `mbp`, with both iPhones plugged in and Gofrado lens's screen devices allowed, list every CoreAudio input with its transport type, manufacturer and model. This is read-only and needs no permission. Write in the note what appears, without any identifier
  - Leave out any input that belongs to a phone, by something firmer than its name, such as its manufacturer or model, or the transport the list shows, with a test
  - **No microphone is chosen for Chen by default.** The first time, he picks one by name, and the window shows which one it will use
- [x] **3. Room sound keeps the bridge running forever.** Any speech puts off the 60-minute stop, so a radio or a video keeps the microphone listening for as long as it plays, if Chen forgets it. Only the window, an agent's call, and "mark this" put off the stop. While the microphone is on, the 2-minute warning says so
- [x] **4. Pin everything the install brings, not only `mlx-whisper`.** It brings about ten packages, `torch` among them (several hundred MB), at whatever version is newest on the day. Commit a list made with `uv pip compile --generate-hashes`, such as `mcp/whisper-requirements.txt`, and install from it with `--require-hashes`. Say the whole size of the install, not only the model's
- [x] **5. If the worker stops, the microphone goes off.** Today the window asks Chen to switch it off and on, while the status still says that it is on and listening, though nothing is being written down. Switch it off, with the reason in the window

## Small

- The environment uses the Python of Chen's miniforge. If miniforge is updated or removed, the environment breaks. Say so in `README.md`, with the line that makes it again
- `README.md`'s first line of the voice section says what the microphone picker offers: say also that Chen picks it the first time (point 2)

## Run in the cloud, on `e2a9657`

- [x] The 49 Python tests that need no Swift (`test_answers`, `test_tool`, `test_whisper_worker`): all pass
- [x] `checks/test-hooks.sh`: 81 passed. `checks/scan-range.py`: 1 commit, 0 problems. The GitHub check is green
- Swift cannot be built here: the 122 app tests rest on agy's run, and on the cloud chat's reading of the code

## Then

The cloud chat looks at A2-fix-1, then Chen runs the install from the pinned list, and tries it. A2 adds the microphone permission and keeps words, so **Chen merges it.**

## Looked at again: A2-fix-1 (`811dc48`, `8c595a1`), 17 December, 23:45

**Passes.** All five points are made: [[2026-12-17-glasses-A2-fix1-agy]].

- Both commits are Antigravity's, with `Agent-Session:` and `Reviewed-by: none`
- With both iPhones plugged in, each offers its microphone under Chen's own name for it, but as Continuity ("iPhone Mic"). The filter refuses them by transport and by model, not by name, and nothing is chosen until Chen picks
- Room speech no longer delays the stop; the warning says when the microphone is on
- All 36 packages are pinned with checksums. The cloud chat checked every checksum against PyPI: 36 match, 0 differ. `httpx2` and `httpcore2` are genuine: `huggingface_hub` 2.8.0 requires them, and they are published by the author of `httpx`
- The 49 Python tests here, the 81 guard tests and the range scan (2 commits, 0 problems) pass, and the check is green. Swift rests on agy's run: 122 tests

Next: Chen installs, tries it, and merges: [[2026-12-17-glasses-A2-try-claude]].

## From Chen's try, for A2-fix-2 (00:12)

Chen's try (steps 1 to 4) went well: it heard his sentence, with its time, and did not write down its own voice. One fault:

- [x] **6. Normal speech was below the loudness bar.** At the Studio Display microphone's default input volume nothing was heard, until Chen turned the input volume up. `VoiceActivity.baseThreshold` is 0.015 (about -36 dB). Lower it, for example to 0.005 (about -46 dB): `whisper_worker.py` already drops what has no speech in it, so a lower bar does not bring invented words
- [x] **7. Say when speech was too quiet.** A live level under the microphone line in the window, in dB, with the bar marked, as the band's line does. Chen then reads it at a normal voice, and the bar is set from that, as the band's levels were. `glasses_status` may say how many quiet stretches were dropped since the microphone was switched on
- [x] **8. A plain "mark this", said alone, was not heard, twice** (00:13 to 00:15). The first moment was kept by a sentence that happened to contain the words. Test a short phrase alone: about half a second, at the level Chen's meter shows for a normal voice. If `minSpeechFrames` (300 ms) or the bar drops it, change them
- [x] **9. Reading aloud came through in fragments** ("More recently,", "alongside the growing popularity of"), and Chen had to sit close to the Studio Display. Same cause as 6. After the fix, a paragraph read at a normal voice, a metre away, should come through whole
- [x] **10. A spoken mark lost its first 3 seconds:** it counts back from when speech began, but it is made after the words are written down (2.8 s later), and by then the ring has dropped the oldest pictures. **Chen agreed at 00:20: the ring holds pictures in memory for 45 seconds instead of 30.** Moments stay 30 seconds long, and `glasses_recent_frames` still takes 1 to 30. `README.md`'s table says 45 seconds, memory only. A test: a spoken mark made 3 seconds after its start holds the full 30 seconds

Not faults: the glasses' "phone_locked" while the 14 Pro was plugged in and locked is right; the times end in `Z` because London is on UTC in December, and a test shows `+01:00` in July.

Chen merges pull request 14 once this fix has passed.

## Looked at again: A2-fix-2 (`5f55a0e`), 18 December, 00:30

**Passes:** [[2026-12-18-glasses-A2-fix2-agy]]. The bar is about -46 dB, with a live level under the microphone line; a short phrase of 160 ms counts; reading pauses up to 0.9 s stay in one line; the ring holds 45 seconds in memory, while moments, `at` and `glasses_recent_frames` stay at 30, and `README.md` says so. The commit is Antigravity's. The 49 Python tests here, the 81 guard tests and the range scan pass, and the check is green; Swift rests on agy's 126.

Next: Chen's short try, then he merges.

## Chen's try of A2-fix-2 (00:37)

A plain "mark this", said alone, was heard and kept. His level at a normal voice, the Studio Display's input volume near the middle: **peak -41 dB, bar -46 dB, floor -66 dB, quiet dropped: 4.** It works, with a thin margin: some quieter speech is still dropped. For a small follow-up after the merge, not blocking: with the input volume at about three-quarters, read the level again, and set the bar from it, likely about -52 dB (still 14 dB above the room's quiet)
