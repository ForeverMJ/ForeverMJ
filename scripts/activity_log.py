"""Refresh the `~/.activity.log` block of README.md from recent public commits.

    python scripts/activity_log.py            # rewrites README.md in place
    GITHUB_TOKEN=... python scripts/activity_log.py

Reads the owner's public, non-fork repositories through the GitHub REST API
(standard library only), takes the latest commits on each default branch and
writes the newest ones between the activity markers. The block carries no
timestamp of its own, so README.md only changes when there is new activity.
"""

import json
import os
import re
import urllib.request
from html import escape
from pathlib import Path

OWNER = "ForeverMJ"
SKIP_REPOS = {OWNER}          # the profile repo itself: its commits are this bot
REPOS_TO_SCAN = 8             # most recently pushed repositories
COMMITS_PER_REPO = 3
LINES = 6
MAX_PER_REPO = 2
NAME_W = 22
MSG_W = 52
README = Path(__file__).resolve().parent.parent / "README.md"
START, END = "<!--START_SECTION:activity-->", "<!--END_SECTION:activity-->"


def api(path: str):
    req = urllib.request.Request(
        f"https://api.github.com{path}",
        headers={"Accept": "application/vnd.github+json", "User-Agent": "profile-activity-log"},
    )
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def recent_commits():
    repos = api(f"/users/{OWNER}/repos?type=owner&sort=pushed&per_page=30")
    repos = [r for r in repos if not (r["fork"] or r["private"] or r["archived"]) and r["name"] not in SKIP_REPOS]
    for repo in repos[:REPOS_TO_SCAN]:
        try:
            commits = api(f"/repos/{OWNER}/{repo['name']}/commits?per_page={COMMITS_PER_REPO}")
        except Exception:  # empty repository, API hiccup: skip it rather than fail the run
            continue
        for c in commits:
            subject = c["commit"]["message"].splitlines()[0].strip()
            if subject.startswith("Merge ") or (c.get("author") or {}).get("type") == "Bot":
                continue
            yield c["commit"]["committer"]["date"], repo["name"], subject


def render(entries) -> str:
    rows = []
    for date, repo, subject in entries:
        if len(subject) > MSG_W:
            subject = subject[: MSG_W - 1] + "…"
        link = f'<a href="https://github.com/{OWNER}/{repo}">{escape(repo)}</a>'
        rows.append(f"{date[:10]}  {link}{' ' * max(1, NAME_W - len(repo))}{escape(subject)}")
    return "\n".join(rows)


def main():
    entries, per_repo = [], {}
    for entry in sorted(recent_commits(), reverse=True):
        repo = entry[1]
        if per_repo.get(repo, 0) < MAX_PER_REPO:  # keep one busy repo from filling the log
            per_repo[repo] = per_repo.get(repo, 0) + 1
            entries.append(entry)
    entries = entries[:LINES]
    if not entries:
        print("no activity found; README left unchanged")
        return
    text = README.read_text(encoding="utf-8")
    # markers share lines with the log so they leave no blank lines inside the <pre>
    block = f"{START}{render(entries)}{END}"
    new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, text, flags=re.S)
    if new == text:
        print("activity unchanged")
        return
    README.write_text(new, encoding="utf-8")
    print("README.md updated")


if __name__ == "__main__":
    main()
