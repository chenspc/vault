# U-1: Anki on `uranus`, the same steps in blocks
#gofrado/plans

Written by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD), 22 December 2026, 14:10 UTC, at Chen's ask. The same commands as [[Gofrado - U-1 Anki on uranus, your steps 19 December 2026]] (agy's review folded in), only grouped: nothing added or dropped. That note stays the reference; its "why" for each line is not repeated here.

- **`[chen]`** blocks: in your own shell on `uranus` (sudo asks your password once)
- **`[puck]`** blocks: in a `puck` shell, opened with `cd / && sudo -iu puck`
- **`[Mac]`** blocks: on your Mac
- Paste one block, read what it prints, and **stop at the first error**. Each block is followed by its check and what the check should print
- Placeholders: `<URANUS>` (your SSH target), `<SERVICE_CLONE>` (your Mac's clone), `<TARBALL_URL>`, `<URANUS_TAILNET_NAME>`
- Ready now: B-180-fix-3 is on `service` `main`. **Block 9 waits**: C-95 is not on `app` `main` yet

## 1. The user and the packages `[chen]`

- [x] Run:
```
sudo useradd -m -s /bin/bash -U puck
sudo passwd -l puck
sudo chmod 0700 /home/puck
printf '[User]\nSystemAccount=true\n' | sudo tee /var/lib/AccountsService/users/puck >/dev/null
sudo loginctl enable-linger puck
sudo apt install -y xvfb x11vnc xauth x11-utils zstd libxcb-xinerama0 libxcb-cursor0 libnss3 libxcb-icccm4 libxcb-keysyms1 libasound2 xdg-utils libxkbcommon-x11-0 libxcb-image0 libxcb-render-util0 libxcb-randr0 libxcb-shape0 libxcb-xfixes0 libxcb-xkb1 libegl1 libgl1 libopengl0 libgbm1 libxcomposite1 libxdamage1 libxrandr2 libxtst6 libatk-bridge2.0-0 libcups2 curl
```
- [x] Check:
```
getent group puck; id -nG puck; sudo passwd -S puck | cut -d' ' -f2; stat -c '%a %U:%G' /home/puck; loginctl show-user puck -p Linger
```
  Expect: `puck:x:<n>:` with nothing after the last colon; `puck`; `L`; `700 puck:puck`; `Linger=yes`

## 2. The wall, before anything listens `[chen]`

- [x] Run:
```
sudo mkdir -p /etc/gofrado-anki && printf '%s\n' 'add table inet gofrado_anki' 'flush table inet gofrado_anki' 'table inet gofrado_anki {' ' chain output {' '  type filter hook output priority filter; policy accept;' "  oifname \"lo\" tcp dport 8765 meta skuid != $(id -u puck) reject with tcp reset" "  oifname \"lo\" tcp dport 8787 meta skuid != { $(id -u puck), 0 } reject with tcp reset" "  oifname \"lo\" tcp dport 443 meta skuid != $(id -u puck) reject with tcp reset" "  oifname \"lo\" tcp dport 5917 meta skuid != { $(id -u puck), $(id -u chen), 0 } reject with tcp reset" ' }' '}' | sudo tee /etc/gofrado-anki/anki-loopback.nft >/dev/null
sudo nft -c -f /etc/gofrado-anki/anki-loopback.nft && echo "nft file ok"
printf '%s\n' '[Unit]' 'Description=Gofrado: only puck reaches Anki and its service on loopback' 'Before=network-pre.target' 'Wants=network-pre.target' '[Service]' 'Type=oneshot' 'RemainAfterExit=yes' 'ExecStart=/usr/sbin/nft -f /etc/gofrado-anki/anki-loopback.nft' 'ExecStop=/usr/sbin/nft delete table inet gofrado_anki' '[Install]' 'WantedBy=multi-user.target' | sudo tee /etc/systemd/system/gofrado-anki-nft.service >/dev/null
sudo systemctl daemon-reload && sudo systemctl enable --now gofrado-anki-nft
```
  (Never `flush ruleset`.) If "nft file ok" does not print, stop before the last two lines
- [x] Check:
```
sudo nft list table inet gofrado_anki | grep -c 'reject with tcp reset'; sudo nft list tables
```
  Expect: `4`; and the list still holds `ufw`'s and Tailscale's tables beside `gofrado_anki`

## 3. The virtual display `[puck]`

- [x] Open the `puck` shell: `cd / && sudo -iu puck`
- [x] Run:
```
printf '%s\n' '[ -n "${XDG_RUNTIME_DIR:-}" ] || export XDG_RUNTIME_DIR="/run/user/$(id -u)"' >> ~/.profile && . ~/.profile
printf 'add :17 . %s\n' "$(mcookie)" | xauth -f ~/.Xauthority -
mkdir -p ~/.config/systemd/user && printf '%s\n' '[Unit]' 'Description=Xvfb :17 for Anki' '[Service]' 'ExecStart=/usr/bin/Xvfb :17 -screen 0 1280x800x24 -nolisten tcp -auth %h/.Xauthority' 'Restart=always' '[Install]' 'WantedBy=default.target' > ~/.config/systemd/user/anki-display.service
systemctl --user daemon-reload && systemctl --user enable --now anki-display
```
- [x] Check:
```
echo "$XDG_RUNTIME_DIR"; stat -c '%a' ~/.Xauthority; xauth -f ~/.Xauthority list | awk '{print $2, length($3)}'; systemctl --user is-active anki-display
```
  Expect: `/run/user/<puck's number>`; `600`; `MIT-MAGIC-COOKIE-1 32` (never the cookie); `active`

**Sections 1 and 2 done by Chen, 22 December 2026, by 14:15 UTC. Section 3 first ran as `chen`; undone in `chen`'s account and run again as `puck` at 14:17, all five checks as expected.**

## 4. Anki `[puck]`

- [x] Find the Linux launcher's link on apps.ankiweb.net (26.11, named `anki-launcher-<VERSION>-linux.tar.zst`), then run, with the link in place of `<TARBALL_URL>`:
```
mkdir -p ~/Downloads ~/anki-launcher && curl -fLo ~/Downloads/anki.tar.zst '<TARBALL_URL>' && sha256sum ~/Downloads/anki.tar.zst && tar --zstd -xf ~/Downloads/anki.tar.zst -C ~/anki-launcher --strip-components=1 && echo "unpacked"
```
  Compare the printed sum with the release page's, if it gives one
- [x] The first run, by hand. It stays running; leave this shell alone:
```
DISPLAY=:17 XAUTHORITY=~/.Xauthority QT_QPA_PLATFORM=xcb ANKI_WAYLAND=0 QTWEBENGINE_CHROMIUM_FLAGS=--disable-gpu TZ=Europe/London ~/anki-launcher/anki
```

## 5. Your sign-in, once, through the viewer

- [x] **`[puck]`, a second `puck` shell** (`cd / && sudo -iu puck`). The first line asks a one-time password; the second waits until you disconnect:
```
x11vnc -storepasswd
x11vnc -display :17 -auth ~/.Xauthority -localhost -rfbport 5917 -rfbauth ~/.vnc/passwd -once -shared
```
  If the window drops (a Cmd key in Screen Sharing can close it) and you need to reconnect, Ctrl-C the viewer and run it with `-forever -shared` in place of `-once -shared`; stop it with Ctrl-C once Anki is shut. Inside the window, type by hand and use the mouse: no Cmd keys
- [x] **`[Mac]`**, a Terminal tab that stays open (the tunnel), then a second tab:
```
ssh -L 5917:127.0.0.1:5917 <URANUS>
```
```
open vnc://127.0.0.1:5917
```
- [x] In Anki's window, in this order:
  - [x] Finish the first-run dialog
  - [x] **Tools → Add-ons → Get Add-ons**, code `2055492159` (AnkiConnect). **Do not restart** when it asks. Check: listed under Add-ons
  - [x] **Sync**, sign in to AnkiWeb (the password only there). If asked: **Download from AnkiWeb, never Upload**. Check: your decks, as on the Mac
  - [x] **Preferences → Syncing**: sync on profile open/close on, sync media on
  - [x] **Help → About**: 26.11 (if not, tell the lead: O-808 waits for it)
  - [x] **File → Exit**, and wait for the first `puck` shell to return to its prompt (the close sync)
- [x] Close Screen Sharing and end the Mac's `ssh -L` tab
- [x] **`[puck]`**:
```
rm -f ~/.vnc/passwd; pgrep -u puck -f 'x11vnc|anki' || echo "nothing running"
```
  Expect: `nothing running`

## 6. The env file and the key `[puck]`

- [x] Run (the secrets go straight into the file and are never printed):
```
mkdir -p -m 700 ~/.config/gofrado-service && install -m 600 /dev/null ~/.config/gofrado-service/env
echo GOFRADO_SERVICE_MODE=anki >> ~/.config/gofrado-service/env
python3 -c "import secrets;print('GOFRADO_TOKEN='+secrets.token_urlsafe(32))" >> ~/.config/gofrado-service/env
python3 -c "import secrets;print('GOFRADO_ANKI_KEY='+secrets.token_hex(32))" >> ~/.config/gofrado-service/env
echo "GOFRADO_HOST=127.0.0.1" >> ~/.config/gofrado-service/env
echo GOFRADO_PORT=8787 >> ~/.config/gofrado-service/env
python3 -c "import json,os,pathlib as P;h=P.Path.home();k=[l.split('=',1)[1] for l in (h/'.config/gofrado-service/env').read_text().splitlines() if l.startswith('GOFRADO_ANKI_KEY=')][0];p=h/'.local/share/Anki2/addons21/2055492159/meta.json';assert p.is_file(),'install 2055492159 in section 5 first';m=json.loads(p.read_text());c=m.get('config') or {};c.update(apiKey=k,apiLogPath=None,webBindAddress='127.0.0.1',webBindPort=8765,webCorsOriginList=[]);m['config']=c;p.write_text(json.dumps(m));os.chmod(p,0o600)"
```
- [x] Check:
```
cut -d= -f1 ~/.config/gofrado-service/env; stat -c '%a' ~/.local/share/Anki2/addons21/2055492159/meta.json
```
  Expect: the five names (`GOFRADO_SERVICE_MODE`, `GOFRADO_TOKEN`, `GOFRADO_ANKI_KEY`, `GOFRADO_HOST`, `GOFRADO_PORT`), no values; `600`

## 7. Anki and the service as user services

- [x] **`[puck]`**, the Anki unit, `uv` and Python 3.13:
```
printf '%s\n' '[Unit]' 'Description=Anki on :17' 'BindsTo=anki-display.service' 'After=anki-display.service' '[Service]' 'Environment=DISPLAY=:17 XAUTHORITY=%h/.Xauthority QT_QPA_PLATFORM=xcb ANKI_WAYLAND=0 QTWEBENGINE_CHROMIUM_FLAGS=--disable-gpu TZ=Europe/London' 'ExecStart=%h/anki-launcher/anki' 'Restart=always' 'RestartSec=10' 'KillSignal=SIGTERM' 'TimeoutStopSec=30' '[Install]' 'WantedBy=default.target' > ~/.config/systemd/user/anki.service
curl -LsSf https://astral.sh/uv/install.sh | sh
~/.local/bin/uv python install 3.13 && ~/.local/bin/uv venv --python 3.13 ~/.venvs/duo-service
```
- [x] **`[Mac]`**, the service's code (from your clone's `main`, which holds B-180):
```
git -C <SERVICE_CLONE> fetch -q origin && git -C <SERVICE_CLONE> archive --format=tar.gz -o ~/service.tgz origin/main && scp ~/service.tgz <URANUS>:~/service.tgz && rm -f ~/service.tgz
```
- [x] **`[chen]`**:
```
sudo install -o puck -g puck -m 600 ~/service.tgz /home/puck/service.tgz && rm -f ~/service.tgz
```
- [x] **`[puck]`**, install it and start both services:
```
mkdir -p ~/src/service && tar xzf ~/service.tgz -C ~/src/service && rm -f ~/service.tgz
~/.local/bin/uv pip install --python ~/.venvs/duo-service/bin/python ~/src/service
printf '%s\n' '[Unit]' 'Description=Gofrado service, Anki only' 'Wants=anki.service' 'After=anki.service' '[Service]' 'Environment=TZ=Europe/London PYTHONUNBUFFERED=1' 'ExecStart=%h/.venvs/duo-service/bin/python -m duo_service' 'WorkingDirectory=%h' 'Restart=on-failure' 'RestartSec=3' '[Install]' 'WantedBy=default.target' > ~/.config/systemd/user/gofrado-anki-service.service
systemctl --user daemon-reload && systemctl --user enable --now anki gofrado-anki-service
```
- [x] Check:
```
~/.venvs/duo-service/bin/python -c 'import duo_service;print(duo_service.__version__)'; systemctl --user is-active anki gofrado-anki-service; journalctl --user -u gofrado-anki-service -n 20 --no-pager | grep -i "service mode"
```
  Expect: `0.57.0`; `active` twice; "service mode: Anki only (the sitting's routes alone)"

**Sections 4 to 7 done by Chen, 22 December 2026, 15:15 UTC: Anki 26.11, the service 0.57.0, both units active, "service mode: Anki only".**

## 8. The address

**Chen's choice (answer 498, 22 December 2026, 15:32 UTC, superseding 497):** no extra wall for port 443. The tailnet keeps its allow-all rule; any device on it can reach the service's door, which still needs the pairing code. `/etc/gofrado-anki/anki-tailnet-in.nft` is removed; the loopback wall stays as it is. In "Check it works", the three 443 lines now read `OPEN` (the tailnet route), and the Mac's `curl … /health` after `tailscale serve` succeeds: both expected.
- [x] **[chen]** `sudo rm -f /etc/gofrado-anki/anki-tailnet-in.nft` (the half-made file; nothing was loaded)

- [x] **Tailscale's admin console first:** an ACL rule, `uranus` port 443 from your phone and iPad only
- [x] **`[chen]`**:
```
sudo tailscale serve --bg 8787 && tailscale serve status
```
  Expect: `https://<URANUS_TAILNET_NAME>` → `http://127.0.0.1:8787`
- [x] **`[Mac]`**: `curl -m 3 https://<URANUS_TAILNET_NAME>/health` fails (the ACL keeps the Mac out)

**Section 8 and the checks done by Chen, 22 December 2026, 15:40 UTC: `tailscale serve` running; every wall refused; AnkiConnect wants its key; both secrets present and in no journal; the service takes `anki_sitting`; three units active. Left: section 9 (the phone, after C-95 ships: J-31) and the reboot check. (Sections 8 and the checks done.)**

## Check it works (all but the phone's)

- [x] **`[puck]`**:
```
python3 -c "import json,urllib.request as u;print(u.urlopen(u.Request('http://127.0.0.1:8765',json.dumps({'action':'version','version':6}).encode())).read())"
grep -cE '^GOFRADO_(ANKI_KEY|TOKEN)=.{32,}' ~/.config/gofrado-service/env
journalctl --user -u gofrado-anki-service -u anki --no-pager | grep -cFf <(sed -n 's/^GOFRADO_\(ANKI_KEY\|TOKEN\)=//p' ~/.config/gofrado-service/env)
python3 -c "import json,pathlib as P,urllib.request as u;t=[l.split('=',1)[1] for l in (P.Path.home()/'.config/gofrado-service/env').read_text().splitlines() if l.startswith('GOFRADO_TOKEN=')][0];print(json.loads(u.urlopen(u.Request('http://127.0.0.1:8787/v1/state',headers={'Authorization':'Bearer '+t})).read())['takes'])"
```
  Expect, line by line: "valid api key must be provided"; `2`; `0`; `['anki_sitting']`
- [x] **`[chen]`**, the walls (each line should be refused):
```
for u in titania oberon chen; do printf '%s 8765: ' $u; sudo -u $u curl -s -m 2 http://127.0.0.1:8765 >/dev/null && echo OPEN || echo refused; done
printf 'titania 8787: '; sudo -u titania curl -s -m 2 http://127.0.0.1:8787/health >/dev/null && echo OPEN || echo refused
for u in titania oberon chen; do printf '%s 443: ' $u; sudo -u $u curl -s -k -m 2 https://<URANUS_TAILNET_NAME>/health >/dev/null && echo OPEN || echo refused; done
printf 'titania display: '; sudo -u titania env DISPLAY=:17 xdpyinfo >/dev/null 2>&1 && echo OPEN || echo refused
for u in oberon titania; do printf '%s home: ' $u; sudo -u $u ls /home/puck >/dev/null 2>&1 && echo OPEN || echo refused; done
grep -c '/home/puck' /usr/local/gofrado-claude/settings.json
tailscale serve status | head -3
```
  Expect: every line `refused`; then `2`; and `tailscale serve status` still serves it
- [x] **`[chen]`**: `sudo reboot`; then **`[puck]`**: `systemctl --user is-active anki-display anki gofrado-anki-service` gives `active` three times

## 9. The phone (waits for C-95 on `app` `main`)

- [ ] **`[puck]`, in your own SSH terminal from the Mac**, Gofrado's lens and any screen capture paused. It shows the pairing code once:
```
sed -n 's/^GOFRADO_TOKEN=//p' ~/.config/gofrado-service/env
```
  Copy it, run `clear`, paste on the phone by Universal Clipboard. Never into a chat or a note
- [ ] Phone: **Settings** ("On my Mac") → **Anki on another computer**: the address `<URANUS_TAILNET_NAME>` and the **Pairing code**; **Save**. Check: "Set: a review asks the other computer."
- [ ] **`[Mac]`**: `pbcopy < /dev/null`, then **Cmd+K** in Terminal
- [ ] Phone, Mac off: a sitting; Begin syncs, answers land, and your Mac's Anki shows them after its sync (B-180's Must try)

## Undo

As in the 19 December note's "Undo".
