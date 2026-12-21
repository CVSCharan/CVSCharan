#!/usr/bin/env python3
"""Restyle user-statistician SVG output into compact shadcn-inspired profile cards."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from html import escape

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"

def svg_text(path):
    root = ET.parse(ASSETS / path).getroot()
    return [" ".join("".join(node.itertext()).split()) for node in root.iter() if node.tag.endswith("text")]

def number_after(items, label, offset=1):
    try:
        i = items.index(label)
        return items[i + offset]
    except (ValueError, IndexError):
        return "—"

def write_card(path, title, eyebrow, body, width=520, height=260):
    content = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{escape(title)}">
  <rect x="0.75" y="0.75" width="{width-1.5}" height="{height-1.5}" rx="14" fill="#09090b" stroke="#27272a" stroke-width="1.5"/>
  <circle cx="25" cy="28" r="4" fill="#22d3ee"/>
  <text x="38" y="32" fill="#a1a1aa" font-family="Inter,ui-sans-serif,system-ui,sans-serif" font-size="10" font-weight="650" letter-spacing="1.6">{escape(eyebrow.upper())}</text>
  <text x="24" y="66" fill="#fafafa" font-family="Inter,ui-sans-serif,system-ui,sans-serif" font-size="19" font-weight="650">{escape(title)}</text>
  {body}
</svg>"""
    (ASSETS / path).write_text(content, encoding="utf-8")

def streak_card():
    items = svg_text("raw-streak.svg")
    total = number_after(items, "Total Contributions", -1)
    total_range = number_after(items, "Total Contributions", 1)
    current_range = number_after(items, "Current Streak", 1)
    current = number_after(items, "Current Streak", 2)
    longest = number_after(items, "Longest Streak", -1)
    longest_range = number_after(items, "Longest Streak", 1)
    body = f"""
  <g font-family="Inter,ui-sans-serif,system-ui,sans-serif">
    <text x="26" y="116" fill="#fafafa" font-size="30" font-weight="700">{escape(total)}</text>
    <text x="26" y="138" fill="#a1a1aa" font-size="11">Total contributions</text>
    <text x="26" y="157" fill="#71717a" font-size="9">{escape(total_range)}</text>
    <text x="260" y="116" fill="#22d3ee" font-size="30" font-weight="700" text-anchor="middle">{escape(current)}</text>
    <text x="260" y="138" fill="#a1a1aa" font-size="11" text-anchor="middle">Current streak · days</text>
    <text x="260" y="157" fill="#71717a" font-size="9" text-anchor="middle">{escape(current_range)}</text>
    <text x="494" y="116" fill="#fafafa" font-size="30" font-weight="700" text-anchor="end">{escape(longest)}</text>
    <text x="494" y="138" fill="#a1a1aa" font-size="11" text-anchor="end">Longest streak · days</text>
    <text x="494" y="157" fill="#71717a" font-size="9" text-anchor="end">{escape(longest_range)}</text>
    <path d="M24 184 H496" stroke="#27272a"/>
    <text x="26" y="211" fill="#a1a1aa" font-size="10">Consistency is measured in daily contribution activity.</text>
  </g>"""
    write_card("github-streak.svg", "Streak & consistency", "CONTRIBUTION HISTORY", body)

def activity_card():
    items = svg_text("raw-contributions.svg")
    commits_year = number_after(items, "Commits", 1)
    commits_total = number_after(items, "Commits", 2)
    prs_year = number_after(items, "Pull Requests", 1)
    contributed = number_after(items, "Contributed To", 1)
    private = number_after(items, "Private Contributions", 1)
    body = f"""
  <g font-family="Inter,ui-sans-serif,system-ui,sans-serif">
    <text x="26" y="112" fill="#fafafa" font-size="31" font-weight="700">{escape(commits_year)}</text>
    <text x="26" y="132" fill="#a1a1aa" font-size="11">Commits · past year</text>
    <text x="202" y="112" fill="#fafafa" font-size="31" font-weight="700">{escape(prs_year)}</text>
    <text x="202" y="132" fill="#a1a1aa" font-size="11">Pull requests · past year</text>
    <text x="378" y="112" fill="#fafafa" font-size="31" font-weight="700">{escape(contributed)}</text>
    <text x="378" y="132" fill="#a1a1aa" font-size="11">Repos contributed to</text>
    <path d="M24 153 H496" stroke="#27272a"/>
    <text x="26" y="178" fill="#a1a1aa" font-size="11">All-time commits</text>
    <text x="494" y="178" fill="#e4e4e7" font-size="12" font-weight="600" text-anchor="end">{escape(commits_total)}</text>
    <text x="26" y="201" fill="#a1a1aa" font-size="11">Private contributions</text>
    <text x="494" y="201" fill="#e4e4e7" font-size="12" font-weight="600" text-anchor="end">{escape(private)}</text>
  </g>"""
    write_card("github-contributions.svg", "Contribution activity", "PAST 12 MONTHS", body)

def language_card():
    items = svg_text("raw-languages.svg")
    langs = []
    for item in items:
        match = re.match(r"^(.+?)\s+(\d+(?:\.\d+)?)%$", item)
        if match and match.group(1) != "Other":
            langs.append((match.group(1), float(match.group(2))))
    langs = langs[:7]
    if not langs:
        langs = [("Language data unavailable", 0.0)]
    rows = []
    for idx, (name, pct) in enumerate(langs):
        y = 108 + idx * 18
        bar_width = max(2, 300 * pct / max(langs[0][1], 1))
        rows.append(f"""
    <text x="26" y="{y}" fill="#d4d4d8" font-size="10.5">{escape(name)}</text>
    <rect x="170" y="{y-9}" width="300" height="5" rx="2.5" fill="#27272a"/>
    <rect x="170" y="{y-9}" width="{bar_width:.1f}" height="5" rx="2.5" fill="#22d3ee"/>
    <text x="494" y="{y}" fill="#a1a1aa" font-size="10" text-anchor="end">{pct:.2f}%</text>""")
    body = '<g font-family="Inter,ui-sans-serif,system-ui,sans-serif">' + "".join(rows) + "</g>"
    write_card("github-languages.svg", "Language distribution", "PUBLIC REPOSITORIES", body)

def repository_card():
    items = svg_text("raw-repositories.svg")
    nonforks = number_after(items, "My Repositories", 1)
    total = number_after(items, "My Repositories", 2)
    starred = number_after(items, "Starred By", 1)
    forked = number_after(items, "Forked By", 1)
    watched = number_after(items, "Watched By", 1)
    body = f"""
  <g font-family="Inter,ui-sans-serif,system-ui,sans-serif">
    <text x="26" y="116" fill="#fafafa" font-size="34" font-weight="700">{escape(nonforks)}</text>
    <text x="26" y="136" fill="#a1a1aa" font-size="11">Non-fork repositories</text>
    <text x="270" y="116" fill="#fafafa" font-size="34" font-weight="700">{escape(total)}</text>
    <text x="270" y="136" fill="#a1a1aa" font-size="11">Total repositories</text>
    <path d="M24 157 H496" stroke="#27272a"/>
    <text x="26" y="184" fill="#a1a1aa" font-size="11">Repositories starred</text>
    <text x="170" y="184" fill="#e4e4e7" font-size="12" font-weight="600">{escape(starred)}</text>
    <text x="270" y="184" fill="#a1a1aa" font-size="11">Forked</text>
    <text x="330" y="184" fill="#e4e4e7" font-size="12" font-weight="600">{escape(forked)}</text>
    <text x="390" y="184" fill="#a1a1aa" font-size="11">Watched</text>
    <text x="494" y="184" fill="#e4e4e7" font-size="12" font-weight="600" text-anchor="end">{escape(watched)}</text>
  </g>"""
    write_card("github-repositories.svg", "Repository footprint", "ACCOUNT OVERVIEW", body)

if __name__ == "__main__":
    ASSETS.mkdir(exist_ok=True)
    for required in ("raw-contributions.svg", "raw-languages.svg", "raw-repositories.svg", "raw-streak.svg"):
        if not (ASSETS / required).exists():
            raise SystemExit(f"Missing generated source: {required}")
    activity_card()
    streak_card()
    language_card()
    repository_card()
