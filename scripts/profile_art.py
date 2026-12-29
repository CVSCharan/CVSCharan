"""Profile illustrations, drawn in the same coordinate system as the charts."""


def hero(card):
    c = card.c
    small = card.compact
    w, h = card.width, 152 if small else 210
    cx, scale = (278, .47) if small else (633, 1)
    if card.tablet:
        cx, scale = 420, .68
    connector = -134 if small else -178
    card.add(f"""<defs>
  <pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse">
    <circle cx="8" cy="8" r="1" fill="{c['muted']}"/>
  </pattern>
  <linearGradient id="fade"><stop stop-color="white" stop-opacity="0"/><stop offset="1" stop-color="white"/></linearGradient>
  <mask id="mesh"><rect x="{w//2}" width="{w//2}" height="{h}" fill="url(#fade)"/></mask>
</defs>
<rect x="{w//2}" y="6" width="{w//2-6}" height="{h-12}" fill="url(#dots)" mask="url(#mesh)" opacity=".48"/>
<g transform="translate({cx} {h//2}) scale({scale})" fill="none" stroke-linejoin="round" stroke-linecap="round">
  <g stroke="{c['muted']}" opacity=".55" stroke-width="1.3">
    <path d="M-75 0h-32l-23 -23H{connector} M75 0h28l22 -22h16 M-52 53l-35 18h-44 M50 52l34 18h39 M0 -45v-36"/>
    <path d="M-54 -45l-39 -20h-28 M52 -44l37 -19h24" stroke-dasharray="3 5"/>
  </g>
  <g fill="{c['bg']}" stroke="{c['green']}" stroke-width="1.8">
    <circle cx="{connector}" cy="-23" r="4"/><circle cx="141" cy="-22" r="4"/>
    <circle cx="-131" cy="71" r="4"/><circle cx="123" cy="70" r="4"/><circle cy="-81" r="4"/>
  </g>""")
    # Three planes with exposed edges and a small code mark on the top plane.
    for offset, top in ((31, c["bg"]), (0, c["bg"]), (-31, c["tint"])):
        card.add(f"""  <g transform="translate(0 {offset})" stroke="{c['green']}" stroke-width="1.6">
    <path d="M-82 0v8L0 49l82 -41V0" fill="{c['tint']}"/>
    <path d="M0 -41L82 0 0 41 -82 0Z" fill="{top}"/>
    <path d="M0 41v8"/>
  </g>""")
    card.add(f"""  <path d="M-17 -39l-15 8 15 8 M17 -39l15 8 -15 8 M8 -44l-16 26" stroke="{c['green']}" stroke-width="4"/>
</g>""")
    x = card.pad
    card.text(x, 69 if small else 109, "CVS Charan", 32 if small else 58, weight=500)
    card.text(x, 99 if small else 148, "Software engineer · India", 14 if small else 21, "muted")
    return card.svg("CVS Charan, software engineer in India", h, "panel")


# Short lines fit the phone layout. Join them for wider displays and alt text.
INTRO = (
    ("What I build",
     ("I build developer tools and web apps", "with TypeScript and Python.",
      "For desktop apps, I use C++ and Qt."),
     "M8 6l-6 6 6 6 M16 6l6 6-6 6 M14 3l-4 18"),
    ("Current focus",
     ("I’m designing controls for AI coding tools", "so teams can choose models,",
      "set budgets and approve actions."),
     "M12 3a9 9 0 1 0 9 9 M12 7a5 5 0 1 0 5 5 M12 12l6-6 M18 6V3l3-2v3h3l-3 2Z"),
)


def intro(card):
    mobile = card.compact and not card.tablet
    if mobile:
        row, baseline_offset, tx = 126, 32, card.pad
    elif card.tablet:
        row, baseline_offset, tx = 96, 31, 186
    else:
        row, baseline_offset, tx = 80, 34, 210
    x = card.pad
    for i, (label, lines, icon) in enumerate(INTRO):
        top = i * row
        if i:
            card.line(x, top, card.right, top)
        baseline = top + baseline_offset
        card.add(f'<path transform="translate({x} {baseline-16}) scale(.88)" d="{icon}" '
                 f'fill="none" stroke="{card.c["green"]}" stroke-width="1.8" '
                 'stroke-linecap="round" stroke-linejoin="round"/>')
        card.text(x + 31, baseline, label, 16 if card.compact else 17, weight=500)
        if not card.compact:
            lines = (" ".join(lines[:2]), lines[2])
        y = baseline + 26 if mobile else baseline
        for line in lines:
            card.text(tx, y, line, 15 if card.compact else 16)
            y += 22 if card.compact else 24
    return card.svg("What I build and my current focus", 2 * row)


def engineering_map(card):
    items = [
        ("Interfaces", "React · TypeScript", "M3 4h18v16H3z M3 9h18 M8 9v11"),
        ("Backend systems", "Python · PostgreSQL", "M3 4h18v6H3z M3 14h18v6H3z M6 7h1 M6 17h1"),
        ("AI tooling", "MCP · OpenTelemetry",
         "M5 9a3 3 0 1 0 0 -6 3 3 0 1 0 0 6 M19 15a3 3 0 1 0 0 -6 3 3 0 1 0 0 6 "
         "M5 21a3 3 0 1 0 0 -6 3 3 0 1 0 0 6 M8 7l8 4 M8 17l8 -4"),
    ]
    for i, (title, detail, icon) in enumerate(items):
        if card.compact:
            x, y = 40, 42 + i * 72
            if i:
                card.line(x, y-52, x, y-20)
            tx, ty, align = 76, y-3, "start"
        else:
            x, y = 144 + i * 256, 39
            if i:
                card.line(x-228, y, x-28, y)
            tx, ty, align = x, 86, "middle"
        card.add(f'<circle cx="{x}" cy="{y}" r="20" fill="{card.c["tint"]}"/>')
        card.add(f'<path transform="translate({x-12} {y-12})" d="{icon}" fill="none" '
                 f'stroke="{card.c["green"]}" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/>')
        card.text(tx, ty, title, 17, anchor=align, weight=500)
        card.text(tx, ty+23, detail, 15, "muted", align)
    return card.svg("Interfaces, backend systems and AI tooling", 228 if card.compact else 134)
