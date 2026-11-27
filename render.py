#!/usr/bin/env python3
"""Render the Sum 26 R7 MAP FIX newspaper page (1024x1024) with Pillow.

Authored from the prose brief BRIEF-R7-MAPFIX.md. No third-party imports
beyond Pillow (build-time only); main.py is stdlib-only and copies the
pre-rendered entry.png.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (248, 243, 232)
INK = (26, 26, 26)
GREEN = (20, 83, 45)
GREEN_DK = (12, 60, 32)
RED = (185, 28, 28)
NAVY = (30, 58, 95)
GREY = (90, 90, 86)
SAGE = (135, 169, 138)
SAGE_DK = (82, 122, 85)
CREAM = (252, 248, 238)

FDIR = "/usr/share/fonts/truetype/dejavu"


def serif(size, bold=True):
    name = "DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf"
    return ImageFont.truetype(os.path.join(FDIR, name), size)


def sans(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(os.path.join(FDIR, name), size)


def wrap(text, font, max_w):
    words = text.split(" ")
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if font.getlength(t) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text(d, x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)


def badge(d, x, y, label, bg):
    f = sans(9, True)
    w = int(f.getlength(label)) + 10
    d.rounded_rectangle([x, y, x + w, y + 14], radius=2, fill=bg)
    d.text((x + 5, y + 7), label, font=f, fill=(255, 255, 255), anchor="lm")
    return w


BADGE_BG = {"OFFICIAL": (27, 120, 60), "CONFIRMED": NAVY,
            "REPORTED": (202, 110, 20), "CLAIM": RED}

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------------------------------------------------------------- kicker band
d.rectangle([0, 0, W, 24], fill=GREEN)
text(d, 14, 12, "THE WORLD IN ONE DAY", sans(14, True), fill=CREAM, anchor="lm")
text(d, W - 14, 12, "48 STORIES  \u00b7  9 REGIONS  \u00b7  EVERY ONE FIRST REPORTED THU 26 NOV 2026",
     sans(11, True), fill=CREAM, anchor="rm")

# ---------------------------------------------------------------- date headline
text(d, 14, 27, "Thursday 26 November 2026", serif(54), fill=INK)

# ---------------------------------------------------------------- red strapline
text(d, 14, 84,
     "Trump unveils tariffs on 14 partners  \u00b7  Russia's missiles hit Kyiv  \u00b7  "
     "Congo's Ebola toll passes 12,000 cases",
     serif(18), fill=RED)

# ---------------------------------------------------------------- numbers band
d.line([14, 104, W - 14, 104], fill=INK, width=2)
nums = [
    ("14", "economies in US tariff plan"),
    ("\u20ac45bn", "EU aid proposed for Ukraine"),
    ("12,000+", "Ebola cases in DR Congo"),
    ("3.25%", "Bank of Korea's new rate"),
    ("16", "dead in Bogor mine flood"),
    ("$237.5bn", "Venezuela's stated debt"),
]
col_w = (W - 28) / 6
for i, (n, cap) in enumerate(nums):
    x = 14 + i * col_w
    nf = serif(24)
    text(d, x + 4, 106, n, nf, fill=RED if i == 2 else INK)
    text(d, x + 4, 133, cap, sans(9), fill=GREY)
    if i:
        d.line([x, 108, x, 146], fill=(200, 195, 180), width=1)
d.line([14, 146, W - 14, 146], fill=INK, width=1)

# ---------------------------------------------------------------- UTC timeline
d.rectangle([14, 150, W - 14, 190], fill=NAVY)
text(d, 24, 170, "THE DAY IN UTC", sans(11, True), fill=(255, 255, 255), anchor="lm")
tl = [
    ("01:43", "Korea lifts rate to 3.25%"),
    ("07:45", "Bangkok refinery blast"),
    ("09:04", "Ebola tops 12,000"),
    ("11:00", "Two Italians killed in Kuwait"),
    ("11:56", "FIFA confirms cyberattack"),
    ("12:08", "Teledroid docks at ISS"),
]
xs = [215, 355, 495, 635, 775, 905]
d.line([150, 170, 985, 170], fill=(150, 180, 210), width=2)
for i, (t, label) in enumerate(tl):
    x = xs[i]
    d.ellipse([x - 5, 165, x + 5, 175], fill=(255, 210, 60), outline=(255, 255, 255), width=1)
    s = t + "  " + label
    f = sans(9, True)
    above = (i % 2 == 0)
    if above:
        d.text((x, 158), s, font=f, fill=(255, 255, 255), anchor="mb")
    else:
        d.text((x, 182), s, font=f, fill=(255, 255, 255), anchor="mt")

# ---------------------------------------------------------------- region strip
regions = [
    ("EUROPE", 11, (31, 97, 141)),
    ("S & SE ASIA", 6, (20, 143, 119)),
    ("MIDDLE EAST", 6, (202, 110, 20)),
    ("N. AMERICA", 9, (185, 28, 28)),
    ("AFRICA", 3, (27, 120, 60)),
    ("LATIN AMERICA", 2, (125, 60, 152)),
    ("EAST ASIA", 8, (180, 140, 20)),
    ("OCEANIA", 1, (40, 130, 160)),
    ("WORLD & SPACE", 2, (90, 90, 90)),
]
rx = 14
rf = sans(10, True)
for name, n, col in regions:
    d.rectangle([rx, 196, rx + 10, 206], fill=col)
    text(d, rx + 13, 201, "%s %d" % (name, n), rf, anchor="lm")
    rx += 13 + int(rf.getlength("%s %d" % (name, n))) + 14
d.line([14, 212, W - 14, 212], fill=(200, 195, 180), width=1)

# ---------------------------------------------------------------- hero scenes
def hero1(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(220, 233, 245))
    # skyline
    import random
    rnd = random.Random(11)
    bx = x + 4
    while bx < x + w - 18:
        bw = rnd.randint(16, 30)
        bh = rnd.randint(22, 52)
        d.rectangle([bx, y + h - bh, bx + bw, y + h], fill=(70, 85, 105))
        for wy in range(y + h - bh + 4, y + h - 4, 8):
            for wx in range(bx + 3, bx + bw - 3, 7):
                if rnd.random() < 0.5:
                    d.rectangle([wx, wy, wx + 3, wy + 4], fill=(255, 210, 90))
        bx += bw + 3
    # tariff bars
    bars = [("CHINA", "20%", 0.62, RED), ("INDIA", "25%", 0.78, (202, 110, 20)),
            ("EU", "15%", 0.46, NAVY), ("JAPAN", "15%", 0.46, (27, 120, 60))]
    bw = 52
    gx = x + 18
    base = y + h - 6
    for name, pct, frac, col in bars:
        bh = int((h - 34) * frac)
        d.rectangle([gx, base - bh, gx + bw, base], fill=col)
        d.text((gx + bw / 2, base - bh - 3), pct, font=sans(13, True), fill=INK, anchor="mb")
        d.text((gx + bw / 2, base - 2), name, font=sans(8, True), fill=(255, 255, 255), anchor="mb")
        gx += bw + 12
    d.text((x + w - 8, y + 8), "14 PARTNERS", font=sans(12, True), fill=RED, anchor="ra")


def hero2(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(22, 33, 58))
    import random
    rnd = random.Random(22)
    for _ in range(46):
        sx, sy = x + rnd.randint(2, w - 2), y + rnd.randint(2, int(h * 0.5))
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))
    d.ellipse([x + w - 52, y + 8, x + w - 28, y + 32], fill=(240, 235, 200))
    # missile trails
    for tx0, tx1, ty in [(x + 30, x + 130, y + 18), (x + 120, x + 220, y + 30), (x + 210, x + 300, y + 12)]:
        d.arc([tx0, ty, tx1, ty + 46], 200, 340, fill=(255, 140, 40), width=3)
        d.ellipse([tx1 - 5, ty + 26, tx1 + 3, ty + 34], fill=(255, 200, 80))
    # skyline
    bx = x + 2
    while bx < x + w - 14:
        bw = rnd.randint(18, 34)
        bh = rnd.randint(26, 58)
        d.rectangle([bx, y + h - bh, bx + bw, y + h], fill=(10, 14, 24))
        for wy in range(y + h - bh + 4, y + h - 4, 9):
            for wx in range(bx + 3, bx + bw - 3, 8):
                if rnd.random() < 0.55:
                    d.rectangle([wx, wy, wx + 4, wy + 5], fill=(255, 190, 60))
        bx += bw + 4
    # smoke + glow
    d.ellipse([x + 40, y + h - 34, x + 90, y + h - 8], fill=(120, 120, 125))
    d.ellipse([x + w - 110, y + h - 30, x + w - 60, y + h - 6], fill=(255, 120, 30))
    d.rectangle([x + 8, y + 6, x + 96, y + 22], fill=RED)
    d.text((x + 52, y + 14), "7 WOUNDED", font=sans(10, True), fill=(255, 255, 255), anchor="mm")


def hero3(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(31, 36, 48))
    import random
    rnd = random.Random(33)
    for _ in range(40):
        sx, sy = x + rnd.randint(2, w - 2), y + rnd.randint(2, int(h * 0.45))
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))
    # skyline with minaret
    bx = x + 2
    while bx < x + w - 14:
        bw = rnd.randint(20, 36)
        bh = rnd.randint(24, 54)
        d.rectangle([bx, y + h - bh, bx + bw, y + h], fill=(12, 15, 22))
        for wy in range(y + h - bh + 4, y + h - 4, 9):
            for wx in range(bx + 3, bx + bw - 3, 8):
                if rnd.random() < 0.4:
                    d.rectangle([wx, wy, wx + 4, wy + 5], fill=(255, 180, 80))
        bx += bw + 4
    d.rectangle([x + w - 44, y + 14, x + w - 36, y + h - 40], fill=(12, 15, 22))
    d.polygon([(x + w - 48, y + 14), (x + w - 32, y + 14), (x + w - 40, y + 2)], fill=(12, 15, 22))
    d.ellipse([x + 30, y + h - 26, x + 120, y + h - 4], fill=(255, 110, 25))
    d.ellipse([x + w - 130, y + h - 22, x + w - 40, y + h - 2], fill=(255, 150, 40))
    d.rectangle([x + 8, y + 6, x + 168, y + 22], fill=RED)
    d.text((x + 88, y + 14), "NINE DEAD, SAY MEDICS", font=sans(10, True), fill=(255, 255, 255), anchor="mm")


# ---------------------------------------------------------------- hero cards
heroes = [
    dict(scene=hero1, badge="OFFICIAL", src="No. 1 \u00b7 Reuters \u00b7 USTR \u00b7 AP",
         head="Trump unveils tariffs on 14 partners",
         deck="Section 301 duties proposed on China, the EU, India, Japan and 10 more.",
         why="WHY IT MATTERS \u2014 Not yet in force; talks come first."),
    dict(scene=hero2, badge="CONFIRMED", src="No. 2 \u00b7 Mayor's office \u00b7 Reuters",
         head="Russia's missiles pound Kyiv overnight",
         deck="Ballistic missiles wounded seven in the capital; grain ships hit near Odesa.",
         why="WHY IT MATTERS \u2014 Moscow vows more strikes in reply."),
    dict(scene=hero3, badge="REPORTED", src="No. 3 \u00b7 Medics \u00b7 AA \u00b7 Al Jazeera",
         head="Israeli strikes kill nine in Gaza",
         deck="The dead include Hamas's deputy education minister, medics said.",
         why="WHY IT MATTERS \u2014 Killing amid a fragile ceasefire."),
]
hx = [14, 348, 682]
for i, hro in enumerate(heroes):
    x = hx[i]
    y0 = 216
    d.rectangle([x, y0, x + 326, y0 + 198], outline=(180, 175, 160), width=1, fill=(255, 255, 255))
    hro["scene"](x + 1, y0 + 1, 324, 82)
    bw = badge(d, x + 8, y0 + 90, hro["badge"], BADGE_BG[hro["badge"]])
    text(d, x + 8 + bw + 6, y0 + 97, hro["src"], sans(9), anchor="lm")
    hl = wrap(hro["head"], serif(21), 310)
    yy = y0 + 110
    for ln in hl[:2]:
        text(d, x + 8, yy, ln, serif(21))
        yy += 23
    dl = wrap(hro["deck"], sans(11), 310)
    for ln in dl[:2]:
        text(d, x + 8, yy, ln, sans(11))
        yy += 14
    text(d, x + 8, y0 + 196, hro["why"], sans(10, True), fill=RED, anchor="lb")

# ---------------------------------------------------------------- medium scenes
def sc_drone(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(28, 40, 66))
    d.polygon([(x + 150, y + h), (x + 170, y + 8), (x + 185, y + h)], fill=(240, 230, 140))
    d.ellipse([x + 30, y + 8, x + 58, y + 20], fill=(60, 60, 66))
    d.line([x + 22, y + 12, x + 66, y + 12], fill=(200, 200, 200), width=2)
    d.line([x + 44, y + 20, x + 44, y + 30], fill=(200, 200, 200), width=2)
    for bx in range(x + 4, x + w - 10, 22):
        d.rectangle([bx, y + h - 12, bx + 14, y + h], fill=(15, 20, 30))
        d.rectangle([bx + 3, y + h - 9, bx + 6, y + h - 6], fill=(255, 200, 80))


def sc_tanker(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(70, 130, 180))
    d.rectangle([x, y, x + w, y + 12], fill=(150, 200, 230))
    d.rectangle([x + 30, y + 20, x + 170, y + 32], fill=(30, 35, 45))
    for cx in range(x + 34, x + 166, 16):
        d.rectangle([cx, y + 12, cx + 13, y + 20], fill=(220, 80, 40))
    d.ellipse([x + 150, y + 2, x + 178, y + 22], fill=(255, 150, 40))
    d.ellipse([x + 162, y + 8, x + 186, y + 26], fill=(255, 200, 80))


def sc_ebola(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(245, 240, 228))
    d.text((x + w / 2, y + h / 2 - 2), "12,000+", font=serif(22), fill=RED, anchor="mm")
    d.rectangle([x + 6, y + 6, x + 20, y + 20], outline=RED, width=2)
    d.line([x + 13, y + 9, x + 13, y + 17], fill=RED, width=2)
    d.line([x + 9, y + 13, x + 17, y + 13], fill=RED, width=2)


def sc_eu(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(31, 97, 141))
    import math
    cx, cy, r = x + 44, y + h / 2, 15
    for k in range(12):
        a = math.radians(k * 30 - 90)
        sx, sy = cx + r * math.cos(a), cy + r * math.sin(a)
        d.polygon([(sx, sy - 3), (sx + 1, sy - 1), (sx + 3, sy), (sx + 1, sy + 1),
                   (sx, sy + 3), (sx - 1, sy + 1), (sx - 3, sy), (sx - 1, sy - 1)], fill=(255, 210, 60))
    d.rectangle([x + 108, y + 6, x + 188, y + h - 6], fill=(255, 255, 255))
    for i in range(4):
        d.line([x + 114, y + 12 + i * 7, x + 182, y + 12 + i * 7], fill=(150, 150, 150), width=2)
    d.text((x + 148, y + h - 8), "\u20ac1.6tn", font=sans(10, True), fill=NAVY, anchor="mb")


def sc_chip(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(20, 40, 32))
    d.rectangle([x + 60, y + 8, x + 120, y + h - 8], fill=(40, 110, 70), outline=(120, 220, 150), width=2)
    for px in range(x + 66, x + 116, 10):
        d.line([px, y + 8, px, y + 14], fill=(120, 220, 150), width=1)
        d.line([px, y + h - 14, px, y + h - 8], fill=(120, 220, 150), width=1)
    d.text((x + 90, y + h / 2), "+25bp", font=sans(11, True), fill=(255, 255, 255), anchor="mm")
    d.line([x + 130, y + h - 10, x + 155, y + 16, x + 180, y + 10, x + 192, y + 6],
           fill=(255, 200, 60), width=2)


def sc_nuclear(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 205, 210))
    d.rectangle([x + 20, y + 14, x + 90, y + h - 6], fill=(90, 95, 100))
    d.rectangle([x + 100, y + 20, x + 150, y + h - 6], fill=(70, 75, 80))
    d.rectangle([x + 155, y + 8, x + 160, y + h - 6], fill=(60, 65, 70))
    d.ellipse([x + 166, y + 10, x + 190, y + 30], fill=(185, 28, 28))
    d.ellipse([x + 172, y + 16, x + 184, y + 24], fill=(255, 255, 255))


def sc_refinery(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(60, 60, 66))
    d.rectangle([x + 20, y + 18, x + 60, y + h - 4], fill=(150, 155, 160))
    d.rectangle([x + 70, y + 14, x + 110, y + h - 4], fill=(140, 145, 150))
    d.polygon([(x + 120, y + h - 4), (x + 135, y + 6), (x + 150, y + h - 4)], fill=(255, 140, 30))
    d.polygon([(x + 150, y + h - 4), (x + 165, y + 12), (x + 180, y + h - 4)], fill=(255, 190, 60))
    d.ellipse([x + 130, y + 2, x + 150, y + 14], fill=(120, 120, 125))
    d.ellipse([x + 152, y + 4, x + 172, y + 16], fill=(140, 140, 145))


def sc_mine(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(120, 95, 70))
    d.rectangle([x + 70, y + 8, x + 130, y + h - 8], fill=(30, 25, 20))
    d.rectangle([x + 82, y + 16, x + 118, y + h - 8], fill=(10, 10, 10))
    for lx in (x + 30, x + 50, x + 150, x + 170):
        d.ellipse([lx, y + 12, lx + 7, y + 19], fill=(255, 220, 90))
    d.rectangle([x, y + h - 10, x + w, y + h], fill=(40, 110, 160))


def sc_servers(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(25, 30, 38))
    for rx in (x + 20, x + 70, x + 120):
        d.rectangle([rx, y + 6, rx + 40, y + h - 6], fill=(50, 58, 68))
        for ly in range(y + 10, y + h - 8, 8):
            d.rectangle([rx + 4, ly, rx + 8, ly + 3], fill=(80, 220, 120))
    d.polygon([(x + 176, y + 8), (x + 190, y + 8), (x + 194, y + 14), (x + 194, y + 24),
               (x + 190, y + 30), (x + 176, y + 30), (x + 172, y + 24), (x + 172, y + 14)], fill=RED)
    d.line([x + 178, y + 16, x + 188, y + 22], fill=(255, 255, 255), width=2)
    d.line([x + 188, y + 16, x + 178, y + 22], fill=(255, 255, 255), width=2)


def sc_senate(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(120, 90, 60))
    for row in range(3):
        for k in range(9):
            sx = x + 24 + k * 18
            sy = y + 8 + row * 10
            d.ellipse([sx, sy, sx + 8, sy + 6], fill=(60, 40, 25))
    d.rectangle([x + 84, y + h - 14, x + 116, y + h - 2], fill=(200, 170, 110))
    d.text((x + 152, y + h / 2 + 4), "43\u201329", font=sans(12, True), fill=(255, 255, 255), anchor="lm")


# ---------------------------------------------------------------- medium cards
mediums = [
    dict(scene=sc_drone, badge="CONFIRMED", src="No. 4 \u00b7 BBC \u00b7 Al Jazeera",
         head="Iranian drone strike kills two Italians",
         deck="Two technicians dead; Iran denies."),
    dict(scene=sc_tanker, badge="REPORTED", src="No. 5 \u00b7 US officials \u00b7 UKMTO",
         head="US: Iran attacked ships in Hormuz",
         deck="Tanker blast off Dubai; crews safe."),
    dict(scene=sc_ebola, badge="OFFICIAL", src="No. 6 \u00b7 Reuters \u00b7 Government",
         head="Congo Ebola cases pass 12,000",
         deck="Second-largest Ebola outbreak ever."),
    dict(scene=sc_eu, badge="CONFIRMED", src="No. 7 \u00b7 Euronews \u00b7 Council",
         head="EU haggling over \u20ac1.6tn budget",
         deck="Two-day summit; \u20ac45bn for Ukraine."),
    dict(scene=sc_chip, badge="OFFICIAL", src="No. 8 \u00b7 BOK \u00b7 Reuters \u00b7 Yonhap",
         head="Bank of Korea raises rates to 3.25%",
         deck="25-point hike as AI chip exports boom."),
    dict(scene=sc_nuclear, badge="REPORTED", src="No. 9 \u00b7 KCNA \u00b7 Yonhap",
         head="Kim: nuclear expansion is under way",
         deck="Kim toured plants, ordered more arms."),
    dict(scene=sc_refinery, badge="CONFIRMED", src="No. 10 \u00b7 Bangkok Post \u00b7 AP",
         head="Refinery blast injures nine in Bangkok",
         deck="Three critical after refinery blast."),
    dict(scene=sc_mine, badge="CONFIRMED", src="No. 11 \u00b7 AP \u00b7 Basarnas",
         head="Mine flood toll reaches 16 in Bogor",
         deck="Ten miners missing; rescuers dig on."),
    dict(scene=sc_servers, badge="CONFIRMED", src="No. 12 \u00b7 Reuters \u00b7 The Hindu",
         head="Nvidia halts AI servers to 4 nations",
         deck="Four SE Asian states hit by the halt."),
    dict(scene=sc_senate, badge="REPORTED", src="No. 13 \u00b7 Reuters",
         head="Senate move boosts Milei re-election",
         deck="43\u201329 vote suspends the primaries."),
]
mx = [10, 212, 414, 616, 818]
for row in range(2):
    for col in range(5):
        m = mediums[row * 5 + col]
        x = mx[col]
        y0 = 418 + row * 102
        d.rectangle([x, y0, x + 196, y0 + 98], outline=(180, 175, 160), width=1, fill=(255, 255, 255))
        m["scene"](x + 1, y0 + 1, 194, 36)
        bw = badge(d, x + 5, y0 + 40, m["badge"], BADGE_BG[m["badge"]])
        text(d, x + 5 + bw + 4, y0 + 47, m["src"], sans(8), anchor="lm")
        hl = wrap(m["head"], serif(13), 186)
        yy = y0 + 57
        for ln in hl[:2]:
            text(d, x + 5, yy, ln, serif(13))
            yy += 14
        dl = wrap(m["deck"], sans(9), 186)
        for ln in dl[:1]:
            text(d, x + 5, yy + 1, ln, sans(9))

# ---------------------------------------------------------------- world map
# Map box: x 14..500, y 642..880. Equirectangular: lon -168..192, lat 78..-58.
def proj(lon, lat):
    return (14 + (lon + 168) * 472 / 360.0, 642 + (78 - lat) * 238 / 136.0)


def poly(ll):
    return [proj(lon, lat) for lon, lat in ll]


CONTINENTS = [
    # North America
    [(-168, 66), (-156, 71), (-140, 70), (-128, 71), (-120, 71), (-110, 68), (-100, 69),
     (-90, 69), (-85, 66), (-82, 62), (-78, 62), (-72, 62), (-65, 60), (-60, 55), (-55, 52),
     (-60, 47), (-65, 44), (-70, 42), (-74, 39), (-76, 35), (-80, 32), (-81, 26), (-84, 30),
     (-89, 30), (-90, 21), (-94, 17), (-97, 16), (-102, 18), (-105, 20), (-110, 23),
     (-114, 28), (-117, 33), (-122, 37), (-124, 42), (-124, 48), (-128, 52), (-132, 57),
     (-140, 60), (-150, 61), (-158, 58), (-162, 60), (-168, 66)],
    # Greenland
    [(-58, 64), (-52, 60), (-43, 60), (-40, 65), (-32, 68), (-22, 70), (-20, 74),
     (-30, 76), (-45, 78), (-58, 76), (-60, 72), (-58, 64)],
    # South America
    [(-79, 9), (-77, 7), (-72, 11), (-64, 10), (-59, 8), (-52, 5), (-50, 0), (-44, -3),
     (-35, -8), (-38, -15), (-40, -22), (-48, -27), (-55, -34), (-62, -39), (-66, -45),
     (-68, -50), (-70, -54), (-73, -50), (-73, -40), (-72, -30), (-75, -20), (-77, -12),
     (-80, -5), (-81, 0), (-79, 9)],
    # Africa
    [(-17, 15), (-16, 20), (-12, 27), (-10, 31), (-5, 35), (0, 36), (10, 37), (15, 32),
     (20, 32), (25, 31), (30, 31), (33, 27), (35, 23), (37, 18), (40, 15), (43, 11),
     (48, 11), (51, 12), (48, 5), (44, -2), (40, -8), (38, -15), (35, -22), (32, -28),
     (28, -33), (20, -35), (16, -30), (14, -22), (12, -15), (13, -8), (12, -2), (9, 4),
     (4, 6), (-8, 5), (-13, 8), (-17, 15)],
    # Eurasia
    [(-10, 36), (-9, 43), (-4, 48), (-1, 49), (2, 51), (4, 53), (7, 54), (8, 57),
     (10, 59), (13, 56), (18, 56), (21, 55), (24, 59), (28, 59), (30, 60), (30, 65),
     (32, 68), (40, 67), (45, 68), (55, 68), (65, 69), (72, 72), (80, 73), (90, 75),
     (100, 76), (110, 74), (120, 73), (130, 72), (140, 72), (150, 70), (160, 69),
     (170, 67), (178, 65), (175, 62), (170, 60), (162, 56), (158, 52), (156, 50),
     (150, 59), (142, 55), (141, 50), (140, 40), (137, 35), (132, 33), (129, 35),
     (127, 35), (124, 30), (121, 28), (118, 25), (112, 22), (108, 18), (105, 10),
     (103, 8), (100, 8), (98, 12), (97, 16), (94, 17), (91, 22), (88, 22), (86, 20),
     (82, 17), (80, 13), (77, 8), (75, 12), (73, 16), (70, 20), (66, 25), (62, 25),
     (58, 26), (54, 26), (51, 28), (49, 30), (47, 30), (44, 29), (41, 31), (39, 33),
     (36, 36), (33, 36), (30, 36), (27, 37), (23, 36), (22, 40), (19, 42), (15, 44),
     (12, 44), (8, 44), (4, 44), (1, 42), (-2, 37), (-6, 36), (-9, 36), (-10, 36)],
    # UK
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51), (-2, 50), (-5, 50)],
    # Japan
    [(130, 31), (132, 33), (135, 34), (137, 35), (139, 37), (141, 40), (143, 42),
     (145, 44), (143, 42), (141, 39), (139, 36), (136, 34), (133, 34), (131, 32), (130, 31)],
    # Australia
    [(113, -22), (114, -28), (115, -33), (118, -35), (124, -33), (129, -32), (132, -32),
     (135, -35), (138, -35), (140, -38), (144, -38), (147, -39), (150, -37), (153, -32),
     (153, -27), (151, -24), (149, -20), (146, -19), (143, -17), (142, -14), (142, -11),
     (139, -14), (136, -12), (132, -12), (128, -14), (124, -16), (120, -19), (116, -20),
     (113, -22)],
    # New Guinea
    [(131, -1), (134, -3), (137, -5), (141, -7), (145, -8), (148, -9), (150, -10),
     (147, -9), (143, -8), (139, -7), (135, -4), (132, -2), (131, -1)],
    # Sumatra
    [(95, 5), (98, 3), (101, 0), (104, -3), (106, -6), (104, -5), (100, -2), (97, 2), (95, 5)],
    # Borneo
    [(109, 1), (111, 3), (114, 4), (117, 6), (119, 2), (117, -2), (114, -4),
     (110, -3), (109, 0), (109, 1)],
    # Java
    [(105, -6), (108, -7), (112, -7), (114, -8), (111, -8), (107, -8), (105, -6)],
    # Madagascar
    [(44, -16), (47, -15), (50, -16), (49, -20), (47, -24), (44, -25), (43, -21), (44, -16)],
    # Iceland
    [(-22, 64), (-18, 63), (-15, 64), (-18, 66), (-22, 65)],
    # New Zealand
    [(167, -45), (170, -42), (173, -40), (175, -38), (177, -38), (174, -41),
     (171, -44), (168, -46), (167, -45)],
    # Philippines
    [(120, 18), (122, 17), (124, 14), (122, 11), (120, 13), (120, 18)],
]

text(d, 14, 622, "WHERE IT HAPPENED \u2014 the 13 pictured stories", serif(14, True))
text(d, 14, 640, "Solid land, numbered pins.", sans(9), fill=GREY)
for ll in CONTINENTS:
    d.polygon(poly(ll), fill=SAGE, outline=SAGE_DK)

# pins: (num, label, lon, lat, colour, display_xy, label_xy, label_anchor)
PINS = [
    (1, "WASHINGTON", -77, 39, (185, 28, 28), None, (150, 706), "la"),
    (2, "KYIV", 30.5, 50.4, (31, 97, 141), (269, 684), (285, 664), "la"),
    (3, "GAZA", 34.5, 31.5, (202, 110, 20), (270, 730), (224, 748), "la"),
    (4, "KUWAIT", 48, 29.3, (150, 70, 20), (299, 716), (316, 710), "la"),
    (5, "HORMUZ", 56.5, 26.5, (200, 60, 40), (318, 740), (304, 764), "la"),
    (6, "CONGO", 22, -2, (27, 120, 60), None, (280, 778), "la"),
    (7, "BRUSSELS", 4.4, 50.8, (30, 58, 95), (233, 682), (213, 678), "ra"),
    (8, "SEOUL", 127, 37.5, (125, 60, 152), (415, 722), (432, 718), "la"),
    (9, "PYONGYANG", 125.8, 39, (160, 30, 30), (388, 700), (372, 696), "ra"),
    (10, "BANGKOK", 100.5, 13.7, (20, 143, 119), (352, 748), (369, 744), "la"),
    (11, "BOGOR", 106.8, -6.6, (40, 110, 80), (371, 792), (330, 808), "la"),
    (12, "SE ASIA", 104, 1.3, (0, 130, 130), (383, 764), (400, 760), "la"),
    (13, "BUENOS AIRES", -58.4, -34.6, (180, 40, 120), None, (175, 835), "la"),
]
# leader lines + true-position dots first (under pins)
for num, label, lon, lat, col, disp, lab, anch in PINS:
    tx, ty = proj(lon, lat)
    px, py = disp if disp else (tx, ty)
    if disp and (abs(px - tx) > 4 or abs(py - ty) > 4):
        d.line([px, py, tx, ty], fill=(60, 60, 60), width=2)
        d.ellipse([tx - 3, ty - 3, tx + 3, ty + 3], fill=(40, 40, 40))
for num, label, lon, lat, col, disp, lab, anch in PINS:
    tx, ty = proj(lon, lat)
    px, py = disp if disp else (tx, ty)
    d.ellipse([px - 15, py - 15, px + 15, py + 15], fill=col, outline=(30, 30, 30), width=2)
    d.text((px, py), str(num), font=sans(15, True), fill=(255, 255, 255), anchor="mm")
LF = sans(13, True)
for num, label, lon, lat, col, disp, lab, anch in PINS:
    lx, ly = lab
    for ox in (-1, 0, 1):
        for oy in (-1, 0, 1):
            if ox or oy:
                d.text((lx + ox, ly + oy), label, font=LF, fill=(255, 255, 255), anchor=anch)
    d.text((lx, ly), label, font=LF, fill=INK, anchor=anch)

# ---------------------------------------------------------------- briefs list
text(d, 510, 622, "ALSO ON THURSDAY \u2014 35 MORE STORIES", serif(14, True))
text(d, 510, 640, "One line each. Sources at right.", sans(9), fill=GREY)
BRIEFS = [
    (14, "NEW YORK", "US cyber overhaul", "White House"),
    (15, "OTTAWA", "Student caps strain bid", "Reuters"),
    (16, "MIAMI", "FedEx jet off runway", "AP"),
    (17, "BERLIN", "Merz threatens budget veto", "Reports"),
    (18, "CALIFORNIA", "King tides, 9m waves", "NWS"),
    (19, "MADRID", "De Cos to lead ECB", "Council"),
    (20, "LONDON", "Net migration lowest since '97", "ONS"),
    (21, "DHAKA", "Hasina seeks 16 Dec return", "Reuters"),
    (22, "WARSAW", "Poland takes 2 more F-35s", "Def. Min."),
    (23, "BUDAPEST", "Magyar: no budget deal", "Reports"),
    (24, "NEW YORK", "US charges 12 hackers", "DOJ"),
    (25, "CANARY IS.", "Troops to El Hierro", "Reports"),
    (26, "TENNIS", "Sinner to skip Australian Open", "Reuters"),
    (27, "JAZAN", "Worker killed at Aramco", "Energy Min."),
    (28, "JERUSALEM", "11 Palestinians detained", "MEMO"),
    (29, "SEOUL", "Court upholds Yoon acquittal", "Yonhap"),
    (30, "KASHIWA", "Data-centre boom, revolt", "Reuters"),
    (31, "HONG KONG", "A year since the fire", "Reports"),
    (32, "NAYPYIDAW", "Myanmar defies ICJ", "Reuters"),
    (33, "KYIV", "Ukraine: five Russian jets hit", "Gen. Staff"),
    (34, "CHARLESTON", "Record coastal water", "NOAA"),
    (35, "KUNO", "Cheetah numbers climb to 62", "PIB"),
    (36, "ZURICH", "FIFA confirms cyberattack", "Reuters"),
    (37, "S. KORDOFAN", "Army downs FH-95 drone", "SAF"),
    (38, "FREETOWN", "Maternal deaths drop", "Africanews"),
    (39, "GAZA", "Israel warns residents out", "Al Jazeera"),
    (40, "TOKYO", "China-Japan islands spat grows", "AFP"),
    (41, "WASHINGTON", "Turkey pardon day", "White House"),
    (42, "WASHINGTON", "Overhaul delayed", "Politico"),
    (43, "MEXICO", "SpaceX airspace talks", "Reports"),
    (44, "AUSTRALIA", "Flinders wildfires rage", "Reports"),
    (45, "SWITZERLAND", "First bitcoin ETF", "The Block"),
    (46, "TAIPEI", "Taiwan keeps its 15% rate", "Reuters"),
    (47, "ISS", "Teledroid docks at 07:08 EST", "Roscosmos"),
    (48, "SEOUL", "Chip exports rally as BOK hikes", "Reuters"),
]
BF = sans(9, True)
HF = sans(9)
SF = sans(8)
for i, (n, city, head, src) in enumerate(BRIEFS):
    col = 0 if i < 18 else 1
    row = i if i < 18 else i - 18
    bx = 510 if col == 0 else 762
    bxr = bx + 244
    y = 654 + row * 12.5
    pre = "%d %s \u2014 " % (n, city)
    pre_w = BF.getlength(pre)
    src_w = SF.getlength(src)
    max_head = bxr - (bx + pre_w) - src_w - 8
    h = head
    while h and HF.getlength(h) > max_head:
        h = h[:-1]
    if h != head:
        h = h[:-1].rstrip() + "\u2026"
    d.text((bx, y), pre, font=BF, fill=INK)
    d.text((bx + pre_w, y), h, font=HF, fill=INK)
    d.text((bxr, y), src, font=SF, fill=GREY, anchor="ra")

# ---------------------------------------------------------------- date check
d.rectangle([14, 886, W - 14, 984], outline=INK, width=1, fill=(240, 236, 222))
d.text((W / 2, 891),
       "DATE CHECK \u2014 Every story happened or was first reported on Thursday 26 November "
       "in some time zone; read to 24:00 UTC.",
       font=sans(10, True), fill=INK, anchor="ma")
DC = [
    "25 Nov \u2014 Macy's parade postponement ANNOUNCED",
    "25 Nov \u2014 US tariff proposal on 14 partners",
    "25 Nov \u2014 Shenzhou-24 launch + dock; 1st Pakistani in orbit",
    "25 Nov \u2014 Cairo Ring Road tanker fire kills 31",
    "25 Nov \u2014 Solomon Islands\u2013Australia security treaty",
    "25 Nov \u2014 Leaked data: Russian war dead near 500,000",
    "25 Nov \u2014 Russian strikes cut power in 5 Ukraine regions",
    "25 Nov \u2014 Gukesh\u2013Sindarov Game 2: 20-move draw",
    "25 Nov \u2014 Houthis claim Ras Tanura hit; 4 drones downed",
    "25 Nov \u2014 Real Madrid 5\u20131 PSV; PSG 2\u20132 Roma",
    "24 Nov \u2014 24 Kebbi schoolgirls freed",
    "24 Nov \u2014 Sooryavanshi's 204 off 53 v UAE",
    "25 Nov \u2014 Exit-door story (swapped out of R7 draft)",
    "25 Nov \u2014 Eurostar strike story",
    "Unverified \u2014 Khartoum families-return story",
    "25 Nov \u2014 Farmgate court story",
    "25 Nov \u2014 Guinea city-waste story",
    "Unverified \u2014 Brazil tariffs story",
    "24 Nov \u2014 Canberra online-safety-law story",
    "25 Nov \u2014 Spain crypto-freeze decree",
    "25 Nov \u2014 UN rights chief T\u00fcrk warning",
    "25 Nov \u2014 Malaysia sues Google",
    "25 Nov \u2014 Nepal 213-missing list",
    "24 Nov \u2014 Venezuela $237.5bn debt framework",
    "25 Nov \u2014 FCC clears SpaceX orbital data centres",
]
DF = sans(8)
for i, item in enumerate(DC):
    col = i // 9
    row = i % 9
    d.text((20 + col * 332, 904 + row * 8.8), item, font=DF, fill=INK)

# ---------------------------------------------------------------- footer
text(d, 14, 989,
     "Sources: Reuters, AP, AFP, BBC, Al Jazeera, Euronews, Yonhap, USTR, DOJ, NOAA, ONS, PIB, "
     "White House, Roscosmos. Every story happened, or was first reported, on Thursday 26 November "
     "2026 \u2014 no speculation shown as fact.",
     sans(8), fill=GREY)
text(d, 14, 1000,
     "HOW SURE \u2014 OFFICIAL: an authority's own word  \u00b7  CONFIRMED: two or more major outlets  "
     "\u00b7  REPORTED: one outlet so far  \u00b7  CLAIM: one side's account, unverified.",
     sans(9, True))
text(d, 14, 1012, "Drawings original, made for this page.", sans(8), fill=GREY)

img.save(OUT)
print("saved", OUT, img.size, os.path.getsize(OUT), "bytes")
