"""Rebuild the dynamic sections of README.md.

Run daily by .github/workflows/build.yml. Standard library only.
Set GITHUB_TOKEN to avoid API rate limits.
"""

from __future__ import annotations

import datetime as dt
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

USER = "kavunHasan"
HAL_DATA = "https://kavunhasan.github.io/hal-fiyat-radar/data/dashboard.json"
HAL_SITE = "https://kavunhasan.github.io/hal-fiyat-radar/"
SKIP_REPOS = {USER}  # the profile repo itself
ROOT = Path(__file__).parent


def fetch_json(url: str) -> object:
    req = urllib.request.Request(url, headers={"User-Agent": "profile-readme-builder"})
    token = os.environ.get("GITHUB_TOKEN")
    if token and url.startswith("https://api.github.com/"):
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def tl(x: float) -> str:
    """Turkish number format: 1234.5 -> 1.234,50"""
    s = f"{x:,.2f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def pct(x: float) -> str:
    sign = "+" if x > 0 else "−" if x < 0 else ""
    return f"{sign}%{abs(x):.1f}".replace(".", ",")


def hal_section() -> str:
    d = fetch_json(HAL_DATA)
    movers = [m for m in d["movers"] if m.get("wow_pct") is not None]
    up = sorted(movers, key=lambda m: m["wow_pct"], reverse=True)[:3]
    down = sorted(movers, key=lambda m: m["wow_pct"])[:2]
    rows = ["| | Product | Price | Week |", "|---|---|---:|---:|"]
    for m in up + down:
        arrow = "🔺" if m["wow_pct"] > 0 else "🔻"
        rows.append(
            f"| {arrow} | {m['canonical']} | {tl(m['price'])} TL/{m['unit']} | {pct(m['wow_pct'])} |"
        )
    week = dt.date.fromisoformat(d["meta"]["week"])
    end = week + dt.timedelta(days=6)
    meta = d["meta"]
    return "\n".join(
        [
            f"Week of {week:%d %b} – {end:%d %b %Y}, {meta['products_tracked']} products tracked.",
            "",
            *rows,
            "",
            f"[Full dashboard →]({HAL_SITE})",
        ]
    )


def activity_section(limit: int = 6) -> str:
    repos = fetch_json(f"https://api.github.com/users/{USER}/repos?per_page=100&sort=pushed")
    items = []
    for repo in repos:
        if repo["fork"] or repo["archived"] or repo["private"] or repo["name"] in SKIP_REPOS:
            continue
        commits = fetch_json(
            f"https://api.github.com/repos/{USER}/{repo['name']}/commits?per_page=5&author={USER}"
        )
        for c in commits:
            msg = c["commit"]["message"].splitlines()[0]
            when = c["commit"]["author"]["date"]
            items.append((when, repo["name"], msg, c["html_url"]))
        if len(items) >= limit * 3:
            break
    items.sort(reverse=True)
    seen: dict[str, int] = {}
    lines = []
    for when, name, msg, url in items:
        if seen.get(name, 0) >= 2:  # at most two lines per repo
            continue
        seen[name] = seen.get(name, 0) + 1
        msg = (msg[:55].rstrip(" ,;:") + "…") if len(msg) > 56 else msg
        lines.append(f"- **[{name}](https://github.com/{USER}/{name})**: [{msg}]({url}) · {when[:10]}")
        if len(lines) == limit:
            break
    return "\n".join(lines) or "_Nothing yet._"


def replace(text: str, marker: str, body: str) -> str:
    pattern = re.compile(rf"(<!-- {marker} starts -->).*?(<!-- {marker} ends -->)", re.S)
    if not pattern.search(text):
        raise SystemExit(f"marker '{marker}' not found in README.md")
    return pattern.sub(lambda m: f"{m.group(1)}\n{body}\n{m.group(2)}", text)


def main() -> int:
    path = ROOT / "README.md"
    text = path.read_text(encoding="utf-8")
    for marker, build in (("hal", hal_section), ("activity", activity_section)):
        try:
            text = replace(text, marker, build())
        except SystemExit:
            raise
        except Exception as e:  # keep the last good section if a source is down
            print(f"warning: {marker} section skipped: {e}", file=sys.stderr)
    path.write_text(text, encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
