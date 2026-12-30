#!/usr/bin/env python3
"""Rebuild profile buttons and project cards for desktop, tablet and mobile."""
from base64 import b64encode
from functools import lru_cache
from html import escape
from textwrap import wrap
from profile_theme import ASSETS, FONT, ROOT, THEMES

# Each pair of phone lines forms one desktop line.
PROJECTS = [
    ("URL Shortener", "py-url-shortener-monolith",
     ("Creates QR codes", "and short links with",
      "optional passwords", "and expiry dates."),
     ("Python · FastAPI", "HTMX · PostgreSQL")),
    ("AI Trader", "ai-trading-monolith",
     ("Tests options", "strategies with",
      "simulated trades", "on Indian markets."),
     ("TypeScript · React", "Elysia · PostgreSQL")),
    ("Lead Forge Web", "lead-forge-web",
     ("Helps teams review", "leads, share notes",
      "and track which", "prospects convert."),
     ("Next.js · TypeScript", "Prisma · Supabase")),
    ("Lead Forge Engine", "lead-forge-engine",
     ("Finds creators on", "YouTube, audits",
      "their websites and", "scores sales leads."),
     ("Python · YouTube API", "HTTPX · Supabase")),
    ("SignalScout", "signal-scout",
     ("Turns web articles,", "search results and",
      "YouTube transcripts", "into research briefs."),
     ("Python · Google ADK", "Gemini · Trafilatura")),
    ("DevPulse", "devpulse",
     ("Turns Git commits", "and GitHub releases",
      "into short updates", "for developers."),
     ("Python · Google ADK", "Gemini · GitHub API")),
    ("SpecForge", "specforge",
     ("Reviews specs and", "code changes for",
      "security, speed and", "usability issues."),
     ("TypeScript · Vitest", "Google ADK · Gemini")),
    ("StreamForge", "ott-monolith",
     ("Adjusts video quality", "to network speed",
      "and saves a watchlist", "for each profile."),
     ("Next.js · hls.js", "PostgreSQL · Redis")),
    ("Swamy’s Hot Foods", "swamyshotfoods-pwa",
     ("Lets staff update", "the menu, opening",
      "hours and shop", "notices in real time."),
     ("React · TypeScript", "Vite · Tailwind CSS")),
    ("Portfolio V5", "portfolio-v5",
     ("Lets visitors explore", "my projects and ask",
      "a chatbot about my", "work experience."),
     ("Next.js · Prisma", "PostgreSQL · Gemini")),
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


# Keep deliberate phone line breaks, with one sentence per line on desktop.
FEATURED = [
    ("CVSTHRA Gateway", "cvsthra-gateway", "Python · FastAPI · React · SQLite · MCP",
     "CVSTHRA routes requests from coding\n"
     "tools to AI models across providers.\n"
     "It tracks costs locally, enforces monthly\n"
     "budgets and detects repeated tool calls.",
     cvsthra_logo),
    ("OpsCopilot", "opscopilot", "Python · Google ADK · Gemini · SQLite · MCP",
     "OpsCopilot answers incident questions\n"
     "using your team’s runbooks.\n"
     "It drafts tickets for human review and\n"
     "records approvals in an audit log.",
     project_logo("opscopilot.svg")),
    ("Activity Tracker", "activity-tracker-desktop-cpp", "C++17 · Qt 6 · QML · Qt Quick · CMake",
     "Activity Tracker lets you prioritize tasks\n"
     "and move them across a Kanban board.\n"
     "It totals the time you plan for each day\n"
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


def tech_labels(stack, x, y, columns, *, compact=False, narrow=False, cell=None):
    """Size tags to their contents and align labels in the same column."""
    names = stack.split(" · ")
    font, size, height = (13, 15, 26) if compact else (14, 17, 30)
    inset = 6 if narrow else 9
    gap = 6 if narrow else 8
    left = x
    parts = []
    for i, name in enumerate(names):
        row, col = divmod(i, columns)
        if col == 0:
            left = x
        width = cell or 2*inset + size + 5 + round(TECH_ICONS[name][1]*font/14)
        top = y + row*(height+6)
        parts.append(
            f'    <g transform="translate({left} {top})">\n'
            f'      <rect class="chip" x=".5" y=".5" width="{width-1}" height="{height-1}" rx="7"/>\n'
            f'      <g transform="translate({inset} {(height-size)/2:g})">{tech_mark(name, size)}</g>\n'
            f'      <text class="tech" x="{inset+size+5}" y="{height//2+5}" font-size="{font}">{escape(name)}</text>\n'
            '    </g>'
        )
        left += width + gap
    return "\n".join(parts), top + height


# GitHub adds the profile sidebar at desktop widths. Use the same compact
# layout for small laptops and tablets, with the phone variant first.
SIZES = (("-mobile", "(max-width: 460px)"), ("-tablet", "(max-width: 960px)"), ("", None))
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


def status_badge(label, right, center, compact=False, mobile=False):
    """Align the badge with the repository mark."""
    status = STATUS.get(label)
    if not status:
        return ""
    version = status.startswith("v")
    light, dark, text_width, icon = STATUS_STYLES["Version" if version else status]
    if version:
        text_width = sum(4 if ch == "." else 8 for ch in status)
    if mobile and status == "Paper trading":
        status, text_width = "Paper", 35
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


def balanced_lines(text):
    """Fit short card summaries in three lines without breaking words."""
    for width in range(len(text)//3, len(text)+1):
        lines = wrap(text, width, break_long_words=False, break_on_hyphens=False)
        if len(lines) <= 3:
            return lines


def featured_image(label, tech, description, mark, variant):
    small = variant == "-mobile"
    w, pad, step = (360, 20, 22) if small else (800, 28, 24)
    lines = description.splitlines() if small else description.replace("\n", " ").replace(". ", ".\n").splitlines()
    if variant == "-tablet":
        w, pad, step = 550, 22, 22
        lines = balanced_lines(description.replace("\n", " "))
    tools, bottom = tech_labels(tech, pad, 58, 3 if small else 5, compact=bool(variant))
    y = bottom + (28 if small else 30)
    height = y + (len(lines)-1)*step + 23
    body = "\n".join(
        f'    <text x="{pad}" y="{y+i*step}" font-size="16">{escape(line)}</text>'
        for i, line in enumerate(lines)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{height}" viewBox="0 0 {w} {height}">
  <title>{escape(label)}</title>
  <desc>{escape(description)} {escape(tech)}</desc>
{project_style()}  <rect x=".5" y=".5" width="{w-1}" height="{height-1}" rx="10"/>
  <g fill="none" stroke-linejoin="round" stroke-linecap="round" stroke-width="1.8">
    {mark(pad)}
    {repository_mark(w-pad, 33, 18)}
  </g>
  <g font-family="{FONT}">
    <text x="{pad+36}" y="40" font-size="{18 if small else 20}" font-weight="500">{escape(label)}</text>
{status_badge(label, w-pad-28, 33, compact=small)}
{tools}
{body}
  </g>
</svg>
"""


def project_image(label, slug, description, stack, variant, column):
    small, tablet = variant == "-mobile", variant == "-tablet"
    # Each card owns half of the center gap. Outer edges line up with the full-width cards.
    canvas, gutter, cell = {"": (400, 6, 124), "-tablet": (275, 4, 112), "-mobile": (180, 3, 116)}[variant]
    w = canvas - gutter
    cx, cy, size = (26, 24, 24) if small else (35, 30, 26)
    if tablet:
        cx, cy, size = 30, 28, 24
    extension = ".png" if slug in {"portfolio-v5", "swamyshotfoods-pwa"} else ".svg"
    uri = logo_uri(slug + extension)
    tile = ""
    if slug == "portfolio-v5":
        # Keep the thin blue monogram legible on both backgrounds.
        tile = (f'<rect style="fill:#fff;stroke:#d1d9e0" stroke-width="1" '
                f'x="{cx-size//2}" y="{cy-size//2}" width="{size}" height="{size}" rx="6"/>')
        size -= 2
    elif slug == "swamyshotfoods-pwa":
        # Compensate for the app PNG's transparent margins.
        size += 4
    tx, ty = (14, 58) if small else (60, 36)
    title_size = 15 if variant else 17
    tracking = ""
    pad, step = (14, 18) if small else (22, 22)
    lines = description if small else (" ".join(description[:2]), " ".join(description[2:]))
    if tablet:
        tx, ty = 50, 34
        # The longest names share a single line with the badge on tablets.
        if len(label) > 16:
            title_size = 14
            tracking = ' letter-spacing="-.38"'
        pad, step = 17, 20
        lines = balanced_lines(" ".join(description))
    mark_size = 14 if tablet else 16
    mark_right = w - (13 if tablet else pad)
    badge_right = mark_right - mark_size - (7 if tablet else 9)
    tools, bottom = tech_labels(" · ".join(stack), pad, 72 if small else 53, 1 if small else 2,
                                compact=bool(variant), narrow=tablet, cell=cell)
    top = bottom + (24 if variant else 28)
    card_height = top + (len(lines)-1)*step + (18 if small else 22)
    # Keep each action closer to its card than to the next pair.
    h = card_height + (5 if slug in PROJECT_ACTIONS else 0)
    body = "\n".join(
        f'    <text x="{pad}" y="{top+i*step}" font-size="{14 if small else 15 if tablet else 16}">{escape(line)}</text>'
        for i, line in enumerate(lines)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{canvas}" height="{h}" viewBox="0 0 {canvas} {h}">
  <title>{escape(label)}</title>
  <desc>{escape(" ".join(description))} {escape(" · ".join(stack))}</desc>
{project_style()}  <g transform="translate({column*gutter} 0)">
  <rect x=".5" y=".5" width="{w-1}" height="{card_height-1}" rx="9"/>
  <g fill="none" stroke-linejoin="round" stroke-linecap="round" stroke-width="1.8">
    {tile}<image x="{cx-size//2}" y="{cy-size//2}" width="{size}" height="{size}" href="{uri}"/>
    {repository_mark(mark_right, cy, mark_size)}
  </g>
  <g font-family="{FONT}">
    <text x="{tx}" y="{ty}" font-size="{title_size}" font-weight="500"{tracking}>{escape(label)}</text>
{status_badge(label, badge_right, cy, compact=bool(variant), mobile=small)}
{tools}
{body}
  </g>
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
SECTIONS = [
    ("featured", "#featured-projects", "Featured projects", "Featured",
     "M12 2.5l3 6 6.6 1-4.8 4.7 1.2 6.6-6-3.1-6 3.1 1.2-6.6-4.8-4.7 6.6-1Z"),
    ("more", "#more-projects", "More projects", "More",
     "M3 3h7v7H3z M14 3h7v7h-7z M3 14h7v7H3z M14 14h7v7h-7z"),
    ("tools", "#tools-i-use", "Tools", "Tools",
     "M14.5 3.4a6 6 0 0 0-6.2 7.9l-5 5a2.9 2.9 0 0 0 4.1 4.1l5-5a6 6 0 0 0 8-7.2l-4 4-4.4-4.4 4-4Z"),
    ("activity", "#github-activity", "Activity", "Activity",
     "M2 12h5l3-9 4 18 3-9h5"),
]
PLAY = "M21.5 12a9.5 9.5 0 1 1-19 0 9.5 9.5 0 1 1 19 0Z M10 8l6 4-6 4Z"
# Card bodies link to source. Pair each web action with its own card, even if
# the project list is reordered. The engine has docs and no public UI.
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
    "Staff sign-in": 5.65, "Visit portfolio": 6.1,
}


def shortcut_image(item, variant, index, count, *, card_action=False):
    _, target, label, short, icon = item
    external = not target.startswith("#")
    mobile = variant == "-mobile"
    if card_action:
        # Single-line actions follow the same gutters as their project cards.
        width, h, gap = {
            "-mobile": (360, 44, 6), "-tablet": (550, 42, 8), "": (800, 42, 12)
        }[variant]
        caption = short if mobile else label
    else:
        width, h, gap = {"-mobile": (360, 62, 6), "-tablet": (552, 46, 8), "": (804, 46, 12)}[variant]
        caption = short if mobile or (variant and external) or target == "#featured-projects" else label
    stacked = mobile and not card_action
    w = width // count
    font = 14 if variant else 15
    if external:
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
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <title>{escape(label)}</title>
  <style>
    rect {{fill:{light['panel']};stroke:{light['border']}}} text {{fill:{light['ink']}}}
    path {{stroke:{light['green']}}}
    @media (prefers-color-scheme:dark) {{
      rect {{fill:{dark['panel']};stroke:{dark['border']}}} text {{fill:{dark['ink']}}}
      path {{stroke:{dark['green']}}}
    }}
  </style>
  {background}
  <g fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
    {symbol}
  </g>
  <text x="{tx:g}" y="{ty:g}" text-anchor="{'middle' if stacked else 'start'}" font-family="{FONT}" font-size="{font}">{escape(caption)}</text>
</svg>
"""


def shortcut_row(items, prefix="navigation/", *, card_action=False):
    links = []
    for index, item in enumerate(items):
        slug, target, label, _, _ = item
        path = ASSETS / f"{prefix}{slug}"
        path.parent.mkdir(exist_ok=True)
        base = f"./assets/{prefix}{slug}"
        sources = []
        for suffix, media in SIZES:
            svg = shortcut_image(item, suffix, index, len(items), card_action=card_action)
            path.with_name(f"{path.name}{suffix}.svg").write_text(svg, encoding="utf-8")
            if media:
                sources.append(f'<source media="{media}" srcset="{base}{suffix}.svg">')
        links.append(f'<a href="{target}"><picture>{"".join(sources)}'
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


def project_link(slug, alt, width):
    sources = "".join(f'<source media="{media}" srcset="./assets/projects/{slug}{suffix}.svg">'
                      for suffix, media in SIZES if media)
    name = alt.split(" · ")[0]
    status = STATUS.get(name)
    if status:
        alt += f" ({status})"
    return (f'  <a href="https://github.com/CVSCharan/{slug}" title="View {escape(name)} on GitHub"><picture>{sources}'
            f'<img width="{width}%" src="./assets/projects/{slug}.svg" alt="{escape(alt)}"></picture></a>')


def main():
    for suffix, _ in SIZES:
        (ASSETS / f"contact{suffix}.svg").write_text(contact_panel(suffix), encoding="utf-8")

    folder = ASSETS / "projects"
    folder.mkdir(exist_ok=True)
    featured = []
    for name, slug, tech, description, mark in FEATURED:
        for suffix, _ in SIZES:
            image = featured_image(name, tech, description, mark, suffix)
            (folder / f"{slug}{suffix}.svg").write_text(image, encoding="utf-8")
        alt = f"{name} · {tech}. {description}".replace("\n", " ")
        featured.append(f"<p>\n{project_link(slug, alt, 100)}\n</p>")

    links = []
    for index, (name, slug, description, stack) in enumerate(PROJECTS):
        for suffix, _ in SIZES:
            image = project_image(name, slug, description, stack, suffix, index % 2)
            (folder / f"{slug}{suffix}.svg").write_text(image, encoding="utf-8")
        alt = f"{name} · {' · '.join(stack)}. {' '.join(description)}"
        links.append(project_link(slug, alt, 50).strip())

    path = ROOT / "README.md"
    text = path.read_text(encoding="utf-8")
    start, end = "<!-- profile-links:start -->", "<!-- profile-links:end -->"
    before, region = text.split(start)
    _, after = region.split(end)
    text = before + start + "\n" + shortcut_row(PROFILE_LINKS, "link-") + "\n" + end + after

    start, end = "<!-- projects:start -->", "<!-- projects:end -->"
    before, region = text.split(start)
    _, after = region.split(end)
    # Do not introduce whitespace between two 50% images on the same row.
    groups = []
    for i in range(0, len(links), 2):
        pair = "".join(links[i:i+2])
        actions = [PROJECT_ACTIONS.get(project[1]) for project in PROJECTS[i:i+2]]
        if any(actions):
            if not all(actions):
                raise ValueError("Both columns in an action row need a destination")
            pair += "<br>\n  " + shortcut_row(actions, card_action=True)
        groups.append('<p align="center">\n  ' + pair + "\n</p>")
    grid = "\n\n".join(groups)
    block = "\n\n".join([start, shortcut_row(SECTIONS), "## Featured projects", *featured,
                          "### More projects", grid, end])
    path.write_text(before + block + after, encoding="utf-8")


if __name__ == "__main__":
    main()
