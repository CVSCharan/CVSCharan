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


def calendar(card, days, stats):
    small = card.compact
    start, end = days[0][0], days[-1][0]
    period = f"{start:%d %b %Y} – {end:%d %b %Y}"
    heading = f"{stats['year']:,} contributions"
    card.text(card.pad, 38 if small else 43, heading, 21 if small else 24, weight=500)
    if small:
        card.text(card.pad, 62, period, 14, "muted")
        # A 365-day window always spans 53 Sunday-aligned columns.
        split = 26*7 - (start.weekday()+1) % 7
        heatmap(card, days[:split], 104, 27)
        heatmap(card, days[split:], 216, 27)
    else:
        card.text(card.right, 42, period, 15, "muted", "end")
        heatmap(card, days, 90, 53)

    y = 316 if small else 210
    card.text(card.pad, y, "Daily activity", 13, "muted")
    card.text(card.right-118, y, "Less", 13, "muted", "end")
    for index, fill in enumerate(card.c["levels"]):
        card.add(f'<rect x="{card.right-110 + index*14}" y="{y-10}" width="11" height="11" rx="2" fill="{fill}"/>')
    card.text(card.right, y, "More", 13, "muted", "end")
    card.line(card.pad, y+19, card.right, y+19)
    metrics = [(stats["active"], "Active days"), (stats["rate"], "Consistency"), (stats["avg"], "Daily average")]
    for i, (value, label) in enumerate(metrics):
        x = card.width * (i+.5)/3
        card.text(x, y+57, value, 24, "green", "middle", weight=500)
        card.text(x, y+80, label, 14 if small else 16, "muted", "middle")
    return card.svg(f"{heading}, {period}", y+104)


def overview(card, rows):
    """Three columns on desktop, label/value pairs on narrow screens."""
    small = card.compact
    for i, group in enumerate(rows):
        top = i * (128 if small else 100)
        if i:
            card.line(card.pad, top, card.right, top)
        for j, (label, value) in enumerate(group):
            if small:
                y = top + 36 + j*34
                card.text(card.pad, y, label, 16, "muted")
                card.text(card.right, y, value, 17, anchor="end", weight=500)
            else:
                x = card.width * (j+.5)/3
                card.text(x, top+44, value, 24, anchor="middle", weight=500)
                card.text(x, top+71, label, 16, "muted", "middle")
    return card.svg("Contribution history, yearly activity and repositories", len(rows)*(128 if small else 100))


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
    gap = 42
    cell = (card.inner + gap)/cols
    for i, (name, percent) in enumerate(shares.items()):
        color = LANG_COLORS.get(name, ("#db61a2", "#d18616", "#8957e5", "#2da4aa")[i % 4])
        # Rounded shares can add to 99.9 or 100.1. Normalize the stacked bar.
        width = card.inner * percent / total
        card.add(f'<rect x="{x:.3f}" y="{y}" width="{width:.3f}" height="16" '
                 f'fill="{color}" clip-path="url(#bar)"/>')
        x += width
        left = card.pad + (i % cols)*cell
        baseline = y + 54 + (i // cols)*34
        card.add(f'<circle cx="{left:g}" cy="{baseline-5}" r="5.5" fill="{color}" '
                 f'stroke="{card.c["ink"]}" stroke-opacity=".18"/>')
        card.text(left+17, baseline, name, 16)
        card.text(left+cell-gap, baseline, f"{percent:.1f}%", 15, "muted", "end", mono=True)
    return card.svg(f"{summary} across {scope}", baseline+28)
