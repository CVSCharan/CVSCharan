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
                 levels=["#212830", "#0e4429", "#006d32", "#26a641", "#39d353"]),
    "light": dict(bg="#ffffff", panel="#f6f8fa", border="#d1d9e0", ink="#1f2328",
                  muted="#59636e", green="#137333", tint="#dafbe1",
                  levels=["#eff2f5", "#aceebb", "#4ac26b", "#30a14e", "#116329"]),
}


class Card:
    def __init__(self, theme, compact, tablet=False):
        self.c = THEMES[theme]
        self.compact = compact
        self.tablet = tablet
        self.width, self.pad = (540, 22) if tablet else (360, 20) if compact else (800, 28)
        self.right = self.width - self.pad
        self.inner = self.right - self.pad
        self.parts = []

    def add(self, markup):
        self.parts.append(markup)

    def text(self, x, y, value, size=16, color="ink", anchor="start", mono=False, weight=400):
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


def variants(name, draw, *data, tablet=False):
    """Use the original filenames for full-size dark graphics."""
    for theme, suffix in (("dark", ""), ("light", "-light")):
        if tablet:
            svg = draw(Card(theme, True, tablet=True), *data)
            (ASSETS / f"{name}-tablet{suffix}.svg").write_text(svg, encoding="utf-8")
        for compact, size in ((False, ""), (True, "-mobile")):
            svg = draw(Card(theme, compact), *data)
            (ASSETS / f"{name}{size}{suffix}.svg").write_text(svg, encoding="utf-8")
