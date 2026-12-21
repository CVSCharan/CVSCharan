#!/usr/bin/env python3
"""Generate a GitHub-style contribution calendar for the profile README."""
from datetime import date, datetime, timedelta, timezone
from html import escape
from pathlib import Path
import json
import os
import urllib.request

LOGIN = "CVSCharan"
ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets" / "github-calendar.svg"
API = "https://api.github.com/graphql"


def fetch_calendar(start: date, end: date):
    token = os.environ.get("METRICS_TOKEN")
    if not token:
        raise SystemExit("METRICS_TOKEN is required; add the existing repository secret.")
    query = """
    query($login: String!, $from: DateTime!, $to: DateTime!) {
      user(login: $login) {
        contributionsCollection(from: $from, to: $to) {
          contributionCalendar {
            totalContributions
            weeks {
              contributionDays {
                date
                contributionCount
              }
            }
          }
        }
      }
    }
    """
    payload = {
        "query": query,
        "variables": {
            "login": LOGIN,
            "from": datetime.combine(start, datetime.min.time(), timezone.utc).isoformat(),
            "to": datetime.combine(end, datetime.max.time(), timezone.utc).isoformat(),
        },
    }
    request = urllib.request.Request(
        API,
        data=json.dumps(payload).encode(),
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "CVSCharan-profile-calendar",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        result = json.load(response)
    if result.get("errors"):
        raise SystemExit(f"GitHub GraphQL error: {result['errors']}")
    user = result.get("data", {}).get("user")
    if not user:
        raise SystemExit("GitHub did not return the requested user.")
    return user["contributionsCollection"]["contributionCalendar"]


def streaks(days, today):
    active = sorted(day for day, count in days.items() if count > 0)
    if not active:
        return 0, 0
    longest = run = 0
    previous = None
    for day in active:
        run = run + 1 if previous and day == previous + timedelta(days=1) else 1
        longest = max(longest, run)
        previous = day
    current = 0
    cursor = today if days.get(today, 0) else today - timedelta(days=1)
    while days.get(cursor, 0) > 0:
        current += 1
        cursor -= timedelta(days=1)
    return current, longest


def main():
    today = datetime.now(timezone.utc).date()
    start = today - timedelta(days=364)
    calendar = fetch_calendar(start, today)
    weeks = calendar["weeks"]
    days = {
        date.fromisoformat(item["date"]): int(item["contributionCount"])
        for week in weeks
        for item in week["contributionDays"]
    }
    current_streak, longest_streak = streaks(days, today)

    cell = 11
    gap = 4
    step = cell + gap
    grid_width = len(weeks) * step - gap
    width = max(980, grid_width + 220)
    grid_x = (width - grid_width) // 2
    grid_y = 91
    height = 202

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="GitHub contribution activity for the past year">',
        f'<rect x="1" y="1" width="{width-2}" height="{height-2}" rx="14" fill="#09090b" stroke="#27272a"/>',
        '<g font-family="Inter,ui-sans-serif,system-ui,sans-serif">',
        '<circle cx="25" cy="27" r="4" fill="#22d3ee"/>',
        '<text x="38" y="31" fill="#a1a1aa" font-size="10" font-weight="650" letter-spacing="1.5">GITHUB CONTRIBUTIONS · LAST 12 MONTHS</text>',
        f'<text x="25" y="66" fill="#fafafa" font-size="25" font-weight="700">{calendar["totalContributions"]:,}</text>',
        '<text x="25" y="82" fill="#a1a1aa" font-size="10">contributions</text>',
        f'<text x="{width//2}" y="66" fill="#22d3ee" font-size="25" font-weight="700" text-anchor="middle">{current_streak}</text>',
        f'<text x="{width//2}" y="82" fill="#a1a1aa" font-size="10" text-anchor="middle">current streak · days</text>',
        f'<text x="{width-25}" y="66" fill="#fafafa" font-size="25" font-weight="700" text-anchor="end">{longest_streak}</text>',
        f'<text x="{width-25}" y="82" fill="#a1a1aa" font-size="10" text-anchor="end">longest streak · days</text>',
    ]

    month_seen = set()
    for col, week in enumerate(weeks):
        week_days = week["contributionDays"]
        if not week_days:
            continue
        first_day = date.fromisoformat(week_days[0]["date"])
        month_key = (first_day.year, first_day.month)
        if month_key not in month_seen:
            month_seen.add(month_key)
            label = first_day.strftime("%b")
            parts.append(
                f'<text x="{grid_x + col*step}" y="105" fill="#a1a1aa" font-size="9">{label}</text>'
            )
        for item in week_days:
            day = date.fromisoformat(item["date"])
            count = int(item["contributionCount"])
            row = day.weekday()
            if count == 0:
                fill = "#161b22"
            elif count < 3:
                fill = "#0e4429"
            elif count < 6:
                fill = "#006d32"
            elif count < 10:
                fill = "#26a641"
            else:
                fill = "#39d353"
            x = grid_x + col * step
            y = grid_y + row * step
            parts.append(
                f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2" fill="{fill}">'
                f'<title>{escape(item["date"])}: {count} contributions</title></rect>'
            )

    # Weekday labels, aligned with the Monday-first contribution calendar.
    for label, row in (("Mon", 0), ("Wed", 2), ("Fri", 4)):
        parts.append(
            f'<text x="{grid_x-9}" y="{grid_y + row*step + 9}" fill="#71717a" '
            f'font-size="8" text-anchor="end">{label}</text>'
        )

    legend_y = height - 17
    legend_x = width - 174
    parts.append(f'<text x="{legend_x-34}" y="{legend_y+8}" fill="#71717a" font-size="8">Less</text>')
    for index, fill in enumerate(("#161b22", "#0e4429", "#006d32", "#26a641", "#39d353")):
        parts.append(
            f'<rect x="{legend_x + index*15}" y="{legend_y}" width="10" height="10" rx="2" fill="{fill}"/>'
        )
    parts.append(f'<text x="{legend_x+83}" y="{legend_y+8}" fill="#71717a" font-size="8">More</text>')
    parts.append("</g></svg>")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text("\n".join(parts), encoding="utf-8")


if __name__ == "__main__":
    main()
