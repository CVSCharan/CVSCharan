#!/usr/bin/env python3
"""Render a readable language composition graphic from GitHub public repo data."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from html import escape
from pathlib import Path
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request

LOGIN = "CVSCharan"
ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets" / "github-languages.svg"
API = "https://api.github.com"
COLORS = ["#38bdf8", "#a78bfa", "#34d399", "#fbbf24", "#fb7185", "#2dd4bf", "#818cf8", "#f97316", "#64748b"]
WIDTH, HEIGHT = 1120, 510


def api_json(path, token):
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "CVSCharan-profile-language-chart",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    for attempt in range(5):
        try:
            request = urllib.request.Request(API + path, headers=headers)
            with urllib.request.urlopen(request, timeout=35) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            if error.code == 404:
                return {}
            if error.code in (403, 429, 502, 503) and attempt < 4:
                time.sleep(2 ** attempt)
                continue
            raise
    raise RuntimeError(f"GitHub API retries exhausted for {path}")


def get_repositories(token):
    repositories, page = [], 1
    while True:
        batch = api_json(
            f"/users/{LOGIN}/repos?type=owner&sort=created&direction=desc&per_page=100&page={page}",
            token,
        )
        if not batch:
            break
        repositories.extend(
            repo for repo in batch
            if not repo.get("fork")
            and not repo.get("private", False)
            and repo.get("visibility", "public") == "public"
        )
        if len(batch) < 100:
            break
        page += 1
    return repositories


def get_languages(repository, token):
    full_name = urllib.parse.quote(repository["full_name"], safe="/")
    return repository["full_name"], api_json(f"/repos/{full_name}/languages", token)


def svg_text(x, y, value, size, fill, weight=400, anchor="start", family="DM Sans, Inter, ui-sans-serif, system-ui, sans-serif"):
    return (
        f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{fill}" '
        f'font-family="{family}" font-size="{size}" font-weight="{weight}">{escape(str(value))}</text>'
    )


def main():
    token = os.environ.get("GITHUB_TOKEN")
    repositories = get_repositories(token)
    if not repositories:
        raise SystemExit("No public non-fork repositories returned.")

    language_maps = {}
    with ThreadPoolExecutor(max_workers=8) as pool:
        futures = [pool.submit(get_languages, repo, token) for repo in repositories]
        for future in as_completed(futures):
            name, languages = future.result()
            language_maps[name] = languages or {}

    totals = Counter()
    for repo in repositories:
        totals.update(language_maps.get(repo["full_name"], {}))

    total_bytes = sum(totals.values())
    if not total_bytes:
        raise SystemExit("GitHub returned no language byte data.")

    ranked = totals.most_common(8)
    remainder = total_bytes - sum(value for _, value in ranked)
    if remainder:
        ranked.append(("Other", remainder))

    shares = [(name, value, value / total_bytes * 100) for name, value in ranked]
    count_repos = sum(1 for repo in repositories if language_maps.get(repo["full_name"]))
    colors = COLORS[:len(shares)]

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-labelledby="title desc">',
        '<title id="title">Programming language composition</title>',
        '<desc id="desc">A donut chart and ranked bars showing language byte shares across public non-fork repositories.</desc>',
        '<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#0b1422"/><stop offset="1" stop-color="#0a0f18"/></linearGradient></defs>',
        f'<rect x="1" y="1" width="{WIDTH-2}" height="{HEIGHT-2}" rx="20" fill="url(#bg)" stroke="#263445"/>',
        '<circle cx="34" cy="34" r="4" fill="#38bdf8"/>',
        svg_text(49, 38, "LANGUAGE COMPOSITION / PUBLIC REPOSITORIES", 11, "#91a4b8", 500),
        svg_text(34, 82, "What the codebase is made of", 25, "#edf4fb", 600),
        svg_text(WIDTH-34, 38, f"{count_repos} REPOSITORIES  ·  {len(totals)} LANGUAGES", 11, "#91a4b8", 400, "end", "DM Mono, ui-monospace, monospace"),
        svg_text(34, 108, "Share of detected source-code bytes · top languages shown individually", 13, "#8b9aab", 400),
        '<line x1="34" y1="128" x2="1086" y2="128" stroke="#263445"/>',
    ]

    # Donut: distinct colour segments, no glow, with the total in its centre.
    cx, cy, radius = 265, 310, 122
    circumference = 2 * 3.141592653589793 * radius
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{radius}" fill="none" stroke="#1e293b" stroke-width="28"/>')
    offset = 0.0
    for (name, value, percent), color in zip(shares, colors):
        segment = circumference * percent / 100
        out.append(
            f'<circle cx="{cx}" cy="{cy}" r="{radius}" fill="none" stroke="{color}" '
            f'stroke-width="28" stroke-dasharray="{segment:.2f} {circumference-segment:.2f}" '
            f'stroke-dashoffset="{-offset:.2f}" transform="rotate(-90 {cx} {cy})"/>'
        )
        offset += segment

    out += [
        svg_text(cx, cy-5, f"{len(totals)}", 37, "#f1f5f9", 600, "middle"),
        svg_text(cx, cy+20, "LANGUAGES", 11, "#8b9aab", 500, "middle"),
        svg_text(cx, cy+48, f"{total_bytes / (1024*1024):.1f} MB", 13, "#b8c7d6", 500, "middle", "DM Mono, ui-monospace, monospace"),
        svg_text(265, 478, f"{count_repos} public repositories with language data", 12, "#8293a6", 400, "middle"),
        svg_text(520, 158, "LANGUAGE", 10, "#718399", 500),
        svg_text(1080, 158, "SHARE", 10, "#718399", 500, "end"),
    ]

    bar_x, bar_width, first_y, row_gap = 520, 430, 190, 38
    for index, ((name, value, percent), color) in enumerate(zip(shares, colors)):
        y = first_y + index * row_gap
        out.append(f'<circle cx="{bar_x+4}" cy="{y-4}" r="5" fill="{color}"/>')
        out.append(svg_text(bar_x+18, y, name, 14, "#d7e1eb", 500))
        out.append(f'<rect x="{bar_x+150}" y="{y-13}" width="{bar_width}" height="8" rx="4" fill="#1c2938"/>')
        out.append(f'<rect x="{bar_x+150}" y="{y-13}" width="{bar_width*percent/max(p[2] for p in shares):.2f}" height="8" rx="4" fill="{color}"/>')
        out.append(svg_text(1080, y, f"{percent:.1f}%", 13, "#e2eaf2", 500, "end", "DM Mono, ui-monospace, monospace"))

    out += [
        '<line x1="520" y1="475" x2="1080" y2="475" stroke="#263445"/>',
        svg_text(520, 494, "Percentages are based on GitHub language-byte totals, not commit counts.", 10, "#718399", 400),
        "</svg>",
    ]
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text("\n".join(out), encoding="utf-8")
    print(f"Generated language composition chart from {len(repositories)} public non-fork repositories; {len(totals)} languages.")


if __name__ == "__main__":
    main()
