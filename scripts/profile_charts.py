"""Responsive charts for the profile README."""
from datetime import timedelta


ICONS = {
    "calendar": "M5 5h14q2 0 2 2v12q0 2-2 2H5q-2 0-2-2V7q0-2 2-2Z M7 3v4 M17 3v4 M3 10h18 M8 14h2 M14 14h2 M8 17h2",
    "chart": "M3 3v18h18 M8 16v-5 M13 16V5 M18 16V8",
    "profile": "M16 7a4 4 0 1 1-8 0 4 4 0 1 1 8 0Z M4 21v-2c0-7 16-7 16 0v2",
    "code": "M7 6l-6 6 6 6 M17 6l6 6-6 6 M14 3l-4 18",
    "commit": "M2 12h5 M17 12h5 M17 12a5 5 0 1 1-10 0 5 5 0 1 1 10 0Z",
    "pull": "M6 8v8 M6 8a2.5 2.5 0 1 1 0-5 2.5 2.5 0 1 1 0 5 M6 21a2.5 2.5 0 1 1 0-5 2.5 2.5 0 1 1 0 5 M18 21a2.5 2.5 0 1 1 0-5 2.5 2.5 0 1 1 0 5 M18 16v-3q0-3-3-3H9L6 7",
    "issue": "M21 12a9 9 0 1 1-18 0 9 9 0 1 1 18 0Z M14 12a2 2 0 1 1-4 0 2 2 0 1 1 4 0Z",
    "review": "M3 4h18v14H9l-5 4v-4H3Z M8 11l3 3 5-6",
    "repo": "M4 18V5q0-2 2-2h14v18H6a2.5 2.5 0 0 1 0-5h14 M8 7h7",
    "external": "M9 3h6v5H9z M2 16h7v5H2z M15 16h7v5h-7z M12 8v4 M5.5 16v-4h13v4",
    "public": "M21 12a9 9 0 1 1-18 0 9 9 0 1 1 18 0Z M3 12h18 M12 3c-5 4-5 14 0 18 5-4 5-14 0-18Z",
    "private": "M5 10h14v11H5Z M8 10V7a4 4 0 1 1 8 0v3 M12 14v3",
    "work": "M3 7h18v13H3Z M8 7V4h8v3 M3 12h18 M12 11v3",
    "weekend": "M3 7h14v7a5 5 0 0 1-5 5H8a5 5 0 0 1-5-5Z M17 8h2a3 3 0 1 1 0 6h-2 M6 2v2 M10 2v2 M14 2v2",
    "source": "M3 6h7l2 3h9v11H3Z",
    "star": "M12 2l3 6.5 7 1-5 5 1 7-6-3.5-6 3.5 1-7-5-5 7-1Z",
    "fork": "M5 7a2 2 0 1 1 0-4 2 2 0 1 1 0 4 M19 7a2 2 0 1 1 0-4 2 2 0 1 1 0 4 M12 21a2 2 0 1 1 0-4 2 2 0 1 1 0 4 M5 7v2q0 3 3 3h8q3 0 3-3V7 M12 12v5",
    "eye": "M2 12q10-15 20 0-10 15-20 0Z M15 12a3 3 0 1 1-6 0 3 3 0 1 1 6 0Z",
}


def icon(card, name, x, y, size=22, color="green"):
    card.add(f'<path transform="translate({x:g} {y-size/2:g}) scale({size/24:g})" '
             f'd="{ICONS[name]}" stroke="{card.c[color]}" fill="none" stroke-width="1.8" '
             'stroke-linecap="round" stroke-linejoin="round"/>')


def mobile(card):
    return card.compact and not card.tablet


def header(card, mark, title, scope):
    """Use one header for all panels, with the scope on a separate line when narrow."""
    icon(card, mark, card.pad, 31)
    card.text(card.pad + 31, 37, title, 17 if card.compact else 19, weight=500)
    if card.compact:
        card.text(card.pad, 62, scope, 14, "muted")
        bottom = 80
    else:
        card.text(card.right, 36, scope, 14, "muted", "end")
        bottom = 60
    card.line(card.pad, bottom, card.right, bottom)
    return bottom


def details(card, top, rows, icons):
    """Pair related counts across columns, keeping the same order on phones."""
    columns = 1 if mobile(card) else 2
    gap = 28 if card.tablet else 56
    width = (card.inner + gap) / columns - gap
    pitch = 37 if card.compact else 39
    for index, ((label, value), mark) in enumerate(zip(rows, icons, strict=True)):
        row, col = divmod(index, columns)
        x = card.pad + col * (width + gap)
        y = top + 8 + row * pitch
        if row:
            card.line(x, y, x + width, y)
        center = y + pitch / 2
        icon(card, mark, x, center, 17, "muted")
        card.text(x + 25, center + 5, label, 14 if card.compact else 15)
        card.text(x + width, center + 5, value, 15 if card.compact else 16, anchor="end", weight=500)
    return top + 20 + ((len(rows) + columns - 1) // columns) * pitch


def highlights(card, top, metrics, accent=True):
    """Equal-width columns for a single time frame."""
    dated = bool(metrics[0][2])
    if dated and (mobile(card) or (card.tablet and any(len(note) > 22 for _, _, note in metrics))):
        for value, label, note in metrics:
            card.text(card.pad, top+28, label, 16, weight=500)
            card.text(card.pad, top+50, note, 14, "muted")
            card.text(card.right, top+29, value, 20, "green", "end", weight=500)
            top += 68
            card.line(card.pad, top, card.right, top)
        return top
    height = 104 if dated else 80
    step = card.width / len(metrics)
    for i, (value, label, note) in enumerate(metrics):
        x = (i+.5)*step
        if i:
            card.line(i*step, top+18, i*step, top+height-18)
        card.text(x, top+34, value, 21 if card.compact else 24,
                  "green" if accent else "ink", "middle", weight=500)
        card.text(x, top+58, label, 13 if mobile(card) else 15, "muted", "middle")
        if note:
            card.text(x, top+81, note, 13 if card.tablet else 14, "muted", "middle")
    card.line(card.pad, top+height, card.right, top+height)
    return top+height


def activity_colors(card):
    # Empty days need contrast against the same panel color as the toolkit.
    return [card.c["border"], *card.c["levels"][1:]]


def heatmap(card, days, top, columns):
    """Align each band to Sundays and leave room for day and month labels."""
    x0 = card.pad + (34 if card.compact else 40)
    step = (card.right - x0 + 2) / columns
    side = step - 2
    sunday = days[0][0] - timedelta(days=(days[0][0].weekday() + 1) % 7)
    colors = activity_colors(card)
    for day, count in days:
        col, row = divmod((day - sunday).days, 7)
        x, y = x0 + step * col, top + step * row
        if day.day == 1 and x+26 <= card.right:
            card.text(x, top-9, day.strftime("%b"), 13, "muted")
        level = sum(count >= threshold for threshold in (1, 3, 6, 10))
        fill = colors[level]
        card.add(f'<rect x="{x:.2f}" y="{y:.2f}" width="{side:.2f}" height="{side:.2f}" '
                 f'rx="2" fill="{fill}"><title>{day}: {count} contributions</title></rect>')
    for label, row in (("Mon", 1), ("Wed", 3), ("Fri", 5)):
        card.text(card.pad, top + row*step + side/2 + 4, label, 12 if card.compact else 13, "muted")
    return round(top + 7*step)


def calendar(card, days, stats, recent, rows):
    start, end = days[0][0], days[-1][0]
    period = f"{start:%d %b %Y} – {end:%d %b %Y}"
    heading = f"{stats['year']:,} contributions"
    top = header(card, "calendar", heading, f"{len(days)} days · {period}")
    top = highlights(card, top, [(value, label, "") for label, value in recent])
    if card.compact:
        split = 26*7 - (start.weekday()+1) % 7
        top = heatmap(card, days[:split], top+40, 27)
        top = heatmap(card, days[split:], top+34, 27)
    else:
        top = heatmap(card, days, top+43, 53)

    y = top+25
    card.text(card.pad, y, f"Peak · {stats['best']}", 13 if mobile(card) else 14, "muted")
    card.text(card.right-109, y, "Less", 13, "muted", "end")
    for i, fill in enumerate(activity_colors(card)):
        card.add(f'<rect x="{card.right-102+i*13}" y="{y-10}" width="11" height="11" rx="2" fill="{fill}"/>')
    card.text(card.right, y, "More", 13, "muted", "end")
    card.line(card.pad, y+18, card.right, y+18)
    top = highlights(card, y+18, [
        (stats["active"], "Active days", ""),
        (stats["rate"], "Consistency", ""),
        (stats["avg"], "Daily average", ""),
    ], accent=False)
    # Keep full labels in the report, abbreviating only where space is tight.
    short = {"External repositories contributed to": "External repositories"}
    if card.tablet:
        short.update({"Repositories with commits": "Repos with commits", "Pull request reviews": "PR reviews"})
    rows = [(short.get(label, label), value) for label, value in rows]
    marks = ("commit", "pull", "issue", "review", "repo", "external", "public", "private", "work", "weekend")
    return card.svg(f"{heading}, {period}", details(card, top, rows, marks), "panel")


def overview(card, metrics, rows):
    top = header(card, "profile", "Profile totals", "All-time activity")
    top = highlights(card, top, metrics)
    marks = ("commit", "pull", "repo", "source", "profile", "star", "fork", "eye")
    return card.svg("All-time contributions, streaks and repositories", details(card, top, rows, marks), "panel")


# GitHub language colors. Every segment also has a text label and a percentage.
LANG_COLORS = {
    "TypeScript": "#3178c6", "JavaScript": "#f1e05a", "CSS": "#663399",
    "Python": "#3572a5", "HTML": "#e34c26", "QML": "#44a51c",
    "Go": "#00add8", "C++": "#f34b7d", "Other": "#8b949e",
}


def languages(card, data):
    scope = f'{data["languages"]} languages · {data["repositories"]} repositories · {data["mib"]:.1f} MiB'
    top = header(card, "code", "Languages by code volume", scope)
    y = top + 22
    shares = data["shares"]
    total = sum(shares.values()) or 1
    x = card.pad
    card.add(f'<clipPath id="bar"><rect x="{x}" y="{y}" width="{card.inner}" height="14" rx="6"/></clipPath>')
    columns = 2 if mobile(card) else 3
    if card.compact and any(len(name) > 11 for name in shares):
        columns -= 1
    gap = 16 if mobile(card) else 22 if card.tablet else 46
    cell = (card.inner + gap)/columns
    for i, (name, percent) in enumerate(shares.items()):
        color = LANG_COLORS.get(name, ("#db61a2", "#d18616", "#8957e5", "#2da4aa")[i % 4])
        width = card.inner * percent / total
        card.add(f'<rect x="{x:.3f}" y="{y}" width="{width:.3f}" height="14" '
                 f'fill="{color}" clip-path="url(#bar)"/>')
        x += width
        row, col = divmod(i, columns)
        left = card.pad + col*cell
        baseline = y + 49 + row*37
        if row:
            card.line(left, baseline-23, left+cell-gap, baseline-23)
        card.add(f'<circle cx="{left+5:g}" cy="{baseline-5}" r="5" fill="{color}" '
                 f'stroke="{card.c["ink"]}" stroke-opacity=".2"/>')
        font = 14 if card.compact else 15
        card.text(left+18, baseline, name, font)
        card.text(left+cell-gap, baseline, f"{percent:.1f}%", font, anchor="end", weight=500)
    footer = y + 68 + ((len(shares)-1)//columns)*37
    card.line(card.pad, footer, card.right, footer)
    card.text(card.pad, footer+27, "Public repositories only. Forks are excluded.", 14, "muted")
    return card.svg(f"Languages by code volume, {scope}", footer+45, "panel")


def trends(card, data, monthly):
    end = data["through"]
    months = data["months"]
    peak = max(1, max(count for _, count in months))
    scope = f"{months[0][0]:%b %Y} – {end.day} {end:%b %Y}"
    top = header(card, "chart", "Monthly contributions", scope)
    if card.compact:
        # Put totals in their own column. Even the largest percentage needs room.
        total_x = card.right - 96
        bar_start, bar_end = card.pad + 78, total_x - 56
        for label, x, align in (("Month", card.pad, "start"), ("Total", total_x, "end"),
                                ("Change", card.right, "end")):
            card.text(x, top+26, label, 14, "muted", align, weight=500)
        top += 40
        for i, ((_, count), (name, total, change)) in enumerate(zip(months, monthly, strict=True)):
            y = top + i*36
            card.line(card.pad, y, card.right, y)
            card.text(card.pad, y+23, name, 14)
            card.text(total_x, y+23, total, 15, anchor="end", weight=500)
            color = "green" if change.startswith("+") else "muted"
            card.text(card.right, y+23, change, 14, color, "end")
            width = bar_end-bar_start
            card.add(f'<rect x="{bar_start}" y="{y+14}" width="{width}" height="8" rx="4" fill="{card.c["border"]}"/>')
            if count:
                opacity = ".55" if i == len(months)-1 else ".95"
                card.add(f'<rect x="{bar_start}" y="{y+14}" width="{width*count/peak:.2f}" height="8" '
                         f'rx="4" fill="{card.c["green"]}" fill-opacity="{opacity}"/>')
        bottom = top + len(months)*36 + 8
    else:
        # One shared baseline and one column per month, including the partial month.
        base = top + 164
        step = card.inner / len(months)
        for y in (base-120, base-60, base):
            card.line(card.pad, y, card.right, y)
        for i, ((month, count), (_, total, change)) in enumerate(zip(months, monthly, strict=True)):
            x = card.pad + (i+.5)*step
            h = 120 * count / peak
            if count:
                opacity = ".55" if i == len(months)-1 else ".95"
                card.add(f'<rect x="{x-15:g}" y="{base-h:.2f}" width="30" height="{h:.2f}" '
                         f'rx="4" fill="{card.c["green"]}" fill-opacity="{opacity}"/>')
            card.text(x, base-h-9, total, 14, anchor="middle", weight=500)
            card.text(x, base+23, month.strftime("%b"), 15, anchor="middle")
            color = "green" if change.startswith("+") else "muted"
            # Preserve the full percentages in the report, including zero-base cases.
            compact = {"No change": "0%", "From zero": "New"}.get(change, change.replace(".0%", "%"))
            card.text(x, base+44, compact, 12 if len(compact)>7 else 13, color, "middle")
        bottom = base+62
    card.line(card.pad, bottom, card.right, bottom)
    card.text(card.pad, bottom+27, "Last two full months" if mobile(card) else "Change between the last two full months", 14, "muted")
    card.text(card.right, bottom+27, f'{data["comparison"]}   {data["change"]}', 14, anchor="end", weight=500)
    return card.svg("Monthly totals and change from the previous month", bottom+45, "panel")
