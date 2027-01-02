# Gofrado: the workshop's four guards, your steps, from 4 January 2027
#gofrado/start

**By the Claude lead** (https://claude.ai/code/session_01AyWSDZYQ55FE6p5oyfQ9Jg). Moved here on 2 January 2027 from [[Gofrado - waiting for you]]; the steps are unchanged. **Not before 4 January. About 20 minutes.**

They make it harder for a worker on Linux or the Studio to write what it should not, or to let one of your keys out. Google passed them, and passed the script that puts them up. **It does nothing while a job is running,** and until the end of 3 January one always is; so it waits until the run is over. Nothing else waits for it. Each machine: first a look that changes nothing, then the change; `--back` undoes it.

## On the MacBook

- [ ] Bring the clone to `main`, and the command centre:

```
chen update && chen cc
```

- [ ] Send to Linux. No password (your own ssh, `chen@uranus`). It stops if `~/walls-up-sent` is already there; it ends `sent <commit> to chen@uranus`:

```
H=chen@uranus; test -r "$HOME/.config/gofrado/leak-patterns" && TEAM="${GOFRADO_TEAM:-$(cd "$(dirname "$(realpath "$(command -v chen)")")/.." && pwd)}" && test -f "$TEAM/tools/walls-up" && C="$(git -C "$TEAM" rev-parse main)" && F=(tools/walls-up tools/channel-systemd/claude-linux-settings.json tools/gofrado-studio/push tools/gofrado-agy/push tools/gofrado-agy/talion-settings.json) && git -C "$TEAM" archive "$C" "${F[@]}" | ssh "$H" 'umask 077 && mkdir -m 700 walls-up-sent && tar -x -f - -C walls-up-sent' && { echo "commit $C"; git -C "$TEAM" ls-tree "$C" -- "${F[@]}"; } | ssh "$H" 'umask 077 && cat > walls-up-sent/sent.txt' && ssh "$H" 'umask 077 && cat > walls-up-sent/leak-patterns' < "$HOME/.config/gofrado/leak-patterns" && echo "sent $C to $H" || echo "NOT SENT: say so to the lead"
```

- [ ] Send to the Studio: the same block with its first word changed, ending `sent <commit> to chen@menglou`:

```
H=chen@menglou; test -r "$HOME/.config/gofrado/leak-patterns" && TEAM="${GOFRADO_TEAM:-$(cd "$(dirname "$(realpath "$(command -v chen)")")/.." && pwd)}" && test -f "$TEAM/tools/walls-up" && C="$(git -C "$TEAM" rev-parse main)" && F=(tools/walls-up tools/channel-systemd/claude-linux-settings.json tools/gofrado-studio/push tools/gofrado-agy/push tools/gofrado-agy/talion-settings.json) && git -C "$TEAM" archive "$C" "${F[@]}" | ssh "$H" 'umask 077 && mkdir -m 700 walls-up-sent && tar -x -f - -C walls-up-sent' && { echo "commit $C"; git -C "$TEAM" ls-tree "$C" -- "${F[@]}"; } | ssh "$H" 'umask 077 && cat > walls-up-sent/sent.txt' && ssh "$H" 'umask 077 && cat > walls-up-sent/leak-patterns' < "$HOME/.config/gofrado/leak-patterns" && echo "sent $C to $H" || echo "NOT SENT: say so to the lead"
```

## On Linux: `ssh chen@uranus`

- [ ] Look. `sudo` asks for **your password on uranus**. Its first line names the commit the MacBook said; then one line a row (`stands`, `missing`, `would put`); nothing changes:

```
sudo /usr/bin/python3 -I ~/walls-up-sent/tools/walls-up linux --patterns-from ~/walls-up-sent/leak-patterns
```

- [ ] Put the rows up (`sudo` may ask for your password on uranus again):

```
sudo /usr/bin/python3 -I ~/walls-up-sent/tools/walls-up linux --do --patterns-from ~/walls-up-sent/leak-patterns
```

- [ ] Take the folder away (no password), then `exit`:

```
rm -rf ~/walls-up-sent
```

## On the Studio: `ssh chen@menglou`

- [ ] Look. `sudo` asks for **your password on menglou**:

```
sudo /usr/bin/python3 -I ~/walls-up-sent/tools/walls-up studio --patterns-from ~/walls-up-sent/leak-patterns
```

- [ ] Put the rows up (`sudo` may ask for your password on menglou again):

```
sudo /usr/bin/python3 -I ~/walls-up-sent/tools/walls-up studio --do --patterns-from ~/walls-up-sent/leak-patterns
```

- [ ] Take the folder away (no password), then `exit`:

```
rm -rf ~/walls-up-sent
```

## Last, on the MacBook

- [ ] Bring every poller up to date:

```
chen pollers --wait
```

## What you see when it went well

- The first line is `walls-up: from commit <the commit the MacBook said>`. Every row says `done` or `stands`; `patterns` says `same`; every `proof` says `refused`; `managed-claude` gives its md5's first eight before and after. A second `--do` says `stands` on every row.
- A `STOP` row was left as it was, its reason on its line (a file not as it was sent stops there). A `NOT SO` proof means a wall did not hold: run the same line with `--back` in place of `--do`, and tell the lead. `--back` names the run it puts back (the last `--do` that changed anything, kept in root's own folder) and puts back every row of it; a row changed since is left, said on its line.
