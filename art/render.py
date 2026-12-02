#!/usr/bin/env python3
"""Render Sundai Linux's artwork from the Sundai logo files in ../brand.

    ./art/render.py            # writes logo.png, menu-sundai.png, wordmark-*.png, wallpaper-*.jpg,
                               # and social-preview.png (the repository's card on GitHub, 1280x640)

The Sundai mark and the SUNDAI wordmark are Sundai's own artwork (brand/,
from the brand kit at sundai.foundation/brandbook), drawn here at their own
proportions and never redrawn: the mark is the kit's vector file, the wordmark
is the kit's six paths. This script only places them on a page: a tile for the
egg's icon, a poster for each wallpaper.

Needs a Mac with Google Chrome (the pages are drawn by Chrome, headless) and
`sips` (the JPEG and the 64 px icon). Nothing here runs inside the egg.
"""
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")

# Sundai's palette, read out of the logo files: the mark's gradient runs
# blue, pink, yellow; the wordmark's AI is gold; the light logo is navy.
BLUE, PINK, YELLOW, GOLD, NAVY = "#2CA8DE", "#ED75AF", "#FFE600", "#F7B44F", "#151C3F"
NIGHT, PAPER = "#0B0D1C", "#FBF8F3"

# The SUNDAI wordmark: the six paths of brand/sundai_noclub_dark_horizontal.svg
# (viewBox 0 0 673 230; the mark sits in the first 220 units).
LETTERS = [
    "M287 148.728V136.07H335.07V124.693H299.017V112.676H287V100.017H299.017V88H347.728V100.658H299.658V112.035H335.711V124.052H347.728V136.711H335.711V148.728H287Z",
    "M372.014 148.728V136.711H359.996V88H372.655V136.07H408.066V88H420.724V136.711H408.707V148.728H372.014Z",
    "M435.262 148.728V100.017H447.279V88H483.972V100.017H495.99V148.728H483.331V100.658H447.92V148.728H435.262Z",
    "M523.185 136.07H558.596V100.658H523.185V136.07ZM510.527 148.728V88H559.237V100.017H571.255V136.711H559.237V148.728H510.527Z",
]
LETTERS_AI = [
    "M597.668 112.035H633.079V100.658H597.668V112.035ZM585.01 148.728V100.017H597.027V88H633.72V100.017H645.738V148.728H633.079V124.693H597.668V148.728H585.01Z",
    "M660.275 148.728V88H672.933V148.728H660.275Z",
]


def lockup(scheme, scale, left, top):
    """The horizontal logo without "Club": the mark, then SUNDAI. `scheme`
    is the page it sits on: the kit's "dark" files are the ones for a dark page."""
    ink = "#FFFFFF" if scheme == "dark" else NAVY
    mark = "file://" + os.path.join(ROOT, "brand", f"sundai_logo_{scheme}.svg")
    paths = "".join(f'<path d="{d}" fill="{ink}"/>' for d in LETTERS)
    paths += "".join(f'<path d="{d}" fill="{GOLD}"/>' for d in LETTERS_AI)
    return (f'<div style="position:absolute;left:{left}px;top:{top}px;width:673px;height:230px;'
            f'transform:scale({scale});transform-origin:0 0">'
            f'<img src="{mark}" style="position:absolute;left:0;top:0;width:220px;height:230px">'
            f'<svg viewBox="0 0 673 230" width="673" height="230" style="position:absolute;left:0;top:0">{paths}</svg>'
            f'</div>')


def confetti(scheme, width=2560, height=1600, cell=22, count=70, clear=None):
    """A scatter of the mark's square tiles toward the lower right, the same
    every render (a fixed sequence, no clock and no random seed). `clear` is
    a (left, top, right, bottom) box no tile may touch: the words on a card."""
    out, x = [], 20261201
    for _ in range(count):
        vals = []
        for _ in range(4):
            x = (1103515245 * x + 12345) % 2147483648
            vals.append(x / 2147483648)
        u, v, s, c = vals
        # denser toward the corner: both coordinates pushed to the far edge
        px = int((1 - u * u) * width / cell) * cell
        py = int((1 - v * v * 0.9) * height / cell) * cell
        if px < width * 0.47 and py < height * 0.56:
            continue
        size = cell if s < 0.7 else 2 * cell
        if clear and px < clear[2] and px + size > clear[0] and py < clear[3] and py + size > clear[1]:
            continue
        colour = (BLUE, PINK, GOLD, YELLOW)[int(c * 4) % 4]
        alpha = (0.10 + 0.25 * s) if scheme == "dark" else (0.14 + 0.30 * s)
        out.append(f'<div style="position:absolute;left:{px}px;top:{py}px;width:{size}px;height:{size}px;'
                   f'background:{colour};opacity:{alpha:.2f}"></div>')
    return "".join(out)


def wallpaper(scheme):
    dark = scheme == "dark"
    ground = (f"radial-gradient(1500px 1100px at 88% 92%, rgba(237,117,175,.22), transparent 70%),"
              f"radial-gradient(1300px 900px at 6% 4%, rgba(44,168,222,.16), transparent 70%),"
              f"linear-gradient(160deg, {NIGHT}, {NAVY})") if dark else (
              f"radial-gradient(1500px 1100px at 88% 92%, rgba(237,117,175,.26), transparent 70%),"
              f"radial-gradient(1300px 900px at 6% 4%, rgba(44,168,222,.20), transparent 70%),"
              f"linear-gradient(160deg, #FFFFFF, {PAPER})")
    line1, line2 = (BLUE, "#B9C2E6") if dark else ("#1B7FB0", "#4B5380")
    scale, left, top = 1.7, 300, 500
    tx, ty = left + int(287 * scale), top + int(172 * scale)
    return (f'<body style="margin:0;width:2560px;height:1600px;overflow:hidden;position:relative;background:{ground}">'
            f'{confetti(scheme)}{lockup(scheme, scale, left, top)}'
            f'<div style="position:absolute;left:{tx}px;top:{ty}px;font:700 34px Menlo,monospace;'
            f'letter-spacing:9.2px;color:{line1};white-space:nowrap">LINUX FOR SUNDAY HACKS</div>'
            f'<div style="position:absolute;left:{tx}px;top:{ty + 62}px;font:400 20px Menlo,monospace;'
            f'letter-spacing:4.7px;color:{line2};white-space:nowrap">A WHOLE COMPUTER, SEALED INSIDE AN EGG.</div>'
            f'</body>')


def social():
    """The repository's social preview (GitHub: 1280x640, with the edges kept
    clear because a card is cropped differently from place to place): the
    logo and the two lines of the wallpaper, centred, and who it is built with."""
    ground = (f"radial-gradient(760px 520px at 90% 96%, rgba(237,117,175,.24), transparent 70%),"
              f"radial-gradient(660px 460px at 5% 2%, rgba(44,168,222,.18), transparent 70%),"
              f"linear-gradient(160deg, {NIGHT}, {NAVY})")
    scale = 1.18
    left, top = (1280 - int(673 * scale)) // 2, 138
    tx, ty = left + int(287 * scale), top + int(172 * scale)
    return (f'<body style="margin:0;width:1280px;height:640px;overflow:hidden;position:relative;background:{ground}">'
            f'{confetti("dark", 1280, 640, 14, 90, clear=(220, 110, 1060, 600))}{lockup("dark", scale, left, top)}'
            f'<div style="position:absolute;left:{tx}px;top:{ty}px;font:700 23px Menlo,monospace;'
            f'letter-spacing:6.6px;color:{BLUE};white-space:nowrap">LINUX FOR SUNDAY HACKS</div>'
            f'<div style="position:absolute;left:{tx}px;top:{ty + 44}px;font:400 14px Menlo,monospace;'
            f'letter-spacing:3.2px;color:#B9C2E6;white-space:nowrap">A WHOLE COMPUTER, SEALED INSIDE AN EGG.</div>'
            f'<div style="position:absolute;left:0;right:0;top:520px;text-align:center;font:400 17px Menlo,monospace;'
            f'letter-spacing:2.4px;color:#8E97C4;white-space:nowrap">VS CODE · CLAUDE · CODEX · GIT · PYTHON · NODE · DOCKER</div>'
            f'<div style="position:absolute;left:0;right:0;top:556px;text-align:center;font:700 15px Menlo,monospace;'
            f'letter-spacing:2.4px;color:{GOLD};white-space:nowrap">RUNS WITH EGG RUN · EGGRUN.AI</div>'
            f'</body>')


def tile():
    """The egg's icon: the mark on a night tile, corners at the app-icon ratio."""
    mark = "file://" + os.path.join(ROOT, "brand", "sundai_logo_dark.svg")
    return (f'<body style="margin:0;width:512px;height:512px;overflow:hidden;background:transparent">'
            f'<div style="width:512px;height:512px;border-radius:115px;position:relative;'
            f'background:linear-gradient(160deg, {NIGHT}, {NAVY})">'
            f'<img src="{mark}" style="position:absolute;left:83px;top:75px;width:346px;height:362px"></div></body>')


def wordmark(scheme):
    return (f'<body style="margin:0;width:1346px;height:460px;overflow:hidden;background:transparent;position:relative">'
            f'{lockup(scheme, 2, 0, 0)}</body>')


def shoot(html, width, height, out, scratch):
    page = os.path.join(scratch, os.path.basename(out) + ".html")
    with open(page, "w") as f:
        f.write("<!doctype html><meta charset=utf-8>" + html)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    "--force-device-scale-factor=1", "--default-background-color=00000000",
                    f"--user-data-dir={os.path.join(scratch, 'profile')}",
                    f"--window-size={width},{height}", f"--screenshot={out}", "file://" + page],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def main():
    if not os.path.exists(CHROME):
        sys.exit(f"render: no Chrome at {CHROME} (set CHROME=)")
    scratch = tempfile.mkdtemp(prefix="sundai-art-")
    try:
        shoot(tile(), 512, 512, os.path.join(ROOT, "logo.png"), scratch)
        shoot(social(), 1280, 640, os.path.join(ROOT, "social-preview.png"), scratch)
        subprocess.run(["sips", "-z", "64", "64", os.path.join(ROOT, "logo.png"),
                        "--out", os.path.join(ROOT, "menu-sundai.png")], check=True, stdout=subprocess.DEVNULL)
        for scheme in ("dark", "light"):
            shoot(wordmark(scheme), 1346, 460, os.path.join(ROOT, f"wordmark-{scheme}.png"), scratch)
            png = os.path.join(scratch, f"wallpaper-{scheme}.png")
            shoot(wallpaper(scheme), 2560, 1600, png, scratch)
            subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "90", png,
                            "--out", os.path.join(ROOT, f"wallpaper-{scheme}.jpg")],
                           check=True, stdout=subprocess.DEVNULL)
    finally:
        shutil.rmtree(scratch, ignore_errors=True)
    for name in ("logo.png", "social-preview.png", "menu-sundai.png", "wordmark-dark.png", "wordmark-light.png",
                 "wallpaper-dark.jpg", "wallpaper-light.jpg"):
        print(name, os.path.getsize(os.path.join(ROOT, name)), "bytes")


if __name__ == "__main__":
    main()
