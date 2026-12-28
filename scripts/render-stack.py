#!/usr/bin/env python3
"""Build local technology and navigation SVGs. See assets/ICON-SOURCES.md."""
import json
from pathlib import Path
import sys
import tarfile

from profile_theme import ASSETS, FONT, variants

# Names without a prefix are Devicon marks. Octicons represent concepts.
GROUPS = {
    "Languages": [("TypeScript", "typescript"), ("JavaScript", "javascript"), ("Python", "logos:python"),
                  ("Go", "logos:go"), ("Java", "java"), ("C", "c")],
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

LINKS = {"portfolio": "octicon:globe-16", "linkedin": "linkedin",
         "email": "octicon:mail-16", "repositories": "octicon:repo-16"}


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
    """Export local marks so project cards can be rebuilt offline."""
    folder = ASSETS / "tech-icons"
    folder.mkdir(exist_ok=True)
    names = (
        "logos:python", "react", "fastapi", "sqlite", "octicon:mcp-24",
        "gemini", "cplusplus", "logos:qt", "cmake", "postgresql", "htmx",
        "typescript", "nextjs", "logos:prisma", "logos:supabase-icon",
        "logos:youtube-icon", "github", "vitest", "redis", "vitejs", "tailwindcss",
    )
    # These SVGs are embedded as images, so each handles its own theme.
    adaptive = {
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
    "Backend": ("FastAPI", "Node.js", "PostgreSQL", "SQLite", "Redis", "MongoDB"),
    "AI & delivery": ("Google ADK", "MCP", "OpenTelemetry", "Docker", "AWS", "GitHub"),
}


def stack(card, packs, groups):
    small = card.compact
    pitch = 112 if card.tablet else 178 if small else 86
    columns = 3 if small and not card.tablet else 6
    left = 12 if small else 142
    step = (card.width - left - 12) / columns
    ink = card.c["ink"]
    for row, (heading, entries) in enumerate(groups.items()):
        top = row * pitch
        if row:
            card.line(card.pad, top, card.right, top)
        card.text(card.pad, top + (30 if small else 49), heading, 16, weight=500)
        for i, (label, name) in enumerate(entries):
            x = left + (i % columns + .5)*step
            y = top + (62 + 66*(i // columns) if small else 31)
            if label == "Google ADK":
                body = (ASSETS / "tech-icons/adk.svg").read_text().split("<title>ADK</title>")[1].split("</svg>")[0]
                box = 'viewBox="28 28 456 456"'
            else:
                box, body = mark(packs, name, ink)
            fill = ink if name in ("express", "expo", "vercel") else "#000"
            # Adapt dark monochrome paths and preserve the multicolor details.
            if card.c["bg"] != "#ffffff":
                for color in ("#010101", "#181616", "#130754", "#252f3e"):
                    body = body.replace(color, ink)
                body = body.replace("#00618a", "#68b8da")
                if name == "logos:django-icon":
                    card.add(f'<rect x="{x-15:g}" y="{y-15}" width="30" height="30" rx="4" fill="#5bb894"/>')
                if name == "nextjs":
                    card.add(f'<circle cx="{x:g}" cy="{y}" r="15" fill="#f0f6fc"/>')
            elif name in ("react", "reactnative"):
                body = body.replace("#61dafb", "#087ea4")
            width = {"logos:go": 40, "logos:docker-icon": 36}.get(name, 28)
            card.add(f'<svg x="{x-width/2:g}" y="{y-14}" width="{width}" height="28" '
                     f'{box} fill="{fill}">{body}</svg>')
            card.text(x, y+33, label, 14, anchor="middle")
    return card.svg("Languages, frameworks and developer tools", len(groups)*pitch)


def link(packs, key, name, small):
    """Keep the mark and label in one clickable image, even at narrow widths."""
    label = {"linkedin": "LinkedIn", "repositories": "Repos" if small else "Repositories"}.get(key, key.title())
    w = 64 if small else {"portfolio": 108, "linkedin": 110, "email": 88, "repositories": 136}[key]
    h = 54 if small else 34
    x, y = (22, 5) if small else (10, 8)
    size = 20 if small else 18
    tx, ty = (32, 44) if small else (35, 22)
    anchor = "middle" if small else "start"
    box, body = mark(packs, name, "currentColor")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <style>svg {{color:#0969da}} @media (prefers-color-scheme:dark) {{svg {{color:#58a6ff}}}}</style>
  <svg x="{x}" y="{y}" width="{size}" height="{size}" {box}>{body}</svg>
  <text x="{tx}" y="{ty}" fill="currentColor" font-family="{FONT}" font-size="{14 if small else 15}" text-anchor="{anchor}">{label}</text>
</svg>
"""


def main():
    packs = load_icons(Path(sys.argv[1]))
    project_icons(packs)
    variants("tech-stack", stack, packs, GROUPS)
    lookup = dict(entry for entries in GROUPS.values() for entry in entries)
    short = {title: [(label, lookup[label]) for label in labels] for title, labels in HIGHLIGHTS.items()}
    variants("toolkit", stack, packs, short, tablet=True)
    for key, name in LINKS.items():
        for suffix, small in (("", False), ("-mobile", True)):
            path = ASSETS / f"link-{key}{suffix}.svg"
            path.write_text(link(packs, key, name, small), encoding="utf-8")


if __name__ == "__main__":
    main()
