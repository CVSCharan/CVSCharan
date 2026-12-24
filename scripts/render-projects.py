#!/usr/bin/env python3
"""Rebuild the static project links and their local desktop and phone graphics."""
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


def project_image(label, mark, small):
    light, dark = THEMES["light"], THEMES["dark"]
    w, h = (176, 83) if small else (390, 73)
    x, y = (18, 23) if small else (32, 32)
    tx, ty = (14, 59) if small else (60, 38)
    arrow = w - (22 if small else 30)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <title>{escape(label)}</title>
  <style>
    rect {{fill:{light['panel']};stroke:{light['border']}}} text {{fill:{light['ink']}}}
    .mark {{stroke:{light['green']}}} .arrow {{stroke:{light['muted']}}}
    @media (prefers-color-scheme:dark) {{
      rect {{fill:{dark['panel']};stroke:{dark['border']}}} text {{fill:{dark['ink']}}}
      .mark {{stroke:{dark['green']}}} .arrow {{stroke:{dark['muted']}}}
    }}
  </style>
  <rect x="3.5" y=".5" width="{w-7}" height="{h-9 if small else h-11}" rx="9"/>
  <g fill="none" stroke-linejoin="round" stroke-linecap="round" stroke-width="1.8">
    <path class="mark" transform="translate({x-7} {y-10}) scale(.88)" d="{mark}"/>
    <path class="arrow" transform="translate({arrow} {y})" d="M-5 5L5-5 M-4-5h9v9"/>
  </g>
  <text x="{tx}" y="{ty}" font-family="{FONT}" font-size="{15 if small else 17}" font-weight="400">{escape(label)}</text>
</svg>
"""


def main():
    folder = ASSETS / "projects"
    folder.mkdir(exist_ok=True)
    links = []
    for name, slug, mark in PROJECTS:
        for small, suffix in ((False, ""), (True, "-mobile")):
            (folder / f"{slug}{suffix}.svg").write_text(project_image(name, mark, small), encoding="utf-8")
        links.append(f'  <a href="https://github.com/CVSCharan/{slug}"><picture>'
                     f'<source media="(max-width: 600px)" srcset="./assets/projects/{slug}-mobile.svg">'
                     f'<img width="49%" src="./assets/projects/{slug}.svg" alt="{escape(name)}"></picture></a>')

    path = ROOT / "README.md"
    text = path.read_text(encoding="utf-8")
    start, end = "<!-- projects:start -->", "<!-- projects:end -->"
    before, region = text.split(start)
    _, after = region.split(end)
    block = "\n".join([start, '<p align="center">', *links, "</p>", end])
    path.write_text(before + block + after, encoding="utf-8")


if __name__ == "__main__":
    main()
