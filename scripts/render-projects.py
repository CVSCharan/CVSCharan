#!/usr/bin/env python3
"""Rebuild the static project links and their local desktop and phone graphics."""
from base64 import b64encode
from functools import lru_cache
from html import escape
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
    .divider {{stroke:{light['border']}}} .arrow {{stroke:{light['muted']}}} .tech {{fill:{light['muted']}}}
    @media (prefers-color-scheme:dark) {{
      rect {{fill:{dark['panel']};stroke:{dark['border']}}} text {{fill:{dark['ink']}}}
      .divider {{stroke:{dark['border']}}} .arrow {{stroke:{dark['muted']}}} .tech {{fill:{dark['muted']}}}
    }}
  </style>
"""


TECH_ICONS = {
    "Python": "python.svg", "FastAPI": "fastapi.svg", "React": "react.svg",
    "SQLite": "sqlite.svg", "MCP": "mcp-24.svg", "Google ADK": "adk.svg",
    "Gemini": "gemini.svg", "C++17": "cplusplus.svg", "Qt 6": "qt.svg",
    "QML": "qml32.png", "Qt Quick": "qt.svg", "CMake": "cmake.svg",
    "HTMX": "htmx.svg", "PostgreSQL": "postgresql.svg", "TypeScript": "typescript.svg",
    "Elysia": "elysia.svg", "Next.js": "nextjs.svg", "Prisma": "prisma.svg",
    "Supabase": "supabase-icon.svg", "YouTube API": "youtube-icon.svg",
    "HTTPX": "httpx.jpg", "Trafilatura": "trafilatura.png", "GitHub API": "github.svg",
    "Vitest": "vitest.svg", "hls.js": "hls.svg", "Redis": "redis.svg",
    "Vite": "vitejs.svg", "Tailwind CSS": "tailwindcss.svg",
}


def tech_mark(name, size):
    uri = logo_uri(TECH_ICONS[name], "tech-icons")
    if name == "Trafilatura":
        # Show the bird from the original lockup, since the name is already printed.
        bird = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 210 199">'
                f'<image width="775" height="199" href="{uri}"/></svg>')
        uri = "data:image/svg+xml;base64," + b64encode(bird.encode()).decode("ascii")
    if name == "Google ADK":
        # Allow for the transparent margins around the ADK artwork.
        return f'<image x="-2" y="-2" width="{size+4}" height="{size+4}" href="{uri}"/>'
    return f'<image width="{size}" height="{size}" href="{uri}"/>'


def tech_grid(stack, width, pad, top, *, columns, size, font, pitch):
    """Keep the logo and label together and align their centers across rows."""
    parts = [f'    <path class="divider" d="M{pad} {top+.5}H{width-pad}"/>']
    step = (width - 2*pad) / columns
    # Leave more room for Google ADK in the middle of the phone layout.
    offsets = (0, 92, 216) if columns == 3 else [round(i*step) for i in range(columns)]
    for index, name in enumerate(stack.split(" · ")):
        row, col = divmod(index, columns)
        x = pad + offsets[col]
        y = top + 13 + pitch*row
        parts.append(
            f'    <g transform="translate({x} {y})">\n'
            f'      {tech_mark(name, size)}\n'
            f'      <text class="tech" x="{size+6}" y="{size//2+5}" font-size="{font}">{escape(name)}</text>\n'
            '    </g>'
        )
    return "\n".join(parts)


def featured_image(label, tech, description, mark, small):
    w, pad, y, step = (360, 20, 70, 22) if small else (800, 28, 76, 24)
    lines = description.splitlines() if small else description.replace("\n", " ").replace(". ", ".\n").splitlines()
    footer = y + len(lines)*step
    height = footer + (76 if small else 52)
    tools = tech_grid(tech, w, pad, footer, columns=3 if small else 5,
                      size=16 if small else 18, font=14, pitch=26)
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
    <path class="arrow" transform="translate({w-pad-6} 33)" d="M-6 6L6-6 M-5-6h11V5"/>
  </g>
  <g font-family="{FONT}">
    <text x="{pad+36}" y="40" font-size="20" font-weight="500">{escape(label)}</text>
{body}
{tools}
  </g>
</svg>
"""


def project_image(label, slug, description, stack, small):
    w, h = (176, 276) if small else (390, 192)
    cx, cy, size = (26, 24, 24) if small else (35, 30, 26)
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
    arrow = w - (22 if small else 30)
    pad, top, step, footer = (14, 86, 18, 156) if small else (22, 69, 21, 109)
    lines = description if small else (" ".join(description[:2]), " ".join(description[2:]))
    body = "\n".join(
        f'    <text x="{pad}" y="{top+i*step}" font-size="{14 if small else 16}">{escape(line)}</text>'
        for i, line in enumerate(lines)
    )
    tools = tech_grid(" · ".join(stack), w, pad, footer, columns=1 if small else 2,
                      size=16, font=13 if small else 14, pitch=23 if small else 26)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <title>{escape(label)}</title>
  <desc>{escape(" ".join(description))} {escape(" · ".join(stack))}</desc>
{project_style()}  <rect x="3.5" y=".5" width="{w-7}" height="{h-9 if small else h-11}" rx="9"/>
  <g fill="none" stroke-linejoin="round" stroke-linecap="round" stroke-width="1.8">
    {tile}<image x="{cx-size//2}" y="{cy-size//2}" width="{size}" height="{size}" href="{uri}"/>
    <path class="arrow" transform="translate({arrow} {cy})" d="M-5 5L5-5 M-4-5h9v9"/>
  </g>
  <g font-family="{FONT}">
    <text x="{tx}" y="{ty}" font-size="{15 if small else 17}" font-weight="500">{escape(label)}</text>
{body}
{tools}
  </g>
</svg>
"""


def project_link(slug, alt, width):
    return (f'  <a href="https://github.com/CVSCharan/{slug}"><picture>'
            f'<source media="(max-width: 600px)" srcset="./assets/projects/{slug}-mobile.svg">'
            f'<img width="{width}%" src="./assets/projects/{slug}.svg" alt="{escape(alt)}"></picture></a>')


def main():
    folder = ASSETS / "projects"
    folder.mkdir(exist_ok=True)
    featured = []
    for name, slug, tech, description, mark in FEATURED:
        for small, suffix in ((False, ""), (True, "-mobile")):
            image = featured_image(name, tech, description, mark, small)
            (folder / f"{slug}{suffix}.svg").write_text(image, encoding="utf-8")
        alt = f"{name} · {tech}. {description}".replace("\n", " ")
        featured.append(f"<p>\n{project_link(slug, alt, 100)}\n</p>")

    links = []
    for name, slug, description, stack in PROJECTS:
        for small, suffix in ((False, ""), (True, "-mobile")):
            image = project_image(name, slug, description, stack, small)
            (folder / f"{slug}{suffix}.svg").write_text(image, encoding="utf-8")
        alt = f"{name} · {' · '.join(stack)}. {' '.join(description)}"
        links.append(project_link(slug, alt, 49))

    path = ROOT / "README.md"
    text = path.read_text(encoding="utf-8")
    start, end = "<!-- projects:start -->", "<!-- projects:end -->"
    before, region = text.split(start)
    _, after = region.split(end)
    grid = "\n".join(['<p align="center">', *links, "</p>"])
    block = "\n\n".join([start, *featured, "### More projects", grid, end])
    path.write_text(before + block + after, encoding="utf-8")


if __name__ == "__main__":
    main()
