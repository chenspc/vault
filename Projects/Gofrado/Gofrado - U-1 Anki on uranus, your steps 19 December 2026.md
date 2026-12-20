# U-1: Anki on `uranus` for the "Anki only" service: Chen's steps (reviewed by agy)
#gofrado/plans

Written by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD), 19 December 2026, drafted by an agent from the papers named below and decided by the lead; for agy's review before Chen follows it.

From the design, agy's sign-off, answers 348, 354, 355, 311, and B-180 (`piece/B-180-fix-3`, once on `service` `main`). One line at a time. **[sudo]**: yours, as `chen`. The rest as `puck`: `cd / && sudo -iu puck` (section 3's first step keeps `XDG_RUNTIME_DIR` set in every `puck` shell after it). Placeholders: `<URANUS>` (your SSH target), `<SERVICE_CLONE>` (your Mac's clone). `puck` holds your live collection: never in a test copy (answer 299).

## 1. The user

- [ ] **[sudo]** `sudo useradd -m -s /bin/bash -U puck` makes `puck` with its own group. Check: `getent group puck` lists no other members, and `id -nG puck` gives `puck` alone (not `sudo` or `plugdev`)
- [ ] **[sudo]** `sudo passwd -l puck` means no password login. Check: `sudo passwd -S puck` shows `L`
- [ ] **[sudo]** `sudo chmod 0700 /home/puck` keeps the home private. Check: `stat -c '%a %U:%G' /home/puck` gives `700 puck:puck`
- [ ] **[sudo]** `printf '[User]\nSystemAccount=true\n' | sudo tee /var/lib/AccountsService/users/puck`: off the login screen, as `oberon`
- [ ] **[sudo]** `sudo loginctl enable-linger puck`: services start at boot. Check: `loginctl show-user puck -p Linger` gives `Linger=yes`
- [ ] **[sudo]** `sudo apt install xvfb x11vnc xauth x11-utils zstd libxcb-xinerama0 libxcb-cursor0 libnss3 libxcb-icccm4 libxcb-keysyms1 libasound2 xdg-utils libxkbcommon-x11-0 libxcb-image0 libxcb-render-util0 libxcb-randr0 libxcb-shape0 libxcb-xfixes0 libxcb-xkb1 libegl1 libgl1 libopengl0 libgbm1 libxcomposite1 libxdamage1 libxrandr2 libxtst6 libatk-bridge2.0-0 libcups2 curl`: the display, Anki's and Qt's libraries, and `curl`

## 2. The wall, first

Before anything listens. agy's rule: never `flush ruleset`.

- [ ] **[sudo]** `sudo mkdir -p /etc/gofrado-anki && printf '%s\n' 'add table inet gofrado_anki' 'flush table inet gofrado_anki' 'table inet gofrado_anki {' ' chain output {' '  type filter hook output priority filter; policy accept;' "  oifname \"lo\" tcp dport 8765 meta skuid != $(id -u puck) reject with tcp reset" "  oifname \"lo\" tcp dport 8787 meta skuid != { $(id -u puck), 0 } reject with tcp reset" "  oifname \"lo\" tcp dport 443 meta skuid != $(id -u puck) reject with tcp reset" "  oifname \"lo\" tcp dport 5917 meta skuid != { $(id -u puck), $(id -u chen), 0 } reject with tcp reset" ' }' '}' | sudo tee /etc/gofrado-anki/anki-loopback.nft`: only `puck` opens Anki's port (8765) on loopback; the service's port (8787) also lets root through, for `tailscaled`'s `https` (the lead's decision 4, agreed by agy); `tailscale serve`'s port (443) only `puck`, so no one on `uranus` reaches the service through `tailscaled`; the viewer's port (5917) only `puck`, you and root. Check: `sudo nft -c -f /etc/gofrado-anki/anki-loopback.nft` prints nothing
- [ ] **[sudo]** `printf '%s\n' '[Unit]' 'Description=Gofrado: only puck reaches Anki and its service on loopback' 'Before=network-pre.target' 'Wants=network-pre.target' '[Service]' 'Type=oneshot' 'RemainAfterExit=yes' 'ExecStart=/usr/sbin/nft -f /etc/gofrado-anki/anki-loopback.nft' 'ExecStop=/usr/sbin/nft delete table inet gofrado_anki' '[Install]' 'WantedBy=multi-user.target' | sudo tee /etc/systemd/system/gofrado-anki-nft.service`, as `gofrado-adb-wall.service`
- [ ] **[sudo]** `sudo systemctl daemon-reload && sudo systemctl enable --now gofrado-anki-nft`. Check: `sudo nft list table inet gofrado_anki` shows the four rules; `sudo nft list tables` still shows `ufw`'s and Tailscale's

## 3. The virtual display (as `puck`)

- [ ] `printf '%s\n' '[ -n "${XDG_RUNTIME_DIR:-}" ] || export XDG_RUNTIME_DIR="/run/user/$(id -u)"' >> ~/.profile && . ~/.profile`: once, so `systemctl --user` works in every `puck` shell, after a reboot and in the undo. Check: `echo $XDG_RUNTIME_DIR` gives `/run/user/` and `puck`'s number
- [ ] `printf 'add :17 . %s\n' "$(mcookie)" | xauth -f ~/.Xauthority -` makes the display's cookie, off every command line. Check: `stat -c '%a' ~/.Xauthority` gives `600`, and `xauth -f ~/.Xauthority list | awk '{print $2, length($3)}'` gives `MIT-MAGIC-COOKIE-1 32` (never the cookie itself)
- [ ] `mkdir -p ~/.config/systemd/user && printf '%s\n' '[Unit]' 'Description=Xvfb :17 for Anki' '[Service]' 'ExecStart=/usr/bin/Xvfb :17 -screen 0 1280x800x24 -nolisten tcp -auth %h/.Xauthority' 'Restart=always' '[Install]' 'WantedBy=default.target' > ~/.config/systemd/user/anki-display.service` writes the display's unit
- [ ] `systemctl --user daemon-reload && systemctl --user enable --now anki-display` starts it. Check: `systemctl --user is-active anki-display` gives `active`

## 4. Anki (as `puck`)

The papers assume **26.11**, the current Linux release (`O-8-exact-figures.md:16`). No `sudo pip`: the launcher installs Anki under `~/.local/share/AnkiProgramFiles`.

- [ ] `mkdir -p ~/Downloads && curl -fLo ~/Downloads/anki.tar.zst <TARBALL_URL_FROM_APPS_ANKIWEB_NET>`: the Linux launcher, to a fixed name (recent archives are named `anki-launcher-<VERSION>-linux.tar.zst`)
- [ ] `sha256sum ~/Downloads/anki.tar.zst`. Check: it matches the release page's value, if the page gives one
- [ ] `mkdir -p ~/anki-launcher && tar --zstd -xf ~/Downloads/anki.tar.zst -C ~/anki-launcher --strip-components=1`: unpacked in `puck`'s home
- [ ] **Decided (b), in `puck`'s home:** (a) the official `sudo ./install.sh` (into `/usr/local`); (b) `~/anki-launcher/anki` in `puck`'s home only. **Suggest (b)**, as the design says
- [ ] `DISPLAY=:17 XAUTHORITY=~/.Xauthority QT_QPA_PLATFORM=xcb ANKI_WAYLAND=0 QTWEBENGINE_CHROMIUM_FLAGS=--disable-gpu TZ=Europe/London ~/anki-launcher/anki`: the first run, by hand, so the launcher asks any question here, never in a unit. Leave it running

## 5. Your sign-in, once (the design's viewer)

- [ ] In a second `puck` shell: `x11vnc -storepasswd`: a one-time viewer password
- [ ] `x11vnc -display :17 -auth ~/.Xauthority -localhost -rfbport 5917 -rfbauth ~/.vnc/passwd -once`: the viewer, loopback only, gone at disconnect
- [ ] On the Mac: `ssh -L 5917:127.0.0.1:5917 <URANUS>`: the tunnel
- [ ] On the Mac: `open vnc://127.0.0.1:5917`: Anki's window
- [ ] In Anki: finish the first-run dialog. Then **Tools → Add-ons → Get Add-ons**, code `2055492159` (AnkiConnect). Do not restart Anki when the add-on dialog asks: **File → Exit** below shuts it, so section 6 writes `apiKey` before AnkiConnect ever listens. Check: it is listed under Add-ons
- [ ] In Anki: **Sync**, sign in to AnkiWeb (the password only there, answer 348). If asked, choose **Download from AnkiWeb, never Upload**. Check: your decks, as on the Mac
- [ ] In Anki: **Preferences → Syncing**: sync on profile open/close on, sync media on
- [ ] **Help → About**: 26.11, or tell the lead (O-808 waits for it)
- [ ] In Anki: **File → Exit**. Wait for the first `puck` shell to return to its prompt (the close sync), then close the Mac's Screen Sharing window and exit the Mac's `ssh -L` tunnel. Check: `pgrep -u puck -f 'x11vnc|anki'` prints nothing
- [ ] `rm -f ~/.vnc/passwd`

## 6. The env file and the key (as `puck`)

- [ ] `mkdir -p -m 700 ~/.config/gofrado-service && install -m 600 /dev/null ~/.config/gofrado-service/env`: the env file, `0600`
- [ ] `echo GOFRADO_SERVICE_MODE=anki >> ~/.config/gofrado-service/env`
- [ ] `python3 -c "import secrets;print('GOFRADO_TOKEN='+secrets.token_urlsafe(32))" >> ~/.config/gofrado-service/env`: this machine's own pairing code, never shown
- [ ] `python3 -c "import secrets;print('GOFRADO_ANKI_KEY='+secrets.token_hex(32))" >> ~/.config/gofrado-service/env`: AnkiConnect's key, never shown
- [ ] `echo "GOFRADO_HOST=127.0.0.1" >> ~/.config/gofrado-service/env`: loopback only; `tailscale serve` (section 8) gives the phone `https`, as on the Mac
- [ ] `echo GOFRADO_PORT=8787 >> ~/.config/gofrado-service/env`: the port the wall and `tailscale serve` name. Check: `cut -d= -f1 ~/.config/gofrado-service/env` lists the five names, no values
- [ ] `python3 -c "import json,os,pathlib as P;h=P.Path.home();k=[l.split('=',1)[1] for l in (h/'.config/gofrado-service/env').read_text().splitlines() if l.startswith('GOFRADO_ANKI_KEY=')][0];p=h/'.local/share/Anki2/addons21/2055492159/meta.json';assert p.is_file(),'install 2055492159 in section 5 first';m=json.loads(p.read_text());c=m.get('config') or {};c.update(apiKey=k,apiLogPath=None,webBindAddress='127.0.0.1',webBindPort=8765,webCorsOriginList=[]);m['config']=c;p.write_text(json.dumps(m));os.chmod(p,0o600)"`: key, no request log, loopback, port 8765 into AnkiConnect's settings, silently (Anki shut); it stops if the add-on is missing. Check: `stat -c '%a' ~/.local/share/Anki2/addons21/2055492159/meta.json` gives `600`

## 7. Anki and the service as user services (as `puck`)

- [ ] `printf '%s\n' '[Unit]' 'Description=Anki on :17' 'BindsTo=anki-display.service' 'After=anki-display.service' '[Service]' 'Environment=DISPLAY=:17 XAUTHORITY=%h/.Xauthority QT_QPA_PLATFORM=xcb ANKI_WAYLAND=0 QTWEBENGINE_CHROMIUM_FLAGS=--disable-gpu TZ=Europe/London' 'ExecStart=%h/anki-launcher/anki' 'Restart=always' 'RestartSec=10' 'KillSignal=SIGTERM' 'TimeoutStopSec=30' '[Install]' 'WantedBy=default.target' > ~/.config/systemd/user/anki.service`
- [ ] `curl -LsSf https://astral.sh/uv/install.sh | sh`: `uv`, as for `oberon` (T-9)
- [ ] `~/.local/bin/uv python install 3.13 && ~/.local/bin/uv venv --python 3.13 ~/.venvs/duo-service`: Python 3.13 (the system's is 3.10)
- [ ] **Decided (a), after `chen ff service B-180-fix-3` has put B-180 on `main`:** `puck` has no GitHub access. (a) a `git archive` copy over `scp`, staged through home folders, never `/tmp`, in the three steps below; (b) a read-only deploy key for `puck`. **Suggest (a)**
- [ ] On the Mac: `git -C <SERVICE_CLONE> archive --format=tar.gz -o ~/service.tgz main && scp ~/service.tgz <URANUS>:~/service.tgz && rm -f ~/service.tgz`
- [ ] **[sudo]** `sudo install -o puck -g puck -m 600 ~/service.tgz /home/puck/service.tgz && rm -f ~/service.tgz`
- [ ] `mkdir -p ~/src/service && tar xzf ~/service.tgz -C ~/src/service && rm -f ~/service.tgz`
- [ ] `~/.local/bin/uv pip install --python ~/.venvs/duo-service/bin/python ~/src/service`. Check: `~/.venvs/duo-service/bin/python -c 'import duo_service;print(duo_service.__version__)'`
- [ ] `printf '%s\n' '[Unit]' 'Description=Gofrado service, Anki only' 'Wants=anki.service' 'After=anki.service' '[Service]' 'Environment=TZ=Europe/London PYTHONUNBUFFERED=1' 'ExecStart=%h/.venvs/duo-service/bin/python -m duo_service' 'WorkingDirectory=%h' 'Restart=on-failure' 'RestartSec=3' '[Install]' 'WantedBy=default.target' > ~/.config/systemd/user/gofrado-anki-service.service`: it reads the env file itself; no secret in the unit
- [ ] `systemctl --user daemon-reload && systemctl --user enable --now anki gofrado-anki-service`. Check: `systemctl --user is-active anki gofrado-anki-service` gives `active` twice; `journalctl --user -u gofrado-anki-service -n 20` shows "service mode: Anki only (the sitting's routes alone)"

## 8. The address (`tailscale serve`)

- [ ] **Tailscale's ACL** (admin console), before anything is served: `uranus` port 443 from your phone and iPad only
- [ ] **[sudo]** `sudo tailscale serve --bg 8787`: `https` on `uranus`'s tailnet name, to the service on loopback, as on your Mac (the service's README, "Publish it to the tailnet"). Check: `tailscale serve status` shows `https://<URANUS_TAILNET_NAME>` → `http://127.0.0.1:8787`; from the Mac, `curl -m 3 https://<URANUS_TAILNET_NAME>/health` fails (the ACL)

## 9. The phone (C-95, as `puck`)

This section and the phone sitting in "Check it works" wait for C-95 (`C-95-fix-5`) on `app` `main` and installed on your phone. Sections 1 to 8 and the other checks can run once `chen ff service B-180-fix-3` has put B-180 on `service` `main`.

- [ ] **Decided (a):** the pairing code is seen once. In your own SSH terminal from the Mac, as `puck`, with Gofrado's lens and any screen capture paused: `sed -n 's/^GOFRADO_TOKEN=//p' ~/.config/gofrado-service/env`, copy, `clear`, paste on the phone by Universal Clipboard. Never a chat or a note
- [ ] Phone: **Settings** ("On my Mac") → **Anki on another computer**: the address `<URANUS_TAILNET_NAME>` (the app adds `https://`, as for your Mac) and the **Pairing code**; **Save**. Check: the line says "Set: a review asks the other computer."
- [ ] On the Mac: `pbcopy < /dev/null`: clears Universal Clipboard
- [ ] In the Mac's Terminal: **Cmd+K**: clears its scrollback

## Check it works

- [ ] As `puck`: `python3 -c "import json,urllib.request as u;print(u.urlopen(u.Request('http://127.0.0.1:8765',json.dumps({'action':'version','version':6}).encode())).read())"` gives "valid api key must be provided"
- [ ] **[sudo]** `sudo -u titania curl -m 2 http://127.0.0.1:8765` and the same as `oberon` and `chen`: "Connection refused"
- [ ] **[sudo]** `sudo -u titania curl -m 2 http://127.0.0.1:8787/health`: "Connection refused" (the wall), while `tailscale serve status` still serves it
- [ ] **[sudo]** `sudo -u titania curl -k -m 2 https://<URANUS_TAILNET_NAME>/health` and the same as `oberon` and `chen`: "Connection refused" (the wall on 443)
- [ ] **[sudo]** `sudo -u titania env DISPLAY=:17 xdpyinfo`: refused ("unable to open display")
- [ ] As `puck`: `grep -cE '^GOFRADO_(ANKI_KEY|TOKEN)=.{32,}' ~/.config/gofrado-service/env` gives `2`: both secrets are there, so the next check cannot pass empty
- [ ] As `puck`: `journalctl --user -u gofrado-anki-service -u anki --no-pager | grep -cFf <(sed -n 's/^GOFRADO_\(ANKI_KEY\|TOKEN\)=//p' ~/.config/gofrado-service/env)` gives `0`: neither secret in either journal
- [ ] As `puck`: `python3 -c "import json,pathlib as P,urllib.request as u;t=[l.split('=',1)[1] for l in (P.Path.home()/'.config/gofrado-service/env').read_text().splitlines() if l.startswith('GOFRADO_TOKEN=')][0];print(json.loads(u.urlopen(u.Request('http://127.0.0.1:8787/v1/state',headers={'Authorization':'Bearer '+t})).read())['takes'])"` gives `['anki_sitting']` (the code stays inside Python)
- [ ] **[sudo]** `sudo -u oberon ls /home/puck` and `sudo -u titania ls /home/puck`: refused
- [ ] As `chen`: `grep -c '/home/puck' /usr/local/gofrado-claude/settings.json` gives `2`
- [ ] Phone, Mac off: a sitting; Begin syncs, answers land, and your Mac's Anki shows them after its sync (B-180's Must try)
- [ ] `sudo reboot`, then `systemctl --user is-active anki-display anki gofrado-anki-service` as `puck`: `active` three times

Later: O-806 (not built) adds `word-families.json` in `~/.local/share/duo-service/state/`; its report gives the step. **Decided (the end, 5):** `/home/puck` is already hidden in both Linux lanes' settings (T-13), on top of the `0700` home, so no `tools/` change is needed under answer 362; the three checks are in "Check it works".

## Undo

- [ ] As `puck`: sync once in a sitting, then `systemctl --user disable --now gofrado-anki-service anki anki-display`
- [ ] **[sudo]** `sudo tailscale serve --https=443 off` (or `sudo tailscale serve reset` if nothing else is served). Check: `tailscale serve status` shows no serve config
- [ ] **[sudo]** `sudo systemctl disable --now gofrado-anki-nft` (deletes the table), then `sudo rm -r /etc/gofrado-anki /etc/systemd/system/gofrado-anki-nft.service`
- [ ] **[sudo]** `sudo loginctl disable-linger puck`, then `sudo rm /var/lib/AccountsService/users/puck`
- [ ] **[sudo]** `sudo userdel -r puck`: the user, its key, its copy (AnkiWeb keeps yours). Final
- [ ] Tailscale's ACL rule removed; on the phone, empty the address and the Pairing code and **Save**

## The lead's decisions on the draft's open points

- [x] **1, where Anki goes:** in `puck`'s home (no `sudo ./install.sh`), as drafted
- [x] **2, the service's code:** the `git archive` copy over `scp` (no deploy key, no GitHub access for `puck`)
- [x] **3, the pairing code:** seen once in your own SSH terminal, copied by Universal Clipboard, then `clear`, then `pbcopy < /dev/null` and Cmd+K on the Mac; never a chat or a note
- [x] **4, the address:** `https` through `tailscale serve`, the service on loopback, as on your Mac: the app has no exception for plain `http`. The loopback wall lets root (for `tailscaled`) reach port 8787, never 8765
- [x] **5, hiding `/home/puck` in Claude's lane settings:** both Linux lanes' settings already hide it, from T-13: `Read(/home/puck/**)` and `denyRead` `/home/puck` in `tools/channel-systemd/claude-linux-settings.json` (installed on `uranus` on 18 December), and `agy@linux`'s `read_file(/home/puck)` in `tools/channel-poll.sh`; with the `0700` home, no `tools/` edit is needed under answer 362
- [x] agy's review (`reviews/U-1-install-note.md`, passes with changes) is folded in: the wall comes first, ports 443 and 5917 are walled on loopback, the ACL comes before `tailscale serve`, the code is staged through home folders, the X cookie stays off command lines, and the undo turns `tailscale serve` off; the runtime directory persists, the Qt libraries are installed, the pairing code is cleared from the Mac's clipboard and scrollback, and the secret checks cannot pass empty.
