#!/usr/bin/env python3
"""Rebuild the static project links and their local desktop and phone graphics."""
from base64 import b64encode
from html import escape
from profile_theme import ASSETS, FONT, ROOT, THEMES

# Each mark uses a 24 by 24 canvas.
PROJECTS = [
    ("OTP Service", "otp-service",
     "M4 14a6 6 0 1 1 8.5 0 6 6 0 0 1-8.5 0 M12.5 14l7 7 2-2 M17 18.5l2-2 M7 8h.1"),
    ("AI Trading Monolith", "ai-trading-monolith", "M2 18l7-8 4 4 9-10 M15 4h7v7 M3 21h18"),
    ("Lead Forge Web", "lead-forge-web", "M3 4h18v16H3z M3 9h18 M8 9v11 M6 6.5h.2"),
    ("Lead Forge Engine", "lead-forge-engine", "M3 4h18v6H3z M3 14h18v6H3z M6 7h2 M6 17h2"),
    ("Signal Scout", "signal-scout", "M12 12l7-7 M21 11a9 9 0 1 1-8-8 M17 12a5 5 0 1 1-5-5"),
    ("DevPulse", "devpulse", "M2 12h5l3-9 4 18 3-9h5"),
    ("SpecForge", "specforge", "M5 2h9l5 5v15H5z M14 2v6h5 M9 12h6 M9 16h4"),
    ("OTT Monolith", "ott-monolith", "M2 4h20v14H2z M10 8l5 3-5 3z M8 21h8"),
    ("Swamy Shot Foods", "swamyshotfoods-pwa", "M3 8h18l-1 13H4z M8 10V7a4 4 0 1 1 8 0v3"),
    ("Portfolio V5", "portfolio-v5", "M3 7h18v13H3z M8 7V4h8v3 M3 12h18 M10 12v2h4v-2"),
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


def activity_tracker_logo(pad):
    # Embed the original SVG so its gradients, text and panel keep their own styles.
    source = ASSETS / "project-logos" / "activity-tracker.svg"
    data = b64encode(source.read_bytes()).decode("ascii")
    return (f'<image x="{pad-2}" y="19" width="28" height="28" '
            f'href="data:image/svg+xml;base64,{data}"/>')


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
     "M12 2l9 4v6c0 5-5 8-9 10-4-2-9-5-9-10V6z M8 12l3 3 5-6"),
    ("Activity Tracker", "activity-tracker-desktop-cpp", "C++17 · Qt 6 · QML · Qt Quick · CMake",
     "Activity Tracker lets you prioritize tasks\n"
     "and move them across a Kanban board.\n"
     "It totals the time you plan for each day\n"
     "and saves your tasks locally in JSON.",
     activity_tracker_logo),
]


def project_style(featured=False):
    light, dark = THEMES["light"], THEMES["dark"]

    def tech(theme):
        return f" .tech {{fill:{theme['muted']}}}" if featured else ""

    return f"""  <style>
    rect {{fill:{light['panel']};stroke:{light['border']}}} text {{fill:{light['ink']}}}
    .mark {{stroke:{light['green']}}} .arrow {{stroke:{light['muted']}}}{tech(light)}
    @media (prefers-color-scheme:dark) {{
      rect {{fill:{dark['panel']};stroke:{dark['border']}}} text {{fill:{dark['ink']}}}
      .mark {{stroke:{dark['green']}}} .arrow {{stroke:{dark['muted']}}}{tech(dark)}
    }}
  </style>
"""


def featured_image(label, tech, description, mark, small):
    w, pad, y, step = (360, 20, 70, 22) if small else (800, 28, 76, 24)
    lines = description.splitlines() if small else description.replace("\n", " ").replace(". ", ".\n").splitlines()
    footer = y + len(lines)*step + 12
    icon = (mark(pad) if callable(mark)
            else f'<path class="mark" transform="translate({pad} 21)" d="{mark}"/>')
    body = "\n".join(
        f'    <text x="{pad}" y="{y+i*step}" font-size="16">{escape(line)}</text>'
        for i, line in enumerate(lines)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{footer+24}" viewBox="0 0 {w} {footer+24}">
  <title>{escape(label)}</title>
  <desc>{escape(description)} {escape(tech)}</desc>
{project_style(True)}  <rect x=".5" y=".5" width="{w-1}" height="{footer+23}" rx="10"/>
  <g fill="none" stroke-linejoin="round" stroke-linecap="round" stroke-width="1.8">
    {icon}
    <path class="arrow" transform="translate({w-pad-6} 33)" d="M-6 6L6-6 M-5-6h11V5"/>
  </g>
  <g font-family="{FONT}">
    <text x="{pad+36}" y="40" font-size="20" font-weight="500">{escape(label)}</text>
{body}
    <text class="tech" x="{pad}" y="{footer}" font-size="14">{escape(tech)}</text>
  </g>
</svg>
"""


def project_image(label, mark, small):
    w, h = (176, 83) if small else (390, 73)
    x, y = (18, 23) if small else (32, 32)
    tx, ty = (14, 59) if small else (60, 38)
    arrow = w - (22 if small else 30)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <title>{escape(label)}</title>
{project_style()}  <rect x="3.5" y=".5" width="{w-7}" height="{h-9 if small else h-11}" rx="9"/>
  <g fill="none" stroke-linejoin="round" stroke-linecap="round" stroke-width="1.8">
    <path class="mark" transform="translate({x-7} {y-10}) scale(.88)" d="{mark}"/>
    <path class="arrow" transform="translate({arrow} {y})" d="M-5 5L5-5 M-4-5h9v9"/>
  </g>
  <text x="{tx}" y="{ty}" font-family="{FONT}" font-size="{15 if small else 17}" font-weight="400">{escape(label)}</text>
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
    for name, slug, mark in PROJECTS:
        for small, suffix in ((False, ""), (True, "-mobile")):
            (folder / f"{slug}{suffix}.svg").write_text(project_image(name, mark, small), encoding="utf-8")
        links.append(project_link(slug, name, 49))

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
