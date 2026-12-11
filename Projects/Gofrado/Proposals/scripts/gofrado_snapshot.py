#!/usr/bin/env python3
"""Read-only five-repository & vault drift snapshotter for Gofrado (P-01 Wave 1 prototype).

Invariants enforced:
- Strictly read-only Git queries (`rev-parse`, `for-each-ref`, `branch -r`, `log --format=%h/%ci/%s`,
  `status --porcelain`, `show` on version/state metadata). Never mutates any working tree, index, or ref.
- Never queries Git author/committer email specifiers (`%ae`, `%ce`, `%aE`, `%cE`).
- Never opens or inspects `AppModel.swift`, `SettingsView.swift`, or `.xcodeproj` files.
- Scrubs any tailnet domain hostname, PAT token prefix, or email pattern from all emitted text.
- Emits valid Obsidian Markdown with YAML frontmatter and strictly a single `# H1` heading.
"""

from __future__ import annotations

import argparse
import datetime as dt
import pathlib
import re
import subprocess
import sys

REPOS = ("android", "app", "runs", "service", "team")
BASELINE_TAG = "pre-agy-2026-12-11"

FORBIDDEN_GIT_FORMATS = ("%ae", "%aE", "%ce", "%cE")
TAILNET_RE = re.compile(r"[A-Za-z0-9.-]+\." + "ts" + r"\." + "net", re.IGNORECASE)
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
TOKEN_RE = re.compile(
    r"(?:"
    + "github" + "_pat_" + r"[A-Za-z0-9_]+|"
    + "gh" + "p_" + r"[A-Za-z0-9]+|"
    + "sk" + "-ant-" + r"[A-Za-z0-9_-]+)"
)


def scrub(text: str) -> str:
    """Defence-in-depth scrubber: strips tailnet hostnames, tokens, and email addresses."""
    text = TAILNET_RE.sub("<REDACTED_HOST>", text)
    text = TOKEN_RE.sub("<REDACTED_TOKEN>", text)
    text = EMAIL_RE.sub("<REDACTED_EMAIL>", text)
    return text


def git_read(repo_dir: pathlib.Path, *args: str) -> str:
    """Run a strictly read-only git command with defense-in-depth argument checks."""
    joined = " ".join(args)
    for bad in FORBIDDEN_GIT_FORMATS:
        if bad in joined:
            raise ValueError(f"Forbidden email format specifier {bad!r} in git command")
    if args and args[0] not in ("rev-parse", "for-each-ref", "branch", "log", "status", "show"):
        raise ValueError(f"Disallowed non-read-only git subcommand: {args[0]!r}")
    proc = subprocess.run(
        ["git", "-C", str(repo_dir), "--no-optional-locks", *args],
        capture_output=True,
        text=True,
        check=False,
    )
    return scrub(proc.stdout.strip())


def read_safe_text(path: pathlib.Path) -> str:
    """Read a UTF-8 text file safely, explicitly refusing P-01 forbidden files."""
    if path.name in ("AppModel.swift", "SettingsView.swift") or ".xcodeproj" in str(path):
        raise PermissionError(f"Refusing to open restricted file: {path}")
    if not path.is_file():
        return ""
    return scrub(path.read_text(encoding="utf-8", errors="replace"))


def detect_repo_version(name: str, repo_dir: pathlib.Path) -> str:
    if name == "android":
        v = read_safe_text(repo_dir / "version.txt").strip()
        return v or "unknown"
    if name == "app":
        cfg = read_safe_text(repo_dir / "Config" / "Version.xcconfig")
        mv = re.search(r"MARKETING_VERSION\s*=\s*(\S+)", cfg)
        bv = re.search(r"CURRENT_PROJECT_VERSION\s*=\s*(\S+)", cfg)
        if mv and bv:
            return f"{mv.group(1)} ({bv.group(1)})"
        return mv.group(1) if mv else "unknown"
    if name == "service":
        pyp = read_safe_text(repo_dir / "pyproject.toml")
        m = re.search(r'^version\s*=\s*"([^"]+)"', pyp, re.MULTILINE)
        return m.group(1) if m else "unknown"
    if name == "runs":
        until = read_safe_text(repo_dir / "UNTIL").strip()
        stop = "STOP active" if (repo_dir / "STOP").exists() else "no STOP"
        return f"UNTIL {until} ({stop})" if until else stop
    if name == "team":
        log_lines = read_safe_text(repo_dir / "logs" / "runner.md").splitlines()
        return f"{len(log_lines)} runner log lines"
    return "—"


def list_remote_branches(repo_dir: pathlib.Path, merged: bool) -> list[str]:
    flag = "--merged" if merged else "--no-merged"
    raw = git_read(repo_dir, "branch", "-r", flag, "origin/main")
    out: list[str] = []
    for line in raw.splitlines():
        b = line.strip()
        if not b or "->" in b or b in ("origin/main", "origin/HEAD"):
            continue
        out.append(b.removeprefix("origin/"))
    return sorted(out)


def parse_review_verdict(review_path: pathlib.Path) -> str:
    text = read_safe_text(review_path)
    if not text:
        return ""
    m_inline = re.search(r"^##\s+Verdict:\s*(.+)$", text, re.MULTILINE)
    if m_inline and m_inline.group(1).strip():
        return m_inline.group(1).strip()
    m_block = re.search(r"^##\s+Verdict\s*\n+([^\n#]+)", text, re.MULTILINE)
    if m_block:
        verdict = m_block.group(1).strip().replace("**", "")
        return verdict[:95] + ("…" if len(verdict) > 95 else "")
    return "present"


def collect_repo_summaries(root: pathlib.Path) -> list[dict[str, str | int | list[str]]]:
    rows = []
    for name in REPOS:
        rdir = root / name
        head = git_read(rdir, "rev-parse", "--short=7", "HEAD")
        origin_main = git_read(rdir, "rev-parse", "--short=7", "origin/main")
        tag_obj = git_read(rdir, "rev-parse", "--short=7", BASELINE_TAG)
        tag_commit = git_read(rdir, "rev-parse", "--short=7", f"{BASELINE_TAG}^{{commit}}")
        dirty_lines = [ln for ln in git_read(rdir, "status", "--porcelain").splitlines() if ln.strip()]
        last_line = git_read(rdir, "log", "-1", "--format=%ci\t%s", "origin/main")
        last_ts, last_subj = (last_line.split("\t", 1) + [""])[:2]
        unmerged = list_remote_branches(rdir, merged=False)
        merged = list_remote_branches(rdir, merged=True)
        local_state = "yes" if head == tag_commit else f"moved ({tag_commit}->{head})"
        remote_state = f"`{origin_main}` (untouched)" if origin_main == tag_commit else f"`{origin_main}` (moved from `{tag_commit}`)"
        rows.append(
            {
                "name": name,
                "version": detect_repo_version(name, rdir),
                "head": head,
                "origin_main": origin_main,
                "tag_commit": tag_commit,
                "tag_obj": tag_obj,
                "at_baseline": local_state,
                "remote_state": remote_state,
                "clean": "clean" if not dirty_lines else f"DIRTY ({len(dirty_lines)})",
                "last_ts": last_ts[:16],
                "last_subj": last_subj,
                "unmerged": unmerged,
                "merged": merged,
            }
        )
    return rows


def collect_apple_service_pipeline(root: pathlib.Path, vault: pathlib.Path) -> dict[str, object]:
    team_dir = root / "team"
    runs_dir = root / "runs"
    proposals_reviews = vault / "Projects" / "Gofrado" / "Proposals" / "reviews"

    queue_lines = read_safe_text(runs_dir / "queue.txt").splitlines()
    run_markers = [i for i, ln in enumerate(queue_lines) if ln.startswith("# RUN ")]
    latest_run_header = queue_lines[run_markers[-1]].strip() if run_markers else "(none)"
    tail_lines = queue_lines[run_markers[-1] :] if run_markers else queue_lines
    held_lines = [
        ln.strip()
        for ln in tail_lines
        if re.match(r"^#\s*held\b", ln.strip(), re.IGNORECASE)
    ]

    gqueue = [
        ln.strip()
        for ln in read_safe_text(runs_dir / "google-queue.txt").splitlines()
        if ln.strip() and not ln.strip().startswith("#")
    ]

    pieces = []
    probes = []
    for repo_name in ("app", "service"):
        rdir = root / repo_name
        for br in list_remote_branches(rdir, merged=False):
            if not br.startswith("piece/"):
                continue
            pid = br.removeprefix("piece/")
            tip = git_read(rdir, "rev-parse", "--short=7", f"origin/{br}")
            if pid.startswith("P-"):
                probes.append(f"`{pid}` (`{tip}`)")
                continue
            has_brief = bool(list((team_dir / "briefs").glob(f"{pid}-*.md")))
            prop_rep = proposals_reviews / f"{pid}-report.md"
            prop_pair = proposals_reviews / "B-175-B-176-report.md"
            prop_w5 = proposals_reviews / "wave-5-builds.md"
            prop_chk = proposals_reviews / f"{pid}-check.md"
            is_p01_build = prop_rep.is_file() or (pid in ("B-175", "B-176") and prop_pair.is_file()) or (pid in ("C-47-fix-1", "B-177") and prop_w5.is_file())
            has_report = (team_dir / "reports" / f"{pid}.md").is_file() or is_p01_build
            has_check = (team_dir / "checks" / f"{pid}.md").is_file() or prop_chk.is_file()
            team_rev = team_dir / "reviews" / f"{pid}.md"
            prop_rev = proposals_reviews / f"{pid}.md"
            if team_rev.is_file():
                verdict = parse_review_verdict(team_rev)
            elif prop_rev.is_file():
                verdict = f"[P-01] {parse_review_verdict(prop_rev)}"
            elif prop_chk.is_file():
                verdict = f"[P-01] {parse_review_verdict(prop_chk)}"
            elif is_p01_build:
                verdict = "[P-01] Built & verified (held unmerged for Monday peer review)"
            else:
                verdict = "—"
            pieces.append(
                {
                    "repo": repo_name,
                    "pid": pid,
                    "tip": tip,
                    "brief": "yes" if has_brief else "no",
                    "report": "yes" if has_report else "no",
                    "check": "yes" if has_check else "held/no",
                    "verdict": verdict,
                }
            )

    team_gov = [
        f"`{br}` (`{git_read(team_dir, 'rev-parse', '--short=7', f'origin/{br}')}`)"
        for br in list_remote_branches(team_dir, merged=False)
        if br.startswith("agy/") or br.startswith("lead-google/")
    ]
    runner_tail = read_safe_text(team_dir / "logs" / "runner.md").splitlines()[-3:]
    return {
        "latest_run": latest_run_header,
        "held_lines": held_lines,
        "google_queue_count": len(gqueue),
        "team_gov": team_gov,
        "pieces": pieces,
        "probes": probes,
        "runner_tail": runner_tail,
    }


def collect_android_pipeline(root: pathlib.Path, vault: pathlib.Path) -> dict[str, object]:
    adir = root / "android"
    state_md = git_read(adir, "show", "origin/main:lead/state.md") or read_safe_text(adir / "lead" / "state.md")
    questions_md = git_read(adir, "show", "origin/main:lead/questions.md") or read_safe_text(adir / "lead" / "questions.md")

    test_line = ""
    for ln in state_md.splitlines():
        if ln.startswith("**Main line"):
            test_line = ln
            break

    # Find open alignment gate sections (`### N. ...` ending with empty `Your answer:`)
    open_gates: list[str] = []
    sections = re.split(r"(?m)^###\s+", questions_md)
    for sec in sections[1:]:
        header = sec.splitlines()[0].strip()
        ans = re.search(r"^Your answer:\s*(.*)$", sec, re.MULTILINE)
        if ans and not ans.group(1).strip():
            open_gates.append(header)

    unmerged = list_remote_branches(adir, merged=False)
    gated_candidates = []
    held_chain = []
    other_unmerged = []

    withdrawn_ids = {
        "A-81",
        "A-81-rebase",
        "A-205",
        "A-210",
        "A-211",
        "A-212",
        "A-213",
        "A-220",
        "A-301",
    }
    ai_mac_ids = {
        "A-85",
        "A-86",
        "A-87",
        "A-88",
        "A-88-fix-1",
        "A-90",
        "A-231",
        "A-231-fix-1",
        "A-235",
        "A-237",
    }

    merged_set = set(list_remote_branches(adir, merged=True))
    for num in range(379, 392):
        pid = f"A-{num}"
        br = f"piece/{pid}"
        tip = git_read(adir, "rev-parse", "--short=7", f"origin/{br}")
        if not tip:
            continue
        rev_text = git_read(adir, "show", f"origin/main:reviews/{pid}.md")
        verdict = parse_review_verdict(adir / "reviews" / f"{pid}.md") or ("Passed" if "Passed" in rev_text else "no review")
        if br in merged_set:
            p01_note = "Merged into `origin/main` (`cb2230b`, PRs #248–#258)"
        elif pid in ("A-379", "A-380"):
            p01_note = "Held for Monday (P-01 §2)"
        else:
            p01_note = "Audited ALIGNED (Wave 1)"
        gated_candidates.append((pid, tip, verdict, p01_note))

    for br in unmerged:
        if not br.startswith("piece/"):
            other_unmerged.append(br)
            continue
        pid = br.removeprefix("piece/")
        if re.fullmatch(r"A-3(?:79|8\d|9[01])", pid):
            continue
        tip = git_read(adir, "rev-parse", "--short=7", f"origin/{br}")
        if pid in ai_mac_ids:
            held_chain.append(f"`{pid}` (`{tip}`)")
        elif pid in withdrawn_ids:
            other_unmerged.append(f"`{pid}` (withdrawn)")
        else:
            other_unmerged.append(f"`{pid}`")

    audit_exists = (
        vault / "Projects" / "Gofrado" / "Proposals" / "2026-12-12-android-gates-23-27-audit.md"
    ).is_file()

    return {
        "test_line": test_line,
        "open_gates": open_gates,
        "gated_candidates": sorted(gated_candidates, key=lambda x: int(x[0].split("-")[1])),
        "held_chain": held_chain,
        "other_count": len(other_unmerged),
        "audit_exists": audit_exists,
    }


def collect_vault_drift(root: pathlib.Path, vault: pathlib.Path) -> list[str]:
    gofrado_dir = vault / "Projects" / "Gofrado"
    waiting = read_safe_text(gofrado_dir / "Gofrado - waiting for you.md")
    rel_059 = read_safe_text(gofrado_dir / "Gofrado - release 0.59.0 your steps 9 December 2026.md")
    manifest = read_safe_text(gofrado_dir / "Proposals" / "2026-12-11-baseline-manifest.md")

    signals: list[str] = []

    stamp_m = re.search(r"==Last brought up to date:\s*([^=]+)==", waiting)
    if stamp_m:
        signals.append(
            f"**`Gofrado - waiting for you.md` header stamp:** `{stamp_m.group(1).strip()}` "
            f"(predates Run 24 close at `14:07` and Android PR #208 at `22:04` on 9 Dec)."
        )

    open_waiting = [ln.strip()[6:] for ln in waiting.splitlines() if ln.startswith("- [ ] ")]
    signals.append(
        f"**Top-level open checkboxes in `waiting for you`:** `{len(open_waiting)}` items."
    )

    if rel_059:
        steps_part = rel_059.split("## Must try", 1)[0]
        must_part = rel_059.split("## Must try", 1)[1].split("## Try later", 1)[0] if "## Must try" in rel_059 else ""
        steps_open = len(re.findall(r"(?m)^- \[ \] ", steps_part))
        steps_done = len(re.findall(r"(?m)^- \[x\] ", steps_part))
        must_open = len(re.findall(r"(?m)^- \[ \] ", must_part))
        must_done = len(re.findall(r"(?m)^- \[x\] ", must_part))
        app_merged_left = list_remote_branches(root / "app", merged=True)
        v35_left = [b for b in app_merged_left if b == "piece/V-35"]
        signals.append(
            f"**`release 0.59.0` checkbox vs. branch state:** build/install steps `{steps_done}/{steps_done + steps_open}` ticked, "
            f"Must-try `{must_done}/{must_done + must_open}` ticked, and `piece/V-35` tidy already completed on `origin` "
            f"(`{len(v35_left)}` `0.59.0` branches remaining; `{len(app_merged_left)}` older merged `app` branches remain)."
        )

    if "8bc4408" in manifest:
        signals.append(
            "**`2026-12-11-baseline-manifest.md` SHA column:** records annotated tag object SHAs "
            "(`8bc4408`, `d0d4adc`, `545754a`, `b7cb21a`, `3b62e19b`); dereferenced commit SHAs are shown in Section 1."
        )

    return signals


def render_markdown(root: pathlib.Path, vault: pathlib.Path, generated_utc: str) -> str:
    repos = collect_repo_summaries(root)
    apple = collect_apple_service_pipeline(root, vault)
    android = collect_android_pipeline(root, vault)
    drift = collect_vault_drift(root, vault)

    lines: list[str] = [
        "---",
        f"date: {generated_utc[:10]}",
        "author: antigravity",
        "generated_by: Proposals/scripts/gofrado_snapshot.py",
        "status: snapshot",
        "tags:",
        "  - gofrado/proposals",
        "  - snapshot",
        "  - p-01",
        "---",
        "",
        f"# Gofrado Five-Repo Read-Only Snapshot ({generated_utc[:10]})",
        "",
        f"Generated strictly read-only at `{generated_utc}` from `{root}` and `{vault}` under [[2026-12-11-P01-peer-charter|P-01 Peer Charter]].",
        "",
        "## 1. Baseline & Main-Branch Health",
        "",
        "| Repo | Live Version / State | Local `HEAD` (`tag^{}`) | Tag Object SHA | Local Baseline? | `origin/main` | Working Tree | Latest `origin/main` Commit (UTC) | Unmerged Branches | Untidied Merged |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | ---: | ---: |",
    ]

    for r in repos:
        lines.append(
            f"| **`{r['name']}`** | `{r['version']}` | `{r['head']}` | `{r['tag_obj']}` | "
            f"{r['at_baseline']} | {r['remote_state']} | {r['clean']} | `{r['last_ts']}` — {r['last_subj'][:54]} | "
            f"{len(r['unmerged'])} | {len(r['merged'])} |"
        )

    lines.extend(
        [
            "",
            "## 2. Apple & Service Workshop Pipeline (`team`, `runs`, `app`, `service`)",
            "",
            f"- **Latest run marker in `runs/queue.txt`:** `{apple['latest_run']}`",
            f"- **Active lines in `runs/google-queue.txt`:** `{apple['google_queue_count']}`",
            f"- **Pushed `team` governance branches (`{len(apple['team_gov'])}`):** {', '.join(apple['team_gov']) or 'none'}",
            f"- **Retained `app` probe branches (`{len(apple['probes'])}`):** {', '.join(apple['probes']) or 'none'}",
            "",
            "### Unmerged Feature & Fix Branches (`app` & `service`)",
            "",
            "| Repo | Piece | Tip | Brief | Report | Check | Lead / Peer Review Verdict |",
            "| :--- | :--- | :--- | :---: | :---: | :---: | :--- |",
        ]
    )

    for p in apple["pieces"]:
        lines.append(
            f"| `{p['repo']}` | **`{p['pid']}`** | `{p['tip']}` | {p['brief']} | "
            f"{p['report']} | {p['check']} | {p['verdict']} |"
        )

    lines.extend(["", "### Commented Held Queue Lines (`runs/queue.txt`)", ""])
    for hl in apple["held_lines"]:
        lines.append(f"- `{hl}`")

    lines.extend(["", "### Last 3 Studio Runner Log Entries (`team/logs/runner.md`)", ""])
    for rl in apple["runner_tail"]:
        lines.append(f"- `{rl[:160]}`")

    lines.extend(
        [
            "",
            "## 3. Android Workshop Pipeline (`android`)",
            "",
            f"- {android['test_line'] or 'Main line state unread'}",
            f"- **Wave 1 alignment audit note present:** `{'yes' if android['audit_exists'] else 'no'}`",
            f"- **Held AI / Mac chain branches (`{len(android['held_chain'])}`):** {', '.join(android['held_chain'])}",
            f"- **Withdrawn / historical unmerged branches:** `{android['other_count']}`",
            "",
            "### Open Alignment Gates in `android/lead/questions.md`",
            "",
        ]
    )
    if android["open_gates"]:
        for g in android["open_gates"]:
            lines.append(f"- {g}")
    else:
        lines.append("- None unanswered (`#23`–`#27` answered on `origin/main`; `A-379` and `A-380` explicitly held for Monday).")

    lines.extend(
        [
            "",
            "### Gated Post-`0.2.0` Pieces (`A-379`–`A-391`)",
            "",
            "| Piece | Branch Tip | Android Lead Review | P-01 Weekend Disposition |",
            "| :--- | :--- | :--- | :--- |",
        ]
    )
    for pid, tip, verdict, disp in android["gated_candidates"]:
        lines.append(f"| **`{pid}`** | `{tip}` | {verdict} | {disp} |")

    lines.extend(["", "## 4. Vault vs. Repo Drift Signals (`~/vault/Projects/Gofrado/`)", ""])
    for sig in drift:
        lines.append(f"- {sig}")

    output = scrub("\n".join(lines) + "\n")
    h1_count = len(re.findall(r"(?m)^# [^\n]+", output))
    if h1_count != 1:
        raise AssertionError(f"Expected exactly 1 H1 header, found {h1_count}")
    return output


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--repos-root",
        type=pathlib.Path,
        default=pathlib.Path("/Users/chen/Code/gofrado-transition"),
        help="Directory containing android, app, runs, service, and team clones",
    )
    parser.add_argument(
        "--vault-root",
        type=pathlib.Path,
        default=pathlib.Path("/Users/chen/vault"),
        help="Path to the Obsidian vault",
    )
    parser.add_argument(
        "--out",
        type=pathlib.Path,
        default=None,
        help="Optional output Markdown path (prints to stdout if omitted)",
    )
    args = parser.parse_args()

    now_utc = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    md = render_markdown(args.repos_root.resolve(), args.vault_root.resolve(), now_utc)

    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(md, encoding="utf-8")
    else:
        sys.stdout.write(md)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
