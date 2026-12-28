"""Responsive charts for the profile README."""
from datetime import timedelta


def heatmap(card, days, top, columns):
    """Align each band to Sundays. Skip month names that would touch the edge."""
    small = card.compact
    x0 = card.pad + (34 if small else 40)
    step = (card.right - x0 + 2) / columns
    side = step - 2
    sunday = days[0][0] - timedelta(days=(days[0][0].weekday() + 1) % 7)
    for day, count in days:
        col, row = divmod((day - sunday).days, 7)
        x, y = x0 + step * col, top + step * row
        if day.day == 1 and x+27 <= card.right:
            card.text(x, top-9, day.strftime("%b"), 13, "muted")
        level = sum(count >= threshold for threshold in (1, 3, 6, 10))
        fill = card.c['levels'][level]
        card.add(f'<rect x="{x:.2f}" y="{y:.2f}" width="{side:.2f}" height="{side:.2f}" '
                 f'rx="2" fill="{fill}"><title>{day}: {count} contributions</title></rect>')
    for label, row in (("Mon", 1), ("Wed", 3), ("Fri", 5)):
        card.text(card.pad, top + row*step + side/2 + 4, label, 12 if small else 13, "muted")


def band(card, y, height):
    """Tint one continuous header or summary strip inside the outer border."""
    card.add(f'<rect x="1" y="{y}" width="{card.width-2}" height="{height}" fill="{card.c["panel"]}"/>')


def rule(card, y, left=None, right=None):
    x1 = card.pad if left is None else left
    x2 = card.right if right is None else right
    card.add(f'<path d="M{x1:g} {y+.5:g}H{x2:g}" stroke="{card.c["border"]}" stroke-opacity=".58"/>')


def detail_rows(card, top, rows):
    """Two balanced lists on desktop, a single reading order on phones."""
    per_column = len(rows) if card.compact else (len(rows)+1)//2
    gap = 52
    width = card.inner if card.compact else (card.inner-gap)/2
    pitch = 40 if card.compact else 42
    for index, (label, value) in enumerate(rows):
        column, row = divmod(index, per_column)
        left = card.pad + column*(width+gap)
        y = top + 10 + row*pitch
        if row:
            rule(card, y, left, left+width)
        card.text(left, y+pitch//2+5, label, 15 if card.compact else 16, "muted")
        card.text(left+width, y+pitch//2+5, value, 16, anchor="end", weight=500)
    return top + 22 + per_column*pitch


def highlights(card, top, metrics):
    """Three key figures with optional time ranges."""
    dated = bool(metrics[0][2])
    height = 110 if dated else 86
    if not dated:
        band(card, top, height)
    step = card.width / len(metrics)
    for i, (value, label, note) in enumerate(metrics):
        x = (i+.5)*step
        if i:
            card.line(i*step, top+20, i*step, top+height-20)
        card.text(x, top+36, value, 23 if card.compact else 25, "green", "middle", weight=500)
        card.text(x, top+61, label, 14 if card.compact else 16, anchor="middle")
        if note:
            card.text(x, top+85, note, 14, "muted", "middle")
    return top+height


def calendar(card, days, stats, recent, rows):
    small = card.compact
    start, end = days[0][0], days[-1][0]
    period = f"{len(days)} days · {start:%d %b %Y} – {end:%d %b %Y}"
    heading = f"{stats['year']:,} contributions"
    highlights(card, 0, [(value, label, "") for label, value in recent])
    card.add('<g transform="translate(0 86)">')
    card.text(card.pad, 38 if small else 43, heading, 21 if small else 24, weight=500)
    if small:
        card.text(card.pad, 62, period, 14, "muted")
        # A 365-day window always spans 53 Sunday-aligned columns.
        split = 26*7 - (start.weekday()+1) % 7
        heatmap(card, days[:split], 104, 27)
        heatmap(card, days[split:], 262 if card.tablet else 216, 27)
    else:
        card.text(card.right, 42, period, 15, "muted", "end")
        heatmap(card, days, 90, 53)

    y = 404 if card.tablet else 316 if small else 210
    card.text(card.pad, y, f"Peak · {stats['best']}", 13 if small else 14, "muted")
    card.text(card.right-118, y, "Less", 13, "muted", "end")
    for index, fill in enumerate(card.c["levels"]):
        card.add(f'<rect x="{card.right-110 + index*14}" y="{y-10}" width="11" height="11" rx="2" fill="{fill}"/>')
    card.text(card.right, y, "More", 13, "muted", "end")
    top = highlights(card, y+20, [
        (stats["active"], "Active days", ""),
        (stats["rate"], "Consistency", ""),
        (stats["avg"], "Daily average", ""),
    ])
    height = detail_rows(card, top, rows)
    card.add('</g>')
    return card.svg(f"{heading}, {period}", height+86)


def overview(card, metrics, rows):
    if card.compact:
        # Give each date range its own line on narrow screens.
        for i, (value, label, note) in enumerate(metrics):
            y = 12 + i*68
            if i:
                rule(card, y)
            card.text(card.pad, y+28, label, 16)
            card.text(card.pad, y+50, note, 14, "muted")
            card.text(card.right, y+30, value, 20, "green", "end", weight=500)
        top = y+80
    else:
        top = highlights(card, 8, metrics) + 8
    band(card, top, 40)
    card.text(card.pad, top+26, "Account", 14, "muted", weight=500)
    card.text(card.right, top+26, "Total", 14, "muted", "end", weight=500)
    return card.svg("All-time contributions, streaks and repositories", detail_rows(card, top+40, rows))


# GitHub language colors. Every segment also has a text label and a percentage.
LANG_COLORS = {
    "TypeScript": "#3178c6", "JavaScript": "#f1e05a", "CSS": "#663399",
    "Python": "#3572a5", "HTML": "#e34c26", "QML": "#44a51c",
    "Go": "#00add8", "C++": "#f34b7d", "Other": "#8b949e",
}


def languages(card, data):
    small = card.compact
    summary = f'{data["languages"]} languages'
    scope = f'{data["repositories"]} repositories · {data["mib"]:.1f} MiB'
    card.text(card.pad, 38 if small else 43, summary, 21 if small else 24, weight=500)
    if small:
        card.text(card.pad, 62, scope, 14, "muted")
    else:
        card.text(card.right, 42, scope, 15, "muted", "end")

    y = 84 if small else 70
    shares = data["shares"]
    total = sum(shares.values())
    x = card.pad
    card.add(f'<clipPath id="bar"><rect x="{x}" y="{y}" width="{card.inner}" height="16" rx="6"/></clipPath>')
    cols = 1 if small else 3
    gap = 46
    cell = (card.inner + gap)/cols
    for i, (name, percent) in enumerate(shares.items()):
        color = LANG_COLORS.get(name, ("#db61a2", "#d18616", "#8957e5", "#2da4aa")[i % 4])
        # Rounded shares can add to 99.9 or 100.1. Normalize the stacked bar.
        width = card.inner * percent / total
        card.add(f'<rect x="{x:.3f}" y="{y}" width="{width:.3f}" height="16" '
                 f'fill="{color}" clip-path="url(#bar)"/>')
        x += width
        left = card.pad + 6 + (i % cols)*cell
        baseline = y + 57 + (i // cols)*42
        if i >= cols:
            rule(card, baseline-26, left-6, left+cell-gap-6)
        card.add(f'<circle cx="{left:g}" cy="{baseline-5}" r="5.5" fill="{color}" '
                 f'stroke="{card.c["ink"]}" stroke-opacity=".18"/>')
        card.text(left+17, baseline, name, 16)
        card.text(left+cell-gap-6, baseline, f"{percent:.1f}%", 16, anchor="end", weight=500)
    return card.svg(f"{summary} across {scope}", baseline+28)


def trends(card, data, monthly):
    """Show magnitude, exact totals and monthly changes on the same baseline."""
    small = card.compact
    end = data["through"]
    months = data["months"]
    peak = max(1, max(count for _, count in months))
    total_x = card.right-106 if small else 595
    bar_start = 108 if small else 166
    bar_end = total_x - (58 if small else 90)
    card.text(card.pad, 38 if small else 43, "Monthly contributions", 21 if small else 24, weight=500)
    period = f"{months[0][0]:%b %Y} – {end:%b %Y}" if small else f"{months[0][0]:%b %Y} – {end.day} {end:%b %Y}"
    card.text(card.pad, 62 if small else 70, period, 14, "muted")
    card.text(card.right, 62 if small else 43, f'{data["comparison"]}  {data["change"]}',
              14 if small else 16, anchor="end", weight=500)
    top = 82 if small else 92
    band(card, top, 40)
    for label, x, align in (("Month", card.pad, "start"), ("Total", total_x, "end"),
                            ("Change", card.right, "end")):
        card.text(x, top+26, label, 14, "muted", align, weight=500)

    pitch = 40 if small else 42
    for i, ((_, count), (name, total, change)) in enumerate(zip(months, monthly)):
        y = top + 40 + i*pitch
        if i:
            rule(card, y)
        baseline = y + pitch//2 + 5
        card.text(card.pad, baseline, name, 15 if small else 16)
        card.text(total_x, baseline, total, 16, anchor="end", weight=500)
        color = "green" if change.startswith("+") else "muted"
        card.text(card.right, baseline, change, 14 if small else 15, color, "end")
        width = bar_end-bar_start
        card.add(f'<rect x="{bar_start}" y="{baseline-9}" width="{width}" height="8" '
                 f'rx="4" fill="{card.c["border"]}" fill-opacity=".54"/>')
        if count:
            opacity = ".5" if i == len(months)-1 else ".9"
            card.add(f'<rect x="{bar_start}" y="{baseline-9}" width="{width*count/peak:.2f}" height="8" '
                     f'rx="4" fill="{card.c["green"]}" fill-opacity="{opacity}"/>')
    return card.svg("Monthly totals and change from the previous month", top+52+len(months)*pitch)
