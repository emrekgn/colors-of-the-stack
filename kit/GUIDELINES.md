# Colors of the Stack: Logo Guidelines

## 1. The logo
**Idea:** a flame graph, the profiler's picture of the call stack, drawn in colour. Each row is one layer, so the mark says
"one colourful layer at a time." The tallest tower is the hot path, and its tip is the hottest colour.

| Version | File | Use for |
|---|---|---|
| **Substack logo** (symbol on Ink tile) | `substack/colors-of-the-stack-logo-1024.png` | Substack publication logo, social avatars |
| Symbol, full colour | `svg/cots-symbol.svg` | Anywhere the mark stands alone |
| Symbol, small sizes | `svg/cots-symbol-small.svg` | 48 px and below (favicons). It is drawn on a 16 px pixel grid |
| Horizontal lockup | `svg/cots-horizontal.svg` · `-dark.svg` | Substack header wordmark, banners, slides |
| Stacked lockup | `svg/cots-stacked.svg` · `-dark.svg` | Square-ish spaces, title cards |
| One colour | `variants/*-black.svg`, `*-white.svg`, `cots-symbol-mono-7c5cff.svg` | Print, embossing, single-colour use |
| Reversed white (thinned) | `svg/cots-symbol-reversed-white.svg` | White on dark or photo backgrounds |
| Web icons | `web/` (favicon.ico/svg, apple-touch, 192/512, manifest, `head-snippet.html`) | Any website you add later |

`-dark` lockups have light text, for dark backgrounds. The others have Ink text, for light backgrounds.

## 2. Setting it up on Substack
- **Logo:** upload `substack/colors-of-the-stack-logo-1024.png` (square, 1024×1024). The mark sits at 7/8 scale, so it
  survives both the rounded-square crop and a circular crop.
- **Wordmark (optional header image):** use `substack/colors-of-the-stack-wordmark-light-bg.png` if your theme background
  is light, or `…-dark-bg.png` if it is dark. Both are transparent PNGs, 1872×512, cropped tight to the artwork because
  Substack's header adds its own padding. Upload it under Settings → Website → theme editor → Branding → wordmark, and set
  the background colour in the same editor: Paper `#F5F5F7` or white for the light version, Ink `#12131C` for the dark one.

## 3. Construction, clear space and minimum size
- 8-unit grid on a 256 canvas: frames are 32 high, gaps are 8, corner radius is 6. Children always start at their parent's left edge,
  as in a real flame graph.
- The wordmark is **two 9-character monospace lines**, so it forms a perfectly justified block. In the horizontal lockup, the baselines
  sit on the bottoms of the green and violet rows.
- **Clear space:** keep one frame height (32 units, the height of one bar) empty on every side.
- **Minimum size:** horizontal lockup 140 px / 30 mm wide. Symbol 16 px / 6 mm. **Below 48 px, use the small cut.**

## 4. Colour
| Name | Role | HEX | RGB | CMYK (approx.) |
|---|---|---|---|---|
| Violet | root row | `#7C5CFF` | 124 92 255 | 51 64 0 0 |
| Blue | row 2 | `#2D9CFF` | 45 156 255 | 82 39 0 0 |
| Green | row 3 | `#1FCB8F` | 31 203 143 | 85 0 30 20 |
| Amber | row 4 | `#FFB224` | 255 178 36 | 0 30 86 0 |
| Coral | hot path | `#FF5A4E` | 255 90 78 | 0 65 69 0 |
| Ink | background, text | `#12131C` | 18 19 28 | 36 32 0 89 |
| Paper | text on dark | `#F5F5F7` | 245 245 247 | 1 1 0 3 |

The CMYK values are straight conversions, not press-matched. For print, ask the printer for a proof. No Pantone has been chosen.
The bright colours are mainly for screens, and some of them (especially the blue and violet) can't be reproduced exactly in CMYK.

**Approved pairs:** full colour on Ink (primary) · full colour on white/Paper · reversed white on dark or photos ·
black on light · Violet one-colour.

**Optional system idea:** use one row colour per post category to colour-code sections and post images: Violet = design
patterns & deep dives, Blue = system design & architecture, Green = cloud & observability, Amber = AI infra & streaming,
Coral = featured/"hot" posts.

## 5. Typography
- Wordmark: **Source Code Pro Bold** (Adobe, SIL Open Font License 1.1, so it is free to use in a logo). It is already converted to outlines in
  every file. Don't retype it.
- For posts, Substack's own theme fonts are fine. If you want a code-flavoured accent, use Source Code Pro.

## 6. Don'ts
Don't reorder, recolour or add rows · don't rearrange or resize the frames · don't stretch, rotate or skew · don't add
gradients, shadows, glows or 3D · don't put the full-colour mark on busy mid-tone backgrounds (use the white version) ·
don't change the size relationship between the symbol and the wordmark in a lockup.

## 7. Handover notes
- **Tested:** 16 to 256 px size ladder, 16/32/48 px pixel test (the small cut is pixel-sharp), one-colour black and white, greyscale
  (the gaps keep rows separate even where tones are close), squint/blur, mirror and 180° rotation, browser tab, app icon,
  circle avatar and website header mockups (`board/presentation.html`, slides in `board/slides/`).
- **Rebuild:** `uv run -q --with fonttools python build.py`, run in this folder, regenerates `svg/` from the geometry tables.
- **Open items:** trademark / reverse-image search before wider use · printer proofs and Pantone if you ever print it.
