# Builds the Colors of the Stack master SVGs.  Run:  uv run -q --with fonttools python build.py
# Wordmark = Source Code Pro Bold (SIL OFL 1.1), converted to outlines here; no live text ships.
import os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

INK, PAPER = "#12131C", "#F5F5F7"
VIOLET, BLUE, GREEN, AMBER, CORAL = "#7C5CFF", "#2D9CFF", "#1FCB8F", "#FFB224", "#FF5A4E"
FONT = "/usr/share/fonts/adobe-source-code-pro-fonts/SourceCodePro-Bold.otf"
OUT = "kit/svg"

# Flame graph on an 8-unit grid: 32-high frames, 8 gaps, children start at their parent's left edge.
# Rows top→bottom; the tallest tower is the hot path and ends in the hottest colour.
MASTER = [(32,  CORAL,  [(96, 24)]),
          (72,  AMBER,  [(96, 40), (160, 24)]),
          (112, GREEN,  [(32, 56), (96, 56), (160, 48)]),
          (152, BLUE,   [(32, 120), (160, 64)]),
          (192, VIOLET, [(32, 192)])]
# Small-size cut on a 16-unit grid (1 px at 16 px): 2 px frames, 1 px gaps, so nothing blurs.
SMALL = [(16,  CORAL,  [(80, 32)]),
         (64,  AMBER,  [(80, 48), (160, 32)]),
         (112, GREEN,  [(16, 48), (80, 64), (160, 48)]),
         (160, BLUE,   [(16, 128), (160, 80)]),
         (208, VIOLET, [(16, 224)])]


def bars(rows, h=32, rx=6, inset=0, color=None):
    return "".join(f'<rect x="{x+inset}" y="{y+inset}" width="{w-2*inset}" height="{h-2*inset}" rx="{rx}" '
                   f'fill="{color or c}"/>' for y, c, bs in rows for x, w in bs)


def doc(w, h, title, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}" width="{w:g}" height="{h:g}" '
            f'role="img" aria-labelledby="t"><title id="t">{title}</title>{body}</svg>\n')


font = TTFont(FONT)
glyphs, cmap = font.getGlyphSet(), font.getBestCmap()


def text_path(s, x, baseline, em, fill):
    sp = SVGPathPen(glyphs, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
    k = em / 1000
    for ch in s:
        g = cmap[ord(ch)]
        glyphs[g].draw(TransformPen(sp, (k, 0, 0, -k, x, baseline)))
        x += glyphs[g].width * k
    return f'<path fill="{fill}" d="{sp.getCommands()}"/>'


def wordmark(x_ink, b1, em, fill):
    """Two 9-character lines → a justified monospace block; leading 80/88 em = one row pitch at em 88."""
    x = x_ink - 54 * em / 1000                 # 'C' and 't' share the left side bearing (~54/1000)
    b2 = b1 + em * 80 / 88
    return text_path("Colors of", x, b1, em, fill) + text_path("the Stack", x, b2, em, fill), b2


def write(name, svg):
    with open(f"{OUT}/{name}.svg", "w") as f:
        f.write(svg)


os.makedirs(OUT, exist_ok=True)
T = "Colors of the Stack"
write("cots-symbol", doc(256, 256, f"{T} logo", bars(MASTER)))
write("cots-symbol-small", doc(256, 256, f"{T} logo (small sizes)", bars(SMALL, rx=4)))
# Reversed one-colour: each frame inset 1 unit, because white on dark looks heavier than it is.
write("cots-symbol-reversed-white", doc(256, 256, f"{T} logo", bars(MASTER, rx=5, inset=1, color="#FFFFFF")))
# Substack upload: ink tile, mark at 7/8 so the corners stay inside even a circular crop.
write("cots-substack-logo", doc(256, 256, f"{T} logo",
      f'<rect width="256" height="256" fill="{INK}"/><g transform="translate(16 16) scale(0.875)">{bars(MASTER)}</g>'))

# Horizontal: the two baselines sit exactly on the bottoms of the green and violet rows.
for suffix, fill in (("", INK), ("-dark", PAPER)):
    text, _ = wordmark(264, 144, 88, fill)
    write(f"cots-horizontal{suffix}", doc(765, 256, T, bars(MASTER) + text))
    # Stacked: symbol centred over a smaller block; 40-unit gap, 32-unit margins.
    em = 52
    w = 9 * 0.6 * em - (54 + 15) * em / 1000 + 64
    text, b2 = wordmark(32, 264 + 713 * em / 1000, em, fill)
    write(f"cots-stacked{suffix}", doc(round(w), round(b2 + 1.2 + 32),
          T, f'<g transform="translate({w / 2 - 128:.2f} 0)">{bars(MASTER)}</g>' + text))
print("ok")
