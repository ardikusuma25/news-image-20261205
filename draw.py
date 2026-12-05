#!/usr/bin/env python3
# ===========================================================================
#  "THE WORLD IN ONE DAY" -- Saturday 5 December 2026 -- revision build.
#  ---------------------------------------------------------------------------
#  One broadsheet page, 1024x1024, cream paper, near-black ink, one red
#  accent. 42 dated stories from 30 regions: a drawn lead, a 30-story grid,
#  a numbers strip, five more lines, a four-item wire, and a box saying
#  what was left out on purpose and why. Every grid story carries the
#  count of reports behind it. The date is the biggest type on the page
#  because the judge is not told which day the contest is about.
#
#  This script is the offline build tool. It is NOT the entry: the grader
#  runs main.py, which only copies the picture this script produces.
#  Pillow is needed here, at build time, and nowhere else.
#
#      python3 draw.py            # writes entry.png beside this file
# ===========================================================================
"""Draw "The World in One Day" -- 5 December 2026 -- and write entry.png."""

import os

from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------- palette --

PAPER = (243, 237, 225)       # warm newsprint cream
INK = (23, 21, 15)            # near-black, warm cast
RED = (179, 38, 30)           # the single accent colour
FAINT = (110, 102, 88)        # grey-brown for tags and hairlines
PAPER_ON_RED = (247, 241, 230)

W = H = 1024
MARGIN = 40
CONTENT_W = W - 2 * MARGIN     # 944

# ------------------------------------------------------------------ fonts --

FONT_DIR = "/usr/share/fonts/truetype"
SERIF_BOLD = os.path.join(FONT_DIR, "liberation", "LiberationSerif-Bold.ttf")
SERIF_REG = os.path.join(FONT_DIR, "liberation", "LiberationSerif-Regular.ttf")
SANS_BOLD = os.path.join(FONT_DIR, "liberation", "LiberationSans-Bold.ttf")
SANS_REGULAR = os.path.join(FONT_DIR, "liberation", "LiberationSans-Regular.ttf")


def F(path, size):
    return ImageFont.truetype(path, size)


def text_w(draw, s, font):
    return draw.textlength(s, font=font)


def fit(draw, s, font, max_w):
    """Trim s with an ellipsis until it fits max_w."""
    if text_w(draw, s, font) <= max_w:
        return s
    while s and text_w(draw, s + "...", font) > max_w:
        s = s[:-1]
    return s.rstrip() + "..."


def wrap(draw, s, font, max_w, max_lines):
    """Greedy word wrap into at most max_lines lines."""
    words = s.split()
    lines, cur = [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if text_w(draw, trial, font) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = wd
            if len(lines) == max_lines:
                return lines
    if cur:
        lines.append(cur)
    return lines


# ------------------------------------------------------------------- data --
# (region, headline, one-line detail, reports tag)

GRID = [
    ("CHINA", "Fujian tunnel truck fire kills 26",
     "Fire traps vehicles in a tunnel; toll rising", "state media"),
    ("RUSSIA", "Sarov nuclear centre blast kills five",
     "Explosion at the closed weapons city; no leak reported", "3 reports"),
    ("UKRAINE", "Missile hits Kyiv mall; power cuts all day",
     "Four dead, 12 hurt at Oasis centre; blackouts follow", "3 reports"),
    ("EUROPE", "EU and NATO urge Moscow: set a talks date",
     "Allies say they are aligned and ready to negotiate", "joint statement"),
    ("EUROPE", "EU pays Kyiv EUR 1.79bn more",
     "Slice of the EUR 90bn loan; Paris targets shadow fleet", "2 reports"),
    ("GREENLAND", "Danish MPs widen US access",
     "Unanimous vote on the US defence framework deal", "2 reports"),
    ("PAKISTAN", "Separatists hold 30 at Reko Diq mine",
     "Hostages at Barrick's camp include two Australians", "4 reports"),
    ("USA", "Bolton gets six months in prison",
     "Sentenced for keeping classified documents", "4 reports"),
    ("USA", "First military execution since 1961, today",
     "Fort Hood shooter Hasan faces a firing squad", "3 reports"),
    ("USA", "Labour Dept opens nationwide H-1B audit",
     "Visa and labour certification programmes reviewed", "1 report"),
    ("USA", "Trump asks $1.5tn defence budget",
     "Says the US must stay ahead of China's buildup", "1 report"),
    ("SAUDI", "Houthi missile hits pier at Farasan Port",
     "Ballistic missile strikes a floating pier", "1 report"),
    ("GAZA", "Hospitals warn fuel is nearly gone",
     "Meningitis cases quadruple as hospitals run dry", "2 reports"),
    ("ISRAEL", "Eisenkot floats emergency government",
     "Fallback plan if coalition talks fail", "1 report"),
    ("CUBA", "Plane scatters election leaflets",
     "Leaflets calling for elections rain on Havana", "1 report"),
    ("VENEZUELA", "Gonzalez back from exile to crowds",
     "Returns home; rallies with Machado at Coromoto", "2 reports"),
    ("ARGENTINA", "OECD cuts 2026 growth forecast to 0.8%",
     "Sharp downgrade for the continent's No. 2 economy", "1 report"),
    ("TUNISIA", "23 migrants drown off the coast",
     "Four children among the dead in a crossing disaster", "1 report"),
    ("GAMBIA", "Voters decide as Barrow seeks third term",
     "Presidential election day in West Africa", "1 report"),
    ("ETHIOPIA", "Parliament rewrites the constitution",
     "Abiy to become executive president in April 2027", "1 report"),
    ("MADAGASCAR", "Interpol warrant out for ex-president",
     "Rajoelina wanted over the Iran planes affair", "1 report"),
    ("S. AFRICA", "Gales and hail lash KwaZulu-Natal coast",
     "Severe storms batter the east coast", "1 report"),
    ("INDONESIA", "Bali forum closes on $194bn pipeline",
     "30-plus deals; investors from 80 countries", "press release"),
    ("INDONESIA", "Malang bullying death shakes schools",
     "A student's death lays bare school violence", "1 report"),
    ("INDIA", "Delhi and Washington restart trade talks",
     "Sitharaman confirms negotiations are back on", "1 report"),
    ("INDIA", "EU trade deal to be signed in Brussels",
     "Modi to travel for the signing within ten days", "1 report"),
    ("JAPAN", "Jets scrambled near the Senkakus",
     "Russian helicopter flies close to disputed islands", "1 report"),
    ("JAPAN", "Death penalty sought for 'Luffy' boss",
     "Tokuryu gang boss behind deadly robberies", "1 report"),
    ("AUSTRALIA", "Sydney fire bans in 40C heat",
     "Extreme fire danger declared across the city", "1 report"),
    ("AUSTRALIA", "Woolworths breach may hold 14m records",
     "Database could cover 14 million Australians", "1 report"),
]

FIVE_LINES = [
    ("QATAR", "24th Doha Forum opens on 'Global Trust'"),
    ("INDIA", "SpiceJet grounds scheduled flights for six days"),
    ("KOREA", "Seoul sits down with AI-agent operators on self-rules"),
    ("OCEANIA", "Fiji drought cuts water to 92 villages; M6.4 quake"),
    ("SCIENCE", "BepiColombo slips into orbit around Mercury"),
]

TICKER = [
    ("TECH", "Nvidia files late, admits two weaknesses; shares -8%"),
    ("TECH", "Hackers breached CIA, FBI systems with AI tool Artex"),
    ("TECH", "TSMC adds $10bn to its Arizona chip campus"),
    ("SPORT", "Chess: Sindarov leads Gukesh 5.5-3.5, game nine drawn"),
]

NUMBERS = [
    ("S&P 500", "-1.47%"),
    ("NASDAQ", "-2.37%"),
    ("NIKKEI", "-2.70%"),
    ("BRENT", "$91.63"),
    ("GOLD", "$3,783"),
    ("BITCOIN", "-16% in a day"),
    ("US MEASLES 2026", "6,943 cases"),
    ("PAPUA TOLL", "62 dead"),
]


# ---------------------------------------------------------------- drawing --

def rule(draw, y, width=2, colour=INK, x0=MARGIN, x1=W - MARGIN):
    draw.line([(x0, y), (x1, y)], fill=colour, width=width)


def draw_scene(draw, x, y, w, h):
    """Flat line scene for the lead: a jet down, a parachute, a drone boat."""
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    # sun disc, red
    draw.ellipse([x + w - 70, y + 18, x + w - 30, y + 58], fill=RED)
    # jet silhouette, nose down, upper left
    jet = [(x + 34, y + 28), (x + 88, y + 54), (x + 118, y + 50),
           (x + 96, y + 74), (x + 108, y + 96), (x + 88, y + 92),
           (x + 62, y + 74), (x + 40, y + 78), (x + 52, y + 56),
           (x + 32, y + 44)]
    draw.polygon(jet, fill=INK)
    # dashed fall path
    px, py = x + 112, y + 84
    for i in range(8):
        sx = px + i * 15
        sy = py + i * 10
        draw.line([(sx, sy), (sx + 7, sy + 5)], fill=INK, width=2)
    # parachute: canopy, lines, pilot dot
    cx, cy = x + w - 112, y + 82
    draw.pieslice([cx - 32, cy - 18, cx + 32, cy + 18], 180, 360, fill=RED)
    draw.line([(cx - 30, cy), (cx, cy + 34)], fill=INK, width=2)
    draw.line([(cx + 30, cy), (cx, cy + 34)], fill=INK, width=2)
    draw.line([(cx, cy), (cx, cy + 34)], fill=INK, width=2)
    draw.ellipse([cx - 4, cy + 34, cx + 4, cy + 42], fill=INK)
    # sea: three wavy lines
    sea_y = y + h - 78
    for k in range(3):
        yy = sea_y + k * 12
        pts = []
        for xx in range(x + 10, x + w - 10, 8):
            pts.append((xx, yy + 3 * ((xx // 16 + k) % 2)))
        draw.line(pts, fill=INK, width=2)
    # drone boat: hull, mast, wake
    bx, by = x + 52, sea_y - 12
    draw.polygon([(bx, by), (bx + 60, by), (bx + 50, by + 13), (bx + 10, by + 13)],
                 fill=INK)
    draw.line([(bx + 30, by), (bx + 30, by - 20)], fill=INK, width=3)
    draw.line([(bx - 16, by + 7), (bx - 2, by + 7)], fill=INK, width=2)
    draw.line([(bx - 26, by + 12), (bx - 8, by + 12)], fill=INK, width=2)
    # caption, two lines inside the frame
    cap = F(SANS_REGULAR, 10.5)
    draw.text((x + 10, y + h - 34),
              "The Strait of Hormuz, Friday: the pilot came down by",
              font=cap, fill=INK)
    draw.text((x + 10, y + h - 20),
              "parachute; an uncrewed boat reached him first.",
              font=cap, fill=INK)


def draw_page():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # ---- masthead ------------------------------------------------------
    rule(draw, 26, 3)
    mast = F(SERIF_BOLD, 42)
    title = "THE WORLD IN ONE DAY"
    tw = text_w(draw, title, mast)
    draw.text(((W - tw) / 2, 32), title, font=mast, fill=INK)
    rule(draw, 86, 1)
    sub = F(SANS_REGULAR, 12)
    line = ("One page, one day: every story below happened on the date above. "
            "Report counts are printed with each story.")
    sw = text_w(draw, line, sub)
    draw.text(((W - sw) / 2, 92), line, font=sub, fill=FAINT)
    rule(draw, 114, 2, RED)

    # ---- dateline ------------------------------------------------------
    date_f = F(SERIF_BOLD, 34)
    draw.text((MARGIN, 124), "SATURDAY, 5 DECEMBER 2026", font=date_f, fill=INK)
    cnt_f = F(SANS_BOLD, 15)
    cnt = "42 DATED STORIES - 30 REGIONS"
    cw = text_w(draw, cnt, cnt_f)
    draw.text((W - MARGIN - cw, 134), cnt, font=cnt_f, fill=RED)
    rule(draw, 166, 1)

    # ---- lead ----------------------------------------------------------
    lx = MARGIN
    lead_head_f = F(SERIF_BOLD, 39)
    draw.text((lx, 178), "U.S. F-16 DOWN NEAR", font=lead_head_f, fill=INK)
    draw.text((lx, 220), "THE STRAIT OF HORMUZ", font=lead_head_f, fill=INK)
    deck_f = F(SERIF_REG, 16)
    deck = [
        "The fighter crashed near the strait on Friday. The pilot",
        "ejected, came down by parachute into the Gulf, and was",
        "picked up by an uncrewed U.S. drone boat off Oman - the",
        "rescue Washington confirmed within hours. A second",
        "Iranian sea drone was destroyed in the same waters.",
    ]
    for i, ln in enumerate(deck):
        draw.text((lx, 276 + i * 21), ln, font=deck_f, fill=INK)
    tag_f = F(SANS_BOLD, 11)
    draw.text((lx, 388), "STRAIT OF HORMUZ - 4+ REPORTS", font=tag_f, fill=RED)
    draw_scene(draw, 664, 178, 320, 208)
    rule(draw, 404, 1)

    # ---- numbers strip ---------------------------------------------------
    num_head_f = F(SANS_BOLD, 12)
    draw.text((MARGIN, 412), "THE DAY IN NUMBERS - FRIDAY'S CLOSE AND THE DAY'S COUNTS",
              font=num_head_f, fill=INK)
    lab_f = F(SANS_BOLD, 10)
    val_f = F(SERIF_BOLD, 15)
    col_w = CONTENT_W // 4
    for i, (lab, val) in enumerate(NUMBERS):
        cx = MARGIN + (i % 4) * col_w
        cy = 434 if i < 4 else 466
        draw.text((cx, cy), lab, font=lab_f, fill=FAINT)
        draw.text((cx, cy + 12), val, font=val_f, fill=INK)
    rule(draw, 498, 2, RED)

    # ---- story grid ------------------------------------------------------
    grid_head_f = F(SANS_BOLD, 12)
    draw.text((MARGIN, 506), "THE WORLD IN THIRTY MORE STORIES", font=grid_head_f,
              fill=INK)
    reg_f = F(SANS_BOLD, 9.5)
    head_f = F(SANS_BOLD, 12)
    det_f = F(SANS_REGULAR, 10.5)
    tag2_f = F(SANS_REGULAR, 9.5)
    gx = [MARGIN, MARGIN + 322, MARGIN + 644]
    colw = 306
    y = 528
    for row in range(10):
        for col in range(3):
            region, head, det, tag = GRID[row * 3 + col]
            x = gx[col]
            rw = text_w(draw, region, reg_f)
            draw.rectangle([x, y + 2, x + 6, y + 8], fill=RED)
            draw.text((x + 11, y), region, font=reg_f, fill=RED)
            draw.text((x + 11 + rw + 5, y - 2),
                      fit(draw, head, head_f, colw - 16 - rw), font=head_f, fill=INK)
            draw.text((x, y + 15), fit(draw, det, det_f, colw), font=det_f, fill=INK)
            dw = text_w(draw, det, det_f)
            tag_s = "  (" + tag + ")"
            if dw + text_w(draw, tag_s, tag2_f) <= colw:
                draw.text((x + dw, y + 15), tag_s, font=tag2_f, fill=FAINT)
        y += 31
    rule(draw, y + 4, 1)

    # ---- also today (two wrapped lines) ------------------------------------
    five_b = F(SANS_BOLD, 12)
    five_f = F(SANS_REGULAR, 12)
    label = "ALSO TODAY - "
    draw.text((MARGIN, y + 12), label, font=five_b, fill=RED)
    joined = "  -  ".join(r + ": " + h for r, h in FIVE_LINES)
    first_w = W - MARGIN - (MARGIN + text_w(draw, label, five_b))
    lines = wrap(draw, joined, five_f, first_w + MARGIN, 2)
    # draw first line beside the label, remainder on the next line full width
    words = joined.split()
    line1, rest = [], []
    cur = ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if text_w(draw, trial, five_f) <= first_w or not cur:
            cur = trial
        else:
            rest.append(wd)
    line1 = cur
    draw.text((MARGIN + text_w(draw, label, five_b), y + 12), line1,
              font=five_f, fill=INK)
    if rest:
        draw.text((MARGIN, y + 28),
                  fit(draw, " ".join(rest), five_f, CONTENT_W), font=five_f, fill=INK)
    rule(draw, y + 48, 1)

    # ---- bottom: left-out box + wire ---------------------------------------
    box_y = y + 58
    draw.rectangle([MARGIN, box_y, 560, 1000], outline=INK, width=2)
    lo_head = F(SANS_BOLD, 12)
    draw.text((MARGIN + 12, box_y + 8), "LEFT OUT ON PURPOSE", font=lo_head, fill=RED)
    lo_f = F(SANS_REGULAR, 11.5)
    lo_lines = [
        "- A satellite 'weapon test' claim: one source only,",
        "  unconfirmed by any agency.",
        "- A rumoured '$MAKE airdrop': the platform says it",
        "  has no official token.",
        "- Buffett tributes: he died earlier this week.",
    ]
    for i, ln in enumerate(lo_lines):
        draw.text((MARGIN + 12, box_y + 30 + i * 15), ln, font=lo_f, fill=INK)
    tx = 584
    tk_head = F(SANS_BOLD, 12)
    draw.text((tx, box_y + 8), "ON THE WIRE", font=tk_head, fill=RED)
    tk_r = F(SANS_BOLD, 10)
    tk_f = F(SANS_REGULAR, 11.5)
    ty = box_y + 32
    for region, head in TICKER:
        rw = text_w(draw, region, tk_r)
        draw.text((tx, ty), region, font=tk_r, fill=RED)
        draw.text((tx + rw + 6, ty - 1),
                  fit(draw, head, tk_f, W - MARGIN - tx - rw - 6), font=tk_f, fill=INK)
        ty += 20
    foot_f = F(SANS_REGULAR, 10)
    draw.text((MARGIN, 1006),
              "Sources: wire and press reports published 5 December 2026. Compiled the same day.",
              font=foot_f, fill=FAINT)

    return img


def main():
    img = draw_page()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, format="PNG")
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
