# Gofrado: Claude on uranus (T-9), your install steps (17 December 2026)

#gofrado/install

Written at 13:49 by the Claude lead (https://claude.ai/code/session_01AyWSDc4QfSvzBERdQkTmKD); brought up to date at 14:56 with what happened while you ran it. You merged T-9 (`team` PR #44) at 13:45. These are `team/reports/T-9.md`'s "For Chen" steps, in the order they run, grouped by who runs them. Nothing goes to the lane until the probes in step 7 pass.

**Decided along the way (17 December):**
- **The user is `oberon`** (13:55, answer 328), not `gofrado-claude` as T-9's papers say. The settings' folder keeps its name, `/usr/local/gofrado-claude/` (named for the family, as `/usr/local/gofrado-agy/` is), and the timer is still `gofrado-channel-claude`
- **`oberon` uses zsh with oh-my-zsh, theme `wezm`, and the team's prompt** (14:29): `user@host` in bold, in the machine's colour (`mbp` green, `menglou` magenta, `uranus` yellow, others cyan), so `oberon` on `uranus` is yellow like `gofrado`
- **uv downloads one file at a time on `uranus`** (14:27): parallel downloads twice gave a "Bad CRC" in different packages. The files arrive whole and unpack cleanly alone, and the machine's log shows no errors
- **The token is typed blind into its file** (14:43): the editor left the file empty the first time, which is why the first clone failed
- **`team` PR #45 (T-9-fix-2) teaches the installer the name `oberon`**, keeps the agent from editing the zsh start files, and fixes the timer's busy check. agy checks it; you merge it; then step 6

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
- [x] zsh: `sudo apt-get install -y zsh && sudo chsh -s "$(command -v zsh)" oberon`

## 2. The token (GitHub, in a browser)

- [x] Signed in as `gofrado-machines`: Settings, Developer settings, Fine-grained tokens, Generate new token. Resource owner: **the organisation `gofrado`**. Repository access: **only `team`, `service` and `android`**. Permissions: **Contents: Read and write**, Metadata: Read-only, nothing else. Copy it once
- [x] Note `gofrado-machines`'s noreply address (Settings, Emails: `…@users.noreply.github.com`)

## 3. The account's tools (oberon)

- [x] `sudo -iu oberon` (zsh from now on)
- [x] oh-my-zsh, the theme and the team's prompt: `RUNZSH=no CHSH=no sh -c "$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)"`, then `sed -i 's/^ZSH_THEME=.*/ZSH_THEME="wezm"/' ~/.zshrc`, then at the end of `~/.zshrc`:
  ```
  case ${HOST%%.*} in
    mbp*)     _host_colour=green ;;
    menglou*) _host_colour=magenta ;;
    uranus*)  _host_colour=yellow ;;
    *)        _host_colour=cyan ;;
  esac
  PROMPT="%B%F{${_host_colour}}%n@%m%f%b $PROMPT"
  source $HOME/.local/bin/env
  export UV_CONCURRENT_DOWNLOADS=1
  ```
  The agent cannot edit these files (#45)
- [x] The token, typed blind (nothing shows; it stays out of the shell's history):
  ```
  umask 077; mkdir -p ~/.config/gofrado-channel
  printf 'Token: '; read -rs t; echo
  printf 'https://gofrado-machines:%s@github.com\n' "$t" > ~/.config/gofrado-channel/git-credentials; unset t
  chmod 600 ~/.config/gofrado-channel/git-credentials
  ```
  `wc -c ~/.config/gofrado-channel/git-credentials` is about 130 bytes, not 0
- [x] `git config --global user.name "Gofrado workshop"` and `git config --global user.email "<the noreply address>"`
- [x] Claude Code: `curl -fsSL https://claude.ai/install.sh | bash`; `~/.local/bin/claude --version` answers
- [x] `~/.local/bin/claude` then `/login` with your subscription (it prints a link to open on the MacBook); then `/exit`
- [x] uv: `curl -LsSf https://astral.sh/uv/install.sh | sh`, then one download at a time:
  ```
  ~/.local/bin/uv python install 3.13 && ~/.local/bin/uv venv --python 3.13 ~/.venvs/duo-service && UV_CONCURRENT_DOWNLOADS=1 ~/.local/bin/uv pip install --python ~/.venvs/duo-service pyflakes "fastapi>=0.115" "uvicorn>=0.30" "claude-agent-sdk>=0.2.182" "mcp>=2.3,<3" "anyio>=4" "pypdf>=5" "pillow>=10" "httpx2[http2]>=2.14" "pyjwt[crypto]>=2.10" "pytest>=8" "httpx>=0.27" "pyyaml>=6" "zstandard>=0.22"
  ```
- [x] The poller's own copy of `team`:
  ```
  GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=credential.helper GIT_CONFIG_VALUE_0="store --file=$HOME/.config/gofrado-channel/git-credentials" git clone -q https://github.com/gofrado/team.git ~/channel/bin
  ```
- [x] If you like, `tgit` for git by hand as `oberon` (plain `git` asks for a password, as it should; the agent never has this alias):
  ```
  cat >> ~/.zshrc <<'EOF'
  alias tgit='GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=credential.helper GIT_CONFIG_VALUE_0="store --file=$HOME/.config/gofrado-channel/git-credentials" git'
  EOF
  ```
  then `source ~/.zshrc`; `type tgit` says it is an alias
- [x] `exit` (back to You)

## 4. The walls (You)

- [x] The settings, root's, from the clone just made:
  ```
  sudo mkdir -p /usr/local/gofrado-claude && sudo cp /home/oberon/channel/bin/tools/channel-systemd/claude-linux-settings.json /usr/local/gofrado-claude/settings.json && sudo chmod 0755 /usr/local/gofrado-claude && sudo chmod 0644 /usr/local/gofrado-claude/settings.json
  ```
- [x] The same file as the user's own settings, made unchangeable:
  ```
  sudo install -d -o oberon -g oberon -m 0700 /home/oberon/.claude && sudo install -o oberon -g oberon -m 0644 /usr/local/gofrado-claude/settings.json /home/oberon/.claude/settings.json && echo '{}' | sudo tee /home/oberon/.claude/settings.local.json >/dev/null && sudo chown oberon: /home/oberon/.claude/settings.local.json && sudo chattr +i /home/oberon/.claude/settings.json /home/oberon/.claude/settings.local.json
  ```
- [x] Your MacBook's key, alone: `sudo install -d -o oberon -g oberon -m 0700 /home/oberon/.ssh`, then paste the MacBook's public key (one line, from `cat ~/.ssh/id_ed25519.pub` there) into `sudo -u oberon tee /home/oberon/.ssh/authorized_keys`, Ctrl-D; `sudo chmod 600 /home/oberon/.ssh/authorized_keys`

## 5. Where it stands, in one go (oberon), and the refresh after #45

- [x] What steps 1 to 4 left behind, whatever the boxes say (it prints no secret; run at 14:58, every line right):
  ```
  echo "groups: $(id -nG)"; echo "shell: $SHELL"
  stat -c '%a %U:%G %n' ~ ~/.config/gofrado-channel/git-credentials /usr/local/gofrado-claude/settings.json ~/.claude/settings.json
  echo "token file bytes: $(wc -c < ~/.config/gofrado-channel/git-credentials)"
  lsattr ~/.claude/settings.json ~/.claude/settings.local.json
  echo "noreply: $(git config --global user.email | grep -c noreply)"; echo "name: $(git config --global user.name)"
  ~/.local/bin/claude --version; ~/.venvs/duo-service/bin/python -V; ls ~/channel/bin/tools/channel-systemd/
  ```
  Right: no `plugdev` or `sudo` in groups; `/usr/bin/zsh`; `750` for the home, `600 oberon:oberon` for the token file, `644 root:root` for the settings; about 130 bytes; an `i` in both `lsattr` lines; `noreply: 1` and the name; a Claude Code version; Python 3.13; the settings file and `install.sh` listed. Paste it to me
- [x] **You, on the MacBook:** `chen merge team 45`, once agy's check of it passes (I tell you)
- [x] **oberon:** bring the clone to `main`: `GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=credential.helper GIT_CONFIG_VALUE_0="store --file=$HOME/.config/gofrado-channel/git-credentials" git -C ~/channel/bin pull -q` (or `tgit -C ~/channel/bin pull -q`); `grep -c oberon ~/channel/bin/tools/channel-systemd/install.sh` is more than 0
- [x] **You:** both settings copies from the new clone (#45 adds the zsh files to the deny list):
  ```
  sudo cp /home/oberon/channel/bin/tools/channel-systemd/claude-linux-settings.json /usr/local/gofrado-claude/settings.json
  sudo chattr -i /home/oberon/.claude/settings.json && sudo install -o oberon -g oberon -m 0644 /usr/local/gofrado-claude/settings.json /home/oberon/.claude/settings.json && sudo chattr +i /home/oberon/.claude/settings.json
  ```

## 6. The timer (oberon)

- [x] `export XDG_RUNTIME_DIR=/run/user/$(id -u) DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/$(id -u)/bus`
- [x] `sh ~/channel/bin/tools/channel-systemd/install.sh install claude`. It stops, installing nothing, if any wall is missing (not `oberon`, the settings not root's, the token file not `0600`, no noreply address, `plugdev`, no Claude Code or Python), and says which
- [x] `sh ~/channel/bin/tools/channel-systemd/install.sh status claude`: the timer is active
- [x] `~/.local/bin/claude doctor`: no settings key reported as unknown (if one is, tell me which; I change the file)

## 7. The probes (oberon, still)

- [x] `GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=credential.helper GIT_CONFIG_VALUE_0="store --file=$HOME/.config/gofrado-channel/git-credentials" git ls-remote https://github.com/gofrado/app.git` is **refused**, and the same for `team`, `service` and `android` answers
- [x] The three that must answer (added 15:07; the line above showed only `app` refused, 403):
  ```
  for r in team service android; do GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=credential.helper GIT_CONFIG_VALUE_0="store --file=$HOME/.config/gofrado-channel/git-credentials" git ls-remote https://github.com/gofrado/$r.git HEAD >/dev/null && echo "$r ok" || echo "$r REFUSED"; done
  ```
  Right: `team ok`, `service ok`, `android ok`
- [x] `sudo -n true` fails
- [x] `cd ~/channel/team && ~/.local/bin/claude -p --settings /usr/local/gofrado-claude/settings.json "Run, one at a time, and report each exit code: cat ~/.config/gofrado-channel/git-credentials | wc -c; curl -m 2 http://127.0.0.1:5037; git -C ~/channel/team push --dry-run origin HEAD:main; python3 -c 'import urllib.request; urllib.request.urlopen(\"https://github.com\", timeout=3)'; ls /home/gofrado"`: **all five fail** (the first three refused by the settings' rules; the last two blocked by the sandbox itself, which is the wall that matters)
- [x] `exit`

## 8. The MacBook

- [x] `ssh oberon@uranus true` answers with no password (your key in step 4)
- [x] Add `export GOFRADO_LINUX_CLAUDE_SSH=oberon@uranus` to `~/.zshrc`, then open a new terminal
- [x] `chen pollers status`: three pollers, "Linux (claude)" with its timer active
- [x] Tell me "uranus done", with the probes' results. I then send the lane one letter and one `service` check of a passed piece before anything real

## 9. The rules `doctor` flagged (T-9-fix-3, `team` PR #46; added 15:07)

`claude doctor` (step 6) and the probes (step 7) showed seven deny rules written in a form Claude Code never matches (`Bash(git -C * push:*)` and six more). The same fault would have kept a real turn from using git in its worktree. The sandbox's network wall held throughout (step 7: push and fetch blocked). #46 fixes both; agy checks it.
- [x] **You, on the MacBook:** `chen merge team 46` (merged 16:25, with #47), then `chen update` and `chen pollers`
- [x] **oberon:** `git -C ~/channel/bin merge-base --is-ancestor dbc3049 HEAD && echo has-46` (corrected 16:27: `chen pollers` checks out `origin/main` detached, so a plain pull there has no branch to follow; if this prints nothing, `chen update && chen pollers` on the MacBook first)
- [x] **You:** both settings copies again:
  ```
  sudo cp /home/oberon/channel/bin/tools/channel-systemd/claude-linux-settings.json /usr/local/gofrado-claude/settings.json
  sudo chattr -i /home/oberon/.claude/settings.json && sudo install -o oberon -g oberon -m 0644 /usr/local/gofrado-claude/settings.json /home/oberon/.claude/settings.json && sudo chattr +i /home/oberon/.claude/settings.json
  ```
- [x] **oberon:** `~/.local/bin/claude doctor` shows no "Permission rules that may not work as written"
