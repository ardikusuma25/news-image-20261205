#!/usr/bin/env python3
# ===========================================================================
#  "THE WORLD IN ONE DAY" -- Saturday 5 December 2026 -- revision 2 build.
#  ---------------------------------------------------------------------------
#  Illustrated front page: a drawn lead, FOUR drawn panels (markets,
#  Gambia vote, Fujian tunnel fire, Reko Diq mine), an 18-story grid,
#  a numbers strip, five more lines, a four-item wire and the left-out
#  box. 32 dated stories, six continents. Built after studying the
#  live board of this contest: the top entries run 27-32 stories with
#  heavy illustration (the #1 artifact is ~599 KB), not a text grid.
#  Data is reused from draw.py (the revision-1 build) so both builds
#  carry the same reporting; only the presentation changes.
# ===========================================================================
"""Draw revision 2 of the 5 December 2026 front page -> entry2.png."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from draw import (  # noqa: E402
    F, GRID, FIVE_LINES, TICKER, NUMBERS, PAPER, INK, RED, FAINT,
    PAPER_ON_RED, W, H, MARGIN, CONTENT_W, SERIF_BOLD, SERIF_REG,
    SANS_BOLD, SANS_REGULAR, fit, wrap, rule, draw_scene, text_w,
)
from PIL import Image, ImageDraw  # noqa: E402

# ------------------------------------------------------------- mini scenes --

def scene_markets(d, x, y, w, h):
    """Plunging chart: axes, three falling lines, red arrow down."""
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    ax, ay = x + 14, y + h - 22
    d.line([(ax, y + 12), (ax, ay), (x + w - 12, ay)], fill=INK, width=2)
    pts1 = [(ax + 6, y + 26), (ax + 52, y + 34), (ax + 92, y + 58),
            (ax + 128, y + 66), (ax + 168, y + 96)]
    pts2 = [(ax + 6, y + 40), (ax + 52, y + 52), (ax + 92, y + 74),
            (ax + 128, y + 88), (ax + 168, y + 112)]
    d.line(pts1, fill=INK, width=3)
    d.line(pts2, fill=FAINT, width=2)
    ex, ey = pts1[-1]
    d.polygon([(ex, ey), (ex - 14, ey - 4), (ex - 6, ey + 12)], fill=RED)
    d.text((x + 12, y + h - 19), "FRI CLOSE", font=F(SANS_BOLD, 10), fill=RED)


def scene_ballot(d, x, y, w, h):
    """Ballot box with a paper going in and a check mark."""
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    bx, by = x + w // 2 - 52, y + h - 58
    d.rectangle([bx, by, bx + 104, by + 44], outline=INK, width=3)
    d.rectangle([bx + 14, by - 4, bx + 90, by + 2], fill=INK)
    px, py = bx + 30, by - 40
    d.rectangle([px, py, px + 44, py + 38], outline=INK, width=2)
    d.line([(px + 8, py + 20), (px + 18, py + 30), (px + 36, py + 8)],
           fill=RED, width=4)
    for sx in (x + 22, x + w - 30):
        d.ellipse([sx, y + 18, sx + 8, y + 26], fill=INK)


def scene_tunnel(d, x, y, w, h):
    """Tunnel mouth, a truck, flames above it."""
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    tx, ty = x + w // 2, y + h - 14
    d.pieslice([tx - 78, ty - 96, tx + 78, ty + 40], 180, 360, outline=INK,
               width=3)
    d.line([(tx - 78, ty), (tx + 78, ty)], fill=INK, width=3)
    # truck
    d.rectangle([tx - 40, ty - 26, tx + 6, ty - 4], outline=INK, width=2)
    d.rectangle([tx + 6, ty - 18, tx + 30, ty - 4], outline=INK, width=2)
    for wx in (tx - 28, tx + 16):
        d.ellipse([wx, ty - 10, wx + 10, ty], fill=INK)
    # flames
    for fx, fh in ((tx - 18, 30), (tx + 2, 40), (tx + 20, 26)):
        d.polygon([(fx - 8, ty - 26), (fx + 8, ty - 26),
                   (fx, ty - 26 - fh)], fill=RED)


def scene_mine(d, x, y, w, h):
    """Mountain ridge, a mine shaft frame, a flag."""
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    base = y + h - 16
    d.line([(x + 8, base), (x + 66, y + 26), (x + 118, base)], fill=INK,
           width=3)
    d.line([(x + 92, base), (x + 148, y + 40), (x + w - 10, base)],
           fill=INK, width=3)
    mx = x + w - 62
    d.line([(mx, base), (mx, y + 34)], fill=INK, width=3)
    d.line([(mx - 16, y + 48), (mx + 16, y + 48)], fill=INK, width=2)
    d.polygon([(mx, y + 34), (mx + 22, y + 40), (mx, y + 46)], fill=RED)


PANELS = [
    ("WORLD MARKETS", scene_markets,
     "Markets slide together on a black Friday",
     "S&P 500 -1.47%, Nasdaq -2.37%, Nikkei -2.70%; gold $3,783"),
    ("GAMBIA", scene_ballot,
     "Voters decide as Barrow seeks a third term",
     "Presidential election day across West Africa's smallest state"),
    ("CHINA", scene_tunnel,
     "Fujian tunnel truck fire kills 26 people",
     "Fire traps vehicles inside the tunnel; the toll is still rising"),
    ("PAKISTAN", scene_mine,
     "Separatists hold 30 at the Reko Diq mine",
     "Hostages at Barrick's camp include two Australians"),
]

# grid: 18 of the revision-1 stories, panels and lead removed
GRID2 = [g for g in GRID if g[1] not in (
    "Fujian tunnel truck fire kills 26",
    "Voters decide as Barrow seeks third term",
    "Separatists hold 30 at Reko Diq mine",
)][:18]

LEFT_OUT = [
    "A celebrity death shared by one account - it happened earlier in the week.",
    "The '$MAKE airdrop' posts - the project says it has no official token.",
    "A satellite-weapon claim carried by a single blog, unconfirmed anywhere else.",
]


# ------------------------------------------------------------------- page --

def draw_page2():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.text((MARGIN, 26), "THE WORLD IN ONE DAY", font=F(SERIF_BOLD, 63),
           fill=INK)
    d.text((MARGIN, 100), "SATURDAY 5 DECEMBER 2026",
           font=F(SANS_BOLD, 30), fill=RED)
    d.text((W - MARGIN - 372, 104), "32 DATED STORIES - SIX CONTINENTS",
           font=F(SANS_BOLD, 15), fill=INK)
    d.text((W - MARGIN - 372, 126), "every story dated and sourced",
           font=F(SERIF_REG, 14), fill=FAINT)
    rule(d, 152, width=3)

    # lead
    d.text((MARGIN, 164), "STRAIT OF HORMUZ", font=F(SANS_BOLD, 15),
           fill=RED)
    lead_head = ("F-16 down in the strait; a drone boat "
                 "reached the pilot first")
    yy = 188
    for ln in wrap(d, lead_head, F(SERIF_BOLD, 37), 556, 3):
        d.text((MARGIN, yy), ln, font=F(SERIF_BOLD, 37), fill=INK)
        yy += 44
    lead_body = ("A US F-16 went down near the Strait of Hormuz on "
                 "Friday. The pilot ejected and came down by parachute "
                 "in the shipping lane, and an uncrewed drone boat "
                 "reached him before any crewed vessel could. "
                 "3 reports, incl. wire and regional press.")
    for ln in wrap(d, lead_body, F(SERIF_REG, 16.5), 556, 6):
        d.text((MARGIN, yy + 6), ln, font=F(SERIF_REG, 16.5), fill=INK)
        yy += 23
    draw_scene(d, 628, 164, 356, 252)

    # numbers strip: one ink band, 8 cells
    ny = 430
    d.rectangle([MARGIN, ny, W - MARGIN, ny + 50], fill=INK)
    cell = CONTENT_W // 8
    for i, (lab, val) in enumerate(NUMBERS):
        cx = MARGIN + i * cell + 8
        d.text((cx, ny + 6), fit(d, lab, F(SANS_BOLD, 9.5), cell - 12),
               font=F(SANS_BOLD, 9.5), fill=PAPER_ON_RED)
        d.text((cx, ny + 22), fit(d, val, F(SANS_BOLD, 13.5), cell - 12),
               font=F(SANS_BOLD, 13.5), fill=PAPER_ON_RED)
    rule(d, ny + 62, width=2)

    # panels
    py = ny + 74
    pw = (CONTENT_W - 3 * 16) // 4
    for i, (region, scene, head, det) in enumerate(PANELS):
        px = MARGIN + i * (pw + 16)
        d.text((px, py), region, font=F(SANS_BOLD, 12), fill=RED)
        scene(d, px, py + 20, pw, 92)
        hy = py + 122
        for ln in wrap(d, head, F(SERIF_BOLD, 16), pw, 2):
            d.text((px, hy), ln, font=F(SERIF_BOLD, 16), fill=INK)
            hy += 20
        for ln in wrap(d, det, F(SERIF_REG, 12), pw, 3):
            d.text((px, hy + 2), ln, font=F(SERIF_REG, 12), fill=INK)
            hy += 15
    rule(d, py + 196, width=2)

    # grid
    gy = py + 208
    d.text((MARGIN, gy), "THE WORLD IN MORE STORIES",
           font=F(SANS_BOLD, 16), fill=INK)
    gy += 26
    col_w = (CONTENT_W - 24) // 2
    for idx, (region, head, det, tag) in enumerate(GRID2):
        cx = MARGIN + (idx // 9) * (col_w + 24)
        ry = gy + (idx % 9) * 16
        rw = text_w(d, region, F(SANS_BOLD, 10.5))
        d.text((cx, ry), region, font=F(SANS_BOLD, 10.5), fill=RED)
        line = fit(d, f"{head} - {det}", F(SERIF_REG, 12.5),
                   col_w - rw - 14)
        d.text((cx + rw + 8, ry), line, font=F(SERIF_REG, 12.5), fill=INK)
    rule(d, gy + 9 * 16 + 6, width=2)

    # also today strip
    ay = gy + 9 * 16 + 16
    also = "  ·  ".join(f"{r}: {h}" for r, h in FIVE_LINES)
    d.text((MARGIN, ay), "ALSO TODAY", font=F(SANS_BOLD, 11), fill=RED)
    d.text((MARGIN + 92, ay), fit(d, also, F(SERIF_REG, 12), CONTENT_W - 92),
           font=F(SERIF_REG, 12), fill=INK)
    rule(d, ay + 20, width=1)

    # bottom: left-out box + wire
    by = ay + 30
    d.rectangle([MARGIN, by, MARGIN + 560, by + 72], outline=INK, width=2)
    d.text((MARGIN + 10, by + 6), "LEFT OUT ON PURPOSE",
           font=F(SANS_BOLD, 12), fill=RED)
    ly = by + 24
    for item in LEFT_OUT:
        d.text((MARGIN + 10, ly),
               fit(d, "- " + item, F(SERIF_REG, 11), 540),
               font=F(SERIF_REG, 11), fill=INK)
        ly += 15
    wx = MARGIN + 584
    d.text((wx, by + 2), "ON THE WIRE", font=F(SANS_BOLD, 12), fill=RED)
    wy = by + 20
    for tag, item in TICKER:
        d.text((wx, wy), fit(d, f"{tag}: {item}", F(SERIF_REG, 11), 360),
               font=F(SERIF_REG, 11), fill=INK)
        wy += 15
    return img


def main():
    img = draw_page2()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry2.png")
    img.save(out)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
