#!/usr/bin/env python3
"""Rebuild all README graphics and text from saved data, without network access."""
from datetime import date, datetime, timedelta
import json
import xml.etree.ElementTree as ET

from profile_art import engineering_map, hero
from profile_charts import calendar, languages, overview, trends
from profile_theme import ASSETS, ROOT, variants

START = "<!-- metrics:start -->"
END = "<!-- metrics:end -->"


def raw_values(filename):
    return [
        " ".join("".join(node.itertext()).split())
        for node in ET.parse(ASSETS / filename).iter()
        if node.tag.endswith("}text")
    ]


def field(items, label, offset=1):
    return items[items.index(label) + offset]


def number(items, label, offset=1):
    return int(field(items, label, offset).replace(",", ""))


def pretty(day):
    return f"{day.day} {day:%b %Y}"


def date_range(first, last):
    if first == last:
        return pretty(last)
    start = f"{first.day} {first:%b}" if first.year == last.year else pretty(first)
    return f"{start} – {pretty(last)}"


def calendar_stats(days):
    start, end = days[0][0], days[-1][0]
    if len(days) != 365 or end-start != timedelta(days=364):
        raise ValueError("Expected 365 consecutive daily counts")
    # Keep the dates of the longest visible run for the text version.
    active = run = best_run = 0
    record = "—"
    for day, count in days:
        if count > 0:
            active += 1
            run += 1
            if run > best_run:
                best_run = run
                record = date_range(day - timedelta(days=run-1), day)
        else:
            run = 0
    total = sum(count for _, count in days)
    best_date, best_count = max(days, key=lambda pair: pair[1])
    # Allow the current UTC day to be unfinished, like the streak source.
    last = end if days[-1][1] else end - timedelta(days=1)
    counts = dict(days)
    current = 0
    while counts.get(last - timedelta(days=current), 0):
        current += 1
    first = last - timedelta(days=current-1)
    return dict(year=total, active=active, rate=f"{active/len(days):.0%}", avg=f"{total/len(days):.1f}",
                best=f"{best_count:,} on {pretty(best_date)}" if active else "—",
                current=current, dates=date_range(first, last) if current else "—",
                longest=best_run, record=record, reaches_start=first == start)


def growth(previous, current):
    """A zero base has no defined percentage change."""
    if not previous:
        return "From zero" if current else "No change"
    if previous == current:
        return "0%"
    return f"{(current - previous) / previous:+.1%}"


def activity_trends(days):
    # Keep full months and the current month to date. Never compare partial months.
    totals = {}
    weekend = 0
    for day, count in days:
        month = day.replace(day=1)
        if month >= days[0][0]:
            totals[month] = totals.get(month, 0) + count
        if day.weekday() >= 5:
            weekend += count
    months = list(totals.items())[-12:]
    (previous, before), (latest, after) = months[-3:-1]
    total = sum(count for _, count in days)
    split = []
    for name, count in [("Weekdays", total-weekend), ("Weekends", weekend)]:
        share = f"{count/total:.1%}" if total else "—"
        split.append((name, count, share))
    return dict(months=months, through=days[-1][0], split=split,
                comparison=f"{previous:%b} → {latest:%b}", change=growth(before, after))


def profile_stats(days):
    stats = calendar_stats(days)
    streak = raw_values("raw-streak.svg")
    activity = raw_values("raw-contributions.svg")
    repos = raw_values("raw-repositories.svg")
    # A run that fills the visible window may have started before the calendar.
    if stats["reaches_start"] and number(streak, "Current Streak", 2) > stats["current"]:
        stats.update(current=number(streak, "Current Streak", 2), dates=field(streak, "Current Streak"))
    longest = number(streak, "Longest Streak", -1)
    if longest > stats["longest"]:
        stats.update(longest=longest, record=field(streak, "Longest Streak").replace(" - ", " – "))
    if stats["current"] > stats["longest"]:
        stats.update(longest=stats["current"], record=stats["dates"])
    since = field(streak, "Total Contributions").split(" - ")[0]
    try:
        since = pretty(datetime.strptime(since, "%b %d, %Y").date())
    except ValueError:
        pass  # Preserve nonstandard date formats from the upstream SVG.
    stats.update(
        lifetime=number(streak, "Total Contributions", -1),
        since=since,
        commits=number(activity, "Commits"), all_commits=number(activity, "Commits", 2),
        prs=number(activity, "Pull Requests"), all_prs=number(activity, "Pull Requests", 2),
        contributed=number(activity, "Contributed To"), private=number(activity, "Private Contributions"),
        originals=number(repos, "My Repositories"), repos=number(repos, "My Repositories", 2),
        stars=number(repos, "Starred By", 2), forks=number(repos, "Forked By", 2),
        watchers=number(repos, "Watched By", 2),
    )
    return stats


def duration(count):
    return f"{count:,} day" if count == 1 else f"{count:,} days"


def overview_rows(s):
    return [
        [("All-time contributions", f"{s['lifetime']:,}"), ("Current streak", duration(s["current"])),
         ("Longest streak", duration(s["longest"]))],
        [("Commits this past year", f"{s['commits']:,}"), ("Pull requests this past year", f"{s['prs']:,}"),
         ("Issues opened this past year", f"{s['issues']:,}")],
        [("PR reviews this past year", f"{s['reviews']:,}"), ("Repos contributed to", f"{s['contributed']:,}"),
         ("Followers", f"{s['followers']:,}")],
        [("Repositories owned", f"{s['repos']:,}"), ("Stars received", f"{s['stars']:,}"),
         ("Forks by others", f"{s['forks']:,}")],
    ]


def update_readme(days, s, lang, trend):
    path = ROOT / "README.md"
    text = path.read_text(encoding="utf-8")
    if text.count(START) != 1 or text.count(END) != 1 or text.index(END) < text.index(START):
        raise ValueError("README needs one ordered pair of metrics markers")
    shares = " · ".join(f"{name} {pct:.1f}%" for name, pct in lang["shares"].items())
    monthly = []
    previous = None
    for month, count in trend["months"]:
        change = growth(previous, count) if previous is not None else "—"
        if month == trend["months"][-1][0]:
            change = "To date"
        monthly.append(f"| {month:%b %Y} | {count:,} | {change} |")
        previous = count
    monthly_rows = "\n".join(monthly)
    split_rows = "\n".join(f"| {name} | {count:,} ({share}) |" for name, count, share in trend["split"])
    block = f"""
<details>
<summary>View the numbers as text</summary>

| Activity | {pretty(days[0][0])} – {pretty(days[-1][0])} |
| :--- | ---: |
| Contributions | {s['year']:,} |
| Active days | {s['active']} of {len(days)} ({s['rate']}) |
| Daily average | {s['avg']} |
{split_rows}
| Busiest day | {s['best']} |
| Commits | {s['commits']:,} |
| Pull requests | {s['prs']:,} |
| Issues opened | {s['issues']:,} |
| Pull request reviews | {s['reviews']:,} |
| Repositories contributed to | {s['contributed']:,} |
| Private contributions | {s['private']:,} |

Monthly contributions

| Month | Total | Change |
| :--- | ---: | ---: |
{monthly_rows}

| Profile | Total |
| :--- | ---: |
| Contributions since {s['since']} | {s['lifetime']:,} |
| Current streak | {duration(s['current'])} ({s['dates']}) |
| Longest streak | {duration(s['longest'])} ({s['record']}) |
| Commits | {s['all_commits']:,} |
| Pull requests | {s['all_prs']:,} |
| Repositories | {s['repos']:,} ({s['originals']:,} non-forks) |
| Followers | {s['followers']:,} |
| Stars received | {s['stars']:,} |
| Forks by others | {s['forks']:,} |
| Watchers | {s['watchers']:,} |

{lang['languages']} languages across {lang['repositories']} public non-fork repositories ({lang['mib']:.1f} MiB)

{shares}

</details>
"""
    path.write_text(text.split(START)[0] + START + block + END + text.split(END)[1], encoding="utf-8")


def main():
    snapshot = json.loads((ASSETS / "calendar.json").read_text(encoding="utf-8"))
    days = sorted((date.fromisoformat(day), count) for day, count in snapshot["days"].items())
    lang = json.loads((ASSETS / "languages.json").read_text(encoding="utf-8"))
    stats = profile_stats(days)
    stats.update({name: snapshot[name] for name in ("followers", "issues", "reviews")})
    trend = activity_trends(days)
    variants("hero", hero)
    variants("engineering-map", engineering_map)
    variants("github-calendar", calendar, days, stats)
    variants("github-trends", trends, trend)
    variants("github-contributions", overview, overview_rows(stats))
    variants("github-languages", languages, lang)
    update_readme(days, stats, lang, trend)


if __name__ == "__main__":
    main()
