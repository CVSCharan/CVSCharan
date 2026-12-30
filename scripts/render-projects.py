#!/usr/bin/env python3
"""Rebuild profile buttons and project cards for desktop, tablet and mobile."""
from base64 import b64encode
from functools import lru_cache
from html import escape
from profile_theme import ASSETS, FONT, ROOT, THEMES

# Keep descriptions and tool names independent of the layout.
PROJECTS = [
    ("URL Shortener", "py-url-shortener-monolith",
     "Creates QR codes and short links with optional passwords and expiry dates.",
     "Python · FastAPI · HTMX · PostgreSQL"),
    ("AI Trader", "ai-trading-monolith",
     "Tests options strategies with simulated trades on Indian markets.",
     "TypeScript · React · Elysia · PostgreSQL"),
    ("Lead Forge Web", "lead-forge-web",
     "Helps teams review leads, share notes and track which prospects convert.",
     "Next.js · TypeScript · Prisma · Supabase"),
    ("Lead Forge Engine", "lead-forge-engine",
     "Finds creators on YouTube, audits their websites and scores sales leads.",
     "Python · YouTube API · HTTPX · Supabase"),
    ("SignalScout", "signal-scout",
     "Turns web articles, search results and YouTube transcripts into research briefs.",
     "Python · Google ADK · Gemini · Trafilatura"),
    ("DevPulse", "devpulse",
     "Turns Git commits and GitHub releases into short updates for developers.",
     "Python · Google ADK · Gemini · GitHub API"),
    ("SpecForge", "specforge",
     "Reviews specs and code changes for security, speed and usability issues.",
     "TypeScript · Vitest · Google ADK · Gemini"),
    ("StreamForge", "ott-monolith",
     "Adjusts video quality to network speed and saves a watchlist for each profile.",
     "Next.js · hls.js · PostgreSQL · Redis"),
    ("Swamy’s Hot Foods", "swamyshotfoods-pwa",
     "Lets staff update the menu, opening hours and shop notices in real time.",
     "React · TypeScript · Vite · Tailwind CSS"),
    ("Portfolio V5", "portfolio-v5",
     "Lets visitors explore my projects and ask a chatbot about my work experience.",
     "Next.js · Prisma · PostgreSQL · Gemini"),
]


# CvsthraLogo from CVSCharan/cvsthra-gateway, web/src/components/OrpLogo.tsx.
# Center the original 32px artwork in the same 24px slot as the other marks.
def cvsthra_logo(pad):
    return f"""<g class="cvsthra" transform="translate({pad-4} 17)">
      <style>
        .cvsthra {{color:{THEMES['light']['ink']}}}
        @media (prefers-color-scheme:dark) {{.cvsthra {{color:{THEMES['dark']['ink']}}}}}
      </style>
      <path d="M23.5 9.25H13.75C9.74594 9.25 6.5 12.2721 6.5 16C6.5 19.7279 9.74594 22.75 13.75 22.75H23.5" stroke="currentColor" stroke-width="3.2"/>
      <path d="M14.5 16H17.25" stroke="currentColor" stroke-width="2.5" stroke-opacity="0.45"/>
      <circle cx="22.75" cy="16" r="3.1" fill="#6366F1"/>
    </g>"""


@lru_cache(maxsize=None)
def logo_uri(filename, folder="project-logos"):
    # Embedding keeps each logo's gradients, text and theme styles isolated.
    source = ASSETS / folder / filename
    mime = {".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg"}[source.suffix]
    return f"data:{mime};base64," + b64encode(source.read_bytes()).decode("ascii")


def project_logo(filename):
    uri = logo_uri(filename)

    def render(pad):
        return (f'<image x="{pad-2}" y="19" width="28" height="28" '
                f'href="{uri}"/>')

    return render



FEATURED = [
    ("CVSTHRA Gateway", "cvsthra-gateway", "Python · FastAPI · React · SQLite · MCP",
     "CVSTHRA routes requests from coding "
     "tools to AI models across providers. "
     "It tracks costs locally, enforces monthly "
     "budgets and detects repeated tool calls.",
     cvsthra_logo),
    ("OpsCopilot", "opscopilot", "Python · Google ADK · Gemini · SQLite · MCP",
     "OpsCopilot answers incident questions "
     "using your team’s runbooks. "
     "It drafts tickets for human review and "
     "records approvals in an audit log.",
     project_logo("opscopilot.svg")),
    ("Activity Tracker", "activity-tracker-desktop-cpp", "C++17 · Qt 6 · QML · Qt Quick · CMake",
     "Activity Tracker lets you prioritize tasks "
     "and move them across a Kanban board. "
     "It totals the time you plan for each day "
     "and saves your tasks locally in JSON.",
     project_logo("activity-tracker.svg")),
]


def project_style():
    light, dark = THEMES["light"], THEMES["dark"]

    return f"""  <style>
    rect {{fill:{light['panel']};stroke:{light['border']}}} text {{fill:{light['ink']}}}
    .chip {{fill:{light['bg']};stroke-opacity:.72}} .tech {{fill:{light['muted']}}}
    @media (prefers-color-scheme:dark) {{
      rect {{fill:{dark['panel']};stroke:{dark['border']}}} text {{fill:{dark['ink']}}}
      .chip {{fill:{dark['bg']};stroke-opacity:.72}} .tech {{fill:{dark['muted']}}}
    }}
  </style>
"""


# Each mark is paired with the measured label width at 14 px in the profile
# font stack, including Arial fallback. Rendering stays independent of host fonts.
TECH_ICONS = {
    "Python": ("python.svg", 46),
    "FastAPI": ("fastapi.svg", 50),
    "React": ("react.svg", 37),
    "SQLite": ("sqlite.svg", 44),
    "MCP": ("mcp-24.svg", 32),
    "Google ADK": ("adk.svg", 79),
    "Gemini": ("gemini.svg", 45),
    "C++17": ("cplusplus.svg", 43),
    "Qt 6": ("qt.svg", 29),
    "QML": ("qml32.png", 32),
    "Qt Quick": ("qt.svg", 57),
    "CMake": ("cmake.svg", 45),
    "HTMX": ("htmx.svg", 42),
    "PostgreSQL": ("postgresql.svg", 78),
    "TypeScript": ("typescript.svg", 70),
    "Elysia": ("elysia.svg", 38),
    "Next.js": ("nextjs.svg", 45),
    "Prisma": ("prisma.svg", 45),
    "Supabase": ("supabase-icon.svg", 64),
    "YouTube API": ("youtube-icon.svg", 82),
    "HTTPX": ("httpx.jpg", 46),
    "Trafilatura": ("trafilatura.png", 66),
    "GitHub API": ("github.svg", 71),
    "Vitest": ("vitest.svg", 38),
    "hls.js": ("hls.svg", 34),
    "Redis": ("redis.svg", 36),
    "Vite": ("vitejs.svg", 26),
    "Tailwind CSS": ("tailwindcss.svg", 84),
}


def tech_mark(name, size):
    uri = logo_uri(TECH_ICONS[name][0], "tech-icons")
    if name == "Trafilatura":
        # Show the bird from the original lockup, since the name is already printed.
        bird = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 210 199">'
                f'<image width="775" height="199" href="{uri}"/></svg>')
        uri = "data:image/svg+xml;base64," + b64encode(bird.encode()).decode("ascii")
    if name == "Google ADK":
        # Allow for the transparent margins around the ADK artwork.
        return f'<image x="-2" y="-2" width="{size+4}" height="{size+4}" href="{uri}"/>'
    return f'<image width="{size}" height="{size}" href="{uri}"/>'


SIZES = (("-mobile", "(max-width: 460px)"), ("-tablet", "(max-width: 960px)"), ("", None))

# GitHub reserves 82 px around the README on phones, then adds the profile
# sidebar at 768 px. Pick artwork for the available column, including that reset.
# Suffix, picture media, canvas width, content inset.
CARD_LAYOUTS = (
    ("-small", "(max-width: 365px)", 264, 14),
    ("-mobile", "(max-width: 451px)", 324, 16),
    ("-compact", "(max-width: 550px), (min-width: 768px) and (max-width: 840px)", 414, 20),
    ("-tablet", "(max-width: 668px), (min-width: 768px) and (max-width: 954px)", 524, 22),
    ("-wide", "(max-width: 1144px)", 640, 24),
    ("", None, 800, 28),
)


def tech_labels(stack, width, pad, top):
    """Fit the stack into one line, or two balanced rows on small screens."""
    names = stack.split(" · ")
    font, size, height = (13, 15, 28) if width < 400 else (14, 16, 30)
    inset = 6 if width <= 524 else 9
    if width < 300:
        inset, size = 5, 14
    gap = 6 if width < 400 else 8
    available = width - 2*pad
    parts = []
    featured = len(names) == 5
    # Measure each column against the longest label in the same section.
    # Aligned columns keep short labels such as Qt 6 from shifting the next tag.
    stacks = [r[2] for r in FEATURED] if featured else [r[3] for r in PROJECTS]
    columns = list(zip(*(s.split(" · ") for s in stacks), strict=True))
    cells = [2*inset + size + 5 + round(max(TECH_ICONS[n][1] for n in col)*font/14)
             for col in columns]
    if sum(cells) + gap*(len(names)-1) <= available:
        rows = [len(names)]
    elif featured:
        rows = [3, 2] if sum(cells[:3])+2*gap <= available else [2, 3]
    else:
        rows = [2, 2]
        cells = [min(138, (available-gap)//2)]*4
    i = 0
    for row, count in enumerate(rows):
        left = pad
        y = top + row*(height+gap)
        for _ in range(count):
            name, cell = names[i], cells[i]
            if left + cell > width - pad:
                raise ValueError(f"{name} exceeds the {width}px card inset")
            parts.append(
                f'    <g transform="translate({left} {y})">\n'
                f'      <rect class="chip" x=".5" y=".5" width="{cell-1}" height="{height-1}" rx="7"/>\n'
                f'      <g transform="translate({inset} {(height-size)/2:g})">{tech_mark(name, size)}</g>\n'
                f'      <text class="tech" x="{inset+size+5}" y="{height//2+5}" font-size="{font}">{escape(name)}</text>\n'
                '    </g>'
            )
            i += 1
            left += cell + gap
    return "\n".join(parts), y + height


STATUS = {
    "CVSTHRA Gateway": "Local",
    "OpsCopilot": "v0.1.0",
    "Activity Tracker": "Prototype",
    "URL Shortener": "Live",
    "AI Trader": "Paper trading",
    "Lead Forge Web": "Demo",
    "Lead Forge Engine": "Live",
    "SignalScout": "v0.1.0",
    "DevPulse": "v0.1.0",
    "SpecForge": "v0.1.0",
    "StreamForge": "MVP",
    "Swamy’s Hot Foods": "Live",
    "Portfolio V5": "Live",
}


# Icon paths use a 16 px grid. Label widths are measured at the desktop font size.
STATUS_STYLES = {
    "Live": ("#116329", "#56d364", 25,
             '<circle cx="8" cy="8" r="6" fill="currentColor" fill-opacity=".16" stroke="none"/>'
             '<circle cx="8" cy="8" r="3.5" fill="currentColor" stroke="none"/>'),
    "Demo": ("#0550ae", "#79c0ff", 37,
             '<circle cx="8" cy="8" r="6.5"/><path d="M6.5 5.25 11 8l-4.5 2.75Z" fill="currentColor" stroke="none"/>'),
    "Paper trading": ("#0550ae", "#79c0ff", 82,
                      '<path d="M2 2v12h12M4.5 10l3-4 2.5 2.5L14 3"/>'),
    "MVP": ("#09675c", "#56d4bc", 29,
            '<path d="M8 1 14 4.5v7L8 15l-6-3.5v-7Z M2 4.5 8 8l6-3.5 M8 8v7"/>'),
    "Local": (THEMES["light"]["muted"], THEMES["dark"]["muted"], 32,
              '<path d="M1.5 2.5h13v9h-13Z M8 11.5V14 M5 14h6"/>'),
    "Prototype": ("#874d00", "#e3b341", 61,
                  '<path d="M5 1.5h6 M6.5 1.5v5l-4 6a1.3 1.3 0 0 0 1 2h9a1.3 1.3 0 0 0 1-2l-4-6v-5 M5 9h6"/>'),
    "Version": ("#6639ba", "#d2a8ff", 0,
                '<path d="M2 2h6l6.5 6.5-6 6L2 8Z"/><circle cx="5.3" cy="5.3" r=".8"/>'),
}


def status_badge(label, right, center, compact=False):
    """Align the badge with the repository mark."""
    status = STATUS.get(label)
    if not status:
        return ""
    version = status.startswith("v")
    light, dark, text_width, icon = STATUS_STYLES["Version" if version else status]
    if version:
        text_width = sum(4 if ch == "." else 8 for ch in status)
    font, height, pad = (12, 24, 6) if compact else (13, 26, 8)
    tx = pad + 16 + 4
    width = tx + round(text_width * font / 13) + pad
    return f"""    <g class="status" transform="translate({right-width} {center-height//2})">
      <style>
        .status {{color:{light}}}
        .status rect {{fill:currentColor;fill-opacity:.065;stroke:currentColor;stroke-opacity:.24}}
        .status text {{fill:currentColor}}
        @media (prefers-color-scheme:dark) {{.status {{color:{dark}}}}}
      </style>
      <rect x=".5" y=".5" width="{width-1}" height="{height-1}" rx="7"/>
      <g transform="translate({pad} {height//2-8})" fill="none" stroke="currentColor"
         stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round">{icon}</g>
      <text x="{tx}" y="{height//2+4.5:g}" font-size="{font}">{escape(status)}</text>
    </g>"""


def repository_mark(right, center, size):
    """The whole card opens the source repository."""
    uri = logo_uri("github.svg", "tech-icons")
    return (f'<image class="repo" x="{right-size}" y="{center-size//2}" '
            f'width="{size}" height="{size}" opacity=".65" href="{uri}"/>')


def summary_lines(text, width, featured):
    """Use the same line count within each section, with balanced word breaks."""
    if width >= 640:
        return text.replace(". ", ".\n").splitlines()
    lines = {264: 6, 324: 5, 414: 4, 524: 3}[width] if featured else (3 if width < 400 else 2)
    words = text.split()
    result = []
    while lines > 1:
        target = len(" ".join(words)) / lines
        split = min(range(1, len(words)-lines+2),
                    key=lambda i: abs(len(" ".join(words[:i])) - target))
        result.append(" ".join(words[:split]))
        words = words[split:]
        lines -= 1
    return result + [" ".join(words)]


def more_logo(slug, pad):
    extension = ".png" if slug in {"portfolio-v5", "swamyshotfoods-pwa"} else ".svg"
    uri = logo_uri(slug + extension)
    tile = ""
    size = 26
    if slug == "portfolio-v5":
        tile = (f'<rect style="fill:#fff;stroke:#d1d9e0" stroke-width="1" '
                f'x="{pad}" y="20" width="26" height="26" rx="6"/>')
        size = 24
    elif slug == "swamyshotfoods-pwa":
        size = 30
    return tile + f'<image x="{pad+13-size//2}" y="{33-size//2}" width="{size}" height="{size}" href="{uri}"/>'


def project_image(label, slug, tech, description, width, pad, mark=None):
    """A common header, paragraph and stack for both sections."""
    tiny = width < 300
    compact = width < 400
    featured = mark is not None
    title_size = 17 if compact else 20 if featured else 18
    cy = 28 if compact else 34 if featured else 32
    title_x = pad if tiny else pad + (34 if compact else 38)
    title_y = cy + (36 if tiny else 6 if compact else 7)
    icon = mark(pad) if featured else more_logo(slug, pad)
    first = title_y + (31 if compact else 32)
    lines = summary_lines(description, width, featured)
    step = 22 if compact else 23
    body = "\n".join(
        f'    <text x="{pad}" y="{first+i*step}" font-size="16">{escape(line)}</text>'
        for i, line in enumerate(lines)
    )
    tools, bottom = tech_labels(tech, width, pad, first + (len(lines)-1)*step + (16 if compact else 19))
    footer = slug in PROJECT_ACTIONS
    h = bottom + (16 if compact else 20)
    # Extend the panel past the viewport to clip the bottom corners. The
    # two links below draw the lower edge of the same card.
    panel_h = h+12 if footer else h-1
    repo = "" if footer else "  " + repository_mark(width-pad, cy, 18)
    status_right = width - pad - (0 if footer else 28)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{h}" viewBox="0 0 {width} {h}">
  <title>{escape(label)}</title>
  <desc>{escape(description)} {escape(tech)}</desc>
{project_style()}  <rect x=".5" y=".5" width="{width-1}" height="{panel_h}" rx="10"/>
  <g transform="translate(0 {cy-33})" fill="none" stroke-linecap="round">{icon}</g>
{repo}
  <g font-family="{FONT}">
    <text x="{title_x}" y="{title_y}" font-size="{title_size}" font-weight="500">{escape(label)}</text>
{status_badge(label, status_right, cy, compact=compact)}
{body}
{tools}
  </g>
</svg>
"""


# Keep each target a separate link. GitHub does not support interactive SVGs.
GLOBE = "M21.5 12a9.5 9.5 0 1 1-19 0 9.5 9.5 0 1 1 19 0Z M2.5 12h19 M12 2.5c-5 4-5 15 0 19 5-4 5-15 0-19Z"
PROFILE_LINKS = [
    ("portfolio", "https://charan-cvs.dev", "Portfolio", "Portfolio", GLOBE),
    ("linkedin", "https://www.linkedin.com/in/charan-cvs/", "LinkedIn", "LinkedIn", "linkedin.svg"),
    ("email", "mailto:charan.cvs@gmail.com", "Email", "Email", "mail-16.svg"),
    ("repositories", "https://github.com/CVSCharan?tab=repositories", "Repositories", "Repos", "repo-16.svg"),
]
# Match the native IDs on GitHub so jumps also work before its scripts load.
SECTIONS = [
    ("featured", "#user-content-featured-projects", "Featured projects", "Featured",
     "M12 2.5l3 6 6.6 1-4.8 4.7 1.2 6.6-6-3.1-6 3.1 1.2-6.6-4.8-4.7 6.6-1Z"),
    ("more", "#user-content-more-projects", "More projects", "More",
     "M3 3h7v7H3z M14 3h7v7h-7z M3 14h7v7H3z M14 14h7v7h-7z"),
    ("tools", "#user-content-tools-i-use", "Tools", "Tools",
     "M14.5 3.4a6 6 0 0 0-6.2 7.9l-5 5a2.9 2.9 0 0 0 4.1 4.1l5-5a6 6 0 0 0 8-7.2l-4 4-4.4-4.4 4-4Z"),
    ("activity", "#user-content-github-activity", "Activity", "Activity",
     "M2 12h5l3-9 4 18 3-9h5"),
]
PLAY = "M21.5 12a9.5 9.5 0 1 1-19 0 9.5 9.5 0 1 1 19 0Z M10 8l6 4-6 4Z"
# Keep each optional action next to its project, independent of list order.
PROJECT_ACTIONS = {
    "py-url-shortener-monolith": ("shortener", "https://url-shortener.charan-cvs.dev/",
        "Try URL Shortener", "Shorten a URL", "M10 7l2.5-2.5a5 5 0 0 1 7 7L17 14 M14 17l-2.5 2.5a5 5 0 0 1-7-7L7 10 M8.5 15.5l7-7"),
    "ai-trading-monolith": ("ai-trader", "https://ai-trader.charan-cvs.dev/",
        "AI Trader demo", "Trader demo", PLAY),
    "lead-forge-web": ("lead-forge", "https://lead-forge.charan-cvs.dev/login",
        "Lead Forge demo", "Try demo", PLAY),
    "lead-forge-engine": ("engine-docs", "https://github.com/CVSCharan/lead-forge-engine/blob/main/docs/context-retrieval.md",
        "Engine documentation", "Engine docs", "M12 6Q7 3 2 5v14q5-2 10 1 5-3 10-1V5q-5-2-10 1v14"),
    "swamyshotfoods-pwa": ("swamys", "https://swamyshotfoods-pwa.vercel.app/",
        "Staff sign-in", "Staff sign-in", "M7 10V7a5 5 0 0 1 10 0v3 M5 10h14a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1v-9a1 1 0 0 1 1-1Z M12 14v3"),
    "portfolio-v5": ("portfolio", "https://www.charan-cvs.dev/",
        "Visit portfolio", "Visit portfolio", GLOBE),
}


# Approximate label widths in em, used to center each icon and caption as a unit.
LABEL_EM = {
    "Featured": 4.1, "More projects": 6.3, "Tools": 2.35, "Activity": 3.25,
    "Portfolio": 3.85, "LinkedIn": 3.95, "Email": 2.45, "Repositories": 5.65, "Repos": 2.85,
    "Try URL Shortener": 8.45, "Shorten a URL": 6.65, "AI Trader demo": 7, "Trader demo": 5.85,
    "Lead Forge demo": 8, "Try demo": 4.3, "Engine documentation": 10.3, "Engine docs": 5.65,
    "Staff sign-in": 5.65, "Visit portfolio": 6.1, "Source code": 5.65,
    "Open app": 4.55, "Demo": 2.7, "Docs": 2.35, "Sign in": 3.1,
}


def shortcut_image(item, variant, index, count, *, card_action=False):
    _, target, label, short, icon = item
    external = not target.startswith("#")
    mobile = variant == "-mobile"
    if card_action:
        width = next(w for suffix, _, w, _ in CARD_LAYOUTS if suffix == variant)
        h, gap = 46, 0
        caption = short if width < 524 else label
        if width < 300:
            caption = {"Shorten a URL": "Open app", "Trader demo": "Demo",
                       "Try demo": "Demo", "Engine docs": "Docs", "Staff sign-in": "Sign in",
                       "Visit portfolio": "Portfolio"}.get(short, short)
    else:
        width, h, gap = {"-mobile": (360, 62, 6), "-tablet": (552, 46, 8), "": (804, 46, 12)}[variant]
        caption = short if mobile or (variant and external) or target == "#user-content-featured-projects" else label
    stacked = mobile and not card_action
    w = width // count
    font = 14 if variant and (not card_action or width < 400) else 15
    if card_action:
        center = w / 2
        x = .5 if index == 0 else -12
        right = w + 12 if index == 0 else w - .5
        background = (f'<rect x="{x:g}" y="-12" width="{right-x:g}" height="{h+11.5}" rx="10"/>'
                      f'\n  <line x1="0" x2="{w}" y1=".5" y2=".5"/>')
        if index:
            background += f'\n  <line x1=".5" x2=".5" y1="12" y2="{h-12}"/>'
    elif external:
        # Split the gutters between adjacent buttons to keep both outside edges flush.
        x = index * gap / count
        right = x + w - gap * (count-1) / count
        center = (x + right) / 2
        background = f'<rect x="{x+.5:g}" y=".5" width="{right-x-1:g}" height="{h-1}" rx="9"/>'
    else:
        # Clip the inner rounded ends to make a continuous bar of separate links.
        center = w / 2
        left = .5 if index == 0 else -10
        end = w - .5 if index == count - 1 else w + 10
        background = f'<rect x="{left:g}" y=".5" width="{end-left:g}" height="{h-1}" rx="9"/>'
        if index:
            background += f'\n  <rect x=".5" y="{h//4}" width="0.1" height="{h//2}"/>'
    ix = center if stacked else center - (LABEL_EM[caption]*font + 8) / 2
    iy = 19 if stacked else h/2
    tx, ty = (center, 48) if stacked else (ix + 17, h/2 + 5)
    if icon.endswith(".svg"):
        uri = logo_uri(icon, "tech-icons")
        symbol = f'<image x="{ix-9:g}" y="{iy-9:g}" width="18" height="18" href="{uri}"/>'
    else:
        symbol = f'<path transform="translate({ix:g} {iy:g}) scale(.83) translate(-12 -12)" d="{icon}"/>'
    light, dark = THEMES["light"], THEMES["dark"]
    extra = ""
    if card_action:
        ink = "green" if index else "ink"
        extra = f"""
    line {{stroke:{light['border']}}} text {{fill:{light[ink]};font-weight:500}}
    @media (prefers-color-scheme:dark) {{
      line {{stroke:{dark['border']}}} text {{fill:{dark[ink]}}}
    }}"""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <title>{escape(label)}</title>
  <style>
    rect {{fill:{light['panel']};stroke:{light['border']}}} text {{fill:{light['ink']}}}
    path {{stroke:{light['green']}}}
    @media (prefers-color-scheme:dark) {{
      rect {{fill:{dark['panel']};stroke:{dark['border']}}} text {{fill:{dark['ink']}}}
      path {{stroke:{dark['green']}}}
    }}{extra}
  </style>
  {background}
  <g fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
    {symbol}
  </g>
  <text x="{tx:g}" y="{ty:g}" text-anchor="{'middle' if stacked else 'start'}" font-family="{FONT}" font-size="{font}">{escape(caption)}</text>
</svg>
"""


def shortcut_row(items, prefix="navigation/", *, project=""):
    card_action = bool(project)
    links = []
    for index, item in enumerate(items):
        slug, target, label, _, _ = item
        path = ASSETS / f"{prefix}{slug}"
        path.parent.mkdir(exist_ok=True)
        base = f"./assets/{prefix}{slug}"
        sources = []
        sizes = [(s, m) for s, m, _, _ in CARD_LAYOUTS] if card_action else SIZES
        for suffix, media in sizes:
            svg = shortcut_image(item, suffix, index, len(items), card_action=card_action)
            path.with_name(f"{path.name}{suffix}.svg").write_text(svg, encoding="utf-8")
            if media:
                sources.append(f'<source media="{media}" srcset="{base}{suffix}.svg">')
        # Keep the header and source link in one anchor and one keyboard stop.
        content = project + "<br>" if card_action and index == 0 else ""
        links.append(f'<a href="{target}">{content}<picture>{"".join(sources)}'
                     f'<img width="{100/len(items):.3g}%" src="{base}.svg" alt="{escape(label)}"></picture></a>')
    # Whitespace between anchors would add extra width and wrap the final link.
    if card_action:
        return "".join(links)
    return '<p align="center">\n  ' + "".join(links) + '\n</p>'


def contact_panel(variant):
    """One email link with a full-width touch target on phones."""
    mobile = variant == "-mobile"
    w, h, pad = {"": (800, 88, 28), "-tablet": (550, 100, 22), "-mobile": (360, 146, 20)}[variant]
    cy = 46 if mobile else h // 2
    lines = ["Testing AI agents or tracing", "failures in an open-source project?"]
    question = " ".join(lines)
    if not variant:
        lines = [question]
    prompt = "\n".join(
        f'    <text x="{pad+38}" y="{cy+6+(2*i-len(lines)+1)*12}">{line}</text>'
        for i, line in enumerate(lines)
    )
    bw = w-2*pad if mobile else 132
    bx, by = w-pad-bw, h-pad-44 if mobile else cy-22
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <title>{question} Let’s talk.</title>
  <style>
    .panel {{fill:#effaf3;stroke:#abdab8}}
    text {{fill:{THEMES['light']['ink']}}}
    .chat {{stroke:{THEMES['light']['green']}}}
    .button {{fill:{THEMES['light']['green']}}}
    .label {{fill:#fff}}
    @media (prefers-color-scheme:dark) {{
      .panel {{fill:#0e211b;stroke:#28583c}}
      text {{fill:{THEMES['dark']['ink']}}}
      .chat {{stroke:{THEMES['dark']['green']}}}
      .button {{fill:{THEMES['dark']['green']}}}
      .label {{fill:{THEMES['dark']['bg']}}}
    }}
  </style>
  <rect class="panel" x=".5" y=".5" width="{w-1}" height="{h-1}" rx="10"/>
  <g font-family="{FONT}" font-size="16">
    <path class="chat" transform="translate({pad} {cy-12})" fill="none" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"
          d="M5 3h14a3 3 0 0 1 3 3v9a3 3 0 0 1-3 3h-8l-6 4v-4a3 3 0 0 1-3-3V6a3 3 0 0 1 3-3Z M7 9h10 M7 13h6"/>
{prompt}
    <g transform="translate({bx} {by})">
      <rect class="button" width="{bw}" height="44" rx="8"/>
      <path class="label" fill-rule="evenodd" transform="translate({bw//2-44} 13)"
            d="M2 2h14q2 0 2 2v10q0 2-2 2H2q-2 0-2-2V4q0-2 2-2Zm0 1.7 7 5.2 7-5.2Zm-.3 1.9v8.7h14.6V5.6L9 11Z"/>
      <text class="label" x="{bw//2-17}" y="27" font-size="15" font-weight="500">Let’s talk</text>
    </g>
  </g>
</svg>
"""


def project_card(name, slug, tech, description, mark=None):
    base = f"./assets/projects/{slug}"
    sources = []
    for suffix, media, width, pad in CARD_LAYOUTS:
        svg = project_image(name, slug, tech, description, width, pad, mark)
        (ASSETS / "projects" / f"{slug}{suffix}.svg").write_text(svg, encoding="utf-8")
        if media:
            sources.append(f'<source media="{media}" srcset="{base}{suffix}.svg">')
    alt = f"{name} · {tech}. {description} ({STATUS[name]})"
    url = f"https://github.com/CVSCharan/{slug}"
    # Top alignment removes GitHub's inline image baseline gap before the footer.
    align = ' align="top"' if slug in PROJECT_ACTIONS else ""
    image = (f'<picture>{"".join(sources)}<img width="100%"{align} src="{base}.svg" '
             f'alt="{escape(alt)}" title="View {escape(name)} on GitHub"></picture>')
    if slug in PROJECT_ACTIONS:
        source = ("source", url, "Source code", "Source code", "github.svg")
        link = "  " + shortcut_row([source, PROJECT_ACTIONS[slug]], project=image)
    else:
        link = f'  <a href="{url}">{image}</a>'
    return f"<p>\n{link}\n</p>"


def section_heading(label):
    """Keep native anchors and center the title with equal space on both sides."""
    accent = ('<picture><img align="absmiddle" width="36" height="16" '
              'src="./assets/navigation/section-accent.svg" alt=""></picture>')
    return f'<h3 align="center">{accent}{escape(label)}{accent}</h3>'


def main():
    for suffix, _ in SIZES:
        (ASSETS / f"contact{suffix}.svg").write_text(contact_panel(suffix), encoding="utf-8")

    (ASSETS / "projects").mkdir(exist_ok=True)
    featured = [project_card(*project) for project in FEATURED]
    more = [project_card(name, slug, stack, description) for name, slug, description, stack in PROJECTS]

    path = ROOT / "README.md"
    text = path.read_text(encoding="utf-8")
    start, end = "<!-- profile-links:start -->", "<!-- profile-links:end -->"
    before, region = text.split(start)
    _, after = region.split(end)
    text = before + start + "\n" + shortcut_row(PROFILE_LINKS, "link-") + "\n" + end + after

    start, end = "<!-- projects:start -->", "<!-- projects:end -->"
    before, region = text.split(start)
    _, after = region.split(end)
    block = "\n\n".join([start, shortcut_row(SECTIONS),
                          section_heading("Featured projects"), *featured,
                          section_heading("More projects"), *more, end])
    path.write_text(before + block + after, encoding="utf-8")


if __name__ == "__main__":
    main()
