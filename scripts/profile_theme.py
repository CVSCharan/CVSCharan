"""Common SVG layout and GitHub light/dark colors for the profile."""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

THEMES = {
    "dark": dict(bg="#0d1117", panel="#151b23", border="#30363d", ink="#f0f6fc",
                 muted="#a4aeb9", green="#56d364", tint="#123322",
                 levels=["#282f39", "#105438", "#006d32", "#26a641", "#39d353"]),
    "light": dict(bg="#ffffff", panel="#f6f8fa", border="#d1d9e0", ink="#1f2328",
                  muted="#59636e", green="#137333", tint="#dafbe1",
                  levels=["#e1e7ed", "#93dda7", "#4ac26b", "#30a14e", "#116329"]),
}


# GitHub reserves 82 px around the README on phones, then adds the profile
# sidebar at 768 px. Pick artwork for the available column, including that reset.
# Suffix, picture media, canvas width, content inset.
CARD_LAYOUTS = (
    ("-small", "(max-width: 364px)", 264, 14),
    ("-mobile", "(max-width: 436px)", 324, 16),
    ("-compact", "(max-width: 536px), (min-width: 768px) and (max-width: 824px)", 414, 20),
    ("-tablet", "(max-width: 652px), (min-width: 768px) and (max-width: 940px)", 524, 22),
    ("-wide", "(max-width: 1144px)", 640, 24),
    ("", None, 800, 28),
)


class Card:
    def __init__(self, theme, width, pad):
        self.c = THEMES[theme]
        self.width, self.pad = width, pad
        self.compact = width < 800
        self.tablet = 500 <= width < 800
        self.right = self.width - self.pad
        self.inner = self.right - self.pad
        self.parts = []

    def add(self, markup):
        self.parts.append(markup)

    def text(self, x, y, value, size=16, color="ink", anchor="start", mono=False, weight=400):
        # Keep captions legible while reducing body and headline sizes on phones.
        if self.width < 500:
            size = {15: 14, 16: 15, 17: 16, 18: 16, 20: 18, 21: 19}.get(size, size)
        font = MONO if mono else FONT
        self.add(f'<text x="{x:g}" y="{y:g}" text-anchor="{anchor}" fill="{self.c[color]}" '
                 f'font-family="{font}" font-size="{size}" font-weight="{weight}" '
                 f'font-variant-numeric="tabular-nums">{escape(str(value))}</text>')

    def line(self, x1, y1, x2, y2):
        self.add(f'<path d="M{x1:g} {y1:g} L{x2:g} {y2:g}" stroke="{self.c["border"]}"/>')

    def svg(self, title, height, bg="bg"):
        w = self.width
        return "\n".join([
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{height}" '
            f'viewBox="0 0 {w} {height}" role="img" aria-labelledby="title">',
            f'<title id="title">{escape(title)}</title>',
            f'<rect x=".5" y=".5" width="{w-1}" height="{height-1}" rx="10" '
            f'fill="{self.c[bg]}" stroke="{self.c["border"]}"/>',
            *self.parts,
            "</svg>\n",
        ])


def responsive_variants(name, draw, *data, layouts=CARD_LAYOUTS):
    """Render artwork for the available README column at each breakpoint."""
    for size, _, width, pad in layouts:
        for theme, suffix in (("light", "-light"), ("dark", "")):
            card = Card(theme, width, pad)
            svg = draw(card, *data)
            (ASSETS / f"{name}{size}{suffix}.svg").write_text(svg, encoding="utf-8")


def responsive_picture(name, alt, folder="./assets/"):
    lines = ["<p>", "  <picture>"]
    for size, media, _, _ in CARD_LAYOUTS:
        path = folder + name + size
        # Each alternative must match the theme. The next source covers light mode.
        dark = "(prefers-color-scheme: dark)"
        if media:
            dark = ", ".join(f"{query} and {dark}" for query in media.split(", "))
        lines.append(f'    <source media="{dark}" srcset="{path}.svg">')
        if media:
            lines.append(f'    <source media="{media}" srcset="{path}-light.svg">')
    lines.append(f'    <img width="100%" src="{folder}{name}-light.svg" alt="{escape(alt)}">')
    return "\n".join([*lines, "  </picture>", "</p>"])
