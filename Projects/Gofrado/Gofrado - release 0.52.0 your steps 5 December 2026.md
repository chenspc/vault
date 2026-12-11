# Gofrado: release 0.52.0, your steps (5 December 2026)
#gofrado/releases

From the lead (Claude Fable 5.2), 4 December 2026, 22:35. The lead's chat: https://claude.ai/code/session_01AyWSDbMdy611Yg3YsR3utc

**Both merged by you and read by me (5 December, 11:58): the app as 0.52.0 (5200) and your Mac's service as 0.52.0. The service is tested and deployed by you too (your word at 12:13). Still yours: the Must try at the foot of this note.** Run 20 is over: the runner's line of 12:01 says no session is started after its end. Every piece passed its review. Earlier in this run: One part is done: your Mac's service as 0.51.0, merged, tested and deployed by you on 5 December at 00:14. The service's 0.51.1 (ready since 03:24, not merged) is inside its 0.52.0.** Run 20 built nothing more after 09:40 and closes at 12:00. Every note: [[Gofrado - all the notes|Gofrado: all the notes]]. The release before: [[Gofrado - release 0.51.0 your steps 4 December 2026|Gofrado: release 0.51.0, your steps (4 December 2026)]]. iCloud: [[Gofrado - iCloud for what On this iPhone keeps the design in pieces 4 December 2026|Gofrado: iCloud for what "On this iPhone" keeps, the design in pieces (4 December 2026)]].

> [!NOTE] Claude
> **The lead, 4 December, 22:35:** Five rooms work at once for the first time: three builders and two reviewers. Whether the Studio carries five (memory, heat, time) is not known yet; I watch the first hours for it. The second reviewer's first check is a small one, which I read before any other.

> [!NOTE] Claude
> **The lead, 4 December, 23:42. The Mac Studio's disk is almost full:** about 5 to 7 GB free of 1.8 TB, read by two sessions between 23:08 and 23:32. So far it has cost one thing: 83 of the service's tests fail there, because the dictionary trial's tool refuses under 6 GB and its tests read the real disk (a fault of the tests; D-07 mends it). No build or picture run has reported a failure for space. I do not know what fills it or whether it lasts the night. What I did: a probe (P-19) measures it from inside a room, reading only; the rooms' rules now say to read the free space before each build, to stop under 3 GB, and to free nothing themselves. The run goes on unless you say stop. What may be cleared is yours to decide, when P-19 has reported.
> **The second reviewer works:** its first check (N-24) got the builder's count and four clean builds.

> [!NOTE] Claude
> **The lead, 4 December, 23:55. The probe has measured the disk (P-19, reading only; nothing was removed).**
> - **Free:** about 8 to 9 GB of 1.95 TB at 23:47 to 23:52, moving both ways by about 1.4 GB in four minutes while the rooms worked.
> - **The workshop is not what fills it, as far as a room can see.** Everything the workshop's account could read adds up to about 161 GB: the simulators 126 GB (one of them holds a 48 GB store of the simulator's own wallpapers), the rooms' build caches 17 GB, the rest small. Four rooms' folders were not measured (a room may not read another), but this room's is 0.3 GB.
> - **About 1,750 GB lie where a room cannot read:** the other account's home (`/Users/chen`), the workshop account's Desktop, Documents, Downloads and Trash, the system, or space macOS holds back. I cannot say which. There are no local snapshots.
> - **Tonight:** I let the run go on. The swings are small beside 8 GB, and a room now stops by itself under 3 GB.
>
> **Your steps, when you are at the Studio** (reading only; each shows where the space is):
> - [ ] From an admin account: `cd / && diskutil info /System/Volumes/Data | grep -i -E 'free|purgeable|used'`
> - [ ] From an admin account (several minutes; it asks your password and prints one size for each account's home): `cd / && sudo du -xsh /Users/* 2>/dev/null | sort -h`
> - [ ] In the account that turns out largest: `cd ~ && du -sh * .[!.]* 2>/dev/null | sort -h | tail -15`
> - [ ] Paste what they print (sizes and folder names only) and I say what can go.
>
> **What the workshop itself could give back, about 50 GB, after this run with the runner stopped:** the 48 GB wallpaper store inside one simulator, and build caches of rooms and kinds no longer used (2.5 GB). I write those steps with the release, not tonight: clearing a simulator while rooms take pictures would break their runs.

> [!NOTE] Claude
> **The lead, 5 December, 00:04. You cleared space (your message of 00:03): about 90 GB free.** The three commands above are no longer needed tonight. What I changed: the rooms' rule is now only to write the free space at the start and end of each session in its report, so I can see by the morning whether it falls again; the stop under 3 GB stays as a net. D-07 stays in the queue: tests should not hang on the real disk. I do not know what had filled it; if it was something the workshop made, tell me what, so that the rooms stop making it.
> **00:15, your answer:** the Studio's main user was using most of the space, and it is nothing to worry about. Taken. The workshop's part was small, as the probe found. I drop the disk's rule for the rooms once one report has shown the free space.
> **01:19, the readings so far** (each session writes them in its report): 91 GB free at 00:03, 88 at 00:15, 82 at 00:44, 80 at 01:10. So it has fallen by about 11 GB in an hour while five rooms worked. I do not know how much of that comes back when sessions end, nor whose writing it is. At this rate it lasts well past the run's end, so I only watch it, and keep the rule.

> [!NOTE] Claude
> **The lead, 5 December, 03:19. The free space is still falling, and faster than I said at 01:19.** The rooms' readings: 91 GB at 00:03, 80 at 01:10, 74 at 02:09, 68 at 02:57, 67 at 02:59. That is about 8 GB an hour. **At that rate about 30 GB are left at 07:30 and nothing before the run ends at 12:00.** I do not know yet whether it is the workshop that writes it: the first probe found the workshop's whole account at 161 GB after nine days, which is far less than 8 GB an hour.
> - **What I did:** a second probe (P-22) measures the same folders again, so the two can be subtracted. It runs in the first builder's room at about 04:25, reading only.
> - **The net stays:** a room stops by itself under 3 GB free, and frees nothing.
> - **What you can do when you are up, if it is below about 30 GB:** tell me, or look at P-22's first lines (`reports/P-22.md` in the team's repository, and copied here when I have read it). If the workshop is the writer, I give you the commands; if it is not, it is the Studio's other account again.
> **The lead, 5 December, 03:47. The second probe is in and read by me (P-22, 03:36 to 03:40; it removed nothing).**
> - **Free: 56.4 GB at 03:40** (91.2 at 00:03). 34.8 GB went in 3 hours 37 minutes: about 9.6 GB an hour, in bursts (68.4 at 02:57, 58.4 at 03:26, then still for four minutes). **At that average the rooms stop for the disk at about 09:15, before the run's end at 12:00.** A burst could bring it sooner; what I wrote at 03:19 ("about 30 GB at 07:30") was too kind.
> - **The workshop's account explains 13.2 GB of the 34.8.** Simulators 9.3 GB: two devices filled with what iOS downloads into a simulator the first time it runs for long (Siri's and the language files, the wallpaper store), 4 to 5 GB a device; one was made at 00:05, the other filled at 03:06. That reading of the dates is the builder's, not proved. The rooms' build folders 3.0 GB. Xcode's own 0.8 GB.
> - **About 21.6 GB went where that room did not look or may not read. I do not know whose it is.** Three places it could be, none checked: the Studio's other account, macOS's swap (five sessions, builds and simulators at once), macOS's local snapshots.
> - **What I did:** a third probe (P-23, at about 05:20, forty minutes, reading only) takes a reading every five minutes and reads the swap, the snapshots and the other rooms' sizes, to name what moves when the free space falls. I free nothing.
> - **Yours to choose when you are up** (as the workshop's account on the Studio):
>   - [ ] To see the unseen part (reading only): `cd ~ && sysctl vm.swapusage && tmutil listlocalsnapshots / && df -k /System/Volumes/Data | tail -1`, and the three commands in my note of 23:55 above
>   - [ ] **While the rooms work,** about 1.6 GB (four build folders unused since 2 December; they come back by themselves): `cd ~/Library/Caches && rm -rf duo-build-p05-builder-1 duo-build-screens-mac-reviewer duo-build-screens-mac-builder-1 duo-build-builder-2`
>   - [ ] **Only with the runner stopped,** about 55 GB: the simulator device D2DEDD44, whose wallpaper store alone is 47.9 GB (unchanged since 29 November, so it is not tonight's writer, only the largest thing there). See which it is: `cd ~ && xcrun simctl list devices | grep D2DEDD44`. Then, if you choose: `cd ~ && xcrun simctl erase D2DEDD44-CA63-4DE2-A5C3-28CFB38ABB87`. Not known: which room uses it; that room's next picture run then starts from a fresh device, which fills again by 4 to 5 GB
> **The lead, 5 December, 05:18. The third probe is in and read by me (P-23, 04:09 to 04:53; it removed nothing).**
> - **Free: 46.8 GB at 05:09** (a session's own reading; 55.2 at 04:10, 50.0 at 04:51). Since 03:40 that is about 6.5 GB an hour; since 00:03 about 8.7. **By those two rates the number reaches the rooms' stop (3 GB) between about 10:10 and noon.**
> - **Ruled out:** the swap (one file of 1 GB, unchanged all through); the other four rooms (5.1 GB together, +0.03 GB in the watch); this account's temporary and cache folders (under 0.85 GB).
> - **In the watch the free space fell by 5.2 GB and everything measured grew by 1.15 GB.** So 4.05 GB is in nothing a room can measure. It came in two bursts.
> - **The builder's guess, not proved:** Time Machine's local snapshots on the Studio. There were four at 04:09 (one an hour from 00:16) and a fifth was made at 04:17. A snapshot holds every block deleted or overwritten after it, and the rooms rewrite gigabytes of build folders each hour. Nobody in the workshop can measure a snapshot's size.
> - **If that is it:** Apple says these snapshots are kept for 24 hours, are deleted by macOS itself as space is needed, and are counted by the Mac as available space ([About Time Machine local snapshots](https://support.apple.com/102154)). Then the disk does not truly run out. But the number the rooms read still falls, and the rooms stop by that number. Whether macOS frees them fast enough on this Mac I do not know.
> - **Yours to choose when you are up; it also tests the guess:**
>   - [ ] Read the free space: `cd ~ && df -k /System/Volumes/Data | tail -1`
>   - [ ] Apple's own way to delete the snapshots: on the Studio, System Settings, General, Time Machine: turn off automatic backups, wait a few minutes, turn them on again
>   - [ ] Read the free space again with the same command and tell me the two numbers. A jump of tens of GB means the guess is right
> **The lead, 5 December, 07:17. Free: 32.1 GB at 07:07** (the rooms' own readings: 46.4 at 05:10, 40.8 at 05:49, 36.6 at 06:22, 33.5 at 06:39). That is about 7.5 GB an hour since 05:09. **At that rate the rooms stop for the disk at about 11:00.** By my count the last checks of this release end between 10:30 and 11:00, so it is close. Nothing has stopped so far. The test above (Time Machine's automatic backups off and on, the free space read before and after) is still yours, and would settle it.

> Here’s some relevant output. I’ve also put a screenshot `'/Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/screenshots/Screenshot 2026-12-05 at 15.08.54.png'` in the exploration folder which is taken from a Finder window on Studio in the admin’s account, showing 145.58 GB of free space. I think it’s highly likely related to the Time Machine backup. I don’t think this should slow us down now. I’ve reconnected my Time Machine drive, which was removed for a long period of time, and it is doing a Time Machine backup sync now. We can revisit this after run 21. 
```
cd / && diskutil info /System/Volumes/Data | grep -i -E 'free|purgeable|used'%  (base) % cd / && diskutil info /System/Volumes/Data | grep -i -E 'free|purgeable|used'
   Volume Used Space:         2.0 TB (1951929004032 Bytes) (exactly 3812361336 512-Byte-Units)
   Container Free Space:      16.8 GB (16842244096 Bytes) (exactly 32895008 512-Byte-Units)
(base) % cd / && sudo du -xsh /Users/* 2>/dev/null | sort -h                  /
Password:
6.2G	/Users/Shared
176G	/Users/celebrimbor
1.3T	/Users/chen
(base) % cd ~ && df -k /System/Volumes/Data | tail -1                                                                                                                         /
/dev/disk3s5  1948455240 1906382216  16245948   100% 7122167 162459480    4%   /System/Volumes/Data
(base) %
```

> [!NOTE] Claude
> **The lead of run 21 (https://claude.ai/code/session_01AyWSDd9qcg2MvuhismCRya), 5 December, 15:22. Taken: the disk does not hold run 21, and we come back to it after the run.**
> - **Your numbers fit the snapshots.** Finder counts 145.58 GB as available (your picture of 15:08); `df` and `diskutil` count 16.2 to 16.8 GB as free. The difference, about 129 GB, is space macOS says it can give back when it is needed, which is what Apple says of Time Machine's local snapshots. Not proved to be all snapshots: neither command names what the 129 GB is
> - **Where the used space is:** your own account 1.3 TB; the workshop's 176 GB (161 GB on the night of 4 December); Shared 6.2 GB
> - ==**One thing for run 21: the rooms go by `df`'s number, not Finder's.**== It is 16.2 GB now, and a room stops under 3 GB. In run 20 that number fell by 6.5 to 9.6 GB an hour with five rooms at work, and it never came low enough to show whether macOS gives the space back by itself. If it does not, the rooms stop about two hours into the run
> - **What I do:** the rooms' rule stays (under 3 GB a room waits five minutes, up to three times, then ends its session and says so; nothing is lost). I read the rooms' numbers at every wake of the first hours and tell you at once if they sink towards 3 GB
> - **What would take the risk away, only if you want it, about a minute on the Studio before bed:** System Settings, General, Time Machine: automatic backups off, a few minutes, on again (Apple's own way to delete the local snapshots; the block of 05:18 above). It would interrupt the backup that is running now, so it is yours to weigh. If you leave it, the run's first two hours show what macOS does

## Merged by you on 5 December (your "merged" at 11:56): the app as 0.52.0

> [!NOTE] Claude
> **The lead, 5 December, 09:56:** all 24 pieces in it have passed. Seven are level 3, and I read the code of each myself (N-25, N-26, N-31, N-33, N-40, B-146, J-02). The cut is `piece/V-12` and is frozen from now. In the workshop all 12,398 checks pass and the four builds (iPhone and Mac, each clean and Release) have no errors and no warnings, by the builder and by the reviewer. Must try, Try later, what changed unasked, what nobody verified and the known limits are at the foot of this note.

### In short

- **"On this iPhone" reads print with the phone's camera:** "Scan the cover" in Add a book; "Scan a page" and "Read a screenshot or photo" in Capture. Read on the phone; the photos are not saved and not sent
- **"Remind me to read" in "On this iPhone":** the phone's own reminder, at your hour on your days. A tap opens Library. None on a day with pages logged. Cancelled while "On my Mac" is chosen, and set again when you come back (your answer 160)
- **Notes in "On this iPhone":** your thoughts by day and your words by book, with a search and "Share as Markdown"
- **"Find books in Open Library":** a switch, off until you turn it on. Then Add a book has "Look up in Open Library" and "Scan the barcode"
- **Capture:** "1 word kept." goes by itself after about five seconds, and the instructions on the empty page are gone (your message of 01:58)
- **Hidden books, "On my Mac":** "Forget", once your Mac's service is 0.52.0 (your answer 159)
- **The app's own version** at the foot of Settings, in both modes
- **Groundwork for iCloud, nothing you can see.** Nothing reaches iCloud in this release, and there is no switch for it

### 1. The app: merge, build, onto the phone

- [x] The watcher's window: Ctrl-C
- [x] Merge (one fast-forward of 42 commits, to `piece/V-12`; one of the 42 is a merge commit, where the run's two lines were joined; by my count and the reviewer's no commit carries an address that is not `noreply`):
  ```
  cd ~/Code/Duo && git fetch origin && git merge --ff-only origin/piece/V-12 && git push origin main
  ```
- [x] `cd ~/Code/Duo && sh Checks/version.sh` (it says 0.52.0 (5200))
- [x] `cd ~/Code/Duo && sh Checks/build.sh mac clean` (it ends with 0 errors, 0 warnings)
- [x] `cd ~/Code/Duo && sh Checks/build.sh watch` (the watcher again)
- [x] In Xcode, run Gofrado on the phone. The project file, `Info.plist` and the package's lock file are as your commit left them: outside the code and the checks only the version's file changed
- [x] Tell me "merged" and I read the merge

> [!NOTE] Claude
> **The lead, 5 December, 11:58. The merge is read, and it is right.**
> - GitHub's `main` of the app is the cut, `piece/V-12` (133b146), and its version file says 0.52.0 (5200)
> - From the old `main`: 42 commits, 1 of them a merge, none with an address that is not `noreply`
> - **All 1,221 tracked files in your `~/Code/Duo` are the same as GitHub's** (compared by their hashes on your MacBook: 0 differ, 0 missing)
> - The app's 25 branches are gone from GitHub; the five probes are kept
> - Yours now: the Must try at the foot of this note. My list for the comparison stands in `duo-team/claude-code/_to_delete/` on your MacBook, for you to delete

### 2. Tidy the branches (any time after both merges)

- [x] The app's 25:
  ```
  cd ~/Code/Duo && git push origin --delete piece/B-141 piece/B-143 piece/B-144 piece/B-146 piece/B-147 piece/C-01 piece/C-02 piece/C-03 piece/J-02 piece/J-03 piece/N-21 piece/N-22 piece/N-23 piece/N-24 piece/N-25 piece/N-26 piece/N-27 piece/N-27-fix-1 piece/N-28 piece/N-29 piece/N-31 piece/N-32 piece/N-33 piece/N-40 piece/V-12
  ```
- [x] The service's 13:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git push origin --delete piece/B-138 piece/B-142 piece/B-145 piece/D-02 piece/D-03 piece/D-05 piece/D-06 piece/D-07 piece/D-08 piece/D-09 piece/V-10 piece/V-11 piece/V-13
  ```

Each of these is wholly inside its cut (checked one by one). Kept: the app's `piece/P-05`, `piece/P-10`, `piece/P-15`, `piece/P-17` and `piece/P-20` (probes; the last two have checks owed next run) and the service's `piece/D-10` (built, not released).

> [!NOTE] Claude
> **The lead, 5 December, 12:16. This step was in the wrong place, and that was my mistake** (your question of 12:15). I put the delete line for the service's 13 branches here, under the app's steps, and the app's section above the service's. So a reader going down the note met the line that deletes `piece/V-13` before the line that merges it. The words "any time after both merges" in the heading were the only guard. I had copied the shape of the 0.51.0 note, where the app was the only thing to merge.
> - **What it could have cost:** had you run it before the service's merge, the 0.52.0 cut would have been gone from GitHub. It would still have stood in the workshop's rooms on the Studio and in my own copy, so it could have been brought back, but only with work, and not by me: I never push to `service`
> - **What it did cost:** nothing. You stopped, merged first, and deleted afterwards. `main` is the cut
> - **My rule from now:** a release note holds no delete line for a branch until I have read the merge that holds it. The tidy lines are written after your "merged", one repository at a time, under that repository's own steps

## Done: your Mac's service as 0.52.0 (merged, tested and deployed by you on 5 December, between 11:56 and 12:13; it brought 0.51.1 with it)

> [!NOTE] Claude
> **The lead, 5 December, 09:25:** B-138, B-142, B-145, D-09 and V-13 have passed. B-138 and B-145 are level 3: I read their code myself. **The service only. One merge brings 0.51.1 too:** you need not do the 0.51.1 steps further down first. The cut is `piece/V-13` and is frozen from now. Do this before the app if you want to try "Forget".

### Your steps

- [x] Merge (one fast-forward of 15 commits, to `piece/V-13`; one of the 15 is a merge commit, where a piece took in the 0.51.1 cut; by my count no commit carries an address that is not `noreply`):
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git fetch origin && git merge --ff-only origin/piece/V-13 && git push origin main
  ```
- [x] Test:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && pip install -e ".[dev]" && pytest
  ```
  Expect 3,041 tests in all and none failed (the workshop's count, by both sessions: 3,040 passed, 1 skipped, the one that wants `zstandard`; your 0.51.0 run was 2,881)
- [x] Deploy:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ./deploy/install.sh
  ```
  Expect "Version 0.52.0" and its checks passing
- [x] Tell me "service merged" and I read the merge

> [!NOTE] Claude
> **The lead, 5 December, 11:58. You have merged it, and I read the merge without waiting for your word.** GitHub's `main` of the service was still the old one at 11:56 and was the cut at 11:57.
> - GitHub's `main` of the service is the cut, `piece/V-13` (5f14e65), and it says 0.52.0
> - From the old `main`: 15 commits, 1 of them a merge, none with an address that is not `noreply`
> - **All 318 tracked files in your `duo-service` folder are the same as GitHub's** (0 differ, 0 missing)
> - **12:06: Test is ticked now; Deploy is not.** Until `./deploy/install.sh` has said "Version 0.52.0", your Mac still runs 0.51.0, and "Forget" does not show in the app
> - "The service's 13" under the app's tidy step is ticked, but all 13 branches were still on GitHub at 11:58. Run that line again when you like; it is safe now that `main` holds the cut
> **The lead, 5 December, 12:13. Your message of 12:13 is taken: all four steps are ticked, and the service is merged, tested and deployed.**
> - **Had you run these steps last night? No.** This section was written at 09:25 today. What you ran last night, at 00:14, was 0.51.0. And GitHub's `main` of the service was still 0.51.0's at each of my looks today (07:16, 09:16, 11:56) and the 0.52.0 cut only at 11:57. Your merge command ends in a push, so an earlier merge of 0.51.1 or 0.52.0 would have shown there
> - Running them twice does no harm: the second merge says it is already up to date, and the deploy installs the same version again
> - The service's 13 branches are gone from GitHub now (seen at 12:13); `piece/D-10` is kept. Nothing is lost: `main` is the cut, and each of the 13 was wholly inside it
> - Not verified by me: that your Mac answers as 0.52.0. The first Must try line below ("Test connection") shows it

### Must try

- [x] **"On my Mac":** in the app, the cog, "Test connection". Right: "Connected to Gofrado on your Mac 0.52.0. …"
- [ ] **"On my Mac":** the fetch, in Terminal on your MacBook:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ~/.venvs/duo-service/bin/python tools/coverage_trial.py fetch
  ```
  Right is one of the two results written under 0.51.1 below, with one difference: **the window is no longer silent.** While a file comes, a line about every half minute, of the form "fetch: wiktionary: 8.0 MB of about 50.0 MB" (with the real sizes); then "fetch: wiktionary: reading the raw file for its English lines", lines ending "lines read so far", and last "fetch: wiktionary: N lines read, M English taken". If you see a Python traceback, paste it to me

> [!NOTE] Claude
> **The lead, 5 December, 12:29. Your fetch of 12:26: the tool did what it should, and WordNet's site did not answer.** It is the second of the two right results: three lines that it is trying again, then one plain "Stopped: oewn:" line, no traceback, exit 1, and nothing lost (ECDICT stays whole).
> - **The site, seen from my side at 12:27 to 12:28:** its front page loaded once, and a moment later the site did not answer in time. So it answers on and off; the fault looks like the site's, not your network's. Not proved
> - **Before you try again,** this says in at most twenty seconds whether it answers (a number such as 200 means yes; an error line means no):
>   ```
>   cd ~ && curl -sS -m 20 -o /dev/null -w '%{http_code} %{time_total}s\n' -I https://en-word.net/static/english-wordnet-2025.xml.gz
>   ```
>   When it answers, run the fetch again. The file is small (the site's own page says 10.8 MB)
> - **A fault of the tool's design, found by this:** the big Wiktionary download waits behind WordNet, so one silent site holds up everything. And a file you downloaded yourself cannot be handed to the tool. Both are small; I put them first in the service's room for the next run: each source fetched on its own, and a way to give the tool a file, checked as a downloaded one is
> - **I found no second official address for the 2025 file:** the project's own releases point to this one site
> **The lead, 5 December, 12:33. Your `curl` of 12:32 timed out too, with nothing received.** Its wording ("Operation timed out … with 0 bytes received") is curl's for a server that was reached and then sent nothing.
> - **From my side at 12:32 the site's downloads page loaded,** and the project's own README names exactly the address the tool asks. So the address is right, and the site's pages are up; what is silent is the file, or the site towards your Mac
> - **One line tells which** (a plain page of the same site):
>   ```
>   cd ~ && curl -sS -m 20 -o /dev/null -w '%{http_code} %{time_total}s\n' https://en-word.net/downloads
>   ```
>   - It prints 200: your Mac reaches the site, and it is the file that the site does not hand out. Then, in Safari on the MacBook, open that page and click `english-wordnet-2025.xml.gz`. If Safari gets the file while curl and the tool do not, the site is keeping programs out, and that is not something the tool should get round: you download it yourself, and the next run's piece lets the tool take your file
>   - It times out as well: the whole site is silent towards your Mac. Then it is the route between you and the site; another network (your phone's hotspot) would show it
> - The tool tells the site honestly what it is ("gofrado-coverage-trial"); it does not pose as a browser, and I do not suggest that it should
> **The lead, 5 December, 13:11. Your `curl` of 13:11 on the plain page timed out too.** So the whole site is silent towards your Mac, while its pages loaded from my side at 12:27 and 12:32. It is not the file, and not the tool: it is something between your Mac and that site.
> - **The next line asks the same page once over each of the two kinds of internet address** (at most forty seconds):
>   ```
>   cd ~ && curl -4 -sS -m 20 -o /dev/null -w 'IPv4: %{http_code} %{time_total}s\n' 'https://en-word.net/downloads'
>   cd ~ && curl -6 -sS -m 20 -o /dev/null -w 'IPv6: %{http_code} %{time_total}s\n' 'https://en-word.net/downloads'
>   ```
>   - One line says 200 and the other times out: one of the two routes from your Mac to the site is broken, and programs pick the broken one first. Tell me which
>   - Both time out: try once from another network (the MacBook on your phone's hotspot), and turn off any VPN or Tailscale exit node first if one is on
>   - Both say 200: the site has come back; run the fetch again
> **The lead, 5 December, 13:14. The line I first gave here was one loop, and it hung at "cmdand for>" when you pasted it: my mistake.** Your shell puts a backslash before a `;` that follows a web address, so the loop never ended. Ctrl-C leaves that prompt. The two lines above replace it: one command each, the address in quotes. From now, in a command for you, a web address stands in quotes and nothing but a space follows it
> **The lead, 5 December, 13:16. Both of your lines of 13:16 timed out: IPv4 and IPv6 alike, with nothing received.** So it is not one broken route. Your Mac is reached by other sites (ECDICT came from GitHub last night), and this site's pages load from my side: what is left is your network's path to this one site, or the site keeping your network out. I cannot tell which from here.
> - **Nothing is lost and nothing presses:** the trial needs WordNet only before its real run
> - [ ] If you want to know now: put the MacBook on your phone's hotspot (any VPN or Tailscale exit node off) and run the first of the two lines above once. 200 means your home network's path is the trouble
> - [ ] If it says 200 there, run the fetch on the hotspot and watch for the line "fetch: oewn: N entries". When it shows, WordNet is in and recorded. Then press Ctrl-C before the large Wiktionary file uses your mobile data (a Python traceback after Ctrl-C is expected here and harms nothing), go back to your own network, and run the fetch again: it takes Wiktionary up where it stopped
> - Otherwise leave it, and try the fetch again another day. The next run's first piece in the service's room lets the tool take a file you hand it, and fetches each source on its own
> **The lead, 5 December, 13:21. Your hotspot gave the same two timeouts (13:20). I led you wrong since 12:33: it is most likely the site itself that answers nobody, not your network.**
> - **What I built on, and should not have:** at 12:27 and 12:32 the site's pages "loaded from my side". The tool I read web pages with can answer from a stored copy; I cannot tell that it asked the site itself. The one request of mine that had to go to the site itself (the file, at 12:28) failed
> - **A request of my own to the site at 13:20, from my workspace, timed out with nothing received,** as yours do. My workspace's network is restricted, so alone that proves little; with your two networks it points one way
> - **So:** stop testing; there is nothing to mend on your Mac or your network. The three tests I asked of you after 12:33 could not have found anything. I am sorry for the time
> - **What is left to do:** wait for the site, or question 163 in [[Gofrado - questions for you 30 November 2026|Gofrado: questions for you (30 November 2026)]] (the 2024 edition from Oxford's archive as a stand-in). The next run's first piece in the service's room stands as written
> **The lead of runs 12 to 20, 5 December, 14:16. Your answer 163 is (b): Oxford's 2024 edition stands in, and the 2025 edition replaces it when it can be had.** Found at once: Oxford's repository stands behind a bot check, which refused my own request at 14:15, and your rule says such checks are not got round. So the tool cannot fetch that copy by itself; you can, in Safari. Question 164 in the question list asks how to go on (my suggestion: you download the file and hand it to the tool, once that piece is built)
- [ ] **"On my Mac":** then the plan, as under 0.51.1 below. Send me its "check A" line and its dollar lines before any real run (counts only)
- [x] **"On my Mac", once the app is 0.52.0:** "Forget" on "Test One" and "Test Two"; the line is in the app's Must try

### What changed

- **B-145:** "Forget" for a hidden book with nothing saved under it (your answer 159). Your Mac says for each hidden book whether it can be forgotten, and takes a forgotten title off its hidden list. Nothing else is written: its Bear note, your word bank and Anki are not touched
- **B-138:** a copy of your Mac's thoughts, captured words, books and days read, in the shape "On this iPhone" keeps (your answer 142). Reading only, behind your pairing code like every other request. **Nothing in the app asks for it yet**
- **B-142:** your Mac remembers which words it has taken from the phone, so that a word sent twice is taken once
- **D-09:** the trial's fetch says how far it has come; a disk that cannot be written and a damaged file each end in one plain line; a half-finished WordNet download is taken up at the address it began at
- **V-13:** the number

### Not verified by anyone

- The real fetch, still: the workshop has no network. You are the first
- "Forget" between a real app and your real Mac: both sides were read, and their names match
- The copy asked for by a real phone: nothing asks for it yet

### Known limits

- **"Forget" with a damaged file on your Mac:** if one of three files (your chosen PDFs, your bookcases, your reading plan) is itself damaged, your Mac reads it as empty, and "Forget" could then be offered for a book that has a PDF, a spine or a place in the plan. What would go is that title's row in the hidden list and nothing else. Mended first in the next run
- **The copy leaves out a book** that stands on your shelf while an older removal of the same title is still in Recently Deleted. Nothing uses the copy yet; it is mended before the phone's half is built
- **The fetch:** if your MacBook's disk fills while the English lines are written out, the tool says the raw file is damaged and sets it aside, so the next fetch downloads it again (a file of some gigabytes; its size is not verified). The tool does not start under 6 GB free
- D-10 (one plain line for every other error of the trial's tool, and no stray "Exception occurred" line in the tests) is built but not in 0.52.0

## Inside 0.52.0: your Mac's service's 0.51.1 (the mend of the trial's fetch)

> [!NOTE] Claude
> **The lead, 5 December, 09:25:** not merged by you yet, and no need to do it separately: the 0.52.0 steps above bring it. What is written below stays true, with 0.52.0 where it says 0.51.1.

> I’ve skipped this section’s “Your steps” because I believe the above steps for 0.52.0 have superseded this. 

> [!NOTE] Claude
> **The lead, 5 December, 03:24:** D-07, D-08 and V-11 have passed. This mends the two faults your fetch of 00:16 showed. **The service only; the app stays 0.51.0** (the two numbers may differ). The cut is `piece/V-11` and is frozen from now. A helper read D-08's whole diff, and I read its addresses and the cut myself, because the workshop has no network: **nobody has run this against the real sites. You are the first.**

### Your steps

- [x] Merge (one fast-forward of 5 commits, to `piece/V-11`):
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git fetch origin && git merge --ff-only origin/piece/V-11 && git push origin main
  ```
- [x] Test:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && pip install -e ".[dev]" && pytest
  ```
  Expect 2,918 tests in all and none failed (the workshop's count, by both sessions: 2,917 passed, 1 skipped, the one that wants `zstandard`; your 0.51.0 run was 2,881). The tests no longer depend on how much room your disk has
- [x] Deploy:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ./deploy/install.sh
  ```
  Expect "Version 0.51.1" and its checks passing
- [x] Tell me "service merged" and I read the merge

### Must try

- [x] **"On my Mac":** in the app, the cog, "Test connection". Right: "Connected to Gofrado on your Mac 0.51.1. …"
- [ ] **"On my Mac":** fetch again, in Terminal on your MacBook:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ~/.venvs/duo-service/bin/python tools/coverage_trial.py fetch
  ```
  Right is one of two, and **neither is a Python traceback**:
  - **WordNet's site answers:** after the marks and "fetch: the three open sources", no line for ECDICT (it is whole already), then "fetch: oewn: N entries" with N above 120,000. Then **nothing is printed while the Wiktionary file downloads and is read, possibly for tens of minutes**: leave the window alone. Last, a line beginning "fetch: wiktionary:" with the lines read and the English ones taken
  - **WordNet's site is still down:** three lines beginning "fetch: oewn:" that say it is trying again (after 10, 30 and 90 seconds), then, after about six minutes, one line beginning "Stopped: oewn:" that says the site did not answer and to run fetch again. Nothing is lost; try again later
  - If you see a traceback in either case, paste it to me
- [x] **"On my Mac":** when the fetch has ended with the Wiktionary line, the plan again:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ~/.venvs/duo-service/bin/python tools/coverage_trial.py run --oxford --plan
  ```
  Right: the whole plan, ending "--plan: nothing was sent and no key was read." **Send me its "check A" line and its dollar lines before any real run** (counts only)

### What changed

- **D-08:** a network failure during the fetch ends in one plain line and is tried again three times first. WordNet is asked at `en-word.net/static/…`, the address the project's own releases use, and only then at `/downloads/…`. A half-finished download is taken up again only from the address it began at
- **D-07:** the trial's tests no longer read your real disk's free space (tests only; the real tool still refuses under 6 GB)
- **V-11:** the number

### Not verified by anyone

- The real sites: both WordNet addresses, kaikki.org's, the sizes ("about 3 GB" is still my brief's figure), and a real download taken up again after a break
- Whether the 2025 WordNet file passes the tool's own size check (at least 120,000 entries; the project's table gives the 2025 edition about 136,000 words, and I am assuming those are what the tool counts)

### Known limits

- Nothing is printed while the Wiktionary file downloads
- When `/static/` answers "not found", the tool moves to `/downloads/` without saying so
- If the disk fills on the very last bytes of a download, a traceback still shows; the download is taken up correctly at the next fetch

## Done: your Mac's service as 0.51.0 (merged by you on 5 December, 00:14)

> [!NOTE] Claude
> **The lead, 4 December, 23:57:** D-06 and V-10 passed at 23:54, so this part is ready without waiting for the rest of run 20. **The service only; the app is not touched.** It carries the trial's second and third parts and their guards (D-02, D-03, D-05, D-06). Nothing of it runs by itself: it is the tool `tools/coverage_trial.py`, which only you start. The cut is `piece/V-10` and is frozen from now.

### Your steps

- [x] Merge (one fast-forward of 22 commits, to `piece/V-10`):
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git fetch origin && git merge --ff-only origin/piece/V-10 && git push origin main
  ```
- [x] Test:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && source ~/.venvs/duo-service/bin/activate && pip install -e ".[dev]" && pytest
  ```
  Expect 2,881 tests in all and none failed. The workshop's count is 2,880 passed, 1 skipped (the one wants `zstandard`, which your venv has); about eleven minutes on the Studio. **If your MacBook has under 6 GB free,** some tens of the trial's tests fail with "Only N GB free … 6 GB are needed": that is the tests reading your real disk, not a fault of 0.51.0 (83 failed that way on the Studio tonight; D-07 mends the tests in the next release)
- [x] Deploy:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ./deploy/install.sh
  ```
  Expect "Version 0.51.0" and its checks passing
- [x] Tell me "service merged" and I read the merge. Leave the branches as they are: run 20 still builds on `piece/V-10`

> [!NOTE] Claude
> **The lead, 5 December, 00:15. The merge, read (your "service merged" of 00:14):**
> - GitHub's `main` of the service is the cut (aa98fa2): 22 commits, no merge commit, no private address in them (counted, not printed).
> - On your MacBook, all 311 tracked files of the service's folder are byte for byte the cut's; `pyproject.toml` says 0.51.0.
> - **Your 2,881 passed is the first whole clean run at 0.51.0.** The workshop had none, because of the Studio's disk. That line under "Not verified" is now answered by you.
> - **The line "Exception occurred during processing of request from ('127.0.0.1', …)":** not a failed test. Python prints it when a small stand-in web server inside the tests meets a connection its client has already closed. The workshop saw the same line twice before, with no failure and not at every run (a probe of late November, and a check on 2 December), and nobody traced it. Three places in the tests start such a server: the stand-in for Anki's days, the stand-in for a web page's source, and, new in 0.51.0, the trial's rating page. I do not know which one printed it tonight. If the lines right after it are still in your Terminal (a traceback: file names and an error's type, no word of yours), paste them and I can say. It goes on the list of owed tests either way.
> - Still open here: the two Must try lines below.

### Must try

- [x] **"On my Mac":** in the app, the cog, "Test connection". Right: "Connected to Gofrado on your Mac 0.51.0. …" (0.50.0 means the old service is still running)
- [x] **"On my Mac":** in Terminal on your MacBook:
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ~/.venvs/duo-service/bin/python tools/coverage_trial.py run --oxford --plan
  ```
  Right: the first line is "--plan: makes the run's folder and draws its sample if there is no run yet, and matches it against the open sources already on this Mac; it downloads nothing, sends nothing and reads no key." Then, most likely, "Stopped: --plan: the open sources are not on this Mac yet …" with the command that fetches them. That stop is right. Go no further for this Must try

> [!NOTE] Claude
> **The lead, 5 December, 00:15. Your output of 00:15 (pasted in the chat) is right:** the first line as written, the marks and the bounds, then "Stopped: --plan: the open sources are not on this Mac yet (ecdict, oewn, wiktionary not present and whole) … No run was made, nothing was sent and no key was read." The `[1]` in your prompt is the tool's own way of saying it stopped. This line can be ticked. What comes next is under "The real run", and is yours to start.
> Output

### The real run: yours to start, when you choose

Not before the two lines above are ticked. One Terminal window only.

- [x] **Fetch the open dictionaries:**
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ~/.venvs/duo-service/bin/python tools/coverage_trial.py fetch
  ```
  It downloads three open sources (Wiktionary's extract from kaikki.org, Open English WordNet from en-word.net, ECDICT from GitHub) into `~/.local/share/gofrado-open-data/`, outside Dropbox: "about 3 GB", which is my brief's figure and not measured. It sends nothing of yours (the three sites see your internet address, as any website does), refuses under 6 GB free, and takes up a broken download where it stopped. **Nobody has run it against the real sites:** the workshop has no network. If it stops, send me its "Stopped:" line

> [!NOTE] Claude
> **The lead, 5 December, 00:20. Your fetch of 00:16 (pasted in the chat) stopped at the second source, and showed two faults of the tool. Wait for the mend before you fetch again.**
> - **What worked:** ECDICT is fetched, checked (770,611 rows) and recorded. A second fetch will not download it again. A run folder was made (`run-20261205-0016`); nothing was asked of Claude, nothing sent and no key read.
> - **What failed:** Open English WordNet's site did not answer within 60 seconds. The tool should have said so in one "Stopped:" line; it showed a Python traceback instead. Fault one, mine to mend.
> - **Fault two, likely:** the tool asks for the WordNet file at `en-word.net/downloads/…`, and the address another downloader of the same file uses is `en-word.net/static/…`. The site did not answer my own two tries a minute later either, so I could not confirm which is right.
> - **The mend (D-08, then the service as 0.51.1):** a network fault ends in one plain line and is tried again three times; WordNet is asked at the address that exists. **Ready since 5 December, 03:24: its steps are at the top of this note.**
> - **If you want to settle the address now** (prints two status lines, nothing else): `cd ~ && for p in static downloads; do curl -sI --max-time 30 "https://en-word.net/$p/english-wordnet-2025.xml.gz" | head -1; done`
- [ ] **`--plan` again** (the command above). Right: the whole plan: each step with its calls and "at most $…", a line "check A: N items can be linked, of the 80 it needs", what is sent, what is kept from Claude, the cap, and last "--plan: nothing was sent and no key was read." **Send me the check A line and the dollar lines before you go on** (counts only). If the check A line ends "Q2 cannot be decided in this run", stop there
- [ ] **The run itself:**
  ```
  cd ~/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && nice ~/.venvs/duo-service/bin/python tools/coverage_trial.py run --oxford
  ```
  It prints the same plan, then "Type yes to go on". Only "yes" sends anything. I give you no command with `--yes`

**What leaves your Mac for Anthropic when you type yes** (model `claude-opus-5-5`, your own key; the plan prints these lines itself):

- For the judge: for each sampled word, one sentence of yours, the word as printed, its lemma, and the open dictionaries' meanings
- For check A, because of `--oxford`: the same sentence and word, with your stored Oxford meanings of the linked entry, each its part of speech and gloss
- For the writer: sections 2 and 3 of your `AUTHORING_SPEC.md`, one sentence of yours, the word as printed, your card's part of speech, and the open meanings judged to fit
- Kept from Claude: your card's gloss or Chinese, a book's title, any other card, Anki, Bear
- **Whether Oxford's text may be sent to such a service is a question for the licence you hold, or a lawyer. I do not answer it.** Without `--oxford` nothing of Oxford is sent, and the run then cannot decide its second question

**The money:** at most $8 a run, held in the code; `--max-usd` can only lower it. Each call's most is written to the disk before it is sent, so a stop, Ctrl+C or a crash never loses count; what is recorded can stand above your Console's, never below. The spending shows in the app under Settings, "Claude's use".

### Not verified by anyone

- A real call to Claude, a real key, and the cap against real prices
- How many items check A can link on your real data (the link between a card's sense and the Oxford entry's senses has never been seen)
- Whether your private folder takes the lock (a local folder should; if not, the tool stops with an error before anything is sent)
- A power cut; two copies in two real windows; a keyboard's Ctrl+C
- ~~A whole clean test run at 0.51.0 on a disk with room~~ Done by you on 5 December, 00:14: 2,881 passed on your MacBook

### Known limits

- Two `run` commands started in the same instant, with no run yet, can make two runs, each with its own $8 and its own yes. Hence one window
- `--yes` also answers the question `--new-run` asks
- Two tests are owed (the stop at exactly five failed calls in a row; a second copy shown to write nothing). The code is right in both, by reading

## The pieces of run 20, and where each stands

**Your Mac's service, first: the dictionary trial released as 0.51.0 of the service.** You run nothing real of the trial until this is deployed.

| Piece | What it does | Where it is built | Stands at 09:56 |
|---|---|---|---|
| D-06 | The trial's tool: one copy at a time on a run (the last way to pass the cap of $8), and small truths left by D-05 | service | **passed** at 23:54. I read the lock myself: a second copy on a run stops before it reads or writes anything |
| V-10 | Your Mac's service says 0.51.0, with the trial's second and third parts (D-02, D-03, D-05, D-06) | service | **passed** at 23:54; **merged by you** on 5 December, 00:14 (2,881 passed on your MacBook) |
| B-138 | A copy of your Mac's thoughts, words, books and days read, in the shape "On this iPhone" keeps (your answer 142) | service | **passed** at 09:23 (level 3; I read its route myself: reading only, behind your pairing code). One fault to mend before the phone's half: Known limits above |
| P-19 | A probe: what fills the Mac Studio's disk, reading only | no code | **reported** at 23:52 (above) |
| P-20 | A probe: each answer of a review in "On my Mac" (Again, Hard, Good, Easy, a mark, a flag) reaches the stand-in Mac once and in order, as built now | app, no change to the app | **reported** at 03:27: yes, each answer (Again, Hard, Good, Easy, with a mark and a flag) reaches the stand-in Mac once and in order; seven picture runs, none disturbed by the other rooms. Its check waits for the first reviewer |
| P-21 | A probe: the same review on the app as it was before the pages were rebuilt, and the comparison | app, no change to the app | drafted and **held**: it runs only when no other room is working (the old version's clean-up ends every room's test runner) |
| D-07 | The trial's tests no longer read the real disk's free space | service | **passed** at 01:20 (tests only; 2,885 passed on the Studio, and again with every test told the disk has 1 GB) |
| D-08 | The trial's fetch: a network failure ends in one plain line and is tried again three times; WordNet asked at the address that exists (your fetch of 00:16) | service | **passed** at 03:24 |
| V-11 | Your Mac's service says 0.51.1, with D-07 and D-08 | service | **passed** at 03:24. With D-07 and D-08 it is the release 0.51.1, ready above |
| B-142 | Your Mac remembers the words it has taken from the phone, so that a repeat is ignored | service | **passed** at 09:23 |
| B-145 | "Forget" a hidden book that has nothing saved under it: your Mac's half (your answer 159) | service | **passed** at 09:23 (level 3; I read its code myself: only your Mac's hidden list is written) |
| D-09 | The trial's fetch says how far it has come, about every half minute; a full disk or a damaged file ends in one plain line; a 416 and a part begun at WordNet's second address are handled | service | **passed** at 09:21: for each of its six rules of code a planted fault fails a named test |
| P-23 | A probe: the disk watched for forty minutes, with the swap, the snapshots and the other rooms' sizes | no code | **reported** at 04:53 (above) |
| V-13 | Your Mac's service says 0.52.0, with B-138, B-142, B-145 and D-09 | service | **passed** at 09:21. With B-138, B-142, B-145 and D-09 it is the release 0.52.0 of the service, ready above |
| D-10 | The trial's tool ends any other error in one plain line and writes what happened to a file; two tests; the stray "Exception occurred" line in the tests | service | built at 05:50, all four of its rules by its own report (level 3). **Not in 0.52.0:** it and its check wait for the next run |

**The app, first builder's line.** It starts from B-141, which passed on 4 December and is in this release.

| Piece | What it does | Where it is built | Stands at 09:56 |
|---|---|---|---|
| B-141 | Recently Deleted: checks that hold "Delete now" behind its question, the line about a new photo kept, "not known" for a lost answer | app | **passed** on 4 December |
| N-21 | "Scan the cover" in "On this iPhone": the title and author read on the phone | app | **passed** at 01:20. Nobody has seen a real cover read by a real phone: the simulator cannot read a drawn cover |
| N-22 | Scan a page into Capture, in "On this iPhone" | app | **passed** at 03:23. Nothing leaves the phone; the photos are saved nowhere. Nobody has seen a real page read by a real phone |
| N-23 | A screenshot or photo from Photos into Capture, in "On this iPhone" | app | **passed** at 03:23. The system's own photo picker, which needs no permission to your photo library |
| N-27 | The rule for two devices that changed the same thing | app | **held** at 03:23: for one kind of record the answer differs with which device is asked first. Nothing in the app calls the rule yet, so nothing you do can meet it. Its mend (N-27-fix-1) is queued at the end of this line (brief read by me: the earlier of the two change times is kept, whichever device is asked). The mend was built at 05:27: before it 13 of its new checks failed, all on that one kind of record, and after it none (its report and its check). **The mend passed at 09:23, and N-27's hold is lifted** |
| P-17 | A probe: a tester's first run in "On this iPhone" | app | **reported** at 05:46, read by me. A fresh install cannot reach "On this iPhone" without a typed pairing code, and its first page shows your Mac's address, which is compiled into the app. Questions 161 and 162 in [[Gofrado - questions for you 30 November 2026|Gofrado: questions for you (30 November 2026)]] |
| C-01 to C-03 | iCloud's first three pieces: the seam, the log of changes, a stand-in second device. Nothing goes to iCloud in them | app | all three built by 02:45. **C-01 passed** at 03:51: nothing in the app names CloudKit; eleven kinds of record travel, the switches and Claude's answers stay on each device. **C-02 and C-03 passed** at 05:22: nothing in them reaches iCloud or names CloudKit. What they leave owed before anything is really sent is written down for the next iCloud pieces (the log of changes must survive a stop of the app; two changes in one second; a rule that the copy from iCloud is never sent back) |
| B-146 | "Forget" on a row of Hidden books, where your Mac says it can be done: the app's half (your answer 159) | app | **passed** at 07:22 (level 3; I read the code myself: the button shows only where your Mac says a title can be forgotten, a tap only opens the question, and only its red button sends anything). It shows once your Mac's service is 0.52.0 |
| P-22 | A probe: the disk measured again, against the first probe | no code | **reported** at 03:42 (above) |
| B-147 | On Capture, the line of what was kept ("1 word kept.") goes by itself after five seconds, as a captured thought's does; the instructions above the empty page are gone (your message of 01:58) | app | **passed** at 07:22. Three small things are left for the first piece of the next run; they will stand under Known limits |

**The app, third builder's line.**

| Piece | What it does | Where it is built | Stands at 09:56 |
|---|---|---|---|
| N-24 | A reading reminder as a rule, in "On this iPhone" | app | **passed** at 23:37 |
| N-25 | "Remind me to read" in the space's Settings, with the phone's own notifications | app | **passed** at 01:20 (level 3; I read its notifications code myself: it can list and cancel only its own reminders, never your Mac's). One small mend owed; question 160 for you |
| N-26 | A tap on the reminder opens "On this iPhone"'s Library | app | **passed** at 03:22 (level 3; I read the tap's code myself: a tap on one of your Mac's notifications does exactly what it did) |
| N-32 | The reminder skipped on a day when pages are logged (your answer 140) | app | **passed** at 03:22 |
| N-31 | "Find books in Open Library": the switch, the one door, and what is said (your answers 139 and 149) | app | **passed** at 05:24 (level 3; I read the door myself: with the switch off nothing is sent; with it on, only a title, an author or a barcode's number, only to Open Library's own address, with no cookies). Nothing in the app looks a book up yet: N-33 does. Three small rules from my reading are written into N-33's brief |
| N-28 | Notes in "On this iPhone": thoughts by day and words by book, with a search | app | **passed** at 05:24. It reads only what is on the phone |
| N-29 | Share as Markdown from Notes | app | **passed** at 07:22. It shares every thought, whatever the search shows; the app itself sends nothing |
| B-144 | The app shows its own version at the foot of Settings, in both modes (your remark on 0.51.0's last Must try) | app | **passed** at 07:22 |
| B-143 | Checks the last reviews left owed: the cards' day at 18:00, "Delete now" for a spine, the ticks kept in "Add to word bank" | app | **passed** at 07:22 |
| N-40 | The phone's own reading reminders are cancelled when you choose "On my Mac" and set again when you come back; reminders already delivered are cleared when you turn the switch off (your answer 160) | app | **passed** at 09:22 (level 3; I read its code myself: it can list and remove only the phone's own reading reminders, never one of your Mac's) |
| N-39 | The try-out's six cards become made-up words | app | **dropped from this run** at 03:34, not started: the run's close needs the time. It keeps its brief for the next run |

**After the two app lines are joined** (J-02; then J-03, which writes into the iCloud pieces that the reading reminder stays on each device, as I told you on 4 December): N-33 (a book found in Open Library from "Add a book"), then the version piece (V-12). **Your Mac's service for this release:** D-09 (a line every half minute while the Wiktionary file downloads, and other small truths of the trial's tool), then V-13 (the service as 0.52.0). **J-02, J-03, N-33 and V-12 are queued** in the third builder's room (5 December, 03:39; each brief read whole by me): **The join (J-02) was built at 06:39 and ended as predicted:** exactly the five failures named beforehand, all on the reading reminder's kind of record, and no other; 12,268 checks in the joined tree (its report). **J-03 was built at 07:08: all 12,320 checks pass** (its report). **J-02 and J-03 passed at 09:23** (J-02 is level 3: I compared the joined picture file's names with both lines' myself, and none is dropped). **N-33 was built at 07:56 and V-12 at 08:10: the app is 0.52.0 (5200) and all 12,398 checks pass** (V-12's report). **V-12 passed at 09:51 and N-33 at 09:54** (N-33 is level 3: I read its code myself). The app's steps stand at the top of this note. **D-09, V-13 and D-10 are queued** in the second builder's room (03:44; each read whole by me), with the third disk probe (P-23) between D-09 and V-13. I split the drafted D-09, which was too large for one session: the fetch's part (D-09: a line every half minute while a file comes, a full disk and a damaged file as plain lines) is in 0.52.0; the rest (the tool's `main` ending any other error in one plain line, two tests, the stray line in the tests: D-10, level 3) is built after the cut and waits for the next release.

## Must try

The app as 0.52.0. About twenty minutes, plus the wait for a reminder: start the first line first, since it waits for the next whole hour and the others fit in the wait.

- [ ] **"On this iPhone":** Settings, turn on "Remind me to read" (allow notifications if the phone asks) and set Time to the next whole hour. Right: at that hour a notification "Time to read" comes, naming no book
> Why does it have to be only at whole hours? I don’t see a problem giving the user an option to set it to any arbitrary minute, (or at least increament by 5min like what Apple’s design does in the “bedtime/wake up” UI.

> [!NOTE] Claude
> **The lead of run 21 (https://claude.ai/code/session_01AyWSDd9qcg2MvuhismCRya), 5 December, 16:42:** You are right, and nothing needs it. The time was built as a whole hour (N-25) and you were never asked. Taken as your word, here and at the last line but one: ==the time is set by the minute==, with the system's own time wheel. A piece for it (N-44) is being briefed now, for tonight's cut if it is built in time. Its Must try will say "two minutes from now".
 
- [ ] **"On this iPhone":** tap that reminder. Right: Gofrado opens on Library
- [x] **"On this iPhone":** your Mac out of reach (Tailscale off on the phone). Library, Add a book, "Scan the cover", photograph a book's front (allow the camera if asked). Right: Title and Author are filled from the largest print, "Read from the cover: check the title and author." shows under the button, and nothing is added until you tap Add
> The “Scan the cover” button behaved inconsistly – closed immediately after being pressed for a couple of times before eventually opened the scanner interface. But the scan worked; however, it was inaccurate with the title. I manually corrected the title and pressed Add. Initially, the Look up from OpenLibrary wasn’t turned on in the settings. After turned on, and with the corrected title, it was able to find it. I don’t see a Claude option, but I was assuming that the On this iPhone mode was not testing that. 
> I still don’t understand why “On this iPhone” mode looks so crude compared to the “On my Mac” mode. I would imagine they should look very similar except for their inner working mechanisms. Explain to me if I’m being unreasonable.

> [!NOTE] Claude
> **The lead of run 21, 5 December, 16:42:**
> - **"Scan the cover" closing at once:** a fault, and one the workshop cannot see: its simulator has no camera, so every check there uses a stand-in. A helper is reading the code for what can close it, and question 177 asks what you saw. Until it is found it is a Known limit
> - **The title read wrongly:** the phone takes the largest print on the cover as the title, with no Claude. It will be wrong on covers where the author's name or a slogan is the largest. That is why nothing is added until you tap Add
> - **No Claude option:** right. In "On this iPhone" the cover is read on the phone alone
> - **Why it looks so crude: you are not being unreasonable.** "On this iPhone" was built as a try-out beside "On my Mac": pages of its own, written quickly to prove that the phone can save, schedule and remind by itself, and kept apart so that nothing of your own day on the Mac could be touched. So it has the mechanics and not the design. The workshop's own rule points where you point: a page should ask a seam, with your Mac or the phone behind it, and look the same either way. That was not done for these pages. What it would take, page by page, I do not know yet: a paper on it is being written tonight, and its questions come to you tomorrow
> - **Added at 17:01:** the paper is written: [[Gofrado - one look for both modes what it would take 5 December 2026|Gofrado: one look for both modes, what it would take (5 December 2026)]], with questions 179 to 181. One correction to the line above: the first plan (26 November) was one set of pages; the lead of run 14 went to pages of its own on 1 December and you agreed to it as question 91. What nobody decided is that it should stay plain
 
- [x] **"On this iPhone":** your Mac out of reach (Tailscale off on the phone). Capture, "Scan a page", photograph a page of a book, Save. Right: the page's text stands in the passage, marked, and its words can be tapped and captured
> The Scan page mode also didn’t work (refusing to go back to the Mark words interface when I tried to click the tick) for multiple trials then fixed itself. So it worked to an extend. 
> Again, why does this test need to look so different from the “On my Mac” mode. I feel it’s a little pointless to do these tests when the interface is so raw.

> [!NOTE] Claude
> **The lead of run 21, 5 December, 16:42:** The tick that would not go back to Mark words is a second fault of the same kind (the camera's page, seen only on a real phone): the same helper reads it, and question 177 asks what you saw. **And taken: I stop asking you to try "On this iPhone" page by page while it looks like this.** From the next note its Must try holds only what cannot be checked without your phone (the camera, a real notification, a real request), a line each.
 
- [x] **"On this iPhone":** your Mac out of reach (Tailscale off on the phone). Take a screenshot in a reading app; in Gofrado, Capture, "Read a screenshot or photo", choose it. Right: no question about access to Photos, and its text stands in the passage, marked
- [x] **"On this iPhone":** Notes. Right: your thoughts by day, newest first. Type the beginning of a word from one of them into the search. Right: only thoughts holding a word that begins so. Tap "Words". Right: your captured words under each book, and those from no book last, under "Not from a book"
- [x] **"On this iPhone":** Notes, "Share as Markdown", then "Share", then "Save to Files". Right: a folder with one `.md` file for each thought. It holds every thought, whatever the search shows
- [x] **"On this iPhone":** Settings. Right: "Find books in Open Library" is off. Turn it on. Right: the orange line at the top now ends "Only titles, authors and barcode numbers you look up go to Open Library.", and the footer under the switch says what is sent. Leave it on for the next line
> I did this step by accident in one of the previous steps. 
- [ ] **"On this iPhone":** your Mac out of reach (Tailscale off on the phone), the switch on. Library, Add a book, type a book's title and its author, "Look up in Open Library". Right: up to five books, and under them "Sent to Open Library: the title and the author."; a tap on one fills the title, the author and the pages. Then "Scan the barcode" on the back of a book. Right: that edition first, with its own pages. Nothing is added until Add
> What do you mean by “your Mac out of reach (Tailscale off on the phone), the switch on”, what’s “the switch”. For a few times, the Open library couldn’t be reached, then somehow it started working again and can find the book without me changing anything.

> [!NOTE] Claude
> **The lead of run 21, 5 December, 16:42:** "The switch" was "Find books in Open Library" in Settings, which the line before had asked you to leave on: badly written. From now a Must try line names every control by the words on its screen. Open Library not answering and then answering: I cannot tell from here whether it was Open Library itself or the phone's connection just after Tailscale went off. The app gives up after ten seconds. The sweep in this run (Z-06) makes it say what was sent even when it fails. If it happens again, tell me the words under the button.
 
- [x] **"On my Mac":** Capture with nothing in it. Right: no grey instructions; the paste, scan and photo buttons, "Or type a passage" and "Source not set" are there. Paste a passage, Mark words, tap one word, Capture. Right: "✓ 1 word kept." shows, and after about five seconds goes by itself
> I got a different message “Your Mac is out of reach. 1 word is saved on this iPhone and goes to Captured words when it is back.” I realised that even though I’m in On my Mac mode, Tailscale off on the phone was off. However, this message never goes away. After I turned Tailscale back on, I picked another word, then after about 5 second, the notification went away.

> [!NOTE] Claude
> **The lead of run 21, 5 December, 16:42:** That is the app doing what it was built to do: with your Mac out of reach the word is saved on the phone, and that line was left standing on purpose, as one you may want to act on. Only "✓ 1 word kept." was made to go by itself (B-147). Whether this one should go too is yours: question 176. The line above should have said "with Tailscale on": a slip in the Must try, and the kind the new rule catches.
 
- [x] **"On my Mac" and "On this iPhone":** Settings, scroll to the very end. Right: a small grey line "Gofrado 0.52.0 (5200)", the same in both modes
- [ ] **"On this iPhone":** with "Remind me to read" on at the next whole hour, choose "On my Mac" in Settings. Right: at that hour no reminder comes. Then choose "On this iPhone (try-out)" again and open its Settings. Right: "Remind me to read" is still on, with the same time and days
> How am I supposed to test both this one and the first one on this list at the same time? Do I have to wait for two hours to get two different whole hour time? Ridiculous, change it to any minute.

> [!NOTE] Claude
> **The lead of run 21, 5 December, 16:42:** You could not, without waiting two hours: a badly made test. With the time set by the minute (N-44) both lines take a few minutes, and they are asked again then.
 
- [x] **"On my Mac", after your Mac's service is 0.52.0:** Library, Hidden books, swipe "Test One" to the left (or press and hold it), "Forget". Right: a red question "Forget “Test One”?", which says its Bear note stays; tap "Forget", and the row goes. The same for "Test Two". Their notes in Bear stay: delete them there by hand if you want them gone. If "Forget" is not offered for one of them, the line at the foot of the page says why: tell me what you see

## Try later

- [ ] **"On this iPhone":** Notes' search, once you have many thoughts. Say if it feels slow
- [ ] **"On this iPhone":** Notes, with the phone folded. Is there a black dot above the clock? Say what you see
- [ ] **"On this iPhone":** Settings, scroll to the very end. Is the Done button at the top still there? (You and a workshop run have both seen it gone)
- [ ] **"On my Mac":** left from 0.51.0: with something else still in Recently Deleted, remove a spine, take a new photo of that shelf, then Restore the spine. Right: it is back on the shelf, and a grey line asks you to check where it stands
- [ ] **"On my Mac":** remove two spines of one shelf, take a new photo of that shelf, then in Recently Deleted "Select", choose both, Restore. Right: both are back, and one grey line says "2 of the books restored stand on shelves with a new photo since, so check where they stand."
- [ ] **"On my Mac":** in Recently Deleted, swipe a spine, "Delete now", then Cancel. Right: the spine is still there
- [ ] **"On my Mac":** in Hidden books, press and hold a book you have read or captured words from. Right: "Show again" and no "Forget", and a line at the foot of the page says why. On "Test One", before you forget it: "Forget", then Cancel. Right: the row is still there
- [ ] **"On my Mac":** your Mac out of reach (Tailscale off on the phone), "Forget" on a row and confirm. Right: a red line at the top says your Mac can't be reached, and the row stays
- [ ] **"On my Mac":** your Mac out of reach (Tailscale off on the phone), mark two words and Capture. Right: the line that says your Mac is out of reach and the words are saved on this iPhone stays until you tap a word or start a new passage
- [ ] **"On this iPhone":** mark three words and tap "Capture 3 words". Right: "3 captured" shows, and goes by itself after about five seconds
- [ ] **"On this iPhone":** a cover whose author is set larger than its title. Right: the two fields come swapped; put them right before Add
- [ ] **"On this iPhone":** two pages in one "Scan a page". Right: both texts, in the order taken. A blank sheet: "No text was found. Take it again with the page filling the frame.", and the passage as it was
- [ ] **"On this iPhone":** a screenshot's top line (the time) may come as the passage's first line. Say whether you want such lines left out
- [ ] **"On this iPhone":** close Gofrado fully (swipe it away), then tap the next reading reminder. Right: it opens on Library all the same
- [ ] **"On this iPhone":** with "Remind me to read" on at 21:00, log a few pages before 21:00, then open Settings. Right: "Next: tomorrow at 21:00.", and no reminder tonight
- [ ] **"On this iPhone":** with a reminder from an earlier day still in Notification Centre, turn "Remind me to read" off. Right: it is gone from Notification Centre
- [ ] **"On my Mac":** your Mac's notifications and summaries come as before, and a tap on one opens where it always did
- [ ] **"On this iPhone":** "Scan the cover", then "Look up in Open Library". Right: nothing is asked until you tap "Look up". A title Open Library does not have: one line says so, and what you typed is still there. The switch off: no "Look up" and no "Scan the barcode", and one line says how to turn it on
- [ ] **"On this iPhone":** with the Open Library switch turned on once, "Export everything" and open `read-me.txt`. Right: its first lines say titles, authors and barcode numbers went to Open Library while the switch was on

## What changed that you did not ask for

- **A tester's first run was probed (P-17), and it cannot work yet:** a fresh install shows "Connect" with no way to "On this iPhone", and its address field holds your Mac's address, which is compiled into the app. Questions 161 and 162 in [[Gofrado - questions for you 30 November 2026|Gofrado: questions for you (30 November 2026)]]. I advise against giving anyone a copy until 161 is built
- **Three rules added by me to the Open Library look-up, from my own reading of its switch:** the door to Open Library is made and called in one place each, held by a check; the switch is read at the moment of asking, not from a remembered value; the request's language is fixed to English by us, so the phone's own list of languages is not sent
- **The reading reminder's record stays on each device** when iCloud comes, as I told you on 4 December
- **"Forget"'s question does not name your Mac.** It reads: "It leaves Hidden books, and nothing more of it is saved. Nothing else is deleted: its Bear note stays. If a capture or a reading log names it again, it comes back as a new book."
- **"Share as Markdown" stands above the search** and shares every thought, whatever the search shows
- **In "On this iPhone", "3 captured" goes after five seconds too**
- **The version line is also on the first run's "Connect" page** (the same page underneath; not seen on a screen)
- **With "Open with my Mac next time" turned on in the Settings app while "On this iPhone" is shown,** a tap on a reading reminder opens nothing new: the app stays as it was
- **The builder of "Scan a page" waited for its build with a loop of shell commands,** after the workshop's waiting tool was refused. Accepted this once; no rule changed
- **A helper's count of commit addresses was refused by its permission check. I did not run it for the helper.** The release's own count, made at the cut by me and by the reviewer, is 0 addresses that are not `noreply`
- **Two corrections of my own wording.** Earlier notes had a mark and a flag "go to Anki": they reach your Mac inside the answer and never Anki. And at 07:22 I wrote "with the phone on its side" where the workshop's pictures are of the phone folded
- **Dropped or moved:** the try-out's cards as made-up words (N-39) is left for the next run; the checks of two probes (P-17, P-20) and of the trial tool's D-10 are owed next run; the trial's fetch piece was split, and its second half (D-10) is not in the service's 0.52.0

## Not verified by anyone

- **A real cover, page or photo read by a real phone's camera.** The simulator has no document camera, and its reader could not read a drawn cover
- **A real notification on a real phone:** a reminder arriving, a tap on it, one cancelled by "On my Mac", one cleared from Notification Centre
- **Your Mac's notifications on a real phone after these pieces.** Once you allow notifications in "On this iPhone", your Mac is told they are allowed (the phone has one permission for the whole app), so your Mac's notifications may reach the phone while "On this iPhone" is shown. Nobody has tried it
- **A real request to Open Library, a real barcode, and what iOS itself adds to a request**
- **Anything of iCloud:** the three pieces are checks in the workshop with a stand-in, not Apple's engine, real accounts or two real devices
- **"Forget" between a real app and your real Mac.** Both sides were read, and their names match
- **The version line on an installed copy;** Notes with hundreds of your own thoughts; the Markdown files opened in another app
- **Reviewing in "On my Mac" before the pages were rebuilt against after:** still not compared (P-21 is held)

## Known limits

- **Capture, folded, with the keyboard up on the empty page:** the line about the photo is cut in half at the keyboard's top edge (before this release it was under the keyboard). First piece of the next run
- **"On this iPhone":** "3 captured" shows again for five seconds each time the Capture page comes back
- **"On this iPhone"'s Settings can lose its Done button** after a scroll to the end. Not mended in this release; a piece of its own, first in the next run
- **Each "Share as Markdown" writes every thought again into a new folder** in Gofrado's folder in Files; nothing removes the old ones
- **The sentence under "Remind me to read"** does not yet say that choosing "On my Mac" cancels these reminders
- **"Forget"** is only for a book with nothing saved under it, and only with your Mac's service at 0.52.0
- **Open Library:** when nothing is found, the line that says what was sent is not shown; Cancel does not stop a look-up that is running; the switch's footer says "the title and the author you type", though a title read from a cover is sent too once you tap "Look up"
- **Notes may be slow with many thousands of rows** (read in the code, not measured)
- **Saving a record gets slower as records pile up** (a builder's measurement in the workshop, not on a phone). Timed early in the next run
- **The try-out's cards in the workshop are still common English words,** not made-up ones. They are not from your deck: no room in the workshop holds anything of yours