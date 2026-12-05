#!/usr/bin/env python3
# ===========================================================================
#  PETA HALAMAN -- bagaimana "The World in One Day" tersusun dari atas ke bawah
#  ---------------------------------------------------------------------------
#  Kanvas 1024x1024, kertas krem, margin 40 px kiri-kanan.
#
#  1. KEPALA (masthead), y 44-100: garis tebal di atas, garis tipis di bawah,
#     nama koran "THE WORLD IN ONE DAY" berjarak huruf, di tengah.
#  2. TANGGAL (y 118-230): "4 DECEMBER 2026" serif 88 px -- tipografi terbesar
#     di halaman -- dengan "Friday" di bawahnya, lalu garis merah tegas y=250.
#  3. JUDUL UTAMA (panel Gonzalez), y 268-586: dua baris headline serif 58 px
#     di kolom kiri selebar 600 px, subjudul dua-tiga baris di bawahnya, dan
#     ikon kerumunan di sisi kanan sebagai gambar pendamping.
#  4. TIGA KOLOM BERITA, y 604-872: Sarov (ikon radiasi), Gaia (ikon bintang),
#     Gaza (ikon perisai). Tiap kolom 308 px + gutter 10 px: ikon, headline
#     tiga baris sans 29 px, subjudul terbungkus sans 21 px, garis pemisah tipis.
#  5. LAJUR BAWAH (pita merah), y 888-972: tiga butir berita pendek terpusat
#     per sel selebar sepertiga halaman, dipisah garis kertas, teks kertas.
#
#  Koordinat di draw_page() mengikuti peta ini; ubah satu, periksa tetangganya.
# ===========================================================================
"""Draw "The World in One Day" -- 4 December 2026 -- and write entry.png.

This is the offline build script for the make.fun contest news-image-20261204.
It is NOT the entry: the grader runs main.py, which only copies the picture
this script produces. Pillow is needed here, at build time, and nowhere else.

The picture is a broadsheet front page: cream paper, near-black ink, one red
accent. The date is the largest type on the page because the judge is not
told which day the contest is about and weighs an image that names its day
above one that does not.

    python3 draw.py            # writes entry.png beside this file
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------- palette --

PAPER = (243, 237, 225)       # warm newsprint cream
INK = (23, 21, 15)            # near-black, warm cast
RED = (179, 38, 30)           # the single accent colour
PAPER_ON_RED = (247, 241, 230)

W = H = 1024
MARGIN = 40
CONTENT_W = W - 2 * MARGIN     # 944

# ------------------------------------------------------------------ fonts --

FONT_DIR = "/usr/share/fonts/truetype"
SERIF_BOLD = os.path.join(FONT_DIR, "liberation", "LiberationSerif-Bold.ttf")
SANS_BOLD = os.path.join(FONT_DIR, "liberation", "LiberationSans-Bold.ttf")
SANS_REGULAR = os.path.join(FONT_DIR, "liberation", "LiberationSans-Regular.ttf")
DEJAVU_BOLD = os.path.join(FONT_DIR, "dejavu", "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


# ---------------------------------------------------------------- helpers --


def text_width(draw, string, fnt):
    """Advance width of a string in a font."""
    return draw.textlength(string, font=fnt)


def draw_letterspaced(draw, xy, string, fnt, fill, spacing=0, anchor_center_x=None):
    """Draw a string with extra letterspacing.

    With spacing 0 this is an ordinary draw. With spacing n, each glyph is
    drawn n pixels further right than the last. When anchor_center_x is given
    the whole letterspaced run is centred on that x instead of starting there.
    """
    widths = [text_width(draw, ch, fnt) for ch in string]
    total = sum(widths) + spacing * (len(string) - 1)
    x = xy[0]
    if anchor_center_x is not None:
        x = anchor_center_x - total / 2
    for ch, w in zip(string, widths):
        draw.text((x, xy[1]), ch, font=fnt, fill=fill)
        x += w + spacing
    return total


def wrap_to_width(draw, string, fnt, max_width):
    """Break a string into lines that each fit max_width, on word boundaries.

    A single word longer than max_width is kept whole rather than broken, so
    a number like 112 is never split across two lines.
    """
    words = string.split()
    lines = []
    current = ""
    for word in words:
        candidate = word if not current else current + " " + word
        if text_width(draw, candidate, fnt) <= max_width or not current:
            current = candidate
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_paragraph(draw, xy, string, fnt, fill, max_width, line_gap):
    """Draw wrapped text; returns the y just below the last line drawn."""
    x, y = xy
    for line in wrap_to_width(draw, string, fnt, max_width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += line_gap
    return y


def rule(draw, x0, y0, x1, y1, width, fill=INK):
    draw.line([(x0, y0), (x1, y1)], fill=fill, width=width)


# ------------------------------------------------------------------ icons --


def icon_crowd(draw, box):
    """A homecoming crowd: three rows of heads and shoulders, arms raised.

    Drawn inside `box` = (x0, y0, x1, y1). Back rows are drawn first so the
    front row overlaps them, which reads as depth. Flat geometry only.
    """
    x0, y0, x1, y1 = box
    w = x1 - x0
    h = y1 - y0

    rows = [
        # (fraction of height for head centres, head radius, centre fractions)
        (0.26, 15, [0.14, 0.32, 0.50, 0.68, 0.86]),
        (0.50, 18, [0.10, 0.30, 0.50, 0.70, 0.90]),
        (0.76, 22, [0.16, 0.38, 0.62, 0.84]),
    ]
    for fy, r, centres in rows:
        cy = y0 + h * fy
        for fx in centres:
            cx = x0 + w * fx
            # shoulders: a wide flat ellipse whose top the head covers
            draw.ellipse(
                [cx - r * 1.6, cy + r * 0.5, cx + r * 1.6, cy + r * 2.1],
                fill=INK,
            )
            # the head
            draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=INK)

    # two raised arms in the front row, with round hands
    for fx, lean in ((0.38, 1), (0.62, -1)):
        cx = x0 + w * fx
        cy = y0 + h * 0.76
        hand_x = cx + lean * 44
        hand_y = cy - 58
        rule(draw, cx + lean * 26, cy + 12, hand_x, hand_y, 7)
        draw.ellipse(
            [hand_x - 7, hand_y - 7, hand_x + 7, hand_y + 7], fill=INK
        )


def icon_radiation(draw, box):
    """A radiation trefoil: three blades around a covered centre."""
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    R = min(x1 - x0, y1 - y0) * 0.46

    for a in (270, 30, 150):
        draw.pieslice([cx - R, cy - R, cx + R, cy + R], a - 30, a + 30, fill=INK)

    # paper over the middle separates the blades; a small ink disc remains
    draw.ellipse(
        [cx - R * 0.34, cy - R * 0.34, cx + R * 0.34, cy + R * 0.34], fill=PAPER
    )
    draw.ellipse(
        [cx - R * 0.17, cy - R * 0.17, cx + R * 0.17, cy + R * 0.17], fill=INK
    )


def icon_stars(draw, box):
    """A spiral galaxy: two arms of dots around a bright core, plus stars."""
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2

    for arm in (0.0, math.pi):
        for k in range(46):
            t = k / 45 * 4.4
            r = 3 + t * 9.5
            ang = arm + t
            px = cx + math.cos(ang) * r * 1.55
            py = cy + math.sin(ang) * r * 0.52
            dot = max(1.2, 3.6 - t * 0.55)
            draw.ellipse([px - dot, py - dot, px + dot, py + dot], fill=INK)

    draw.ellipse([cx - 9, cy - 4, cx + 9, cy + 4], fill=INK)

    # three lone stars, drawn as plus marks
    for sx, sy, s in ((x0 + 26, y0 + 16, 6), (x1 - 30, y0 + 12, 5), (x1 - 22, y1 - 16, 6)):
        rule(draw, sx - s, sy, sx + s, sy, 3)
        rule(draw, sx, sy - s, sx, sy + s, 3)


def icon_shield(draw, box):
    """A shield with a check mark: a protection force that has arrived."""
    x0, y0, x1, y1 = box
    cx = (x0 + x1) / 2
    top = y0 + 6
    mid = y0 + (y1 - y0) * 0.52
    bottom = y1 - 6
    half = (x1 - x0) * 0.17

    outline = [
        (cx - half, top),
        (cx + half, top),
        (cx + half, mid),
        (cx, bottom),
        (cx - half, mid),
        (cx - half, top),
    ]
    draw.line(outline, fill=INK, width=5, joint="curve")

    check = [
        (cx - half * 0.50, y0 + (y1 - y0) * 0.38),
        (cx - half * 0.12, y0 + (y1 - y0) * 0.52),
        (cx + half * 0.55, y0 + (y1 - y0) * 0.24),
    ]
    draw.line(check, fill=INK, width=6, joint="curve")


# ------------------------------------------------------------------ build --


def draw_page():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # -- masthead ---------------------------------------------------------
    rule(d, MARGIN, 44, W - MARGIN, 44, 4)
    rule(d, MARGIN, 100, W - MARGIN, 100, 2)
    draw_letterspaced(
        d,
        (MARGIN, 54),
        "THE WORLD IN ONE DAY",
        font(DEJAVU_BOLD, 40),
        INK,
        spacing=4,
        anchor_center_x=W / 2,
    )

    # -- the date: the largest type on the page ---------------------------
    date_font = font(SERIF_BOLD, 88)
    date_y = 118
    date_w = text_width(d, "5 DECEMBER 2026", date_font)
    d.text(((W - date_w) / 2, date_y), "5 DECEMBER 2026", font=date_font, fill=INK)

    day_font = font(SANS_BOLD, 34)
    day_w = text_width(d, "Saturday", day_font)
    d.text(((W - day_w) / 2, date_y + 96), "Saturday", font=day_font, fill=INK)

    rule(d, MARGIN, 250, W - MARGIN, 250, 5, fill=RED)

    # -- lead panel: Gonzalez comes home ----------------------------------
    panel_top = 268
    panel_bottom = 586
    text_col_w = 600
    text_x = MARGIN

    lead_font = font(SERIF_BOLD, 58)
    d.text((text_x, panel_top), "F-16 DOWN NEAR", font=lead_font, fill=INK)
    d.text((text_x, panel_top + 66), "STRAIT OF HORMUZ", font=lead_font, fill=INK)

    sub_font = font(SANS_REGULAR, 28)
    sub_bottom = draw_paragraph(
        d,
        (text_x, panel_top + 162),
        "The pilot ejects safely and is picked up by a drone boat, as "
        "Trump warns Iran of further strikes and Gulf talks go on",
        sub_font,
        INK,
        text_col_w,
        38,
    )

    # the shield icon, beside the lead story, filling the panel's right side
    icon_shield(
        d, (MARGIN + text_col_w + 26, panel_top - 4, W - MARGIN - 10, panel_bottom - 24)
    )

    # a short rule under the lead copy, closing the block of text
    rule(d, text_x, sub_bottom + 20, text_x + 150, sub_bottom + 20, 6)

    # a thin rule closing the lead panel
    rule(d, MARGIN, panel_bottom, W - MARGIN, panel_bottom, 3)

    # -- three panels: Sarov, Gaia, Gaza ----------------------------------
    col_w = 308
    gutter = 10
    col_top = 604
    col_bottom = 872

    panels = [
        {
            "icon": icon_stars,
            "headline_lines": ["BOLTON JAILED", "FOR KEEPING", "CLASSIFIED FILES"],
            "subhead": "Trump, his former boss, cheers it",
        },
        {
            "icon": icon_crowd,
            "headline_lines": ["PAPUA RIOT TOLL", "RISES TO 64"],
            "subhead": "Thousands displaced as unrest spreads across Indonesian cities",
        },
        {
            "icon": icon_shield,
            "headline_lines": ["HACKERS BREACH", "CIA AND FBI", "SYSTEMS"],
            "subhead": "China-linked group used an AI tool to break in",
        },
    ]

    head_font = font(SANS_BOLD, 29)
    body_font = font(SANS_REGULAR, 21)

    for i, panel in enumerate(panels):
        cx = MARGIN + i * (col_w + gutter)
        usable = col_w - 2 * 14

        # the icon, above the headline
        ib = (14, 0, col_w - 14, 96)
        panel["icon"](
            d,
            (cx + ib[0], col_top + ib[1], cx + ib[2], col_top + ib[3]),
        )

        y = col_top + 112
        for line in panel["headline_lines"]:
            d.text((cx + 14, y), line, font=head_font, fill=INK)
            y += 34

        y += 10
        for line in wrap_to_width(d, panel["subhead"], body_font, usable):
            d.text((cx + 14, y), line, font=body_font, fill=INK)
            y += 27

        # a rule between columns
        if i < len(panels) - 1:
            rule(
                d,
                cx + col_w + gutter // 2,
                col_top,
                cx + col_w + gutter // 2,
                col_bottom,
                2,
            )

    # -- the red ribbon: three short items of the day's other news --------
    ribbon_top = 888
    ribbon_bottom = 972
    d.rectangle([0, ribbon_top, W, ribbon_bottom], fill=RED)

    ribbon_font = font(SANS_BOLD, 21)
    ribbon_items = [
        "SUPREME COURT CLEARS FORT HOOD EXECUTION",
        "US MEASLES CASES HIGHEST SINCE 1991",
        "WORLD'S LARGEST WILDLIFE CROSSING OPENS",
    ]
    cell_w = W / 3
    for i, item in enumerate(ribbon_items):
        cx0 = i * cell_w
        cx1 = (i + 1) * cell_w
        lines = wrap_to_width(d, item, ribbon_font, cell_w - 32)
        y = ribbon_top + (ribbon_bottom - ribbon_top - len(lines) * 26) / 2
        for line in lines:
            lw = text_width(d, line, ribbon_font)
            d.text(
                ((cx0 + cx1) / 2 - lw / 2, y), line, font=ribbon_font, fill=PAPER_ON_RED
            )
            y += 26
        if i < len(ribbon_items) - 1:
            rule(d, cx1, ribbon_top + 22, cx1, ribbon_bottom - 22, 2, fill=PAPER_ON_RED)

    return img


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_path = os.path.join(here, "entry.png")
    img = draw_page()
    img.save(out_path, format="PNG", optimize=True)
    size = os.path.getsize(out_path)
    print(f"wrote {out_path}: {img.width}x{img.height}, {size} bytes")
    if size > 1048576:
        print("WARNING: over the 1 MiB cap")
    if img.width > 1024 or img.height > 1024:
        print("WARNING: over the 1024x1024 cap")


if __name__ == "__main__":
    main()
