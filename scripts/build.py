#!/usr/bin/env python3
"""Builds every file in the kit from one mark, one wordmark and one palette.

    python3 scripts/build.py

Needs `resvg` (SVG to PNG) and `magick` (favicon.ico, icon optimisation).
Change the source here, never an exported file.
"""
import json
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# --- Palette -----------------------------------------------------------------
COLORS = {
    "blue": ("#1667F2", "Primary. The mark, the icon tile, links and actions."),
    "ink": ("#0A192F", "Wordmark and text on light. Dark backgrounds."),
    "sky": ("#6BA5FF", "Blue for text and accents on Ink."),
    "white": ("#FFFFFF", "The mark on Blue or Ink. Light backgrounds."),
    "mist": ("#F3F6FA", "Quiet light surface."),
    "slate": ("#4A5A70", "Secondary text on light."),
}
C = {k: v[0] for k, v in COLORS.items()}
SHADOW = "#122A4D"  # Only the oversized mark behind the banners.

# --- Mark --------------------------------------------------------------------
# A pair of braces wearing sunglasses, as one outline. On a 128 grid the stems,
# hooks and the bar fall on multiples of 4, so they stay sharp at 32 px and
# every multiple of it.
MARK = (
    "M44 12L34 12A18 18 0 0 0 16 30L16 46C16 55.9 12 57.3 6.5 59.5C0.8 60.62 0.8 67.38 6.5 68.5C12 70.7 1"
    "6 72.1 16 82L16 98A18 18 0 0 0 34 116L44 116L44 104L35 104A7 7 0 0 1 28 97L28 82C28 73 26 67.6 23 64"
    "L34 64L35 75C35.8 82 39.46 85 45.18 85L47.78 85C53.5 85 56.36 82 57.79 76L58.88 72C59.61 69.8 62 69 "
    "64 69C66 69 68.39 69.8 69.12 72L70.21 76C71.64 82 74.5 85 80.22 85L82.82 85C88.54 85 92.2 82 93 75L9"
    "4 64L105 64C102 67.6 100 73 100 82L100 97A7 7 0 0 1 93 104L84 104L84 116L94 116A18 18 0 0 0 112 98L1"
    "12 82C112 72.1 116 70.7 121.5 68.5C127.2 67.38 127.2 60.62 121.5 59.5C116 57.3 112 55.9 112 46L112 3"
    "0A18 18 0 0 0 94 12L84 12V24H93A7 7 0 0 1 100 31V56H28V31A7 7 0 0 1 35 24H44Z"
)
MX, MY, MW, MH = 2.22, 12, 123.56, 104
# Redrawn on whole pixels for 16 px, where scaling the mark would blur it.
MARK_16 = (
    "M6 1H3.5Q1 1 1 3.5V7H0V9H1V12.5Q1 15 3.5 15H6V13H3.5Q3 13 3 12.5V8H4V10Q4 11 5 11H6Q7 11 7 10V8H9V10"
    "Q9 11 10 11H11Q12 11 12 10V8H13V12.5Q13 13 12.5 13H10V15H12.5Q15 15 15 12.5V9H16V7H15V3.5Q15 1 12.5 1"
    "H10V3H12.5Q13 3 13 3.5V7H3V3.5Q3 3 3.5 3H6Z"
)
TILE_16 = (
    "M6 2H4Q2 2 2 4V7H1V9H2V12Q2 14 4 14H6V12H4.5Q4 12 4 11.5V8H5V9.5Q5 10 5.5 10H6.5Q7 10 7 9.5V8H9V9.5"
    "Q9 10 9.5 10H10.5Q11 10 11 9.5V8H12V11.5Q12 12 11.5 12H10V14H12Q14 14 14 12V9H15V7H14V4Q14 2 12 2H10V4"
    "H11.5Q12 4 12 4.5V7H4V4.5Q4 4 4.5 4H6Z"
)

# --- Type, already outlined --------------------------------------------------
def outlined(name):
    """Path data and its bounds: left, top, width, height, per 1000 em."""
    path = (ROOT / "source" / f"{name}.txt").read_text().strip().split("\t")[1]
    points = [(float(x), float(y)) for x, y in re.findall(r"(-?[\d.]+) (-?[\d.]+)", path)]
    xs, ys = zip(*points)
    return path, min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)


WORD, TAG = outlined("wordmark"), outlined("tagline")
LABS, ORG_TAG = outlined("labs"), outlined("org-tagline")  # jsonbro-labs, the organization


def text(line, x, y, size, fill):
    """Draws outlined text at a font size, with the top left of its ink at (x, y)."""
    s = size / 1000
    return (f'<path fill="{fill}" transform="translate({x - line[1] * s:.2f} {y - line[2] * s:.2f}) scale({s:.5f})" '
            f'd="{line[0]}"/>')


def width(line, size):
    return line[3] * size / 1000


def height(line, size):
    return line[4] * size / 1000


def mark(x, y, h, fill):
    """Draws the mark with the top left of its bounds at (x, y)."""
    s = h / MH
    return f'<path fill="{fill}" transform="translate({x - MX * s:.2f} {y - MY * s:.2f}) scale({s:.5f})" d="{MARK}"/>'


def svg(w, h, body, title="JSONBro"):
    f = lambda v: f"{v:.2f}".rstrip("0").rstrip(".")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{f(w)}" height="{f(h)}" viewBox="0 0 {f(w)} {f(h)}" '
            f'role="img" aria-label="{title}">{body}</svg>\n')


def write(path, content):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content)
    return p


def png(src, dst, w=None, h=None):
    size = (["-w", str(w)] if w else []) + (["-h", str(h)] if h else [])
    (ROOT / dst).parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["resvg", *size, str(ROOT / src), str(ROOT / dst)], check=True)


# --- Compositions ------------------------------------------------------------
WORD_SIZE = 0.96  # font size, against the height of the mark
GAP = 0.27


def horizontal(x, y, h, m, w):
    size = WORD_SIZE * h
    return mark(x, y, h, m) + text(WORD, x + MW * h / MH + GAP * h, y + (h - height(WORD, size)) / 2, size, w)


def horizontal_width(h):
    return MW * h / MH + GAP * h + width(WORD, WORD_SIZE * h)


def tile(radius):
    """The 128 px icon."""
    h = MH * 0.75
    return (f'<rect width="128" height="128" rx="{radius}" fill="{C["blue"]}"/>'
            + mark((128 - h * MW / MH) / 2, (128 - h) / 2, h, C["white"]))


def banner(w, h, lock_h, tag_size, big=None):
    """Ink ground, lockup and tagline. `big` adds the mark, that tall, on the right."""
    gap = lock_h * 0.5
    block = lock_h + gap + height(TAG, tag_size)
    top = (h - block) / 2
    body = f'<rect width="{w}" height="{h}" fill="{C["ink"]}"/>'
    if big:
        lx = tx = w * 0.057
        body += mark(w - big * MW / MH - lx, (h - big) / 2, big, SHADOW)
    else:
        lx, tx = (w - horizontal_width(lock_h)) / 2, (w - width(TAG, tag_size)) / 2
    body += horizontal(lx, top, lock_h, C["white"], C["white"])
    body += text(TAG, tx, top + lock_h + gap, tag_size, C["sky"])
    return svg(w, h, body, "JSONBro. Format it. Picture it. Compare it.")


def logos():
    ways = {"color": (C["blue"], C["ink"]), "white": (C["white"],) * 2, "black": ("#000000",) * 2}
    for name, (m, w) in ways.items():
        ws = WORD_SIZE * MH
        files = {
            f"mark/jsonbro-mark-{name}": svg(MW, MH, mark(0, 0, MH, m)),
            f"wordmark/jsonbro-wordmark-{name}": svg(width(WORD, ws), height(WORD, ws), text(WORD, 0, 0, ws, w)),
            f"horizontal/jsonbro-horizontal-{name}": svg(horizontal_width(MH), MH, horizontal(0, 0, MH, m, w)),
        }
        ss = 62
        sw = width(WORD, ss)
        files[f"stacked/jsonbro-stacked-{name}"] = svg(
            sw, MH + 22 + height(WORD, ss), mark((sw - MW) / 2, 0, MH, m) + text(WORD, 0, MH + 22, ss, w))
        for path, body in files.items():
            write(f"logo/{path}.svg", body)
            png(f"logo/{path}.svg", f"logo/{path}.png", w=1024 if path.startswith("mark/") else 1600)
        write(f"logo/mark/jsonbro-mark-16px-{name}.svg", svg(16, 16, f'<path fill="{m}" d="{MARK_16}"/>'))


def icons():
    write("icon/jsonbro-icon.svg", svg(128, 128, tile(28)))
    write("icon/jsonbro-icon-square.svg", svg(128, 128, tile(0)))
    write("icon/favicon.svg", svg(16, 16, f'<rect width="16" height="16" rx="3.5" fill="{C["blue"]}"/>'
                                          f'<path fill="{C["white"]}" d="{TILE_16}"/>'))
    for s in (16, 32, 48, 64, 128, 256, 512, 1024):
        png("icon/favicon.svg" if s == 16 else "icon/jsonbro-icon.svg", f"icon/png/jsonbro-icon-{s}.png", s, s)
    png("icon/jsonbro-icon-square.svg", "icon/apple-touch-icon.png", 180, 180)
    subprocess.run(["magick", *(str(ROOT / f"icon/png/jsonbro-icon-{s}.png") for s in (16, 32, 48)),
                    str(ROOT / "icon/favicon.ico")], check=True)


def social():
    h = 500 * 0.5
    write("social/avatar.svg", svg(500, 500, f'<rect width="500" height="500" fill="{C["blue"]}"/>'
                                   + mark((500 - h * MW / MH) / 2, (500 - h) / 2, h, C["white"])))
    png("social/avatar.svg", "social/avatar.png", 1000, 1000)
    for name, args in {
        "readme-banner": (2172, 724, 178, 64, 540),
        "social-card": (1280, 640, 106, 38, 390),
        "x-header": (1500, 500, 116, 41),
    }.items():
        write(f"social/{name}.svg", banner(*args))
        png(f"social/{name}.svg", f"social/{name}.png", args[0], args[1])


def org_banner():
    """The jsonbro-labs profile banner. Copied into the .github repository."""
    w, h, lock_h, tag_size, big = 1600, 440, 112, 42, 300
    size, left = WORD_SIZE * lock_h, 96
    top = (h - lock_h * 1.5 - height(ORG_TAG, tag_size)) / 2
    baseline = top + (lock_h - height(WORD, size)) / 2 - WORD[2] * size / 1000
    body = (f'<rect width="{w}" height="{h}" fill="{C["ink"]}"/>'
            + mark(w - big * MW / MH - left, (h - big) / 2, big, SHADOW)
            + horizontal(left, top, lock_h, C["white"], C["white"])
            + text(LABS, left + horizontal_width(lock_h) + 0.36 * size, baseline + LABS[2] * size / 1000, size, C["sky"])
            + text(ORG_TAG, left, top + lock_h * 1.5, tag_size, C["white"]))
    write("social/org-banner.svg", svg(w, h, body, "JSONBro Labs. Open-source tools for JSON."))
    png("social/org-banner.svg", "social/org-banner.png", w, h)


def tokens():
    write("tokens/colors.css", ":root {\n" + "".join(f"  --jsonbro-{k}: {v}; /* {n} */\n" for k, (v, n) in COLORS.items()) + "}\n")
    write("tokens/colors.json", json.dumps({k: {"value": v, "use": n} for k, (v, n) in COLORS.items()}, indent=2) + "\n")


def overview():
    """The brand on one sheet, for sharing, and the clear space picture."""
    W, H = 1600, 1000
    b = f'<rect width="{W}" height="{H}" fill="{C["white"]}"/>'
    b += f'<rect width="800" height="600" fill="{C["blue"]}"/>' + mark(400 - 180 * MW / MH, 120, 360, C["white"])
    b += horizontal(800 + (800 - horizontal_width(112)) / 2, 244, 112, C["blue"], C["ink"])
    b += f'<rect y="600" width="800" height="400" fill="{C["ink"]}"/>'
    b += horizontal((800 - horizontal_width(92)) / 2, 754, 92, C["white"], C["white"])
    for i, k in enumerate(COLORS):
        line = f' stroke="#D9E0EA"' if k in ("white", "mist") else ""
        x, y = 800 + 266.67 * (i % 3), 600 + 200 * (i // 3)
        b += f'<rect x="{x:.2f}" y="{y}" width="266.67" height="200" fill="{C[k]}"{line}/>'
    write("guidelines/overview.svg", svg(W, H, b, "JSONBro logo, lockups and palette"))
    png("guidelines/overview.svg", "guidelines/overview.png", W, H)
    # Clear space: a quarter of the mark's height on every side.
    h, q = 200, 50
    w = horizontal_width(h)
    b = f'<rect width="{w + 2 * q + 80:.1f}" height="380" fill="{C["mist"]}"/><g transform="translate(40 40)">'
    b += f'<rect width="{w + 2 * q:.1f}" height="{h + 2 * q}" fill="{C["white"]}" stroke="{C["blue"]}" stroke-dasharray="6 6"/>'
    b += f'<rect x="{q}" y="{q}" width="{w:.1f}" height="{h}" fill="none" stroke="{C["sky"]}"/>'
    b += "".join(f'<rect x="{x:.1f}" y="{y}" width="{q}" height="{q}" fill="{C["sky"]}" opacity=".3"/>'
                 for x in (0, w + q) for y in (0, h + q))
    b += horizontal(q, q, h, C["blue"], C["ink"]) + "</g>"
    write("guidelines/clear-space.svg", svg(w + 2 * q + 80, 380, b, "Clear space around the logo"))
    png("guidelines/clear-space.svg", "guidelines/clear-space.png", 1400)


def previews():
    """Small pictures for the README, each on its own background so they read in light and dark GitHub."""
    grounds = {"white": (C["white"], C["blue"], C["ink"]), "ink": (C["ink"], C["white"], C["white"]),
               "blue": (C["blue"], C["white"], C["white"])}
    for ground, (fill, m, w) in grounds.items():
        W, H = 640, 300
        bg = f'<rect width="{W}" height="{H}" fill="{fill}"/>'
        h = 84
        write(f"guidelines/preview/horizontal-{ground}.svg",
              svg(W, H, bg + horizontal((W - horizontal_width(h)) / 2, (H - h) / 2, h, m, w), f"Horizontal logo on {ground}"))
        h, size, gap = 104, 62, 22
        top = (H - h - gap - height(WORD, size)) / 2
        write(f"guidelines/preview/stacked-{ground}.svg",
              svg(W, H, bg + mark((W - h * MW / MH) / 2, top, h, m)
                  + text(WORD, (W - width(WORD, size)) / 2, top + h + gap, size, w), f"Stacked logo on {ground}"))
        h = 150
        write(f"guidelines/preview/mark-{ground}.svg",
              svg(W, H, bg + mark((W - h * MW / MH) / 2, (H - h) / 2, h, m), f"Mark on {ground}"))
    for k in COLORS:
        write(f"guidelines/preview/color-{k}.svg",
              svg(160, 72, f'<rect x=".5" y=".5" width="159" height="71" rx="8" fill="{C[k]}" stroke="#8A97A8" stroke-opacity=".5"/>', k.capitalize()))


if __name__ == "__main__":
    for tool in ("resvg", "magick"):
        if not shutil.which(tool):
            raise SystemExit(f"{tool} is required: brew install {'imagemagick' if tool == 'magick' else tool}")
    for step in (logos, icons, social, org_banner, tokens, overview, previews):
        step()
    print("Built the kit in", ROOT)
