<picture>
  <source media="(prefers-color-scheme: dark)" srcset="kit/substack/colors-of-the-stack-wordmark-dark-bg.png">
  <img alt="Colors of the Stack" src="kit/substack/colors-of-the-stack-wordmark-light-bg.png" width="420">
</picture>

Logo and brand files for [Colors of the Stack](https://colorsofthestack.substack.com/), a Substack about backend
engineering, from database internals to cloud infrastructure, one colourful layer at a time.

The logo is a flame graph: the profiler's picture of the call stack, one colour per layer.

## What's here

| Path | What it is |
|---|---|
| `kit/GUIDELINES.md` | Start here: logo versions, Substack setup, colours, clear space, minimum sizes, don'ts |
| `kit/substack/` | The files to upload to Substack (square logo and header wordmark) |
| `kit/svg/` | SVG masters (text is converted to outlines, so no font is needed) |
| `kit/variants/`, `kit/web/` | One-colour versions, favicon and app icons, web manifest |
| `kit/board/` | Presentation board and mockups |
| `concepts/`, `concepts.png` | The first-round concepts (A, Flame Stack, was chosen) |

## Rebuilding

```sh
uv run --with fonttools python build.py   # regenerates kit/svg/
python3 gen.py                            # regenerates concepts/
```

`build.py` reads Source Code Pro Bold (SIL Open Font License 1.1) from
`/usr/share/fonts/adobe-source-code-pro-fonts/`; change `FONT` at the top of the file if yours is elsewhere.
The PNG exports were rendered with headless Chrome from the SVGs, so they are committed rather than rebuilt.
