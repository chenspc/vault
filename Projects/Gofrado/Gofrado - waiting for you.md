# Gofrado: waiting for you
#gofrado/start

**Kept by the Claude lead** (https://claude.ai/code/session_01AyWSDZYQ55FE6p5oyfQ9Jg). Only what is yours to do or answer, the most useful first.

==Last brought up to date: 30 December 2026, 02:40 UTC, by the Claude lead==

**Where things are:** your iPhone has 0.81.0 and the Mac's service is 0.62.0 (your message, 19:11); your Pixel has 0.10.0; whether your iPad has 0.81.0 I do not know yet. Run 34 goes on until the end of 3 January. ==First, one look: the stop of 02:17 (step 1). Then, when it suits you: the Mac's service 0.63.0 (step 8) and Android 0.11.0 (step 9).==

## Five cares, until I say they are mended

- **On an iPad older than 0.81.0, do not open a thought from "Captured"** while your Mac is set up: Gofrado very likely closes. The thought is saved. Mended in 0.81.0, which your iPhone has
- **An export is whole only when its folder holds `entries.gofrado`,** which is written last. If the phone was full or Gofrado closed on the way, make it again. Mended in 0.82.0

- **Mended on your iPhone and your iPad.** If Gofrado is on another iPad of yours with a version older than 0.78.1: update it, or give it a few seconds after you open it before you change anything there. While it brings your devices in step, an older copy can take the place of what you change
- **Do not delete Gofrado from either phone.** Put on again, it would not find its own things in Dropbox
- **On the iPhone, if a book's Chapters page reached from Your Mac shows an error at the top,** leave it and open it again before you add anything. What you add there can replace the list your Mac holds

## The new version, and your MacBook

- **Beside a book:** the six points are in [[Gofrado - when your reading is needed]]; the first about 31 December. Nothing of it is due now
- [x] **0.78.1 sent to Apple:** ready there, 27 December 12:49 (your message)
- [x] **0.78.1 on the iPad, from TestFlight:** done, 27 December 13:11. Apple's question about encryption is answered by you, and from 0.79.0 the app answers it itself (answer 621)
- [x] **The MacBook's line for the ninety minutes:** done, 27 December 16:20
- [x] **0.79.0 sent to Apple** from Xcode's Organizer, 27 December 18:24 (your message). When Apple's email comes, or TestFlight shows 0.79.0, step 1
**28 December asks nothing of you.** The iPad when it suits you; the iPhone a day after it; the service after both. All of it can wait until the 29th or later.

- [x] **0.80.0 sent to TestFlight, and on the iPhone:** done, 29 December, 03:54 (your message)
- [x] **1. 0.80.0 on the iPad:** done, 29 December, 04:39 (your message). It was: "Export everything", then TestFlight, Update. Never delete the app first
    - If you keep in step by iCloud: your iPhone now keeps its things in the same place as the iPad, and fills it again by itself. Leave Gofrado open for a few minutes the first time
- [x] **Android 0.7.1 on the Pixel:** done, 27 December 18:25
- [x] **2. Android 0.9.0 on the Pixel (5 min), 0.8.0 with it.** Google passed both halves at this very version. It goes over 0.7.1 and keeps everything; never uninstall the old one first. On the Pixel: Settings, "Export everything". Then the Pixel on its cable at the Linux machine, `ssh chen@uranus`, and this one line; it ends in `BUILD SUCCESSFUL`:
```
cd ~/Code/android-try && git fetch origin && git checkout --detach ff84a29d && /opt/android-sdk/platform-tools/adb devices && ANDROID_HOME=/opt/android-sdk ./gradlew --no-daemon installDebug
```
- [x] **3. The Command Centre, brought up to date (1 min).** "What changed", resets that were not due, and what each of agy's jobs is asked. Google passed it; the files are in your folder, the old ones beside them. On your MacBook, one line; the page opens at its end:
```
python3 -c 'import json,os;p=os.path.expanduser("~/Library/Application Support/Gofrado command centre/config.json");d=json.load(open(p));d.setdefault("pressure",{})["reset_feeds"]=True;s=json.dumps(d,indent=2);open(p,"w").write(s)' && chen cc
```
- [x] **6. iPhone 0.81.0 (10 min, then Apple's wait).** Google passed it, every check passes, and your data went from 0.80.0 to it and back with nothing lost
    - [ ] On the iPhone and on the iPad: Settings, "Export everything", and keep the folder. It is whole when it holds `entries.gofrado`
    - [ ] On your MacBook, one line; it tells you each step and asks before it sends:
```
chen update && chen testflight
```
    - [x] Sent; on TestFlight since 18:08
    - [x] When TestFlight shows 0.81.0: Update, on the iPad first if you like, then on the iPhone. Never delete the app first
    - [ ] Gofrado may ask once more whether Claude may be asked: the page says what is sent
- [x] **5. Android 0.10.0 on the Pixel:** done, 29 December, 16:45 (your message). Google passed this very version. It goes over 0.9.0 and keeps everything; never uninstall the old one first. On the Pixel: Settings, "Export everything". Then the Pixel on its cable at the Linux machine, `ssh chen@uranus`, and this one line; it ends in `BUILD SUCCESSFUL`. At the first "Scan" it asks for the camera:
- [ ] **1. The stop of 02:17 (1 min, the first thing).** The guard found something shaped like a key in a piece's commits on the Linux machine and pushed nothing. Most likely it is a made-up one in a test, but only you can look. On your MacBook, paste the whole block; it prints no key, only what kind it is and whether it looks made up. Send me what it prints:
```
ssh oberon@uranus python3 - <<'EOF'
import glob,os,re,subprocess as s
B="a67b07142df1c86b57c4bebf5db9e3a22d1aed82"; T="0dd14c2560699c5a75fca6d828c6e4fe94acaa39"
h=os.path.expanduser("~/channel/")
g=lambda d,*a:s.run(["git","-C",d,*a],capture_output=True)
R=[d for d in glob.glob(h+"team*")+glob.glob(h+"sandbox*/*") if os.path.isdir(d) and g(d,"cat-file","-e",T).returncode==0]
if not R: raise SystemExit("NOT FOUND")
t=g(R[0],"log","--no-ext-diff","--no-renames","--format=@@msg%n%B","-a","-p",B+".."+T).stdout.decode("utf8","replace").split("\n")
P=re.compile(r"(?:^|[^A-Za-z0-9_])(github_pat_|gh[pousr]_|sk-ant-|AIza|AKIA)([A-Za-z0-9_-]{8,})|-----BEGIN [A-Z ]*PRIVATE KEY-----(.*)")
f="message"; seen={}
for i,l in enumerate(t):
    if l.startswith("@@msg"): f="message"
    if l.startswith("+++ "): f=l[6:]; continue
    if f!="message" and not l.startswith("+"): continue
    for m in P.finditer(l):
        if m[1]: k,v=m[1],m[2]
        else: k,v="PRIVATE KEY",re.sub(r"\\n|[^A-Za-z0-9+/=]","",m[3]+"".join(x[1:] for x in t[i+1:i+4]))[:200]
        seen.setdefault((k,v),(f,l))
bad=0
for (k,v),(f,l) in seen.items():
    w=re.search(r"(?i)fake|example|made.?up|test|dummy|invent|not.?a|abcdef|012345|123456|(.)\1{4}",v)
    few=len(set(v.lower()))<=10
    real=k=="PRIVATE KEY" and re.match(r"MII|b3BlbnNzaC1rZXktdjE",v) and len(v)>=100
    ok=(w or few or (k=="PRIVATE KEY" and not real)); bad+=not ok
    print("made up" if ok else "LOOK", "|", k, "|", f, "| length", len(v), "| different characters", len(set(v)))
print("shapes looked at:",len(seen),"| to look at:",bad)
EOF
```
- [ ] **9. Android 0.11.0 on the Pixel (5 min), any day.** Google passed this very version. It goes over 0.10.0 and keeps everything; never uninstall the old one first. On the Pixel: Settings, "Export everything", and keep the zip: there is no way back to 0.10.0 without it. Then the Pixel on its cable at the Linux machine, `ssh chen@uranus`, and this one line; it ends in `BUILD SUCCESSFUL`:
```
cd ~/Code/android-try && git fetch origin && git checkout --detach 9edced6a && /opt/android-sdk/platform-tools/adb devices && ANDROID_HOME=/opt/android-sdk ./gradlew --no-daemon installDebug
```
    - New: after a scan, "Next page" opens the camera again; hold "Scan" to read a screenshot or a photo you already have
    - **One care until the iPhone has 0.83.0:** do not change the same book's title, author, length or stars on both phones while one of them is offline: one of the two changes would be lost
- [ ] **8. The Mac's service 0.63.0 (5 min), any day.** Google passed it. Your phone can then ask for the sentences you marked before 0.81.0; on the Mac nothing looks different. On your MacBook, one line at a time, each only if the one before went well:
    - `cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git rev-parse --short HEAD && git pull --ff-only && grep '^version' pyproject.toml`
        - Keep the seven letters it prints first: they are the way back. The last line must say `version = "0.63.0"`
    - `cd /Users/chen && launchctl bootout gui/$(id -u)/local.duo-service ; sleep 2 ; if [ -f /Users/chen/.config/gofrado-service/env ]; then grep -Ec '^[[:space:]]*(GOFRADO|DUO)_STATE_DIR=' /Users/chen/.config/gofrado-service/env || true; else grep -Ec '^[[:space:]]*(GOFRADO|DUO)_STATE_DIR=' /Users/chen/.config/duo-service/env || true; fi`
        - It must print `0`. If it prints anything else, stop and tell me
    - `cd /Users/chen/.local/share/duo-service && test ! -e state-before-0.63.0 && cp -Rp state state-before-0.63.0 && cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ./deploy/install.sh`
        - It ends with "Done. duo-service 0.63.0 now starts at login and restarts if it stops."
    - **The way back,** if something is wrong: `cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git worktree add --detach /Users/chen/Code/duo-service-0.62.0 <the seven letters> && cd /Users/chen/Code/duo-service-0.62.0 && ./deploy/install.sh`
- [x] **7. The Mac's service 0.62.0 (5 min), any day.** Google passed it. No word, sentence or title in its log any more, and no notice code in its backups. On your MacBook, one line at a time, each only if the one before went well:
    - `cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git rev-parse --short HEAD && git pull --ff-only && grep '^version' pyproject.toml`
        - Keep the seven letters it prints first: they are the way back. The last line must say `version = "0.62.0"`
    - `cd /Users/chen && launchctl bootout gui/$(id -u)/local.duo-service ; sleep 2 ; if [ -f /Users/chen/.config/gofrado-service/env ]; then grep -Ec '^[[:space:]]*(GOFRADO|DUO)_STATE_DIR=' /Users/chen/.config/gofrado-service/env || true; else grep -Ec '^[[:space:]]*(GOFRADO|DUO)_STATE_DIR=' /Users/chen/.config/duo-service/env || true; fi`
        - It must print `0`. If it prints anything else, stop and tell me
    - `cd /Users/chen/.local/share/duo-service && test ! -e state-before-0.62.0 && cp -Rp state state-before-0.62.0 && cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ./deploy/install.sh`
        - It ends with "Done. duo-service 0.62.0 now starts at login and restarts if it stops."
    - **The way back,** if something is wrong: `cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git worktree add --detach /Users/chen/Code/duo-service-0.61.0 <the seven letters> && cd /Users/chen/Code/duo-service-0.61.0 && ./deploy/install.sh`
- [x] **4. One line on your MacBook** (started about 19:06; it waits for Google's jobs to end, up to 45 minutes. If it stops with "not moved", run it once more): it brings the way for me to start Google's work again when it holds itself (your answer 638; Google passed it). Not before 19:03: Google's work would stand still while there is still much of its week to use:
```
chen update && chen pollers --wait
```
- [x] **The four answer buttons:** the calm ones for the eight new themes; Gofrado keeps its own (answer 625)

## Once the iPhone and the iPad both come from TestFlight (tomorrow, most likely)

- [x] **9. The Mac's service 0.61.0:** done, 29 December, 04:39 (your message). It was tried beside 0.77.0 and 0.78.1, not beside the 0.75.0 that your iPhone had until today, and it writes your phone's articles to the Mac; so it goes last. One line at a time, each only if the one before went well:
    - `cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && git rev-parse --short HEAD && git pull --ff-only && grep '^version' pyproject.toml`
        - Keep the seven letters it prints first: they are the way back. The last line must say `version = "0.61.0"`
    - `cd /Users/chen && launchctl bootout gui/$(id -u)/local.duo-service ; sleep 2 ; if [ -f /Users/chen/.config/gofrado-service/env ]; then grep -Ec '^[[:space:]]*(GOFRADO|DUO)_STATE_DIR=' /Users/chen/.config/gofrado-service/env || true; else grep -Ec '^[[:space:]]*(GOFRADO|DUO)_STATE_DIR=' /Users/chen/.config/duo-service/env || true; fi`
        - It must print `0`. If it prints anything else, stop and tell me
    - `cd /Users/chen/.local/share/duo-service && test ! -e state-before-0.61.0 && cp -Rp state state-before-0.61.0 && cd /Users/chen/Library/CloudStorage/Dropbox/_claude/exploration/duo-service && ./deploy/install.sh`
        - It ends with "Done. duo-service 0.61.0 now starts at login"
    - What it brings: a title you correct in an article stays corrected; the phone can be given every book your Mac holds; pages logged late are counted on their own day (the last two are used by the next versions of the app)

## No hurry

- [x] **11. The line on your MacBook for Google's ninety minutes:** done; it took at 04:54

- [x] **Book covers:** answered, 27 December 18:45 (629)
- [x] **10. A new lead chat:** done, 29 December, 04:16

## What comes to you next (nothing to do yet)

- **On your three yeses of 05:18 (636 to 638):** the way for me to restart Google's work is built (step 4); the Pixel's page camera begins with its design; "Also here" comes with the cards that show every sentence of a word, after step 1 of "Read first"
- **"Read first", to try:** the design you went through, built behind one switch under Try out, in three steps. The first is built, as 0.82.0, and is being checked and mended; its pictures come to you first
- **Nine small questions about the workshop's rules** come as one page, later this week. Nothing waits for them

**Done since 26 December, and taken off this note:** the line on your MacBook, the Studio's disk keeper, the rules file, Android 0.6.1, the seven small questions, one rulebook, the darker thin line, the Pixel's two pictures, "Change the word", the test robot, the seven pictures. **And on 27 December:** the next shape (620), Apple's question (621), the ten small changes, the nine themes, "Keep in step" on the iPhone, the two Library questions, the page number on "Next page", the website, the two MacBook lines (622).

**Everything else that stood here is put away,** and nothing waits for it: [[Gofrado - put away, nothing waits for this]]. What was done before: [[Gofrado - waiting for you, what was done until 25 December 2026 archive]].
