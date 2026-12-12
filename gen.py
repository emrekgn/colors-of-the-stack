# Generates the three concept SVGs (transparent + Substack tile versions).
import math
PAL = ["#7C5CFF", "#2D9CFF", "#1FCB8F", "#FFB224", "#FF5A4E"]  # violet, blue, green, amber, coral
TILE = "#12131C"

def svg(body, title, bg=None):
    tile = f'<rect width="256" height="256" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256" role="img">'
            f'<title>Colors of the Stack — {title}</title>{tile}{body}</svg>\n')

def flame(scale=1.0):
    # rows bottom→top: (y, [(x, w), ...]); children start at their parent's left edge, like a real flame graph
    # the tallest tower is the "hot path"; its tip gets the hottest colour
    rows = [(194, [(28, 200)]),
            (153, [(28, 124), (160, 68)]),
            (112, [(28, 56), (92, 60), (160, 48)]),
            (71,  [(92, 40), (160, 24)]),
            (30,  [(92, 20)])]
    out = []
    for i, (y, bars) in enumerate(rows):
        for x, w in bars:
            out.append(f'<rect x="{x}" y="{y}" width="{w}" height="32" rx="6" fill="{PAL[i]}"/>')
    return "".join(out)

def fan(gap):
    px, py = 66, 197                      # rivet / pivot
    out = []
    for i, ang in reversed(list(enumerate([0, 15, 30, 45, 60]))):
        out.append(f'<rect x="{px-30}" y="{py-170}" width="60" height="194" rx="14" fill="{PAL[i]}" '
                   f'stroke="{gap}" stroke-width="8" transform="rotate({ang} {px} {py})"/>')
    out.append(f'<circle cx="{px}" cy="{py}" r="7" fill="{gap}"/>')
    return "".join(out)

def c_rings():
    cx, cy = 138, 128                                   # nudged right: the open side carries less weight
    out = [f'<circle cx="{cx}" cy="{cy}" r="10" fill="{PAL[4]}"/>']
    for i, r in enumerate([25, 49, 73, 97]):           # core (db internals) → outer (cloud)
        d = r * math.sqrt(0.5)
        out.append(f'<path d="M{cx+d:.2f} {cy-d:.2f}A{r} {r} 0 1 0 {cx+d:.2f} {cy+d:.2f}" fill="none" '
                   f'stroke="{PAL[i]}" stroke-width="18"/>')
    return "".join(out)

for name, title, fn in [("a-flame", "Flame Stack", lambda bg: flame()),
                        ("b-swatch", "Swatch Stack", lambda bg: fan(bg or "#FFFFFF")),
                        ("c-core", "Core to Cloud", lambda bg: c_rings())]:
    open(f"concepts/{name}.svg", "w").write(svg(fn(None), title))
    open(f"concepts/{name}-tile.svg", "w").write(svg(fn(TILE), title, TILE))
