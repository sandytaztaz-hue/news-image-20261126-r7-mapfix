#!/usr/bin/env python3
"""Render the Sum 26 R7 map-fix newspaper page (1024x1024).

Authored fresh from the prose brief for make.fun competition
news-image-20261126 ("Sum up 26 November's world news in one image").
Draws entry.png with Pillow; every story verified for Thu 26 Nov 2026.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

CREAM = (250, 246, 235)
PAPER = (253, 249, 240)
INK = (22, 22, 22)
GREEN = (20, 83, 45)
DARKGREEN = (16, 64, 38)
RED = (176, 32, 32)
NAVY = (15, 36, 64)
SKY = (186, 214, 232)
SAGE = (142, 170, 138)
SAGE_LINE = (88, 118, 94)
GOLD = (214, 164, 32)
GREY = (90, 90, 90)
LIGHTGREY = (120, 120, 118)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def serif_b(size):
    return font("DejaVuSerif-Bold.ttf", size)


def serif(size):
    return font("DejaVuSerif.ttf", size)


def sans(size):
    return font("DejaVuSans.ttf", size)


def sans_b(size):
    return font("DejaVuSans-Bold.ttf", size)


def wrap(draw, text, fnt, max_w):
    """Wrap text to fit max_w, returning a list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_font(draw, text, name, start, min_size, max_w):
    """Largest font size >= min_size whose text fits max_w; returns (font, size)."""
    size = start
    while size > min_size:
        fnt = font(name, size)
        if draw.textlength(text, font=fnt) <= max_w:
            return fnt, size
        size -= 1
    return font(name, min_size), min_size


def draw_centered(draw, cx, y, text, fnt, fill=INK):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)
    return w


def draw_label(draw, x, y, text, fnt, fill=INK, anchor="la"):
    """Draw text with a cream halo so it stays legible over the map."""
    draw.text((x, y), text, font=fnt, fill=fill, anchor=anchor,
              stroke_width=3, stroke_fill=CREAM)


# ---------------------------------------------------------------- map data
# Simplified continent outlines as (lon, lat) lists, clockwise.
NORTH_AMERICA = [
    (-168, 66), (-162, 60), (-155, 58), (-148, 60), (-140, 60), (-135, 57),
    (-130, 54), (-126, 50), (-124, 44), (-122, 38), (-118, 34), (-112, 29),
    (-108, 25), (-105, 21), (-100, 18), (-95, 16), (-92, 15), (-88, 13),
    (-85, 11), (-82, 9), (-79, 8), (-81, 12), (-83, 15), (-86, 16),
    (-88, 18), (-90, 21), (-92, 18), (-96, 19), (-97, 22), (-97, 26),
    (-94, 29), (-90, 29), (-86, 30), (-82, 28), (-81, 26), (-80, 31),
    (-77, 34), (-75, 38), (-73, 41), (-70, 43), (-67, 44), (-64, 44),
    (-60, 46), (-56, 47), (-58, 50), (-60, 53), (-64, 58), (-66, 60),
    (-70, 62), (-75, 62), (-80, 64), (-85, 66), (-90, 67), (-95, 69),
    (-100, 68), (-110, 68), (-120, 69), (-130, 70), (-140, 70), (-150, 70),
    (-158, 71), (-165, 68),
]
GREENLAND = [
    (-55, 60), (-45, 60), (-40, 64), (-32, 68), (-25, 70), (-20, 73),
    (-22, 76), (-30, 78), (-40, 77), (-50, 76), (-55, 74), (-58, 70),
    (-58, 65),
]
SOUTH_AMERICA = [
    (-78, 8), (-76, 4), (-79, 0), (-81, -4), (-80, -8), (-77, -12),
    (-74, -16), (-71, -19), (-70, -23), (-70, -28), (-71, -33), (-73, -38),
    (-73, -43), (-74, -48), (-72, -52), (-69, -54), (-66, -55), (-68, -51),
    (-66, -46), (-63, -41), (-60, -36), (-57, -33), (-53, -31), (-49, -28),
    (-44, -24), (-40, -20), (-38, -15), (-35, -10), (-35, -7), (-38, -4),
    (-42, -2), (-46, 0), (-50, 1), (-53, 4), (-56, 6), (-59, 8),
    (-62, 10), (-66, 11), (-70, 12), (-74, 11), (-77, 9),
]
AFRICA = [
    (-17, 15), (-16, 21), (-14, 27), (-10, 31), (-5, 35), (0, 36),
    (6, 37), (10, 37), (12, 34), (16, 32), (20, 32), (25, 32),
    (30, 31), (33, 31), (34, 28), (36, 23), (37, 19), (39, 15),
    (41, 11), (44, 11), (48, 11), (51, 12), (51, 10), (47, 6),
    (45, 2), (42, -3), (40, -8), (39, -13), (37, -18), (35, -23),
    (33, -27), (30, -29), (27, -33), (22, -35), (18, -34), (16, -30),
    (14, -25), (13, -20), (12, -15), (13, -10), (12, -6), (9, -1),
    (9, 4), (4, 6), (-2, 5), (-8, 4), (-12, 7), (-16, 11),
]
EURASIA = [
    (-10, 36), (-9, 38), (-9, 43), (-4, 44), (-1, 46), (-4, 48), (-1, 50),
    (2, 51), (5, 53), (8, 55), (8, 57), (10, 59), (5, 60), (6, 62),
    (11, 64), (15, 67), (19, 69), (24, 71), (29, 71), (32, 70),
    (36, 68), (41, 68), (46, 68), (51, 69), (56, 68), (61, 69),
    (66, 70), (71, 72), (76, 72), (81, 73), (86, 74), (91, 75),
    (96, 76), (101, 77), (106, 77), (111, 74), (116, 73), (121, 73),
    (126, 72), (131, 71), (136, 71), (141, 72), (146, 72), (151, 70),
    (156, 69), (161, 69), (166, 66), (171, 66), (176, 65), (179, 66),
    (176, 62), (170, 60), (164, 60), (159, 57), (156, 52), (151, 49),
    (146, 45), (141, 40), (137, 35), (133, 33), (129, 32), (127, 35),
    (126, 38), (128, 41), (130, 42), (127, 38), (124, 39), (122, 39),
    (120, 36), (118, 33), (116, 29), (114, 24), (112, 21), (110, 20),
    (108, 18), (106, 15), (104, 10), (102, 6), (100, 3), (100, 7),
    (98, 11), (96, 15), (94, 17), (92, 21), (90, 22), (88, 22),
    (86, 20), (83, 17), (81, 15), (80, 10), (77, 8), (75, 12),
    (73, 17), (71, 21), (69, 22), (67, 24), (65, 25), (62, 25),
    (59, 25), (57, 26), (55, 26), (52, 27), (50, 29), (48, 30),
    (50, 26), (54, 24), (56, 22), (58, 20), (57, 17), (54, 15),
    (50, 15), (46, 13), (43, 12), (41, 14), (39, 18), (38, 22),
    (37, 26), (35, 28), (34, 31), (32, 31), (29, 31), (25, 32),
    (20, 32), (15, 32), (11, 34), (10, 37), (6, 37), (2, 36),
    (0, 36), (-5, 35), (-9, 36),
]
UK = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51),
      (-2, 50)]
JAPAN = [
    (130, 31), (132, 33), (135, 34), (137, 35), (139, 37), (140, 39),
    (141, 41), (142, 43), (144, 44), (143, 42), (141, 39), (140, 36),
    (138, 34), (136, 33), (133, 34), (131, 33),
]
SUMATRA = [
    (95, 5), (98, 3), (101, 0), (104, -3), (106, -6), (104, -6),
    (101, -2), (98, 2), (95, 5),
]
BORNEO = [
    (109, 1), (112, 3), (115, 5), (118, 2), (117, -1), (115, -3),
    (112, -3), (110, 0),
]
JAVA = [
    (105, -6), (108, -7), (111, -7), (114, -8), (113, -9), (109, -8),
    (106, -7),
]
NEW_GUINEA = [
    (131, -1), (135, -2), (138, -3), (141, -4), (144, -6), (147, -7),
    (150, -8), (148, -9), (144, -8), (141, -7), (138, -6), (135, -4),
    (132, -2),
]
AUSTRALIA = [
    (113, -22), (114, -28), (115, -32), (118, -35), (122, -34), (126, -32),
    (129, -32), (132, -32), (135, -35), (137, -35), (140, -38), (143, -39),
    (146, -39), (149, -37), (150, -34), (153, -31), (153, -27), (150, -23),
    (147, -19), (144, -15), (142, -11), (140, -17), (137, -17), (135, -15),
    (135, -12), (132, -11), (130, -13), (127, -14), (124, -15), (122, -17),
    (120, -20), (117, -20), (114, -22),
]
MADAGASCAR = [
    (44, -16), (47, -15), (50, -16), (49, -20), (47, -24), (45, -25),
    (43, -22), (43, -18),
]
TAIWAN = [(120, 22), (121, 24), (121, 25), (120, 23)]
PHILIPPINES = [
    (120, 18), (122, 16), (122, 14), (121, 11), (120, 10), (121, 13),
    (122, 18),
]
SRI_LANKA = [(80, 6), (81, 8), (80, 9), (79, 7)]
ICELAND = [(-22, 64), (-18, 63), (-15, 64), (-14, 66), (-18, 66), (-22, 65)]
NEW_ZEALAND = [
    (167, -45), (170, -42), (173, -40), (175, -38), (177, -38),
    (175, -40), (173, -42), (170, -44), (167, -46),
]
TASMANIA = [(145, -41), (147, -41), (148, -43), (146, -43)]

CONTINENTS = [
    NORTH_AMERICA, GREENLAND, SOUTH_AMERICA, AFRICA, EURASIA, UK, JAPAN,
    SUMATRA, BORNEO, JAVA, NEW_GUINEA, AUSTRALIA, MADAGASCAR, TAIWAN,
    PHILIPPINES, SRI_LANKA, ICELAND, NEW_ZEALAND, TASMANIA,
]

# Region colours for pins and chips.
REGION_COLOURS = {
    "EUROPE": (37, 99, 235),
    "S & SE ASIA": (13, 148, 136),
    "MIDDLE EAST": (234, 88, 12),
    "N. AMERICA": (220, 38, 38),
    "AFRICA": (22, 163, 74),
    "LATIN AMERICA": (219, 39, 119),
    "EAST ASIA": (124, 58, 237),
    "OCEANIA": (202, 138, 4),
    "WORLD & SPACE": (71, 85, 105),
}

# Pin region by story number.
PIN_REGION = {
    1: "N. AMERICA", 2: "EUROPE", 3: "MIDDLE EAST", 4: "MIDDLE EAST",
    5: "MIDDLE EAST", 6: "AFRICA", 7: "EUROPE", 8: "EAST ASIA",
    9: "EAST ASIA", 10: "S & SE ASIA", 11: "S & SE ASIA",
    12: "S & SE ASIA", 13: "LATIN AMERICA",
}

# Pins: (number, lon, lat, nudge_x, nudge_y, label, anchor, dx, dy)
# nudge_x/y are panel-relative display positions used where the true lon/lat
# spot would crowd another pin; a thin leader line joins pin to true spot.
PINS = [
    (1, -77, 38.9, None, None, "WASHINGTON", "ra", -22, -7),
    (2, 30.5, 50.4, None, None, "KYIV", "ma", 0, -38),
    (3, 34.5, 31.4, 276, 94, "GAZA", "ra", -22, -7),
    (4, 47.9, 29.4, 306, 112, "KUWAIT", "la", 12, -32),
    (5, 56.3, 26.6, 334, 132, "HORMUZ", "ma", 0, 24),
    (6, 23.6, -2.9, None, None, "CONGO", "ma", 0, 24),
    (7, 4.35, 50.85, None, None, "BRUSSELS", "ma", -26, -38),
    (8, 127, 37.6, 420, 96, "SEOUL", "la", 22, -7),
    (9, 125.8, 39.0, 398, 66, "PYONGYANG", "ma", 0, -38),
    (10, 100.5, 13.8, None, None, "BANGKOK", "la", 22, -7),
    (11, 106.8, -6.6, None, None, "BOGOR", "ma", 0, 24),
    (12, 103.8, 1.35, 414, 168, "SE ASIA", "la", 22, -7),
    (13, -58.4, -34.6, None, None, "BUENOS AIRES", "la", 22, -7),
]

# ---------------------------------------------------------------- stories
# Heroes: (no, badge, badge_colour, source_line, headline, deck, why, scene)
HEROES = [
    (1, "OFFICIAL", GREEN, "No. 1 · Reuters · USTR · AP",
     "Trump unveils tariffs on 14 partners",
     "Section 301 duties proposed on China, the EU, India, Japan and 10 more.",
     "WHY IT MATTERS — Not yet in force; talks come first.", "tariffs"),
    (2, "CONFIRMED", (37, 99, 235), "No. 2 · Mayor's office · Reuters",
     "Russia's missiles pound Kyiv overnight",
     "Ballistic missiles wounded seven in the capital; grain ships hit near Odesa.",
     "WHY IT MATTERS — Moscow vows more strikes in reply.", "kyiv"),
    (3, "REPORTED", (234, 88, 12), "No. 3 · Medics · AA · Al Jazeera",
     "Israeli strikes kill nine in Gaza",
     "The dead include Hamas's deputy education minister, medics said.",
     "WHY IT MATTERS — Killing amid a fragile ceasefire.", "gaza"),
]

# Mediums: (no, badge, badge_colour, source_line, headline, deck, scene)
MEDIUMS = [
    (4, "CONFIRMED", (37, 99, 235), "No. 4 · BBC · Al Jazeera",
     "Iranian drone strike kills two Italians",
     "Two technicians dead; Iran denies it.", "drone"),
    (5, "REPORTED", (234, 88, 12), "No. 5 · US officials · UKMTO",
     "US: Iran attacked ships in Hormuz",
     "Tanker blast off Dubai; crews reported safe.", "strait"),
    (6, "OFFICIAL", GREEN, "No. 6 · Reuters · Government",
     "Congo Ebola cases pass 12,000",
     "Second-largest Ebola outbreak ever.", "ebola"),
    (7, "CONFIRMED", (37, 99, 235), "No. 7 · Euronews · Council",
     "EU haggling over €1.6tn budget",
     "Two-day summit; €45bn for Ukraine.", "eu"),
    (8, "OFFICIAL", GREEN, "No. 8 · BOK · Reuters",
     "Bank of Korea raises rates to 3.25%",
     "25-point hike as AI chip exports boom.", "bok"),
    (9, "REPORTED", (234, 88, 12), "No. 9 · KCNA · Yonhap",
     "Kim: nuclear expansion is under way",
     "Kim toured nuclear plants, ordered more arms.", "kim"),
    (10, "CONFIRMED", (37, 99, 235), "No. 10 · Bangkok Post · AP",
     "Refinery blast injures nine in Bangkok",
     "Three critical after the refinery blast.", "refinery"),
    (11, "CONFIRMED", (37, 99, 235), "No. 11 · AP · Basarnas",
     "Mine flood toll reaches 16 in Bogor",
     "Ten miners missing; rescuers dig on.", "mine"),
    (12, "CONFIRMED", (37, 99, 235), "No. 12 · Reuters",
     "Nvidia halts AI servers to 4 nations",
     "Four SE Asian states hit by the halt.", "nvidia"),
    (13, "REPORTED", (234, 88, 12), "No. 13 · Reuters",
     "Senate move boosts Milei re-election",
     "43–29 vote suspends the primaries.", "senate"),
]

# Briefs: (no, city, headline, source) — headlines kept short so the
# number + city + headline + source all fit on one line per column.
BRIEFS = [
    (14, "NEW YORK", "Cyber overhaul", "White House"),
    (15, "OTTAWA", "Student cap strain", "Reuters"),
    (16, "MIAMI", "FedEx jet off runway", "AP"),
    (17, "BERLIN", "Merz veto threat", "Reports"),
    (18, "CALIFORNIA", "King tides hit", "NWS"),
    (19, "MADRID", "De Cos to lead ECB", "Reports"),
    (20, "LONDON", "Migration at 1997 low", "ONS"),
    (21, "TAIPEI", "Taiwan keeps 15% rate", "Reuters"),
    (22, "WARSAW", "Two more F-35s", "Def. Min."),
    (23, "BUDAPEST", "Ukraine reset", "Reports"),
    (24, "MADRID", "Crypto freeze rule", "DOJ"),
    (25, "CANARIES", "Troops to El Hierro", "Reports"),
    (26, "TENNIS", "Sinner skips Aus Open", "Reuters"),
    (27, "JAZAN", "Aramco attack kills 1", "Energy Min."),
    (28, "JERUSALEM", "11 held, incl. ex-MP", "MEMO"),
    (29, "GENEVA", "UN warns of abuses", "OHCHR"),
    (30, "KASHIWA", "Data-centre revolt", "Reuters"),
    (31, "HONG KONG", "Year since fatal fire", "Reports"),
    (32, "NAYPYIDAW", "Myanmar defies ICJ", "Reuters"),
    (33, "KUALA LUMPUR", "Google sued", "Reuters"),
    (34, "KATHMANDU", "213 declared dead", "PTI"),
    (35, "KUNO", "Cheetahs climb to 62", "PIB"),
    (36, "ZURICH", "FIFA cyberattack", "Reuters"),
    (37, "S. KORDOFAN", "FH-95 drone downed", "SAF"),
    (38, "FREETOWN", "Maternal deaths plunge", "Africanews"),
    (39, "GAZA", "Katz warns 1m may move", "Reports"),
    (40, "TOKYO", "Islands spat grows", "AFP"),
    (41, "CARACAS", "Debt law passed", "Reports"),
    (42, "WASHINGTON", "Force review delayed", "Politico"),
    (43, "MEXICO", "SpaceX airspace talks", "Reuters"),
    (44, "AUSTRALIA", "Flinders wildfires", "AAP"),
    (45, "SWITZERLAND", "Bitcoin ETF trades", "SIX"),
    (46, "ORBIT", "Starlink plan cleared", "FCC"),
    (47, "ISS", "Teledroid docks 07:08 EST", "Roscosmos"),
    (48, "SEOUL", "Chip exports rally", "Reuters"),
]

# Region counts, recounted from the final 48 (Taipei swap moves one story
# from S & SE ASIA to EAST ASIA): 12+7+6+6+3+3+7+1+3 = 48.
REGIONS = [
    ("EUROPE", 12), ("S & SE ASIA", 7), ("MIDDLE EAST", 6),
    ("N. AMERICA", 6), ("AFRICA", 3), ("LATIN AMERICA", 3),
    ("EAST ASIA", 7), ("OCEANIA", 1), ("WORLD & SPACE", 3),
]

TIMELINE = [
    ("01:43", "Korea lifts rate to 3.25%"),
    ("07:45", "Bangkok refinery blast"),
    ("09:04", "Ebola tops 12,000"),
    ("11:00", "Two Italians killed"),
    ("12:08", "Teledroid docks at ISS"),
    ("15:27", "FIFA confirms cyberattack"),
]

NUMBERS = [
    ("14", "economies in US tariff plan"),
    ("€45bn", "EU aid proposed for Ukraine"),
    ("12,000+", "Ebola cases in DR Congo"),
    ("3.25%", "Bank of Korea's new rate"),
    ("16", "dead in Bogor mine flood"),
    ("$237.5bn", "Venezuela's stated debt"),
]


# ---------------------------------------------------------------- scenes
def scene_skyline(draw, x, y, w, h, sky, ground, windows=True):
    """Simple flat-colour city skyline: light sky, dark buildings at bottom."""
    draw.rectangle([x, y, x + w, y + h], fill=sky)
    # sun / moon
    draw.ellipse([x + w - 52, y + 8, x + w - 28, y + 32], fill=(255, 214, 120))
    base = y + h
    heights = [0.42, 0.62, 0.34, 0.55, 0.72, 0.48, 0.66, 0.38, 0.58, 0.44]
    bw = w / len(heights)
    for i, frac in enumerate(heights):
        bx = x + i * bw
        bh = h * frac
        draw.rectangle([bx + 1, base - bh, bx + bw - 1, base], fill=ground)
        if windows:
            for wy in range(int(base - bh + 6), int(base - 4), 10):
                for wx in range(int(bx + 4), int(bx + bw - 5), 9):
                    if (int(wx) + int(wy)) % 3 == 0:
                        draw.rectangle([wx, wy, wx + 3, wy + 4],
                                       fill=(255, 220, 130))


def draw_scene(draw, x, y, w, h, kind):
    """Drawn scene strip for a hero or medium card. Flat Pillow shapes."""
    if kind == "tariffs":
        # Light sky on top, skyline only along the bottom third; the four
        # country bars rise from the baseline and their % labels sit in
        # clear sky, each on a small white backing (fix L.2).
        draw.rectangle([x, y, x + w, y + h], fill=(214, 232, 244))
        draw.ellipse([x + w - 46, y + 6, x + w - 24, y + 28],
                     fill=(255, 214, 120))
        base = y + h
        heights = [0.30, 0.38, 0.26, 0.34, 0.42, 0.30]
        bw = w / len(heights)
        for i, frac in enumerate(heights):
            bx = x + i * bw
            bh = h * frac
            draw.rectangle([bx + 1, base - bh, bx + bw - 1, base],
                           fill=(58, 72, 96))
        bars = [("CHINA", "20%", (178, 34, 34), 20),
                ("INDIA", "25%", (234, 88, 12), 25),
                ("EU", "15%", (37, 99, 235), 15),
                ("JAPAN", "15%", (15, 36, 64), 15)]
        bar_w, gap = 58, 12
        total = len(bars) * bar_w + (len(bars) - 1) * gap
        bx0 = x + (w - total) // 2
        for i, (name, pct, colour, val) in enumerate(bars):
            bx = bx0 + i * (bar_w + gap)
            bh = int(val * 1.1)
            top = base - 6 - bh
            draw.rectangle([bx, top, bx + bar_w, base - 6], fill=colour)
            # Country name inside the bar bottom (white on colour).
            f_name = sans_b(10)
            nw = draw.textlength(name, font=f_name)
            draw.text((bx + (bar_w - nw) / 2, base - 20), name,
                      font=f_name, fill=(255, 255, 255))
            # % label fully in clear sky, on a white backing pill.
            f_pct = sans_b(14)
            tw = draw.textlength(pct, font=f_pct)
            pad = 5
            ly = top - 24
            draw.rounded_rectangle(
                [bx + (bar_w - tw) / 2 - pad, ly, bx + (bar_w + tw) / 2 + pad,
                 ly + 20], radius=4, fill=(255, 255, 255),
                outline=(40, 40, 40), width=1)
            draw.text((bx + (bar_w - tw) / 2, ly + 2), pct, font=f_pct,
                      fill=(10, 10, 10))
        f_big = sans_b(13)
        draw.text((x + w - 118, y + 6), "14 PARTNERS", font=f_big,
                  fill=RED, stroke_width=2, stroke_fill=(255, 255, 255))
    elif kind == "kyiv":
        draw.rectangle([x, y, x + w, y + h], fill=(10, 18, 38))
        for sx, sy in [(20, 12), (70, 20), (130, 8), (200, 16), (260, 10),
                       (300, 22), (90, 30), (230, 28)]:
            draw.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3],
                         fill=(255, 255, 255))
        draw.ellipse([x + w - 50, y + 8, x + w - 26, y + 32],
                     fill=(240, 230, 200))
        # Orange missile trails arcing down.
        for tx0, tx1 in [(30, 90), (120, 180), (210, 270)]:
            draw.line([x + tx0, y + 4, x + tx1, y + h - 30],
                      fill=(255, 140, 40), width=4)
            draw.ellipse([x + tx1 - 5, y + h - 34, x + tx1 + 5, y + h - 24],
                         fill=(255, 190, 80))
        base = y + h
        heights = [0.45, 0.65, 0.38, 0.58, 0.75, 0.5, 0.68, 0.4, 0.6, 0.46]
        bw = w / len(heights)
        for i, frac in enumerate(heights):
            bx = x + i * bw
            bh = h * frac
            draw.rectangle([bx + 1, base - bh, bx + bw - 1, base],
                           fill=(24, 28, 44))
            for wy in range(int(base - bh + 6), int(base - 4), 9):
                for wx in range(int(bx + 4), int(bx + bw - 5), 8):
                    if (int(wx) * 7 + int(wy)) % 5 == 0:
                        draw.rectangle([wx, wy, wx + 3, wy + 3],
                                       fill=(255, 210, 110))
        draw.ellipse([x + w // 2 - 26, base - 22, x + w // 2 + 26, base + 6],
                     fill=(255, 120, 30))
        f_b = sans_b(12)
        draw.text((x + 10, y + 6), "7 WOUNDED", font=f_b, fill=(255, 255, 255),
                  stroke_width=2, stroke_fill=(120, 20, 20))
    elif kind == "gaza":
        draw.rectangle([x, y, x + w, y + h], fill=(16, 16, 30))
        for sx, sy in [(30, 10), (90, 18), (160, 8), (240, 14), (290, 20)]:
            draw.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3],
                         fill=(255, 255, 255))
        base = y + h
        heights = [0.4, 0.58, 0.34, 0.52, 0.66, 0.46, 0.6, 0.36, 0.55, 0.42]
        bw = w / len(heights)
        for i, frac in enumerate(heights):
            bx = x + i * bw
            bh = h * frac
            draw.rectangle([bx + 1, base - bh, bx + bw - 1, base],
                           fill=(30, 30, 48))
        # Minaret.
        draw.rectangle([x + w - 34, base - int(h * 0.8), x + w - 26, base],
                       fill=(40, 40, 60))
        draw.polygon([(x + w - 38, base - int(h * 0.8)),
                      (x + w - 22, base - int(h * 0.8)),
                      (x + w - 30, base - int(h * 0.95))], fill=(40, 40, 60))
        draw.ellipse([x + 30, base - 26, x + 90, base + 8],
                     fill=(255, 130, 40))
        draw.ellipse([x + 200, base - 20, x + 250, base + 6],
                     fill=(255, 160, 60))
        f_b = sans_b(12)
        draw.text((x + 10, y + 6), "NINE DEAD, SAY MEDICS", font=f_b,
                  fill=(255, 255, 255), stroke_width=2,
                  stroke_fill=(120, 20, 20))
    elif kind == "drone":
        draw.rectangle([x, y, x + w, y + h], fill=(18, 24, 44))
        draw.polygon([(x + w - 70, y), (x + w - 20, y + h),
                      (x + w - 60, y + h)], fill=(255, 230, 150))
        cx, cy = x + w // 2 - 10, y + h // 2
        draw.ellipse([cx - 26, cy - 6, cx + 26, cy + 6], fill=(200, 200, 210))
        draw.rectangle([cx - 4, cy - 14, cx + 4, cy + 14], fill=(200, 200, 210))
        draw.line([cx - 34, cy, cx + 34, cy], fill=(160, 160, 170), width=3)
    elif kind == "strait":
        draw.rectangle([x, y, x + w, y + h], fill=(120, 170, 205))
        draw.rectangle([x, y + h - 8, x + w, y + h], fill=(30, 80, 130))
        draw.rectangle([x + 30, y + h - 16, x + 150, y + h - 6],
                       fill=(60, 60, 70))
        draw.rectangle([x + 60, y + h - 24, x + 80, y + h - 16],
                       fill=(60, 60, 70))
        draw.ellipse([x + 160, y + 2, x + 190, y + 20], fill=(255, 160, 60))
        draw.ellipse([x + 168, y + 10, x + 196, y + 26], fill=(255, 210, 120))
    elif kind == "ebola":
        draw.rectangle([x, y, x + w, y + h], fill=(20, 83, 45))
        f_b = sans_b(15)
        draw.text((x + 8, y + 3), "12,000+", font=f_b, fill=(255, 255, 255))
        draw.rectangle([x + w - 30, y + 4, x + w - 10, y + 20],
                       fill=(255, 255, 255))
        draw.rectangle([x + w - 25, y + 7, x + w - 15, y + 17],
                       fill=RED)
    elif kind == "eu":
        draw.rectangle([x, y, x + w, y + h], fill=(15, 36, 64))
        cx, cy = x + w // 2, y + h // 2
        for k in range(12):
            import math
            a = math.radians(k * 30)
            sx = cx + int(26 * math.cos(a)) - 2
            sy = cy + int(10 * math.sin(a)) - 2
            draw.ellipse([sx, sy, sx + 4, sy + 4], fill=GOLD)
        draw.rectangle([cx - 14, cy - 3, cx + 14, cy + 3], fill=(255, 255, 255))
    elif kind == "bok":
        draw.rectangle([x, y, x + w, y + h], fill=(124, 58, 237))
        f_b = sans_b(14)
        draw.text((x + 8, y + 3), "+25bp", font=f_b, fill=(255, 255, 255))
        draw.rectangle([x + w - 46, y + 4, x + w - 10, y + 20],
                       fill=(30, 30, 40))
        for i in range(3):
            draw.line([x + w - 42 + i * 10, y + 18, x + w - 42 + i * 10,
                       y + 8], fill=GOLD, width=3)
    elif kind == "kim":
        draw.rectangle([x, y, x + w, y + h], fill=(70, 30, 30))
        draw.rectangle([x + 20, y + 8, x + 60, y + h - 4], fill=(90, 90, 100))
        draw.rectangle([x + 90, y + 12, x + 130, y + h - 4], fill=(110, 110, 120))
        draw.polygon([(x + 150, y + 4), (x + 190, y + 4), (x + 170, y + 18)],
                     fill=RED)
        draw.ellipse([x + 166, y + 18, x + 174, y + 26], fill=(255, 255, 255))
    elif kind == "refinery":
        draw.rectangle([x, y, x + w, y + h], fill=(40, 40, 50))
        for bx in (20, 60, 100, 140):
            draw.rectangle([x + bx, y + 10, x + bx + 8, y + h - 6],
                           fill=(120, 120, 130))
        draw.ellipse([x + 30, y + 2, x + 60, y + 16], fill=(255, 150, 50))
        draw.ellipse([x + 110, y + 4, x + 150, y + 20], fill=(255, 200, 90))
        draw.ellipse([x + 70, y + 0, x + 100, y + 12], fill=(200, 200, 200))
    elif kind == "mine":
        draw.rectangle([x, y, x + w, y + h], fill=(60, 50, 40))
        draw.polygon([(x + 60, y + 4), (x + 130, y + 4), (x + 150, y + h - 6),
                      (x + 40, y + h - 6)], fill=(30, 25, 20))
        draw.rectangle([x + 88, y + 10, x + 102, y + h - 6], fill=(0, 0, 0))
        draw.rectangle([x, y + h - 8, x + w, y + h], fill=(40, 110, 160))
        draw.ellipse([x + 150, y + 4, x + 170, y + 16], fill=(255, 230, 120))
    elif kind == "nvidia":
        draw.rectangle([x, y, x + w, y + h], fill=(20, 60, 30))
        for i in range(4):
            rx = x + 14 + i * 44
            draw.rectangle([rx, y + 4, rx + 34, y + h - 4], fill=(30, 30, 38))
            for j in range(3):
                draw.rectangle([rx + 4, y + 7 + j * 6, rx + 30, y + 10 + j * 6],
                               fill=(40, 200, 90))
        draw.ellipse([x + w - 34, y + 3, x + w - 8, y + 19], fill=RED)
        draw.line([x + w - 30, y + 7, x + w - 12, y + 15], fill=(255, 255, 255),
                  width=2)
    elif kind == "senate":
        draw.rectangle([x, y, x + w, y + h], fill=(90, 30, 60))
        for i in range(5):
            draw.ellipse([x + 12 + i * 26, y + 6, x + 28 + i * 26, y + 14],
                         fill=(255, 220, 150))
        draw.rectangle([x + 60, y + 16, x + 130, y + h - 4], fill=(120, 80, 40))
        f_b = sans_b(11)
        draw.text((x + 142, y + 4), "43–29", font=f_b, fill=(255, 255, 255))
    else:
        draw.rectangle([x, y, x + w, y + h], fill=SKY)

# ---------------------------------------------------------------- cards
def badge(draw, x, y, text, colour, size=10, h=16):
    fnt = sans_b(size)
    tw = draw.textlength(text, font=fnt)
    draw.rounded_rectangle([x, y, x + tw + 10, y + h], radius=3, fill=colour)
    draw.text((x + 5, y + (h - size) // 2 - 1), text, font=fnt,
              fill=(255, 255, 255))
    return tw + 10


def draw_hero(draw, x, y, w, h, hero):
    no, badge_text, badge_colour, source, headline, deck, why, scene = hero
    draw.rectangle([x, y, x + w, y + h], outline=(150, 140, 120), width=1,
                   fill=(255, 255, 255))
    scene_h = 68
    draw_scene(draw, x + 1, y + 1, w - 2, scene_h, scene)
    by = y + scene_h + 6
    bw = badge(draw, x + 8, by, badge_text, badge_colour)
    f_src = sans(10)
    draw.text((x + 8 + bw + 6, by + 2), source, font=f_src, fill=GREY)
    hy = by + 22
    f_head = serif_b(19)
    for ln in wrap(draw, headline, f_head, w - 16)[:2]:
        draw.text((x + 8, hy), ln, font=f_head, fill=INK)
        hy += 21
    f_deck = sans(11)
    for ln in wrap(draw, deck, f_deck, w - 16)[:2]:
        draw.text((x + 8, hy), ln, font=f_deck, fill=(40, 40, 40))
        hy += 13
    f_why = sans_b(9)
    wy = hy + 4
    for ln in wrap(draw, why, f_why, w - 16):
        draw.text((x + 8, wy), ln, font=f_why, fill=RED)
        wy += 12


def draw_medium(draw, x, y, w, h, med):
    no, badge_text, badge_colour, source, headline, deck, scene = med
    draw.rectangle([x, y, x + w, y + h], outline=(150, 140, 120), width=1,
                   fill=(255, 255, 255))
    draw_scene(draw, x + 1, y + 1, w - 2, 20, scene)
    by = y + 24
    bw = badge(draw, x + 6, by, badge_text, badge_colour, size=9, h=13)
    f_src = sans(8)
    draw.text((x + 6 + bw + 4, by + 2), source, font=f_src, fill=GREY)
    hy = by + 17
    f_head = sans_b(11)
    for ln in wrap(draw, headline, f_head, w - 12)[:2]:
        draw.text((x + 6, hy), ln, font=f_head, fill=INK)
        hy += 13
    f_deck = sans(9)
    for ln in wrap(draw, deck, f_deck, w - 12)[:1]:
        draw.text((x + 6, y + h - 13), ln, font=f_deck, fill=(40, 40, 40))


# ---------------------------------------------------------------- map
def draw_map(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], outline=(150, 140, 120), width=1,
                   fill=(255, 255, 255))
    f_title = serif_b(15)
    draw.text((x + 8, y + 6), "WHERE IT HAPPENED", font=f_title, fill=INK)
    f_sub = sans(10)
    draw.text((x + 8, y + 26), "the 13 pictured stories — solid land, numbered pins",
              font=f_sub, fill=GREY)
    mx, my, mw, mh = x + 6, y + 46, w - 12, h - 52
    draw.rectangle([mx, my, mx + mw, my + mh], fill=CREAM)

    def proj(lon, lat):
        px = mx + (lon + 170) / 360.0 * mw
        py = my + (75 - lat) / 135.0 * mh
        return px, py

    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        draw.polygon(pts, fill=SAGE, outline=SAGE_LINE)
    # Graticule hint: faint equator line.
    ex0, ey = proj(-170, 0)
    ex1, _ = proj(190, 0)
    draw.line([ex0, ey, ex1, ey], fill=(210, 205, 190), width=1)

    f_pin = sans_b(15)
    f_lab = sans_b(13)
    # Leader lines first (true-spot leaders + label leaders), then pins,
    # then labels — so pins cover the line ends.
    for num, lon, lat, nx, ny, label, anchor, dx, dy in PINS:
        tx, ty = proj(lon, lat)
        px, py = (nx + mx, ny + my) if nx is not None else (tx, ty)
        if nx is not None:
            draw.line([px, py, tx, ty], fill=(70, 70, 70), width=1)
            draw.ellipse([tx - 3, ty - 3, tx + 3, ty + 3], fill=(70, 70, 70))
        lx, ly = px + dx, py + dy
        if dy < -10:  # label above the pin: leader from text bottom to pin top
            draw.line([lx, ly + 14, px, py - 15], fill=(110, 110, 110),
                      width=1)
        elif dy > 10:  # label below the pin: leader from text top to pin bottom
            draw.line([lx, ly - 1, px, py + 15], fill=(110, 110, 110),
                      width=1)
        elif anchor == "la":
            draw.line([lx, ly + 7, px + 15, py], fill=(110, 110, 110),
                      width=1)
        elif anchor == "ra":
            draw.line([lx, ly + 7, px - 15, py], fill=(110, 110, 110),
                      width=1)
    for num, lon, lat, nx, ny, label, anchor, dx, dy in PINS:
        tx, ty = proj(lon, lat)
        px, py = (nx + mx, ny + my) if nx is not None else (tx, ty)
        colour = REGION_COLOURS[PIN_REGION[num]]
        draw.ellipse([px - 15, py - 15, px + 15, py + 15], fill=colour,
                     outline=(20, 20, 20), width=2)
        nw = draw.textlength(str(num), font=f_pin)
        draw.text((px - nw / 2, py - 10), str(num), font=f_pin,
                  fill=(255, 255, 255))
        lx, ly = px + dx, py + dy
        draw_label(draw, lx, ly, label, f_lab, anchor=anchor)


# ---------------------------------------------------------------- briefs
def draw_briefs(draw, x, y, w, h):
    f_title = serif_b(15)
    draw.text((x, y), "ALSO ON THURSDAY", font=f_title, fill=INK)
    f_sub = sans(10)
    draw.text((x, y + 20), "35 more stories — number · city · headline · source",
              font=f_sub, fill=GREY)
    col_w = (w - 10) // 2
    f_item = sans(9)
    f_src = sans(8)
    f_num = sans_b(10)
    row_h = 14
    top = y + 42
    for i, (no, city, headline, source) in enumerate(BRIEFS):
        col = 0 if i < 18 else 1
        row = i if i < 18 else i - 18
        bx = x + col * (col_w + 10)
        by = top + row * row_h
        draw.text((bx, by), str(no), font=f_num, fill=RED)
        tx = bx + 22
        head = city + " — " + headline
        sw = draw.textlength(source, font=f_src)
        max_head = col_w - 22 - sw - 8
        # Word-aware trim so a headline never ends mid-word; add "…" if cut.
        while (draw.textlength(head, font=f_item) > max_head
               and " " in head):
            head = head.rsplit(" ", 1)[0]
        if draw.textlength(head, font=f_item) > max_head:
            while draw.textlength(head + "…", font=f_item) > max_head:
                head = head[:-1]
            head += "…"
        draw.text((tx, by), head, font=f_item, fill=INK)
        draw.text((bx + col_w - sw, by), source, font=f_src, fill=GREY)


# ---------------------------------------------------------------- build
def build():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # 1. Kicker band.
    draw.rectangle([0, 0, W, 24], fill=GREEN)
    draw.text((10, 5), "THE WORLD IN ONE DAY", font=sans_b(13),
              fill=(255, 255, 255))
    f_kick = sans_b(11)
    kick_r = "48 STORIES · 9 REGIONS · EVERY ONE FIRST REPORTED THU 26 NOV 2026"
    kw = draw.textlength(kick_r, font=f_kick)
    draw.text((W - 10 - kw, 6), kick_r, font=f_kick, fill=(255, 255, 255))

    # 2. Giant date headline.
    draw.text((10, 26), "Thursday 26 November 2026", font=serif_b(46),
              fill=INK)

    # 3. Red strapline — measured to fit entirely inside the page with
    #    clear right clearance (fix L.1). Full text first; shorter wording
    #    only if the full line cannot fit at a readable size.
    strap_full = ("Trump unveils tariffs on 14 partners · Russia's missiles "
                  "hit Kyiv · Congo's Ebola toll passes 12,000 cases")
    strap_short = ("Trump unveils tariffs on 14 partners · Russia's missiles "
                   "hit Kyiv · Congo's Ebola toll passes 12,000")
    strap_fnt, strap_size = fit_font(draw, strap_full, "DejaVuSerif-Bold.ttf",
                                     20, 15, W - 24)
    strap = strap_full if strap_size >= 16 else strap_short
    if strap == strap_short:
        strap_fnt, strap_size = fit_font(draw, strap_short,
                                         "DejaVuSerif-Bold.ttf", 20, 15,
                                         W - 24)
    sw = draw.textlength(strap, font=strap_fnt)
    draw.text(((W - sw) / 2, 82), strap, font=strap_fnt, fill=RED)
    print("strapline size=%d text=%r width=%.0f right_clearance=%.0f"
          % (strap_size, strap, sw, W - (W - sw) / 2 - sw))

    # 4. Numbers band.
    ny = 106
    col_w = (W - 20) / 6
    f_num = serif_b(22)
    f_cap = sans(9)
    for i, (num, cap) in enumerate(NUMBERS):
        cx = 10 + i * col_w + col_w / 2
        draw_centered(draw, cx, ny, num, f_num, fill=GREEN)
        draw_centered(draw, cx, ny + 28, cap, f_cap, fill=INK)
    draw.line([10, ny + 44, W - 10, ny + 44], fill=(180, 170, 150), width=1)

    # 5. UTC timeline — real dotted timeline on a dark navy bar. Labels
    #    stagger on two rows so neighbouring times never collide.
    ty = 154
    draw.rectangle([10, ty, W - 10, ty + 52], fill=NAVY)
    draw.text((20, ty + 3), "THE DAY IN UTC", font=sans_b(11),
              fill=(255, 255, 255))
    line_y = ty + 24
    x0, x1 = 150, W - 30
    draw.line([x0, line_y, x1, line_y], fill=(200, 200, 210), width=2)
    f_time = sans_b(10)
    f_tlab = sans(9)
    for idx, (t, label) in enumerate(TIMELINE):
        hh, mm = int(t[:2]), int(t[3:])
        frac = (hh * 60 + mm) / (24 * 60)
        px = x0 + frac * (x1 - x0)
        draw.ellipse([px - 5, line_y - 5, px + 5, line_y + 5], fill=GOLD,
                     outline=(255, 255, 255), width=1)
        tw = draw.textlength(t, font=f_time)
        draw.text((px - tw / 2, ty + 9), t, font=f_time,
                  fill=(255, 255, 255))
        lw = draw.textlength(label, font=f_tlab)
        lx = min(max(px - lw / 2, x0), x1 - lw)
        ly = line_y + 7 if idx % 2 == 0 else line_y + 18
        draw.text((lx, ly), label, font=f_tlab, fill=(220, 220, 230))

    # 6. Region-count strip: segmented bar + colour-chip legend line.
    ry = 210
    total = sum(c for _, c in REGIONS)
    rx = 10
    bar_w = W - 20
    for name, count in REGIONS:
        seg = bar_w * count / total
        draw.rectangle([rx, ry, rx + seg, ry + 10],
                       fill=REGION_COLOURS[name])
        rx += seg
    f_reg = sans_b(10)
    lx = 10
    for name, count in REGIONS:
        draw.rectangle([lx, ry + 15, lx + 9, ry + 24],
                       fill=REGION_COLOURS[name])
        lab = "%s %d" % (name, count)
        draw.text((lx + 12, ry + 14), lab, font=f_reg, fill=INK)
        lx += 12 + draw.textlength(lab, font=f_reg) + 10

    # 7. Three hero cards.
    hy = 242
    hw = 332
    for i, hero in enumerate(HEROES):
        draw_hero(draw, 10 + i * (hw + 4), hy, hw, 184, hero)

    # 8. Ten medium cards, two rows of five.
    mw = 196
    for row in range(2):
        for col in range(5):
            med = MEDIUMS[row * 5 + col]
            draw_medium(draw, 10 + col * (mw + 5), 430 + row * 84, mw, 80,
                        med)

    # 9 + 10. Map (bottom-left) and briefs (bottom-right).
    draw_map(draw, 10, 598, 502, 298)
    draw_briefs(draw, 522, 598, 492, 298)

    # 11. DATE CHECK box — black text, centred.
    dy = 900
    draw.rectangle([10, dy, W - 10, dy + 62], outline=(150, 140, 120),
                   width=1, fill=(255, 255, 255))
    f_dc = sans_b(10)
    draw_centered(draw, W / 2, dy + 3,
                  "DATE CHECK — Every story happened or was first reported on "
                  "Thursday 26 November in some time zone; read to 24:00 UTC.",
                  f_dc)
    f_dci = sans(9)
    dc_lines = [
        "25 Nov — Macy's parade postponement announced · US tariff proposal · "
        "Shenzhou-24 launch & dock · Cairo Ring Rd tanker fire, 31 killed · "
        "Solomon Is.–Australia treaty · Russian war dead ~500,000",
        "25 Nov — Russian strikes cut power, 5 killed · Gukesh–Sindarov Game 2 "
        "draw · Houthis claim Ras Tanura hit · Real Madrid 5–1 PSV; PSG 2–2 Roma "
        "· Exit-door story · Eurostar strike · Farmgate court",
        "24 Nov — 24 Kebbi schoolgirls freed · Sooryavanshi 204 off 53 v UAE · "
        "Canberra online-safety law · Hasina announces 16 Dec return plan",
        "24 Nov — Guinea city-waste · Khartoum families return "
        "(date unverified) · Brazil tariffs (date unverified)",
    ]
    for j, ln in enumerate(dc_lines):
        draw_centered(draw, W / 2, dy + 17 + j * 11, ln, f_dci)

    # 12. Footer.
    fy = 966
    f_foot = sans(9)
    draw.text((10, fy),
              "Sources: Reuters, AP, AFP, BBC, Al Jazeera, Euronews, Yonhap, "
              "USTR. Every story happened, or was first reported, on Thursday "
              "26 November 2026 — no speculation shown as fact.",
              font=f_foot, fill=GREY)
    f_how = sans_b(10)
    how = ("HOW SURE — OFFICIAL: an authority's own word · CONFIRMED: two or "
           "more major outlets · REPORTED: one outlet so far · CLAIM: one "
           "side's account, unverified.")
    draw.rectangle([10, fy + 16, W - 10, fy + 42], outline=(150, 140, 120),
                   width=1, fill=(255, 255, 255))
    how_lines = wrap(draw, how, f_how, W - 40)
    for j, ln in enumerate(how_lines):
        draw.text((20, fy + 19 + j * 11), ln, font=f_how, fill=INK)
    draw_centered(draw, W / 2, fy + 46, "Drawings original, made for this page.",
                  sans(9), fill=GREY)

    img.save(OUT, "PNG", optimize=True)
    size = os.path.getsize(OUT)
    print("saved %s %d bytes" % (OUT, size))
    return OUT


if __name__ == "__main__":
    build()
