#!/usr/bin/env python3
"""Rebuild all README graphics and text from saved data, without network access."""
from datetime import date, datetime, timedelta, timezone
from html import escape
import json
import xml.etree.ElementTree as ET

from profile_art import INTRO, engineering_map, hero, intro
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
        all_commits=number(activity, "Commits", 2), all_prs=number(activity, "Pull Requests", 2),
        contributed=number(activity, "Contributed To"),
        originals=number(repos, "My Repositories"), repos=number(repos, "My Repositories", 2),
        stars=number(repos, "Starred By", 2), forks=number(repos, "Forked By", 2),
        watchers=number(repos, "Watched By", 2),
    )
    return stats


def duration(count):
    return f"{count:,} day" if count == 1 else f"{count:,} days"


def picture(name, alt):
    return f"""<p>
  <picture>
    <source media="(max-width: 460px) and (prefers-color-scheme: dark)" srcset="./assets/{name}-mobile.svg">
    <source media="(max-width: 460px) and (prefers-color-scheme: light)" srcset="./assets/{name}-mobile-light.svg">
    <source media="(max-width: 960px) and (prefers-color-scheme: dark)" srcset="./assets/{name}-tablet.svg">
    <source media="(max-width: 960px) and (prefers-color-scheme: light)" srcset="./assets/{name}-tablet-light.svg">
    <source media="(prefers-color-scheme: dark)" srcset="./assets/{name}.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/{name}-light.svg">
    <img width="100%" src="./assets/{name}-light.svg" alt="{escape(alt)}">
  </picture>
</p>"""


def text_table(headers, rows):
    """Selectable text for readers who prefer the data without graphics."""
    def row(values):
        return "| " + " | ".join(value.replace("|", r"\|") for value in values) + " |"

    align = [":---"] + ["---:"]*(len(headers)-1)
    return "\n".join([row(headers), row(align), *(row(values) for values in rows)])


def render_metrics(days, s, lang, trend):
    path = ROOT / "README.md"
    text = path.read_text(encoding="utf-8")
    if text.count(START) != 1 or text.count(END) != 1 or text.index(END) < text.index(START):
        raise ValueError("README needs one ordered pair of metrics markers")

    intro_alt = " ".join(f"{label}. {' '.join(lines)}" for label, lines, _ in INTRO)
    before, section = text.split("<!-- intro:start -->")
    _, after = section.split("<!-- intro:end -->")
    text = before + "<!-- intro:start -->\n" + picture("intro", intro_alt) + "\n<!-- intro:end -->" + after

    last_day = days[-1][0]
    updated = datetime.fromisoformat(s["fetched_at"]).astimezone(timezone(timedelta(hours=5, minutes=30)))
    stamp = f"Updated {updated:%d %b %Y at %H:%M} IST · Activity dates use UTC"
    recent = [
        (f"Today ({last_day.day} {last_day:%b})", f"{days[-1][1]:,}"),
        ("Last 7 days", f"{sum(n for _, n in days[-7:]):,}"),
        (f"{last_day.year} to date", f"{s['ytd']:,}"),
    ]
    if not 0 <= s["private"] <= s["year"]:
        raise ValueError("Restricted contributions outside calendar total")
    activity = [
        ("Commits", f"{s['commits']:,}"),
        ("Pull requests", f"{s['prs']:,}"),
        ("Issues opened", f"{s['issues']:,}"),
        ("Pull request reviews", f"{s['reviews']:,}"),
        ("Repositories with commits", f"{s['commit_repos']:,}"),
        ("External repositories contributed to", f"{s['contributed']:,}"),
        ("Public contributions", f"{s['year'] - s['private']:,}"),
        ("Private contributions", f"{s['private']:,}"),
        *((name, f"{count:,} ({share})") for name, count, share in trend["split"]),
    ]
    summary = [
        ("Contributions", f"{s['year']:,}"),
        ("Active days", f"{s['active']} of {len(days)} ({s['rate']})"),
        ("Daily average", s["avg"]),
        ("Busiest day", s["best"]),
    ]
    monthly = []
    previous = None
    for month, count in trend["months"]:
        change = growth(previous, count) if previous is not None else "—"
        if month == trend["months"][-1][0]:
            change = "To date"
        monthly.append((f"{month:%b %Y}", f"{count:,}", change))
        previous = count

    metrics = [
        (f"{s['lifetime']:,}", "Contributions", f"Since {s['since']}"),
        (duration(s["current"]), "Current streak", s["dates"]),
        (duration(s["longest"]), "Longest streak", s["record"]),
    ]
    profile = [
        ("Commits", f"{s['all_commits']:,}"),
        ("Pull requests", f"{s['all_prs']:,}"),
        ("Repositories", f"{s['repos']:,}"),
        ("Non-fork repositories", f"{s['originals']:,}"),
        ("Followers", f"{s['followers']:,}"),
        ("Stars received", f"{s['stars']:,}"),
        ("Forks by others", f"{s['forks']:,}"),
        ("Watchers", f"{s['watchers']:,}"),
    ]
    variants("github-calendar", calendar, days, s, recent, activity, tablet=True)
    variants("github-trends", trends, trend, monthly, tablet=True)
    variants("github-contributions", overview, metrics, profile, tablet=True)
    variants("github-languages", languages, lang, tablet=True)

    period = date_range(days[0][0], days[-1][0])
    scope = (f"GitHub detected {lang['languages']} languages across {lang['repositories']} public repositories "
             f"({lang['mib']:.1f} MiB of source code). Forks are excluded.")
    shares = [(name, f"{pct:.1f}%") for name, pct in lang["shares"].items()]
    streaks = [(label, f"{value} ({note.replace('Since ', 'since ')})") for value, label, note in metrics]
    report = [
        "# GitHub activity",
        """<p align="center">
  <a href="https://github.com/CVSCharan#github-activity">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./profile-button.svg">
      <source media="(prefers-color-scheme: light)" srcset="./profile-button-light.svg">
      <img src="./profile-button-light.svg" width="224" alt="Back to profile">
    </picture>
  </a>
</p>""",
        stamp,
        text_table(("Period", "Contributions"), recent),
        text_table(("Last 365 days", period), summary + activity),
        "## Monthly trends",
        text_table(("Month", "Total", "Change"), monthly),
        "## Profile totals",
        text_table(("Profile", "Total"), streaks + profile),
        "## Languages by code volume",
        scope,
        text_table(("Language", "Share"), shares),
    ]
    (ASSETS / "metrics.md").write_text("\n\n".join(report) + "\n", encoding="utf-8")

    sections = [
        picture("github-calendar", f"{s['year']:,} contributions over {s['active']} active days, {period}. "
                + " · ".join(f"{label} {value}" for label, value in recent)),
        picture("github-trends", "Monthly contributions and change from the previous month. "
                + ". ".join(f"{month}, {total} ({change})" for month, total, change in monthly)),
        '<a name="profile-totals"></a>',
        picture("github-contributions", f"Profile totals. {s['lifetime']:,} contributions since {s['since']}. "
                f"Current streak of {duration(s['current'])}. Longest streak of {duration(s['longest'])}."),
        '<a name="languages-by-code-volume"></a>',
        picture("github-languages", "Languages by code volume. " + scope + " "
                + ", ".join(f"{name} {value}" for name, value in shares)),
        f'<p align="center"><sub>{stamp}</sub></p>',
    ]
    block = "\n\n".join([START, *sections, END])
    path.write_text(text.split(START)[0] + block + text.split(END)[1], encoding="utf-8")


def main():
    snapshot = json.loads((ASSETS / "calendar.json").read_text(encoding="utf-8"))
    days = sorted((date.fromisoformat(day), count) for day, count in snapshot["days"].items())
    lang = json.loads((ASSETS / "languages.json").read_text(encoding="utf-8"))
    stats = profile_stats(days)
    stats.update({name: snapshot[name] for name in
                  ("followers", "issues", "reviews", "commits", "commit_repos", "prs", "private", "fetched_at", "ytd")})
    trend = activity_trends(days)
    variants("hero", hero, tablet=True)
    variants("intro", intro, tablet=True)
    variants("engineering-map", engineering_map)
    render_metrics(days, stats, lang, trend)


if __name__ == "__main__":
    main()
