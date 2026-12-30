"""Profile illustrations, drawn in the same coordinate system as the charts."""
import textwrap


def _platform(card, x, y, radius, depth, surface, edge, side):
    """Draw a rounded tile on a 2:1 isometric grid."""
    r, d = radius, depth
    # Both visible faces share the outline of the top surface.
    card.add(f"""<g transform="translate({x} {y})" stroke="{edge}" stroke-width="1.35" stroke-linejoin="round">
  <path fill="{side}" d="M{-r} 0v{d}q0 2 4 4L-6 {r/2+d-1}q6 3 12 0L{r-4} {d+4}q4-2 4-4V0Z"/>
  <path fill="{card.c['ink']}" stroke="none" opacity=".09" d="M0 0H{r}v{d}L0 {r/2+d}Z"/>
  <path fill="{surface}" d="M-6 {-r/2+1}q6-3 12 0L{r-4}-4q8 4 0 8L6 {r/2-1}q-6 3-12 0L{-r+4} 4q-8-4 0-8Z"/>
</g>""")


def _architecture(card, cx, cy, scale, mobile):
    c = card.c
    grid_radius = 110 if mobile else 245
    # Keep the grid behind the artwork, fading out before the name.
    card.add(f"""<defs>
  <pattern id="grid" width="48" height="24" patternUnits="userSpaceOnUse">
    <path d="M0 0L48 24M0 24L48 0" stroke="{c['border']}" stroke-width=".85"/>
    <circle cx="24" cy="12" r="1.4" fill="{c['muted']}"/>
  </pattern>
  <radialGradient id="fade"><stop stop-color="white"/><stop offset=".55" stop-color="white" stop-opacity=".7"/><stop offset="1" stop-color="white" stop-opacity="0"/></radialGradient>
  <mask id="mesh"><ellipse rx="{grid_radius}" ry="116" fill="url(#fade)"/></mask>
  <linearGradient id="chip" x2="1" y2="1">
    <stop stop-color="#2da44e"/><stop offset="1" stop-color="#116329"/>
  </linearGradient>
</defs>
<g transform="translate({cx} {cy}) scale({scale})" fill="none" stroke-linecap="round" stroke-linejoin="round">
  <rect x="-245" y="-116" width="490" height="232" fill="url(#grid)" mask="url(#mesh)" opacity=".65"/>""")

    # Circuit traces connect the terminal, application and version control.
    if mobile:
        traces = "M-48-16l-30-15 M48 10l29 14 M-28 31l-37 19 M29-32l34-17"
        nodes = [(-78, -31), (77, 24), (-65, 50), (63, -49)]
    else:
        traces = ("M-48 0l-42-21-44 22 M48 0l42 21 44-22 "
                  "M-18-24l-72-36-36 18 M18 24l72 36 36-18 "
                  "M-30 30l-48 24-54-27 M30-30l48-24 54 27")
        nodes = [(-126, -42), (126, 42), (-78, 54), (78, -54)]
    card.add(f'<path d="{traces}" stroke="{c["green"]}" opacity=".6" stroke-width="1.5"/>')
    for x, y in nodes:
        card.add(f'<circle cx="{x}" cy="{y}" r="3.5" stroke="{c["green"]}" '
                 f'stroke-width="1.6" fill="{c["bg"]}"/>')

    if not mobile:
        for x, y in ((-132, 8), (132, -14)):
            _platform(card, x, y, 34, 6, c["bg"], c["muted"], c["panel"])
        card.add(f"""<g stroke="{c['green']}" stroke-width="2.6" transform="translate(-132 8) scale(1 .72)">
  <path d="M-12-7l8 7-8 7 M0 7h12"/>
</g>
<g stroke="{c['green']}" stroke-width="2.3" transform="translate(132 -14) scale(1 .75)">
  <path d="M-7-6V6 M-7 5C-7-3 8 4 8-6"/>
  <circle cx="-7" cy="-9" r="3"/><circle cx="-7" cy="9" r="3"/><circle cx="8" cy="-9" r="3"/>
</g>""")

    for y in (19, -5):
        _platform(card, 0, y, 66, 10, c["bg"], c["green"], c["tint"])
        card.add(f'<path d="M-52 {y+13}l12 6m6 3 4 2" stroke="{c["green"]}" stroke-width="2.2"/>')
    _platform(card, 0, -29, 66, 10, "url(#chip)", c["green"], "#116329")
    card.add("""<path d="M-14-37l-12 8 12 8 M14-37l12 8-12 8 M6-41l-12 24" stroke="white" stroke-width="3.5"/>
</g>""")


def hero(card):
    mobile = card.compact and not card.tablet
    if mobile:
        h = 136
        cx, scale = {264: (207, .49), 324: (261, .58), 414: (321, .76)}[card.width]
        name, role, location = (24 if card.width == 264 else 27), 14, 14
        title_y, role_y, location_y = 48, 74, 104
    elif card.tablet:
        h, cx, scale = (154, 386, .67) if card.width == 524 else (164, 470, .82)
        name, role, location = 35, 16, 15
        title_y, role_y, location_y = 60, 91, 122
    else:
        h, cx, scale = 192, 598, 1
        name, role, location = 50, 21, 16
        title_y, role_y, location_y = 76, 114, 151

    _architecture(card, cx, h//2, scale, mobile)
    x = card.pad
    card.text(x, 36 if card.width == 264 else title_y, "CVS Charan", name, weight=500)
    if card.width == 264:
        card.text(x, 60, "Full-stack software", role)
        card.text(x, 80, "engineer", role)
        location_y = 111
    else:
        card.text(x, role_y, "Full-stack software engineer", role)
    card.add(f"""<g transform="translate({x} {location_y-14})" fill="none" stroke="{card.c['green']}" stroke-width="1.6">
  <path d="M15 7c0 5-6.5 10-6.5 10S2 12 2 7a6.5 6.5 0 1 1 13 0Z"/>
  <circle cx="8.5" cy="7" r="2.3"/>
</g>""")
    card.text(x + 24, location_y, "India", location, "muted")
    return card.svg("CVS Charan, full-stack software engineer in India", h, "panel")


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
        row, baseline_offset, tx = (137 if card.width == 264 else 117), 29, card.pad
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
        if card.width == 264:
            lines = textwrap.wrap(" ".join(lines), width=28)
        elif not card.compact:
            lines = (" ".join(lines[:2]), lines[2])
        y = baseline + 26 if mobile else baseline
        for line in lines:
            card.text(tx, y, line, 15 if card.compact else 16)
            y += 20 if mobile else 22 if card.tablet else 24
    return card.svg("What I build and my current focus", 2 * row)


def engineering_map(card):
    items = [
        ("Interfaces", "React · TypeScript", "M3 4h18v16H3z M3 9h18 M8 9v11"),
        ("Backend systems", "Python · PostgreSQL", "M3 4h18v6H3z M3 14h18v6H3z M6 7h1 M6 17h1"),
        ("AI tooling", "MCP · OpenTelemetry",
         "M5 9a3 3 0 1 0 0 -6 3 3 0 1 0 0 6 M19 15a3 3 0 1 0 0 -6 3 3 0 1 0 0 6 "
         "M5 21a3 3 0 1 0 0 -6 3 3 0 1 0 0 6 M8 7l8 4 M8 17l8 -4"),
    ]
    vertical = card.width < 500
    step = (card.inner + 24) / 3
    for i, (title, detail, icon) in enumerate(items):
        if vertical:
            x, y = card.pad + 20, 38 + i * 66
            if i:
                card.line(x, y-46, x, y-20)
            tx, ty, align = x+36, y-3, "start"
        else:
            x, y = card.pad - 12 + (i+.5)*step, 39
            if i:
                card.line(x-step+28, y, x-28, y)
            tx, ty, align = x, 86, "middle"
        card.add(f'<circle cx="{x}" cy="{y}" r="20" fill="{card.c["tint"]}"/>')
        card.add(f'<path transform="translate({x-12} {y-12})" d="{icon}" fill="none" '
                 f'stroke="{card.c["green"]}" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/>')
        card.text(tx, ty, title, 17, anchor=align, weight=500)
        card.text(tx, ty+23, detail, 15, "muted", align)
    return card.svg("Interfaces, backend systems and AI tooling", 208 if vertical else 134)
