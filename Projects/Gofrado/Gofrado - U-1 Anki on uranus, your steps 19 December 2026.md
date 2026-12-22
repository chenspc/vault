# U-1: Anki on `uranus` for the "Anki only" service: Chen's steps (reviewed by agy)
#gofrado/plans

Written by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD), 19 December 2026, drafted by an agent from the papers named below and decided by the lead; for agy's review before Chen follows it.

From the design, agy's sign-off, answers 348, 354, 355, 311, and B-180 (`piece/B-180-fix-3`, once on `service` `main`). One line at a time. **[sudo]**: yours, as `chen`. The rest as `puck`: `cd / && sudo -iu puck` (section 3's first step keeps `XDG_RUNTIME_DIR` set in every `puck` shell after it). Placeholders: `<URANUS>` (your SSH target), `<SERVICE_CLONE>` (your Mac's clone). `puck` holds your live collection: never in a test copy (answer 299).

## 1. The user

- [x] **[sudo]** `sudo useradd -m -s /bin/bash -U puck` makes `puck` with its own group. Check: `getent group puck` lists no other members, and `id -nG puck` gives `puck` alone (not `sudo` or `plugdev`)
- [x] **[sudo]** `sudo passwd -l puck` means no password login. Check: `sudo passwd -S puck` shows `L`
- [x] **[sudo]** `sudo chmod 0700 /home/puck` keeps the home private. Check: `stat -c '%a %U:%G' /home/puck` gives `700 puck:puck`
- [x] **[sudo]** `printf '[User]\nSystemAccount=true\n' | sudo tee /var/lib/AccountsService/users/puck`: off the login screen, as `oberon`
- [x] **[sudo]** `sudo loginctl enable-linger puck`: services start at boot. Check: `loginctl show-user puck -p Linger` gives `Linger=yes`
- [x] **[sudo]** `sudo apt install xvfb x11vnc xauth x11-utils zstd libxcb-xinerama0 libxcb-cursor0 libnss3 libxcb-icccm4 libxcb-keysyms1 libasound2 xdg-utils libxkbcommon-x11-0 libxcb-image0 libxcb-render-util0 libxcb-randr0 libxcb-shape0 libxcb-xfixes0 libxcb-xkb1 libegl1 libgl1 libopengl0 libgbm1 libxcomposite1 libxdamage1 libxrandr2 libxtst6 libatk-bridge2.0-0 libcups2 curl`: the display, Anki's and Qt's libraries, and `curl`

```
chen@uranus % sudo useradd -m -s /bin/bash -U puck                                               /
chen@uranus % getent group puck                                                                  /
puck:x:1005:
chen@uranus % id -nG puck                                                                        /
puck
chen@uranus % sudo passwd -l puck                                                                /
passwd: password expiry information changed.
chen@uranus % sudo passwd -S puck                                                                /
puck L 12/22/2026 0 99999 7 -1
chen@uranus % sudo chmod 0700 /home/puck                                                         /
chen@uranus % stat -c '%a %U:%G' /home/puck                                                      /
700 puck:puck
chen@uranus % printf '[User]\nSystemAccount=true\n' | sudo tee /var/lib/AccountsService/users/puck
[User]
SystemAccount=true
chen@uranus % sudo loginctl enable-linger puck                                                   /
chen@uranus % loginctl show-user puck -p Linger                                                  /
Linger=yes
chen@uranus % sudo apt install xvfb x11vnc xauth x11-utils zstd libxcb-xinerama0 libxcb-cursor0 libnss3 libxcb-icccm4 libxcb-keysyms1 libasound2 xdg-utils libxkbcommon-x11-0 libxcb-image0 libxcb-render-util0 libxcb-randr0 libxcb-shape0 libxcb-xfixes0 libxcb-xkb1 libegl1 libgl1 libopengl0 libgbm1 libxcomposite1 libxdamage1 libxrandr2 libxtst6 libatk-bridge2.0-0 libcups2 curl
Reading package lists... Done
Building dependency tree... Done
Reading state information... Done
libatk-bridge2.0-0 is already the newest version (2.38.0-3).
libatk-bridge2.0-0 set to manually installed.
libegl1 is already the newest version (1.4.0-1).
libegl1 set to manually installed.
libgl1 is already the newest version (1.4.0-1).
libgl1 set to manually installed.
libopengl0 is already the newest version (1.4.0-1).
libopengl0 set to manually installed.
libxcb-icccm4 is already the newest version (0.4.1-1.1build2).
libxcb-icccm4 set to manually installed.
libxcb-image0 is already the newest version (0.4.0-2).
libxcb-image0 set to manually installed.
libxcb-keysyms1 is already the newest version (0.4.0-1build3).
libxcb-keysyms1 set to manually installed.
libxcb-randr0 is already the newest version (1.14-3ubuntu3).
libxcb-randr0 set to manually installed.
libxcb-render-util0 is already the newest version (0.3.9-1build3).
libxcb-render-util0 set to manually installed.
libxcb-shape0 is already the newest version (1.14-3ubuntu3).
libxcb-shape0 set to manually installed.
libxcb-xfixes0 is already the newest version (1.14-3ubuntu3).
libxcb-xfixes0 set to manually installed.
libxcb-xinerama0 is already the newest version (1.14-3ubuntu3).
libxcb-xinerama0 set to manually installed.
libxcb-xkb1 is already the newest version (1.14-3ubuntu3).
libxcb-xkb1 set to manually installed.
libxcomposite1 is already the newest version (1:0.4.5-1build2).
libxcomposite1 set to manually installed.
libxdamage1 is already the newest version (1:1.1.5-2build2).
libxdamage1 set to manually installed.
libxkbcommon-x11-0 is already the newest version (1.4.0-1).
libxkbcommon-x11-0 set to manually installed.
libxrandr2 is already the newest version (2:1.5.2-1build1).
libxrandr2 set to manually installed.
x11-utils is already the newest version (7.7+5build2).
x11-utils set to manually installed.
xauth is already the newest version (1:1.1-1build2).
xauth set to manually installed.
zstd is already the newest version (1.4.8+dfsg-3build1).
zstd set to manually installed.
curl is already the newest version (7.81.0-1ubuntu1.32).
libasound2 is already the newest version (1.2.6.1-1ubuntu1.4).
libcups2 is already the newest version (2.4.1op1-1ubuntu4.24).
libcups2 set to manually installed.
libgbm1 is already the newest version (23.2.1-1ubuntu3.1~22.04.4).
libgbm1 set to manually installed.
libnss3 is already the newest version (2:3.98-0ubuntu0.22.04.5).
libnss3 set to manually installed.
libxtst6 is already the newest version (2:1.2.3-1ubuntu0.22.04.1).
libxtst6 set to manually installed.
xdg-utils is already the newest version (1.1.3-4.1ubuntu3~22.04.1).
xdg-utils set to manually installed.
xvfb is already the newest version (2:21.1.4-2ubuntu1.7~22.04.16).
The following additional packages will be installed:
  tk tk8.6
The following NEW packages will be installed
  libxcb-cursor0 tk tk8.6 x11vnc
0 to upgrade, 4 to newly install, 0 to remove and 3 not to upgrade.
Need to get 1,046 kB of archives.
After this operation, 2,267 kB of additional disk space will be used.
Do you want to continue? [Y/n] y
Get:1 http://gb.archive.ubuntu.com/ubuntu jammy/main amd64 tk8.6 amd64 8.6.12-1build1 [12.8 kB]
Get:2 http://gb.archive.ubuntu.com/ubuntu jammy/main amd64 tk amd64 8.6.11+1build2 [3,058 B]
Get:3 http://gb.archive.ubuntu.com/ubuntu jammy/universe amd64 x11vnc amd64 0.9.16-8 [1,019 kB]
Get:4 http://gb.archive.ubuntu.com/ubuntu jammy/universe amd64 libxcb-cursor0 amd64 0.1.1-4ubuntu1 [10.5 kB]
Fetched 1,046 kB in 0s (3,554 kB/s)
Selecting previously unselected package tk8.6.
(Reading database ... 276424 files and directories currently installed.)
Preparing to unpack .../tk8.6_8.6.12-1build1_amd64.deb ...
Unpacking tk8.6 (8.6.12-1build1) ...
Selecting previously unselected package tk.
Preparing to unpack .../tk_8.6.11+1build2_amd64.deb ...
Unpacking tk (8.6.11+1build2) ...
Selecting previously unselected package x11vnc.
Preparing to unpack .../x11vnc_0.9.16-8_amd64.deb ...
Unpacking x11vnc (0.9.16-8) ...
Selecting previously unselected package libxcb-cursor0:amd64.
Preparing to unpack .../libxcb-cursor0_0.1.1-4ubuntu1_amd64.deb ...
Unpacking libxcb-cursor0:amd64 (0.1.1-4ubuntu1) ...
Setting up tk8.6 (8.6.12-1build1) ...
Setting up libxcb-cursor0:amd64 (0.1.1-4ubuntu1) ...
Setting up tk (8.6.11+1build2) ...
Setting up x11vnc (0.9.16-8) ...
Processing triggers for desktop-file-utils (0.26-1ubuntu3) ...
Processing triggers for gnome-menus (3.36.0-1ubuntu3) ...
Processing triggers for libc-bin (2.35-0ubuntu3.19) ...
Processing triggers for man-db (2.10.2-1) ...
Processing triggers for mailcap (3.70+nmu1ubuntu1.22.04.1) ...
```

## 2. The wall, first

Before anything listens. agy's rule: never `flush ruleset`.

- [x] **[sudo]** `sudo mkdir -p /etc/gofrado-anki && printf '%s\n' 'add table inet gofrado_anki' 'flush table inet gofrado_anki' 'table inet gofrado_anki {' ' chain output {' '  type filter hook output priority filter; policy accept;' "  oifname \"lo\" tcp dport 8765 meta skuid != $(id -u puck) reject with tcp reset" "  oifname \"lo\" tcp dport 8787 meta skuid != { $(id -u puck), 0 } reject with tcp reset" "  oifname \"lo\" tcp dport 443 meta skuid != $(id -u puck) reject with tcp reset" "  oifname \"lo\" tcp dport 5917 meta skuid != { $(id -u puck), $(id -u chen), 0 } reject with tcp reset" ' }' '}' | sudo tee /etc/gofrado-anki/anki-loopback.nft`: only `puck` opens Anki's port (8765) on loopback; the service's port (8787) also lets root through, for `tailscaled`'s `https` (the lead's decision 4, agreed by agy); `tailscale serve`'s port (443) only `puck`, so no one on `uranus` reaches the service through `tailscaled`; the viewer's port (5917) only `puck`, you and root. Check: `sudo nft -c -f /etc/gofrado-anki/anki-loopback.nft` prints nothing
- [x] **[sudo]** `printf '%s\n' '[Unit]' 'Description=Gofrado: only puck reaches Anki and its service on loopback' 'Before=network-pre.target' 'Wants=network-pre.target' '[Service]' 'Type=oneshot' 'RemainAfterExit=yes' 'ExecStart=/usr/sbin/nft -f /etc/gofrado-anki/anki-loopback.nft' 'ExecStop=/usr/sbin/nft delete table inet gofrado_anki' '[Install]' 'WantedBy=multi-user.target' | sudo tee /etc/systemd/system/gofrado-anki-nft.service`, as `gofrado-adb-wall.service`
- [x] **[sudo]** `sudo systemctl daemon-reload && sudo systemctl enable --now gofrado-anki-nft`. Check: `sudo nft list table inet gofrado_anki` shows the four rules; `sudo nft list tables` still shows `ufw`'s and Tailscale's

```
chen@uranus % sudo mkdir -p /etc/gofrado-anki && printf '%s\n' 'add table inet gofrado_anki' 'flush table inet gofrado_anki' 'table inet gofrado_anki {' ' chain output {' '  type filter hook output priority filter; policy accept;' "  oifname \"lo\" tcp dport 8765 meta skuid != $(id -u puck) reject with tcp reset" "  oifname \"lo\" tcp dport 8787 meta skuid != { $(id -u puck), 0 } reject with tcp reset" "  oifname \"lo\" tcp dport 443 meta skuid != $(id -u puck) reject with tcp reset" "  oifname \"lo\" tcp dport 5917 meta skuid != { $(id -u puck), $(id -u chen), 0 } reject with tcp reset" ' }' '}' | sudo tee /etc/gofrado-anki/anki-loopback.nft
add table inet gofrado_anki
flush table inet gofrado_anki
table inet gofrado_anki {
 chain output {
  type filter hook output priority filter; policy accept;
  oifname "lo" tcp dport 8765 meta skuid != 1004 reject with tcp reset
  oifname "lo" tcp dport 8787 meta skuid != { 1004, 0 } reject with tcp reset
  oifname "lo" tcp dport 443 meta skuid != 1004 reject with tcp reset
  oifname "lo" tcp dport 5917 meta skuid != { 1004, 1000, 0 } reject with tcp reset
 }
}
chen@uranus % printf '%s\n' '[Unit]' 'Description=Gofrado: only puck reaches Anki and its service on loopback' 'Before=network-pre.target' 'Wants=network-pre.target' '[Service]' 'Type=oneshot' 'RemainAfterExit=yes' 'ExecStart=/usr/sbin/nft -f /etc/gofrado-anki/anki-loopback.nft' 'ExecStop=/usr/sbin/nft delete table inet gofrado_anki' '[Install]' 'WantedBy=multi-user.target' | sudo tee /etc/systemd/system/gofrado-anki-nft.service
[Unit]
Description=Gofrado: only puck reaches Anki and its service on loopback
Before=network-pre.target
Wants=network-pre.target
[Service]
Type=oneshot
RemainAfterExit=yes
ExecStart=/usr/sbin/nft -f /etc/gofrado-anki/anki-loopback.nft
ExecStop=/usr/sbin/nft delete table inet gofrado_anki
[Install]
WantedBy=multi-user.target
chen@uranus % sudo systemctl daemon-reload && sudo systemctl enable --now gofrado-anki-nft       /
Created symlink /etc/systemd/system/multi-user.target.wants/gofrado-anki-nft.service → /etc/systemd/system/gofrado-anki-nft.service.
chen@uranus % sudo nft list table inet gofrado_anki                                              /
table inet gofrado_anki {
	chain output {
		type filter hook output priority filter; policy accept;
		oifname "lo" tcp dport 8765 meta skuid != 1004 reject with tcp reset
		oifname "lo" tcp dport 8787 meta skuid != { 0, 1004 } reject with tcp reset
		oifname "lo" tcp dport 443 meta skuid != 1004 reject with tcp reset
		oifname "lo" tcp dport 5917 meta skuid != { 0, 1000, 1004 } reject with tcp reset
	}
}
chen@uranus % sudo nft list tables                                                               /
table ip filter
table ip nat
table ip6 filter
table ip6 nat
table ip mangle
table ip6 mangle
table inet gofrado_adb
table inet gofrado_anki
```

## 3. The virtual display (as `puck`)

- [x] `printf '%s\n' '[ -n "${XDG_RUNTIME_DIR:-}" ] || export XDG_RUNTIME_DIR="/run/user/$(id -u)"' >> ~/.profile && . ~/.profile`: once, so `systemctl --user` works in every `puck` shell, after a reboot and in the undo. Check: `echo $XDG_RUNTIME_DIR` gives `/run/user/` and `puck`'s number
- [x] `printf 'add :17 . %s\n' "$(mcookie)" | xauth -f ~/.Xauthority -` makes the display's cookie, off every command line. Check: `stat -c '%a' ~/.Xauthority` gives `600`, and `xauth -f ~/.Xauthority list | awk '{print $2, length($3)}'` gives `MIT-MAGIC-COOKIE-1 32` (never the cookie itself)
- [x] `mkdir -p ~/.config/systemd/user && printf '%s\n' '[Unit]' 'Description=Xvfb :17 for Anki' '[Service]' 'ExecStart=/usr/bin/Xvfb :17 -screen 0 1280x800x24 -nolisten tcp -auth %h/.Xauthority' 'Restart=always' '[Install]' 'WantedBy=default.target' > ~/.config/systemd/user/anki-display.service` writes the display's unit
- [x] `systemctl --user daemon-reload && systemctl --user enable --now anki-display` starts it. Check: `systemctl --user is-active anki-display` gives `active`

```
chen@uranus % printf '%s\n' '[ -n "${XDG_RUNTIME_DIR:-}" ] || export XDG_RUNTIME_DIR="/run/user/$(id -u)"' >> ~/.profile && . ~/.profile
chen@uranus % echo $XDG_RUNTIME_DIR                                                              /
/run/user/1000
chen@uranus % source .zshrc                                                                      /
source: no such file or directory: .zshrc
chen@uranus [127] % source .profile                                                              /
source: no such file or directory: .profile
chen@uranus [127] % source ~/.zshrc                                                              /
chen@uranus % echo $XDG_RUNTIME_DIR                                                              /
/run/user/1000
chen@uranus % printf 'add :17 . %s\n' "$(mcookie)" | xauth -f ~/.Xauthority -` makes the display's cookie, off every command line. Check: `stat -c '%a' ~/.Xauthority` gives `600`, and `xauth -f ~/.Xauthority list | awk '{print $2, length($3)}
pipe pipe quote>
chen@uranus [130] % printf 'add :17 . %s\n' "$(mcookie)" | xauth -f ~/.Xauthority -` makes the display's cookie, off every command line. Check: `stat -c '%a' ~/.Xauthority` gives `600`, and `xauth -f ~/.Xauthority list | awk '{print $2, length($3)}'
zsh: unmatched '
zsh: parse error in command substitution
chen@uranus % printf 'add :17 . %s\n' "$(mcookie)" | xauth -f ~/.Xauthority -                    /
Using authority file /home/chen/.Xauthority
Writing authority file /home/chen/.Xauthority
chen@uranus % stat -c '%a' ~/.Xauthority                                                         /
600
chen@uranus % xauth -f ~/.Xauthority list | awk '{print $2, length($3)}'                         /
MIT-MAGIC-COOKIE-1 32
MIT-MAGIC-COOKIE-1 32
MIT-MAGIC-COOKIE-1 32
MIT-MAGIC-COOKIE-1 32
chen@uranus % mkdir -p ~/.config/systemd/user && printf '%s\n' '[Unit]' 'Description=Xvfb :17 for Anki' '[Service]' 'ExecStart=/usr/bin/Xvfb :17 -screen 0 1280x800x24 -nolisten tcp -auth %h/.Xauthority' 'Restart=always' '[Install]' 'WantedBy=default.target' > ~/.config/systemd/user/anki-display.service
chen@uranus % systemctl --user daemon-reload && systemctl --user enable --now anki-display       /
Created symlink /home/chen/.config/systemd/user/default.target.wants/anki-display.service → /home/chen/.config/systemd/user/anki-display.service.
chen@uranus % systemctl --user is-active anki-display                                            /
active
chen@uranus %
```

**Sections 1 and 2 done by Chen, 22 December 2026, by 14:15 UTC. Section 3 first ran as `chen`; undone in `chen`'s account and run again as `puck` at 14:17, all five checks as expected.**

```
chen@uranus % systemctl --user disable --now anki-display && rm -f ~/.config/systemd/user/anki-display.service && systemctl --user daemon-reload
xauth -f ~/.Xauthority remove :17
grep -cxF '[ -n "${XDG_RUNTIME_DIR:-}" ] || export XDG_RUNTIME_DIR="/run/user/$(id -u)"' ~/.profile
grep -vxF '[ -n "${XDG_RUNTIME_DIR:-}" ] || export XDG_RUNTIME_DIR="/run/user/$(id -u)"' ~/.profile > ~/.profile.new && mv ~/.profile.new ~/.profile
systemctl --user is-active anki-display; ls /tmp/.X11-unix/ | grep -c X17; xauth -f ~/.Xauthority list | grep -c ':17'
Removed /home/chen/.config/systemd/user/default.target.wants/anki-display.service.
1
inactive
0
0
chen@uranus [1] % cd / && sudo -iu puck                                                          /
puck@uranus:~$ printf '%s\n' '[ -n "${XDG_RUNTIME_DIR:-}" ] || export XDG_RUNTIME_DIR="/run/user/$(id -u)"' >> ~/.profile && . ~/.profile
printf 'add :17 . %s\n' "$(mcookie)" | xauth -f ~/.Xauthority -
mkdir -p ~/.config/systemd/user && printf '%s\n' '[Unit]' 'Description=Xvfb :17 for Anki' '[Service]' 'ExecStart=/usr/bin/Xvfb :17 -screen 0 1280x800x24 -nolisten tcp -auth %h/.Xauthority' 'Restart=always' '[Install]' 'WantedBy=default.target' > ~/.config/systemd/user/anki-display.service
systemctl --user daemon-reload && systemctl --user enable --now anki-display
xauth:  file /home/puck/.Xauthority does not exist
Using authority file /home/puck/.Xauthority
Writing authority file /home/puck/.Xauthority
Created symlink /home/puck/.config/systemd/user/default.target.wants/anki-display.service → /home/puck/.config/systemd/user/anki-display.service.
puck@uranus:~$ whoami; echo "$XDG_RUNTIME_DIR"; stat -c '%a' ~/.Xauthority; xauth -f ~/.Xauthority list | awk '{print $2, length($3)}'; systemctl --user is-active anki-display
puck
/run/user/1004
600
MIT-MAGIC-COOKIE-1 32
active
```

## 4. Anki (as `puck`)

The papers assume **26.11**, the current Linux release (`O-8-exact-figures.md:16`). No `sudo pip`: the launcher installs Anki under `~/.local/share/AnkiProgramFiles`.

- [x] `mkdir -p ~/Downloads && curl -fLo ~/Downloads/anki.tar.zst <TARBALL_URL_FROM_APPS_ANKIWEB_NET>`: the Linux launcher, to a fixed name (recent archives are named `anki-launcher-<VERSION>-linux.tar.zst`)
- [x] `sha256sum ~/Downloads/anki.tar.zst`. Check: it matches the release page's value, if the page gives one
- [x] `mkdir -p ~/anki-launcher && tar --zstd -xf ~/Downloads/anki.tar.zst -C ~/anki-launcher --strip-components=1`: unpacked in `puck`'s home
- [x] **Decided (b), in `puck`'s home:** (a) the official `sudo ./install.sh` (into `/usr/local`); (b) `~/anki-launcher/anki` in `puck`'s home only. **Suggest (b)**, as the design says
- [x] `DISPLAY=:17 XAUTHORITY=~/.Xauthority QT_QPA_PLATFORM=xcb ANKI_WAYLAND=0 QTWEBENGINE_CHROMIUM_FLAGS=--disable-gpu TZ=Europe/London ~/anki-launcher/anki`: the first run, by hand, so the launcher asks any question here, never in a unit. Leave it running

## 5. Your sign-in, once (the design's viewer)

- [x] In a second `puck` shell: `x11vnc -storepasswd`: a one-time viewer password
- [x] `x11vnc -display :17 -auth ~/.Xauthority -localhost -rfbport 5917 -rfbauth ~/.vnc/passwd -once -shared`: the viewer, loopback only, gone at disconnect (`-shared`: macOS Screen Sharing opens a second connection, which the viewer otherwise refuses; the lead, 22 December)
- [x] On the Mac: `ssh -L 5917:127.0.0.1:5917 <URANUS>`: the tunnel
- [x] On the Mac: `open vnc://127.0.0.1:5917`: Anki's window
- [x] In Anki: finish the first-run dialog. Then **Tools → Add-ons → Get Add-ons**, code `2055492159` (AnkiConnect). Do not restart Anki when the add-on dialog asks: **File → Exit** below shuts it, so section 6 writes `apiKey` before AnkiConnect ever listens. Check: it is listed under Add-ons
- [x] In Anki: **Sync**, sign in to AnkiWeb (the password only there, answer 348). If asked, choose **Download from AnkiWeb, never Upload**. Check: your decks, as on the Mac
- [x] In Anki: **Preferences → Syncing**: sync on profile open/close on, sync media on
- [x] **Help → About**: 26.11, or tell the lead (O-808 waits for it)
```
Version 26.11 (3bd44804)
Python 3.13.18 Qt 6.11.2 Chromium 140
```
- [x] In Anki: **File → Exit**. Wait for the first `puck` shell to return to its prompt (the close sync), then close the Mac's Screen Sharing window and exit the Mac's `ssh -L` tunnel. Check: `pgrep -u puck -f 'x11vnc|anki'` prints nothing
- [x] `rm -f ~/.vnc/passwd`

## 6. The env file and the key (as `puck`)

- [x] `mkdir -p -m 700 ~/.config/gofrado-service && install -m 600 /dev/null ~/.config/gofrado-service/env`: the env file, `0600`
- [x] `echo GOFRADO_SERVICE_MODE=anki >> ~/.config/gofrado-service/env`
- [x] `python3 -c "import secrets;print('GOFRADO_TOKEN='+secrets.token_urlsafe(32))" >> ~/.config/gofrado-service/env`: this machine's own pairing code, never shown
- [x] `python3 -c "import secrets;print('GOFRADO_ANKI_KEY='+secrets.token_hex(32))" >> ~/.config/gofrado-service/env`: AnkiConnect's key, never shown
- [x] `echo "GOFRADO_HOST=127.0.0.1" >> ~/.config/gofrado-service/env`: loopback only; `tailscale serve` (section 8) gives the phone `https`, as on the Mac
- [x] `echo GOFRADO_PORT=8787 >> ~/.config/gofrado-service/env`: the port the wall and `tailscale serve` name. Check: `cut -d= -f1 ~/.config/gofrado-service/env` lists the five names, no values
- [x] `python3 -c "import json,os,pathlib as P;h=P.Path.home();k=[l.split('=',1)[1] for l in (h/'.config/gofrado-service/env').read_text().splitlines() if l.startswith('GOFRADO_ANKI_KEY=')][0];p=h/'.local/share/Anki2/addons21/2055492159/meta.json';assert p.is_file(),'install 2055492159 in section 5 first';m=json.loads(p.read_text());c=m.get('config') or {};c.update(apiKey=k,apiLogPath=None,webBindAddress='127.0.0.1',webBindPort=8765,webCorsOriginList=[]);m['config']=c;p.write_text(json.dumps(m));os.chmod(p,0o600)"`: key, no request log, loopback, port 8765 into AnkiConnect's settings, silently (Anki shut); it stops if the add-on is missing. Check: `stat -c '%a' ~/.local/share/Anki2/addons21/2055492159/meta.json` gives `600`

```
puck@uranus:~$ mkdir -p -m 700 ~/.config/gofrado-service && install -m 600 /dev/null ~/.config/gofrado-service/env
puck@uranus:~$ echo GOFRADO_SERVICE_MODE=anki >> ~/.config/gofrado-service/env
puck@uranus:~$ python3 -c "import secrets;print('GOFRADO_TOKEN='+secrets.token_urlsafe(32))" >> ~/.config/gofrado-service/env
puck@uranus:~$ python3 -c "import secrets;print('GOFRADO_ANKI_KEY='+secrets.token_hex(32))" >> ~/.config/gofrado-service/env
puck@uranus:~$ echo "GOFRADO_HOST=127.0.0.1" >> ~/.config/gofrado-service/env
puck@uranus:~$ echo GOFRADO_PORT=8787 >> ~/.config/gofrado-service/env
puck@uranus:~$ cut -d= -f1 ~/.config/gofrado-service/env
GOFRADO_SERVICE_MODE
GOFRADO_TOKEN
GOFRADO_ANKI_KEY
GOFRADO_HOST
GOFRADO_PORT
puck@uranus:~$ python3 -c "import json,os,pathlib as P;h=P.Path.home();k=[l.split('=',1)[1] for l in (h/'.config/gofrado-service/env').read_text().splitlines() if l.startswith('GOFRADO_ANKI_KEY=')][0];p=h/'.local/share/Anki2/addons21/2055492159/meta.json';assert p.is_file(),'install 2055492159 in section 5 first';m=json.loads(p.read_text());c=m.get('config') or {};c.update(apiKey=k,apiLogPath=None,webBindAddress='127.0.0.1',webBindPort=8765,webCorsOriginList=[]);m['config']=c;p.write_text(json.dumps(m));os.chmod(p,0o600)"
puck@uranus:~$ stat -c '%a' ~/.local/share/Anki2/addons21/2055492159/meta.json
600
```

## 7. Anki and the service as user services (as `puck`)

- [x] `printf '%s\n' '[Unit]' 'Description=Anki on :17' 'BindsTo=anki-display.service' 'After=anki-display.service' '[Service]' 'Environment=DISPLAY=:17 XAUTHORITY=%h/.Xauthority QT_QPA_PLATFORM=xcb ANKI_WAYLAND=0 QTWEBENGINE_CHROMIUM_FLAGS=--disable-gpu TZ=Europe/London' 'ExecStart=%h/anki-launcher/anki' 'Restart=always' 'RestartSec=10' 'KillSignal=SIGTERM' 'TimeoutStopSec=30' '[Install]' 'WantedBy=default.target' > ~/.config/systemd/user/anki.service`
- [x] `curl -LsSf https://astral.sh/uv/install.sh | sh`: `uv`, as for `oberon` (T-9)
- [x] `~/.local/bin/uv python install 3.13 && ~/.local/bin/uv venv --python 3.13 ~/.venvs/duo-service`: Python 3.13 (the system's is 3.10)
- [x] **Decided (a), after `chen ff service B-180-fix-3` has put B-180 on `main`:** `puck` has no GitHub access. (a) a `git archive` copy over `scp`, staged through home folders, never `/tmp`, in the three steps below; (b) a read-only deploy key for `puck`. **Suggest (a)**
- [x] On the Mac: `git -C <SERVICE_CLONE> archive --format=tar.gz -o ~/service.tgz main && scp ~/service.tgz <URANUS>:~/service.tgz && rm -f ~/service.tgz`
- [x] **[sudo]** `sudo install -o puck -g puck -m 600 ~/service.tgz /home/puck/service.tgz && rm -f ~/service.tgz`
- [x] `mkdir -p ~/src/service && tar xzf ~/service.tgz -C ~/src/service && rm -f ~/service.tgz`
- [x] `~/.local/bin/uv pip install --python ~/.venvs/duo-service/bin/python ~/src/service`. Check: `~/.venvs/duo-service/bin/python -c 'import duo_service;print(duo_service.__version__)'`
- [x] `printf '%s\n' '[Unit]' 'Description=Gofrado service, Anki only' 'Wants=anki.service' 'After=anki.service' '[Service]' 'Environment=TZ=Europe/London PYTHONUNBUFFERED=1' 'ExecStart=%h/.venvs/duo-service/bin/python -m duo_service' 'WorkingDirectory=%h' 'Restart=on-failure' 'RestartSec=3' '[Install]' 'WantedBy=default.target' > ~/.config/systemd/user/gofrado-anki-service.service`: it reads the env file itself; no secret in the unit
- [x] `systemctl --user daemon-reload && systemctl --user enable --now anki gofrado-anki-service`. Check: `systemctl --user is-active anki gofrado-anki-service` gives `active` twice; `journalctl --user -u gofrado-anki-service -n 20` shows "service mode: Anki only (the sitting's routes alone)"

```
puck@uranus:~$ printf '%s\n' '[Unit]' 'Description=Anki on :17' 'BindsTo=anki-display.service' 'After=anki-display.service' '[Service]' 'Environment=DISPLAY=:17 XAUTHORITY=%h/.Xauthority QT_QPA_PLATFORM=xcb ANKI_WAYLAND=0 QTWEBENGINE_CHROMIUM_FLAGS=--disable-gpu TZ=Europe/London' 'ExecStart=%h/anki-launcher/anki' 'Restart=always' 'RestartSec=10' 'KillSignal=SIGTERM' 'TimeoutStopSec=30' '[Install]' 'WantedBy=default.target' > ~/.config/systemd/user/anki.service
puck@uranus:~$ curl -LsSf https://astral.sh/uv/install.sh | sh
downloading uv 0.14.0 x86_64-unknown-linux-gnu
installing to /home/puck/.local/bin
  uv
  uvx
everything's installed!

To add $HOME/.local/bin to your PATH, either restart your shell or run:

    source $HOME/.local/bin/env (sh, bash, zsh)
    source $HOME/.local/bin/env.fish (fish)
puck@uranus:~$ ~/.local/bin/uv python install 3.13 && ~/.local/bin/uv venv --python 3.13 ~/.venvs/duo-service
cpython-3.13.18-linux-x86_64-gnu (download) ------------------------------ 30.02 MiB/30.18 MiB                                                      Installed Python 3.13.18 in 3.68s
 + cpython-3.13.18-linux-x86_64-gnu (python3.13)
warning: `/home/puck/.local/bin` is not on your PATH
  hint: To use installed Python executables, run
        `export PATH="/home/puck/.local/bin:$PATH"` or
Using CPython 3.13.18
Creating virtual environment at: .venvs/duo-service
Activate with: source .venvs/duo-service/bin/activate
puck@uranus:~$
```
**Sections 4 to 7 done by Chen, 22 December 2026, 15:15 UTC: Anki 26.11, the service 0.57.0, both units active, "service mode: Anki only".**

## 8. The address (`tailscale serve`)

**Chen's choice (answer 498, 22 December 2026, 15:32 UTC, superseding 497):** no extra wall for port 443. The tailnet keeps its allow-all rule; any device on it can reach the service's door, which still needs the pairing code. `/etc/gofrado-anki/anki-tailnet-in.nft` is removed; the loopback wall stays as it is. In "Check it works", the three 443 lines now read `OPEN` (the tailnet route), and the Mac's `curl … /health` after `tailscale serve` succeeds: both expected.
- [x] **[chen]** `sudo rm -f /etc/gofrado-anki/anki-tailnet-in.nft` (the half-made file; nothing was loaded)

- [x] **Tailscale's ACL** (admin console), before anything is served: `uranus` port 443 from your phone and iPad only
- [x] **[sudo]** `sudo tailscale serve --bg 8787`: `https` on `uranus`'s tailnet name, to the service on loopback, as on your Mac (the service's README, "Publish it to the tailnet"). Check: `tailscale serve status` shows `https://<URANUS_TAILNET_NAME>` → `http://127.0.0.1:8787`; from the Mac, `curl -m 3 https://<URANUS_TAILNET_NAME>/health` fails (the ACL)

## 9. The phone (C-95, as `puck`)

This section and the phone sitting in "Check it works" wait for C-95 (`C-95-fix-5`) on `app` `main` and installed on your phone. Sections 1 to 8 and the other checks can run once `chen ff service B-180-fix-3` has put B-180 on `service` `main`.

- [ ] **Decided (a):** the pairing code is seen once. In your own SSH terminal from the Mac, as `puck`, with Gofrado's lens and any screen capture paused: `sed -n 's/^GOFRADO_TOKEN=//p' ~/.config/gofrado-service/env`, copy, `clear`, paste on the phone by Universal Clipboard. Never a chat or a note
- [ ] Phone: **Settings** ("On my Mac") → **Anki on another computer**: the address `<URANUS_TAILNET_NAME>` (the app adds `https://`, as for your Mac) and the **Pairing code**; **Save**. Check: the line says "Set: a review asks the other computer."
- [ ] On the Mac: `pbcopy < /dev/null`: clears Universal Clipboard
- [ ] In the Mac's Terminal: **Cmd+K**: clears its scrollback

**Section 8 and the checks done by Chen, 22 December 2026, 15:40 UTC: `tailscale serve` running; every wall refused; AnkiConnect wants its key; both secrets present and in no journal; the service takes `anki_sitting`; three units active. Left: section 9 (the phone, after C-95 ships: J-31) and the reboot check. (Sections 8 and the checks done.)**

## Check it works

- [x] As `puck`: `python3 -c "import json,urllib.request as u;print(u.urlopen(u.Request('http://127.0.0.1:8765',json.dumps({'action':'version','version':6}).encode())).read())"` gives "valid api key must be provided"
- [x] **[sudo]** `sudo -u titania curl -m 2 http://127.0.0.1:8765` and the same as `oberon` and `chen`: "Connection refused"
- [x] **[sudo]** `sudo -u titania curl -m 2 http://127.0.0.1:8787/health`: "Connection refused" (the wall), while `tailscale serve status` still serves it
- [x] **[sudo]** `sudo -u titania curl -k -m 2 https://<URANUS_TAILNET_NAME>/health` and the same as `oberon` and `chen`: "Connection refused" (the wall on 443)
- [x] **[sudo]** `sudo -u titania env DISPLAY=:17 xdpyinfo`: refused ("unable to open display")
- [x] As `puck`: `grep -cE '^GOFRADO_(ANKI_KEY|TOKEN)=.{32,}' ~/.config/gofrado-service/env` gives `2`: both secrets are there, so the next check cannot pass empty
- [x] As `puck`: `journalctl --user -u gofrado-anki-service -u anki --no-pager | grep -cFf <(sed -n 's/^GOFRADO_\(ANKI_KEY\|TOKEN\)=//p' ~/.config/gofrado-service/env)` gives `0`: neither secret in either journal
- [x] As `puck`: `python3 -c "import json,pathlib as P,urllib.request as u;t=[l.split('=',1)[1] for l in (P.Path.home()/'.config/gofrado-service/env').read_text().splitlines() if l.startswith('GOFRADO_TOKEN=')][0];print(json.loads(u.urlopen(u.Request('http://127.0.0.1:8787/v1/state',headers={'Authorization':'Bearer '+t})).read())['takes'])"` gives `['anki_sitting']` (the code stays inside Python)
- [x] **[sudo]** `sudo -u oberon ls /home/puck` and `sudo -u titania ls /home/puck`: refused
- [x] As `chen`: `grep -c '/home/puck' /usr/local/gofrado-claude/settings.json` gives `2`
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
