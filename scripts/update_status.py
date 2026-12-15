#!/usr/bin/env python3
"""Refresh PR states from the GitHub API and regenerate the README scoreboard.

contributions.json is the source of truth for *which* PRs are tracked; this
script only fills in live state (open / draft / merged / closed) and rewrites
the block between the STATUS markers in README.md. Everything else in the
README is hand-written and left untouched.

Usage:  GITHUB_TOKEN=... python3 scripts/update_status.py
        (works without a token too, but is rate-limited to 60 requests/hour)
"""
import json
import os
import re
import urllib.request
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "contributions.json"
README = ROOT / "README.md"
START, END = "<!-- STATUS:START -->", "<!-- STATUS:END -->"
BADGE = {
    "merged": "![merged](https://img.shields.io/badge/-merged-8250df?style=flat-square)",
    "open": "![open](https://img.shields.io/badge/-in%20review-1f883d?style=flat-square)",
    "draft": "![draft](https://img.shields.io/badge/-draft-6e7781?style=flat-square)",
    "closed": "![closed](https://img.shields.io/badge/-closed-cf222e?style=flat-square)",
}
ORDER = {"merged": 0, "open": 1, "draft": 2, "closed": 3}


def fetch_state(repo: str, number: int) -> str:
    req = urllib.request.Request(f"https://api.github.com/repos/{repo}/pulls/{number}")
    req.add_header("Accept", "application/vnd.github+json")
    if token := os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=20) as resp:
        pr = json.load(resp)
    if pr.get("merged_at"):
        return "merged"
    if pr["state"] == "closed":
        return "closed"
    return "draft" if pr.get("draft") else "open"


def render(prs: list[dict]) -> str:
    counts = Counter(p["state"] for p in prs)
    repos = len({p["repo"] for p in prs})
    lines = [
        START,
        f"**{len(prs)} pull requests** across **{repos} projects**: "
        f"{counts['merged']} merged · {counts['open']} in review · "
        f"{counts['draft']} draft · {counts['closed']} closed",
        "",
        "| Status | Project | Pull request | Opened |",
        "|:--|:--|:--|:--|",
    ]
    for p in sorted(prs, key=lambda p: (ORDER[p["state"]], p["date"]), reverse=False):
        url = f"https://github.com/{p['repo']}/pull/{p['number']}"
        via = ""
        if p.get("landed_via") and p["state"] == "merged":
            via = f" *(landed via [#{p['landed_via']}](https://github.com/{p['repo']}/pull/{p['landed_via']}))*"
        lines.append(
            f"| {BADGE[p['state']]} | `{p['repo'].split('/')[1]}` "
            f"| [#{p['number']}]({url}) {p['title']}{via} | {p['date']} |"
        )
    lines.append(END)
    return "\n".join(lines)


def main() -> None:
    data = json.loads(DATA.read_text())
    for pr in data["pull_requests"]:
        pr["state"] = fetch_state(pr["repo"], pr["number"])
        # A maintainer may close my PR and land its commits through their own
        # combined PR; "landed_via" points at that PR so it counts as merged.
        if pr["state"] == "closed" and pr.get("landed_via"):
            pr["state"] = fetch_state(pr["repo"], pr["landed_via"])
    DATA.write_text(json.dumps(data, indent=2) + "\n")

    text = README.read_text()
    block = re.compile(re.escape(START) + ".*?" + re.escape(END), re.S)
    text = block.sub(lambda _: render(data["pull_requests"]), text)
    # Keep the header badges in sync with the live counts.
    counts = Counter(p["state"] for p in data["pull_requests"])
    text = re.sub(r"badge/merged-\d+", f"badge/merged-{counts['merged']}", text)
    text = re.sub(r"badge/in%20review-\d+", f"badge/in%20review-{counts['open']}", text)
    README.write_text(text)
    print(Counter(p["state"] for p in data["pull_requests"]))


if __name__ == "__main__":
    main()
