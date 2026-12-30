#!/usr/bin/env python3
"""Build local technology and navigation SVGs. See assets/ICON-SOURCES.md."""
import json
from pathlib import Path
import sys
import tarfile

from profile_theme import ASSETS, FONT, THEMES, responsive_variants

# Names without a prefix are Devicon marks. Octicons represent concepts.
GROUPS = {
    "Languages": [("TypeScript", "typescript"), ("JavaScript", "javascript"), ("Python", "logos:python"),
                  ("Go", "logos:go"), ("Java", "logos:java"), ("C", "c")],
    "Frontend": [("React", "react"), ("Next.js", "nextjs"), ("Redux", "redux"),
                 ("Tailwind CSS", "tailwindcss"), ("HTML", "html5"), ("CSS", "css3")],
    "Backend": [("Node.js", "logos:nodejs-icon"), ("Express", "express"), ("FastAPI", "fastapi"),
                ("Django", "logos:django-icon"), ("Flask", "flask"), ("REST", "octicon:plug-24")],
    "Mobile & native": [("React Native", "reactnative"), ("Expo", "expo"), ("Flutter", "flutter"),
                        ("Qt / QML", "logos:qt"), ("C++", "cplusplus"), ("CMake", "cmake")],
    "SQL & NoSQL": [("PostgreSQL", "postgresql"), ("SQLite", "sqlite"), ("MongoDB", "mongodb"),
                    ("MySQL", "mysql"), ("Redis", "redis"), ("Snowflake", "snowflake")],
    "Analytics": [("pandas", "pandas"), ("NumPy", "numpy"), ("Matplotlib", "matplotlib"),
                  ("scikit-learn", "scikitlearn"), ("Power BI", "powerbi"), ("Tableau", "logos:tableau-icon")],
    "AI & tooling": [("TensorFlow", "tensorflow"), ("Google ADK", "google"), ("MCP", "octicon:mcp-24"),
                     ("Model routing", "octicon:workflow-24"), ("RAG", "octicon:book-24"),
                     ("OpenTelemetry", "opentelemetry")],
    "Cloud & ops": [("AWS", "amazonwebservices"), ("Azure", "azure"), ("Google Cloud", "googlecloud"),
                    ("Docker", "logos:docker-icon"), ("Kubernetes", "kubernetes"), ("Nginx", "nginx")],
    "Dev tools": [("Git", "git"), ("GitHub", "github"), ("VS Code", "vscode"),
                  ("Postman", "postman"), ("Figma", "figma"), ("Vercel", "vercel")],
}


def load_icons(folder):
    packs = {}
    for prefix in ("devicon", "logos", "octicon"):
        archive, = folder.glob(f"iconify-json-{prefix}-*.tgz")
        with tarfile.open(archive) as source:
            packs[prefix] = json.load(source.extractfile("package/icons.json"))
    return packs


def mark(packs, name, ink):
    prefix, _, key = name.rpartition(":")
    pack = packs[prefix or "devicon"]
    icon = pack["icons"][key]
    w = icon.get("width", pack.get("width", 16))
    h = icon.get("height", pack.get("height", 16))
    body = icon["body"].replace("currentColor", ink)
    return f'viewBox="0 0 {w} {h}"', body


def project_icons(packs):
    """Export local marks so cards and profile buttons can be rebuilt offline."""
    folder = ASSETS / "tech-icons"
    folder.mkdir(exist_ok=True)
    names = (
        "logos:python", "react", "fastapi", "sqlite", "octicon:mcp-24",
        "linkedin", "octicon:mail-16", "octicon:repo-16",
        "gemini", "cplusplus", "logos:qt", "cmake", "postgresql", "htmx",
        "typescript", "nextjs", "logos:prisma", "logos:supabase-icon",
        "logos:youtube-icon", "github", "vitest", "redis", "vitejs", "tailwindcss",
    )
    # These SVGs are embedded as images, so each handles its own theme.
    accent = (None, THEMES["light"]["green"], THEMES["dark"]["green"])
    adaptive = {
        "octicon:mail-16": accent,
        "octicon:repo-16": accent,
        "react": ("#61dafb", "#087ea4", "#61dafb"),
        "htmx": ("#333", "#333", "#e6edf3"),
        "github": ("#181616", "#181616", "#f0f6fc"),
        "logos:prisma": (None, "#2d3748", "#f0f6fc"),
        "octicon:mcp-24": (None, "#1f2328", "#f0f6fc"),
    }
    for name in names:
        box, body = mark(packs, name, "currentColor")
        style = ""
        if name in adaptive:
            original, light, dark = adaptive[name]
            if original:
                body = body.replace(f'fill="{original}"', 'fill="currentColor"')
            style = (f'<style>svg {{color:{light};fill:currentColor}}'
                     f'@media (prefers-color-scheme:dark) {{svg {{color:{dark}}}}}</style>')
        elif name == "nextjs":
            style = '<style>@media (prefers-color-scheme:dark) {circle {stroke:white;stroke-width:10}}</style>'
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" {box}>{style}{body}</svg>\n'
        (folder / (name.split(":")[-1] + ".svg")).write_text(svg, encoding="utf-8")


HIGHLIGHTS = {
    "Languages": ("TypeScript", "Python", "C++", "JavaScript", "Go", "Java"),
    "Interfaces": ("React", "Next.js", "Tailwind CSS", "React Native", "Flutter", "Qt / QML"),
    "Backend & data": ("FastAPI", "Node.js", "PostgreSQL", "SQLite", "Redis", "MongoDB"),
    "AI & DevOps": ("Google ADK", "MCP", "OpenTelemetry", "Docker", "AWS", "GitHub"),
}


# The green section marks use the same Octicons family as the profile links.
CATEGORY_ICONS = {
    "Languages": "code", "Interfaces": "devices", "Backend & data": "server",
    "AI & DevOps": "workflow-ai", "Frontend": "browser", "Backend": "server",
    "Mobile & native": "device-mobile", "SQL & NoSQL": "database",
    "Analytics": "graph", "AI & tooling": "ai-model", "Cloud & ops": "cloud",
    "Dev tools": "tools",
}


def tool_mark(card, packs, label, name, x, y, size):
    """Fit a brand mark in a common slot, preserving its aspect ratio."""
    ink = card.c["ink"]
    if label == "Google ADK":
        body = (ASSETS / "tech-icons/adk.svg").read_text().split("<title>ADK</title>")[1].split("</svg>")[0]
        box = 'viewBox="28 28 456 456"'
    else:
        box, body = mark(packs, name, ink)
    fill = ink if name in ("express", "expo", "vercel") else "#000"
    # Adapt dark monochrome paths and preserve the multicolor details.
    if card.c == THEMES["dark"]:
        for color in ("#010101", "#181616", "#130754", "#252f3e"):
            body = body.replace(color, ink)
        body = body.replace("#00618a", "#68b8da")
        if name == "sqlite":
            body = body.replace("#003956", "#73c7ec")
        if name == "redux":
            body = body.replace("#764abc", "#b392f0")
        if name == "logos:django-icon":
            card.add(f'<rect x="{x-1:g}" y="{y-1}" width="{size+2}" height="{size+2}" rx="4" fill="#5bb894"/>')
        if name == "nextjs":
            card.add(f'<circle cx="{x+size/2:g}" cy="{y+size/2:g}" r="{size/2+1:g}" fill="{ink}"/>')
    elif name in ("react", "reactnative"):
        body = body.replace("#61dafb", "#087ea4")
    # Wide wordmarks need extra space on both sides of the icon column.
    extra = {"logos:go": 8, "logos:docker-icon": 4, "amazonwebservices": 4}.get(name, 0)
    card.add(f'<svg x="{x-extra/2:g}" y="{y}" width="{size+extra}" height="{size}" '
             f'{box} fill="{fill}">{body}</svg>')


def stack(card, packs, groups):
    mobile = card.compact and not card.tablet
    # On narrower screens move the heading above the tools to free up label space.
    stacked = card.width == 264
    if stacked:
        pitch, columns, size, left, first = 224, 2, 22, card.pad, 50
    elif mobile:
        pitch, columns, size, left, first = 164, 2, 20, card.pad, 50
    elif card.tablet:
        pitch, columns, size, left, first = 140, 3, 22, card.pad, 55
    else:
        pitch, columns, size, left, first = 102, 3, 24, 230, 20
    gap = 0 if stacked else 10 if card.width == 324 else 14
    step = (card.right - left + gap) / columns
    spacing = 58 if stacked else 37 if mobile else 40 if card.tablet else 38
    for row, (heading, entries) in enumerate(groups.items()):
        top = row * pitch
        if row:
            card.line(card.pad, top, card.right, top)
        center = top + (28 if card.compact else pitch//2)
        box, icon = mark(packs, f"octicon:{CATEGORY_ICONS[heading]}-24", card.c["green"])
        card.add(f'<svg x="{card.pad}" y="{center-11}" width="22" height="22" {box}>{icon}</svg>')
        card.text(card.pad + 31, center + 6, heading, 17, weight=500)
        if not card.compact:
            card.line(202, top + 20, 202, top + pitch - 20)
        for i, (label, name) in enumerate(entries):
            x = left + (i % columns) * step
            y = top + first + (i // columns) * spacing
            if stacked:
                center = x + step/2
                tool_mark(card, packs, label, name, center-size/2, y, size)
                card.text(center, y+41, label, 15, anchor="middle")
            else:
                tool_mark(card, packs, label, name, x, y, size)
                offset = 10
                card.text(x + size + offset, y + size//2 + 5, label, 15)
    return card.svg("Languages, frameworks and developer tools", len(groups)*pitch, "panel")


def toolkit_buttons(packs):
    """Use one centered icon and label for the report and profile links."""
    for theme, suffix in (("light", "-light"), ("dark", "")):
        c = THEMES[theme]
        # Measured label widths at 15 px keep the combined content centered.
        for name, label, icon, width in (
            ("toolkit-button", "View full toolkit", "apps", 106),
            ("profile-button", "Back to profile", "person", 102),
            ("metrics-button", "View metrics report", "file", 138),
        ):
            box, body = mark(packs, f"octicon:{icon}-24", c["green"])
            left = (224 - 20 - 10 - width) // 2
            svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="224" height="44" viewBox="0 0 224 44" role="img" aria-labelledby="title">
  <title id="title">{label}</title>
  <rect x=".5" y=".5" width="223" height="43" rx="9" fill="{c['panel']}" stroke="{c['border']}"/>
  <svg x="{left}" y="12" width="20" height="20" {box}>{body}</svg>
  <text x="127" y="27" font-size="15" font-weight="500" font-family="{FONT}" text-anchor="middle" fill="{c['ink']}">{label}</text>
</svg>
"""
            (ASSETS / f"{name}{suffix}.svg").write_text(svg, encoding="utf-8")


def main():
    packs = load_icons(Path(sys.argv[1]))
    project_icons(packs)
    toolkit_buttons(packs)
    responsive_variants("tech-stack", stack, packs, GROUPS)
    lookup = dict(entry for entries in GROUPS.values() for entry in entries)
    short = {title: [(label, lookup[label]) for label in labels] for title, labels in HIGHLIGHTS.items()}
    # Preserve the three original URLs for the former 24-tool summary.
    legacy = (("-mobile", None, 360, 20), ("-tablet", None, 540, 22), ("", None, 800, 28))
    responsive_variants("toolkit", stack, packs, short, layouts=legacy)


if __name__ == "__main__":
    main()
