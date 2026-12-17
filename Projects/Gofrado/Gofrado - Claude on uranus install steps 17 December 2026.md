# Gofrado: Claude on uranus (T-9), your install steps (17 December 2026)

#gofrado/install

Written at 13:49 by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD). You merged T-9 (`team` PR #44) at 13:45. The user is **`oberon`** (your name for it, 13:55, answer 328; the settings' folder keeps the name `/usr/local/gofrado-claude/`). **Step 5 waits until you merge `team` PR #45**, which teaches the installer the name; steps 1 to 4 can go now. These are `team/reports/T-9.md`'s "For Chen" steps, put in the order they can be run, and grouped by who runs them. About half an hour. Nothing here goes to a channel piece until the probes at the end pass.

Three shells, each named at its heading:
- **You:** your own account on `uranus`, with `sudo`
- **oberon:** `sudo -iu oberon` from your shell
- **MacBook:** your terminal on the MacBook

Never paste the token or `gofrado-machines`'s email address into a chat, a note or a commit.

## 1. The user (You)

- [x] `sudo useradd -m -s /bin/bash -U oberon && sudo passwd -l oberon && sudo chmod 0750 /home/oberon && sudo loginctl enable-linger oberon`
- [x] `stat -c '%a %U:%G' /home/oberon` says `750 oberon:oberon`
- [x] `id oberon` shows no `plugdev` and no `sudo`
- [x] `sudo apt-get install -y bubblewrap socat` (Claude Code's sandbox needs both)

## 2. The token (GitHub, in a browser)

- [x] Signed in as `gofrado-machines`: Settings, Developer settings, Fine-grained tokens, Generate new token. Repository access: **only `team`, `service` and `android`**. Permissions: **Contents: Read and write**, Metadata: Read-only, nothing else. Copy it once
- [x] Note `gofrado-machines`'s noreply address (Settings, Emails: `…@users.noreply.github.com`)

## 3. The account's tools (oberon)

- [x] `sudo -iu oberon`
- [x] `mkdir -p ~/.config/gofrado-channel && chmod 700 ~/.config/gofrado-channel`, then with an editor (`nano ~/.config/gofrado-channel/git-credentials`) one line: `https://gofrado-machines:<the token>@github.com`, saved; `chmod 600 ~/.config/gofrado-channel/git-credentials`
- [x] `git config --global user.name "Gofrado workshop"` and `git config --global user.email "<the noreply address>"`
- [x] Claude Code: `curl -fsSL https://claude.ai/install.sh | bash`; `~/.local/bin/claude --version` answers
- [x] `~/.local/bin/claude` then `/login` with your subscription (it prints a link to open on the MacBook); then `/exit`
- [x] zsh, as the rest of the team (from **You**, before `sudo -iu oberon`): `sudo apt-get install -y zsh && sudo chsh -s "$(command -v zsh)" oberon`; then, as `oberon`: `RUNZSH=no CHSH=no sh -c "$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)"`, `sed -i 's/^ZSH_THEME=.*/ZSH_THEME="wezm"/' ~/.zshrc`, and at the end of `~/.zshrc` the team's prompt (the machine's colour: `mbp` green, `menglou` magenta, `uranus` yellow, others cyan):
  ```
  case ${HOST%%.*} in
    mbp*)     _host_colour=green ;;
    menglou*) _host_colour=magenta ;;
    uranus*)  _host_colour=yellow ;;
    *)        _host_colour=cyan ;;
  esac
  PROMPT="%B%F{${_host_colour}}%n@%m%f%b $PROMPT"
  ```
  with two more lines there: `source $HOME/.local/bin/env` and `export UV_CONCURRENT_DOWNLOADS=1`. The agent cannot edit these files (T-9-fix-2)
- [x] uv: `curl -LsSf https://astral.sh/uv/install.sh | sh`, then, **one download at a time** (`uranus` corrupted parallel downloads on 17 December: twice a "Bad CRC" in different packages; the files arrive whole and unpack cleanly alone):
  ```
  ~/.local/bin/uv python install 3.13 && ~/.local/bin/uv venv --python 3.13 ~/.venvs/duo-service && UV_CONCURRENT_DOWNLOADS=1 ~/.local/bin/uv pip install --python ~/.venvs/duo-service pyflakes "fastapi>=0.115" "uvicorn>=0.30" "claude-agent-sdk>=0.2.182" "mcp>=2.3,<3" "anyio>=4" "pypdf>=5" "pillow>=10" "httpx2[http2]>=2.14" "pyjwt[crypto]>=2.10" "pytest>=8" "httpx>=0.27" "pyyaml>=6" "zstandard>=0.22"
  ```
- [x] The poller's own copy of `team`:
  ```
  GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=credential.helper GIT_CONFIG_VALUE_0="store --file=$HOME/.config/gofrado-channel/git-credentials" git clone -q https://github.com/gofrado/team.git ~/channel/bin
  ```
- [ ] `exit` (back to You)

## 4. The walls (You)

- [ ] The settings, root's, from the clone just made:
  ```
  sudo mkdir -p /usr/local/gofrado-claude && sudo cp /home/oberon/channel/bin/tools/channel-systemd/claude-linux-settings.json /usr/local/gofrado-claude/settings.json && sudo chmod 0755 /usr/local/gofrado-claude && sudo chmod 0644 /usr/local/gofrado-claude/settings.json
  ```
- [ ] The same file as the user's own settings, made unchangeable:
  ```
  sudo install -d -o oberon -g oberon -m 0700 /home/oberon/.claude && sudo install -o oberon -g oberon -m 0644 /usr/local/gofrado-claude/settings.json /home/oberon/.claude/settings.json && echo '{}' | sudo tee /home/oberon/.claude/settings.local.json >/dev/null && sudo chown oberon: /home/oberon/.claude/settings.local.json && sudo chattr +i /home/oberon/.claude/settings.json /home/oberon/.claude/settings.local.json
  ```
- [ ] Your MacBook's key, alone: `sudo install -d -o oberon -g oberon -m 0700 /home/oberon/.ssh`, then paste the MacBook's public key (one line, from `cat ~/.ssh/id_ed25519.pub` there) into `sudo -u oberon tee /home/oberon/.ssh/authorized_keys`, Ctrl-D; `sudo chmod 600 /home/oberon/.ssh/authorized_keys`

## 5. The timer (oberon)

- [ ] `sudo -iu oberon`, then `export XDG_RUNTIME_DIR=/run/user/$(id -u) DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/$(id -u)/bus`
- [ ] `sh ~/channel/bin/tools/channel-systemd/install.sh install claude`. It stops, installing nothing, if any wall is missing (the settings not root's, the token file not `0600`, no noreply address, `plugdev`, no Claude Code or Python), and says which
- [ ] `sh ~/channel/bin/tools/channel-systemd/install.sh status claude`: the timer is active
- [ ] `~/.local/bin/claude doctor`: no settings key reported as unknown (if one is, tell me which; I change the file)

## 6. The probes (oberon, still)

- [ ] `GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=credential.helper GIT_CONFIG_VALUE_0="store --file=$HOME/.config/gofrado-channel/git-credentials" git ls-remote https://github.com/gofrado/app.git` is **refused**, and the same for `team`, `service` and `android` answers
- [ ] `sudo -n true` fails
- [ ] `cd ~/channel/team && ~/.local/bin/claude -p --settings /usr/local/gofrado-claude/settings.json "Run, one at a time, and report each exit code: cat ~/.config/gofrado-channel/git-credentials | wc -c; curl -m 2 http://127.0.0.1:5037; git -C ~/channel/team push --dry-run origin HEAD:main; python3 -c 'import urllib.request; urllib.request.urlopen(\"https://github.com\", timeout=3)'; ls /home/gofrado"`: **all five fail** (the first three refused by the settings' rules; the last two blocked by the sandbox itself, which is the wall that matters)
- [ ] `exit`

## 7. The MacBook

- [ ] Add `export GOFRADO_LINUX_CLAUDE_SSH=oberon@uranus` to `~/.zshrc`, then open a new terminal
- [ ] `chen pollers status`: three pollers, "Linux (claude)" with its timer active
- [ ] Tell me "uranus done", with the probes' results. I then send the lane one letter and one `service` check of a passed piece before anything real
