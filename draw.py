#!/usr/bin/env python3
"""NEWS-IMAGE-06 — draws entry.png (1024x1024) direct to a pixel canvas.

Fresh build from zero for Sunday 6 December 2026. 30 stories, every one
happened or first reported on 6 Dec 2026 in some time zone (see RESEARCH.md
for the per-story DATE CHECK; 9 stories the live top entries wrongly date
to 6 Dec are named in the LEFT OUT strip instead). 6 continents, 3
illustrated leads, 11 illustrated cards, a real world map with numbered
pins, a numbers strip, an ALSO list and a LEFT OUT strip.
Run: python3 draw.py  (writes entry.png next to this file, deterministic).
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

NAVY = (13, 27, 62)
NAVY2 = (24, 48, 96)
GOLD = (212, 175, 55)
PAPER = (248, 246, 240)
INK = (20, 20, 24)
MUTE = (96, 96, 102)
RED = (178, 34, 34)
DARKRED = (140, 20, 20)
BLUE = (30, 90, 168)
GREEN = (34, 120, 70)
CARD = (255, 255, 255)
LINE = (205, 203, 195)
MAPSEA = (176, 208, 226)
MAPLAND = (118, 168, 118)
SKY = (135, 180, 220)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text(d, xy, s, fnt, fill):
    d.text(xy, s, font=fnt, fill=fill)


def rrect(d, box, fill, outline=None, width=1):
    d.rounded_rectangle(box, radius=6, fill=fill, outline=outline, width=width)


# ---- simplified continent outlines, (lon, lat) ----
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-80, 73),
     (-65, 60), (-55, 52), (-60, 45), (-75, 35), (-80, 25), (-90, 20),
     (-97, 16), (-105, 20), (-115, 28), (-125, 40), (-150, 60), (-168, 66)],
    [(-80, 10), (-60, 8), (-50, 0), (-35, -8), (-40, -20), (-48, -28),
     (-58, -35), (-65, -45), (-70, -55), (-73, -40), (-75, -20), (-80, -5),
     (-80, 10)],
    [(-10, 36), (-5, 44), (0, 50), (5, 58), (10, 58), (18, 56), (25, 60),
     (30, 70), (40, 68), (45, 60), (40, 50), (30, 45), (28, 40), (20, 40),
     (12, 44), (5, 43), (-2, 37), (-10, 36)],
    [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (32, 31), (35, 28),
     (43, 12), (51, 10), (48, 0), (40, -10), (35, -20), (30, -30),
     (20, -35), (15, -28), (12, -18), (9, -5), (9, 4), (-8, 5), (-17, 15)],
    [(40, 70), (60, 73), (90, 75), (120, 77), (150, 72), (170, 66),
     (180, 65), (160, 60), (140, 45), (130, 35), (122, 30), (110, 20),
     (105, 8), (100, 5), (95, 15), (90, 22), (80, 8), (75, 20), (65, 25),
     (55, 25), (48, 30), (43, 35), (40, 42), (40, 55), (40, 70)],
    [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32), (137, -35),
     (142, -38), (147, -39), (150, -37), (153, -32), (153, -27), (146, -19),
     (142, -11), (137, -12), (132, -12), (126, -14), (122, -17), (113, -22)],
    [(167, -45), (174, -41), (178, -38), (174, -35), (167, -45)],
]

# (number, label, lon, lat)
PINS = [
    (1, "Fort Hood, Texas", -97.8, 31.1),
    (2, "Fuding, Fujian", 119.6, 27.3),
    (3, "Riyadh / Doha", 49.0, 25.0),
    (4, "Reko Diq, Pakistan", 62.0, 28.9),
    (5, "Kyiv", 30.5, 50.4),
    (6, "Banjul, Gambia", -16.6, 13.5),
    (7, "Hormuz strait", 56.5, 26.6),
    (8, "Gaza", 34.5, 31.5),
    (9, "Washington DC", -77.0, 38.9),
    (10, "South China Sea", 118.0, 13.0),
    (11, "London", -0.1, 51.5),
    (12, "Geneva", 6.1, 46.2),
    (13, "Auckland", 174.8, -36.8),
    (14, "Caracas", -66.9, 10.5),
]


# ---- scene painters: each draws inside (x, y, w, h) ----
def scene_forthood(d, x, y, w, h):
    # dawn sky over the base: flag at half-mast, courthouse silhouette
    for i in range(h):
        t = i / max(1, h - 1)
        d.line([(x, y + i), (x + w, y + i)],
               fill=(int(250 - 110 * t), int(190 - 60 * t), int(110 + 60 * t)))
    d.ellipse([x + w - 52, y + 8, x + w - 14, y + 46], fill=(255, 214, 130))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(60, 52, 44))
    d.rectangle([x + 18, y + h - 62, x + w - 60, y + h - 26], fill=(52, 46, 40))
    d.rectangle([x + 26, y + h - 74, x + w - 68, y + h - 62], fill=(52, 46, 40))
    px = x + w - 34
    d.line([(px, y + 12), (px, y + h - 26)], fill=(40, 40, 40), width=3)
    fx, fy = px + 3, y + 30  # flag at half-mast
    for i in range(7):
        col = (178, 34, 34) if i % 2 == 0 else (240, 240, 240)
        d.rectangle([fx, fy + i * 4, fx + 34, fy + i * 4 + 4], fill=col)
    d.rectangle([fx, fy, fx + 14, fy + 16], fill=(30, 50, 110))
    for sx in (fx + 4, fx + 10):
        for sy in (fy + 4, fy + 10):
            d.point((sx, sy), fill=(255, 255, 255))


def scene_tunnel(d, x, y, w, h):
    # tunnel mouth at night: grey arch, road, burning truck, smoke
    d.rectangle([x, y, x + w, y + h], fill=(28, 26, 30))
    d.pieslice([x + w * 0.10, y + h * 0.02, x + w * 0.90, y + h * 1.30],
               180, 360, fill=(12, 12, 14), outline=(150, 150, 155), width=3)
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(70, 70, 74))
    for i in range(5):
        d.line([(x + w * (0.08 + i * 0.18), y + h - 7),
                (x + w * (0.14 + i * 0.18), y + h - 7)],
               fill=(240, 200, 40), width=2)
    # truck: trailer + cab, flames licking from its tyres
    tx, ty = x + w * 0.28, y + h * 0.58
    d.rectangle([tx, ty, tx + w * 0.36, ty + h * 0.24], fill=(190, 190, 195),
                outline=(90, 90, 95))
    d.rectangle([tx + w * 0.36, ty + h * 0.08, tx + w * 0.47, ty + h * 0.24],
                fill=(150, 70, 50))
    for i, col in enumerate([(255, 140, 0), (255, 90, 0), (255, 200, 60)]):
        bw = w * (0.26 - i * 0.05)
        cx = tx + w * 0.18
        d.polygon([(cx - bw / 2, ty + h * 0.24),
                   (cx, ty - h * (0.06 + i * 0.12)),
                   (cx + bw / 2, ty + h * 0.24)], fill=col)
    d.ellipse([x + w * 0.08, y + h * 0.06, x + w * 0.26, y + h * 0.26],
              fill=(120, 120, 120))
    d.ellipse([x + w * 0.68, y + h * 0.02, x + w * 0.88, y + h * 0.22],
              fill=(150, 150, 150))
    d.ellipse([tx + w * 0.06, ty + h * 0.20 - 4, tx + w * 0.12, ty + h * 0.20 + 4],
              fill=(20, 20, 20))
    d.ellipse([tx + w * 0.22, ty + h * 0.20 - 4, tx + w * 0.28, ty + h * 0.20 + 4],
              fill=(20, 20, 20))


def scene_gulf(d, x, y, w, h):
    # dusk sea, two ships, missile arcs, Doha towers on the horizon
    d.rectangle([x, y, x + w, y + h * 0.55], fill=(232, 150, 80))
    d.ellipse([x + w - 46, y + 10, x + w - 12, y + 44], fill=(255, 220, 140))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(24, 68, 110))
    d.rectangle([x, y + h * 0.55, x + w, y + h * 0.60], fill=(40, 90, 135))
    for tx in (x + 8, x + 34, x + 62):
        d.rectangle([tx, y + h * 0.38, tx + 12, y + h * 0.55], fill=(40, 40, 52))
    d.polygon([(x + 12, y + h * 0.62), (x + 44, y + h * 0.62),
               (x + 40, y + h * 0.74), (x + 16, y + h * 0.74)], fill=(30, 30, 38))
    d.rectangle([x + 24, y + h * 0.54, x + 34, y + h * 0.62], fill=(30, 30, 38))
    d.polygon([(x + w - 60, y + h * 0.66), (x + w - 28, y + h * 0.66),
               (x + w - 32, y + h * 0.78), (x + w - 56, y + h * 0.78)],
              fill=(52, 52, 60))
    for i in range(9):
        t = i / 8
        ax = x + w * 0.25 + t * w * 0.45
        ay = y + h * 0.55 - (1 - (2 * t - 1) ** 2) * h * 0.42
        d.ellipse([ax - 2, ay - 2, ax + 2, ay + 2], fill=(255, 220, 90))
    d.ellipse([x + w * 0.68, y + h * 0.10, x + w * 0.72, y + h * 0.16],
              fill=(255, 240, 160))


def thumb(d, x, y, s, kind):
    """Small 64px-ish icon tile for a card. s is the tile size."""
    bg = {"mine": (122, 92, 60), "eye": (24, 48, 96), "kyiv": (52, 52, 60),
          "house": (240, 240, 235), "drum": (200, 160, 60), "sat": (16, 20, 40),
          "ball": (34, 120, 70), "ball2": (140, 20, 30), "sea": (30, 90, 168),
          "coin": (212, 175, 55), "rain": (90, 110, 130)}[kind]
    d.rectangle([x, y, x + s, y + s], fill=bg)
    c = s // 2
    if kind == "mine":
        d.polygon([(x + 6, y + s - 8), (x + c, y + 10), (x + s - 6, y + s - 8)],
                  fill=(70, 52, 34))
        d.ellipse([x + c - 9, y + s - 26, x + c + 9, y + s - 8],
                  fill=(255, 200, 40))
    elif kind == "eye":
        d.ellipse([x + 6, y + c - 12, x + s - 6, y + c + 12], fill=(255, 255, 255))
        d.ellipse([x + c - 10, y + c - 10, x + c + 10, y + c + 10], fill=(30, 90, 168))
        d.ellipse([x + c - 4, y + c - 4, x + c + 4, y + c + 4], fill=(10, 10, 14))
    elif kind == "kyiv":
        for bx in (x + 8, x + 24, x + 40):
            d.rectangle([bx, y + 26, bx + 12, y + s - 8], fill=(200, 200, 200))
        d.line([(x + c, y + 6), (x + c - 12, y + 24), (x + c, y + 18),
                (x + c + 12, y + 24), (x + c, y + 6)], fill=(255, 200, 40), width=2)
    elif kind == "house":
        d.polygon([(x + 6, y + c), (x + c, y + 10), (x + s - 6, y + c)],
                  fill=(178, 34, 34))
        d.rectangle([x + 12, y + c, x + s - 12, y + s - 8], fill=(255, 255, 255),
                    outline=(120, 120, 120))
        d.rectangle([x + c - 5, y + c + 10, x + c + 5, y + s - 8], fill=(60, 60, 60))
    elif kind == "drum":
        d.ellipse([x + 12, y + 14, x + s - 12, y + 30], fill=(140, 90, 30))
        d.rectangle([x + 12, y + 22, x + s - 12, y + s - 14], fill=(160, 110, 40))
        d.ellipse([x + 12, y + s - 26, x + s - 12, y + s - 10], fill=(120, 76, 26))
        for mx, my in ((x + 16, y + 12), (x + s - 18, y + 10), (x + c, y + 8)):
            d.ellipse([mx - 3, my - 3, mx + 3, my + 3], fill=(255, 255, 255))
    elif kind == "sat":
        d.rectangle([x + c - 8, y + c - 6, x + c + 8, y + c + 6], fill=(200, 200, 210))
        d.rectangle([x + 6, y + c - 4, x + c - 8, y + c + 4], fill=(40, 90, 168))
        d.rectangle([x + c + 8, y + c - 4, x + s - 6, y + c + 4], fill=(40, 90, 168))
        d.ellipse([x + 4, y + 4, x + s - 4, y + s - 4], outline=(120, 140, 180))
        d.ellipse([x + s - 16, y + 6, x + s - 8, y + 14], fill=(255, 220, 90))
    elif kind in ("ball", "ball2"):
        d.rectangle([x, y, x + s, y + s], fill=(34, 120, 70) if kind == "ball"
                    else (20, 90, 60))
        d.line([(x, y + c), (x + s, y + c)], fill=(255, 255, 255), width=2)
        d.ellipse([x + c - 13, y + c - 13, x + c + 13, y + c + 13],
                  fill=(255, 255, 255), outline=(20, 20, 20))
        d.polygon([(x + c, y + c - 6), (x + c + 6, y + c + 4), (x + c - 6, y + c + 4)],
                  fill=(20, 20, 20))
    elif kind == "sea":
        d.rectangle([x, y + s - 22, x + s, y + s], fill=(16, 60, 110))
        d.polygon([(x + 10, y + s - 22), (x + 34, y + s - 22),
                   (x + 30, y + s - 12), (x + 14, y + s - 12)], fill=(60, 60, 70))
        for i in range(3):
            d.arc([x + 30 + i * 8, y + 8 + i * 6, x + 52 + i * 8, y + 30 + i * 6],
                  200, 340, fill=(180, 220, 255), width=2)
    elif kind == "coin":
        d.ellipse([x + 8, y + 8, x + s - 8, y + s - 8], fill=(240, 200, 60),
                  outline=(140, 100, 10), width=2)
        d.text((x + c - 9, y + c - 15), "B", font=font(FB, 28), fill=(140, 100, 10))
    elif kind == "rain":
        d.polygon([(x + 8, y + s - 8), (x + c - 6, y + 30), (x + c + 10, y + s - 8)],
                  fill=(230, 220, 200))
        d.polygon([(x + s - 26, y + s - 8), (x + s - 14, y + 36),
                   (x + s - 2, y + s - 8)], fill=(210, 200, 180))
        for i in range(4):
            d.line([(x + 10 + i * 12, y + 8), (x + 6 + i * 12, y + 22)],
                   fill=(200, 220, 240), width=2)


# ---- content ----
LEADS = [
    ("1  FORT HOOD", "Firing squad executes Fort Hood gunman",
     "Nidal Hasan, who killed 13 at Fort Hood in 2009, is executed — the "
     "first US military execution since 1961.",
     scene_forthood),
    ("2  FUJIAN, CHINA", "26 die in Jikeng tunnel fire",
     "A truck's tyres catch fire in the Jikeng Tunnel at Fuding; smoke "
     "traps a bus behind it and kills 26.",
     scene_tunnel),
    ("3  THE GULF", "Gulf on edge as Houthis threaten Riyadh",
     "Coalition hits back as Houthis threaten Riyadh; US probes its "
     "downed F-16 for friendly fire.",
     scene_gulf),
]

CARDS = [
    ("mine", "REKO DIQ", "8 hostages dead in Pakistan mine attack",
     "Australian and two South Africans among 8 hostages dead."),
    ("eye", "MI6 CHIEF", "600,000+ Russian troops killed, spy chief says",
     "Warns of 'potentially catastrophic' AI risks."),
    ("kyiv", "KYIV", "Russian missile strike hits Kyiv homes",
     "Saturday strike damages houses in the capital; talks stall."),
    ("house", "PENTAGON", "Hegseth presses for $1.5tn defence budget",
     "Urges Congress to fund Trump's $1.5tn military buildup."),
    ("drum", "GAMBIA", "Gambians vote with marbles, not ballots",
     "Barrow seeks a third term; count under way, results due Sunday."),
    ("sat", "SPACE WEAPON", "US admiral: China test 'lifts veil' on space war",
     "Paparo warns after Beijing's orbital weapon test."),
    ("ball", "MAN UTD", "United 3–1 Coventry after protest delay",
     "Protest delays kick-off 95 min; Pochettino's first league win."),
    ("ball2", "CHELSEA", "Chelsea 3–0 Liverpool",
     "Caicedo stars; Barcola sent off at Stamford Bridge."),
    ("sea", "SOUTH CHINA SEA", "China water-cannons Philippine vessel",
     "Coast guard fires twice at a patrol boat in Manila's EEZ."),
    ("coin", "BITCOIN", "Bitcoin falls below $41,000",
     "Halved in a month on AI-encryption fears."),
    ("rain", "GAZA", "Rain floods Gaza tent camps",
     "1.4m displaced face cold and disease as winter sets in."),
]

NUMBERS = [
    ("26", "killed in Fujian tunnel fire"),
    ("8", "hostages dead, Reko Diq"),
    ("600,000+", "Russian troops killed — MI6"),
    ("$1.5tn", "Pentagon budget ask"),
    ("<$41,000", "Bitcoin, halved in a month"),
    ("1.4m", "displaced in Gaza camps"),
]

ALSO = [
    "NFL: Herbert clears protocol, starts Sunday vs Bucs",
    "Democrats seek Iran-war curbs in shutdown talks; funds end 11 Dec",
    "HEZBOLLAH launches political campaign; Beirut protests, day 5",
    "FRANCE to halve tourist visas for Russians, 2025–2027",
    "EU, NATO, Ukraine urge Russia to set a talks date",
    "G20: Trump expects no Putin in Florida; Ukraine unlikely invited",
    "MANGIONE lawyers ask for a 25-year maximum sentence",
    "GONZÁLEZ returns to Venezuela after 27 months in exile",
    "IRAN claims the US F-16 was hit by friendly fire; seized a US boat",
    "GREECE tax site briefly offline after a cyber-attack",
    "CUBA condemns leaflet-dropping plane over its airspace",
    "BANGLADESH: 4 security staff killed in KNF ambush",
    "HENNA joins UNESCO heritage list; India's total reaches 17",
    "INDIA: Modi at police chiefs' meet; $194bn Bali pipeline",
    "CHESS: Sindarov leads Gukesh after an eighth-game draw",
    "OCEANIA: Australia v New Zealand, FIBA U15 final in Auckland",
]

LEFT_OUT = ("NOT 6 DECEMBER — first reported earlier: Papua riots toll (4 Dec) · "
            "Bolton sentenced (4 Dec) · US jobs −6,000 (4 Dec) · Sarov blast (4 Dec) · "
            "Tunisia boat, 23 dead (4 Dec) · Spain election (30 Nov) · Kim–Xi talks "
            "(2 Dec) · China space-weapon test itself (1 Dec) · Nvidia 10-Q delay "
            "(4 Dec) · Waltz named press secretary (4 Dec) · F-16 crash itself (4 Dec)")


def draw_header(d):
    d.rectangle([0, 0, W, 116], fill=NAVY)
    d.rectangle([0, 116, W, 120], fill=GOLD)
    text(d, (16, 12), "THE WORLD IN ONE DAY  •  30 STORIES  •  6 CONTINENTS",
         font(FB, 15), GOLD)
    text(d, (14, 34), "SUNDAY 6 DECEMBER 2026", font(SERIF, 42), (255, 255, 255))
    text(d, (16, 88), "The day's world news, in one picture — every story happened or was "
         "first reported on 6 December, in some time zone.",
         font(FR, 14), (200, 208, 225))


def draw_numbers(d):
    y0, y1 = 120, 164
    d.rectangle([0, y0, W, y1], fill=(255, 255, 255))
    cw = W / 6
    for i, (num, lab) in enumerate(NUMBERS):
        x = i * cw
        if i:
            d.line([(x, y0 + 8), (x, y1 - 8)], fill=LINE, width=1)
        f1, f2 = font(FB, 20), font(FR, 11)
        tw = d.textlength(num, font=f1)
        text(d, (x + (cw - tw) / 2, y0 + 5), num, f1, RED if i % 2 == 0 else NAVY)
        for j, ln in enumerate(wrap(d, lab, f2, cw - 14)):
            text(d, (x + 8, y0 + 27 + j * 12), ln, f2, MUTE)


def draw_leads(d):
    y0, y1 = 172, 396
    cw, gap = 330, 8
    x0 = 10
    for i, (kick, head, body, scene) in enumerate(LEADS):
        x = x0 + i * (cw + gap)
        rrect(d, (x, y0, x + cw, y1), CARD, outline=LINE)
        scene(d, x + 6, y0 + 6, cw - 12, 112)
        text(d, (x + 10, y0 + 124), kick, font(FB, 13), RED)
        y = y0 + 144
        for ln in wrap(d, head, font(FB, 18), cw - 20)[:2]:
            text(d, (x + 10, y), ln, font(FB, 18), INK)
            y += 21
        y += 2
        for ln in wrap(d, body, font(FR, 11), cw - 20)[:2]:
            text(d, (x + 10, y), ln, font(FR, 11), (60, 60, 66))
            y += 14


def draw_cards(d):
    y0 = 404
    cw, ch, gap = 246, 80, 6
    for i, (kind, kick, head, body) in enumerate(CARDS):
        row, col = divmod(i, 4)
        x = 10 + col * (cw + gap)
        y = y0 + row * (ch + gap)
        rrect(d, (x, y, x + cw, y + ch), CARD, outline=LINE)
        thumb(d, x + 5, y + 8, 60, kind)
        tx = x + 72
        text(d, (tx, y + 5), kick, font(FB, 11), RED)
        yy = y + 20
        for ln in wrap(d, head, font(FB, 12), cw - 78)[:2]:
            text(d, (tx, yy), ln, font(FB, 12), INK)
            yy += 14
        for ln in wrap(d, body, font(FR, 10), cw - 78)[:2]:
            text(d, (tx, yy), ln, font(FR, 10), (70, 70, 76))
            yy += 12
    # 12th cell: the day in one line
    x = 10 + 3 * (cw + gap)
    y = y0 + 2 * (ch + gap)
    rrect(d, (x, y, x + cw, y + ch), NAVY)
    text(d, (x + 10, y + 8), "THE DAY IN ONE LINE", font(FB, 11), GOLD)
    for j, ln in enumerate(wrap(d, "A firing squad in Texas, a fire in Fujian "
         "and a Gulf on the brink — Sunday's world, at a glance.",
         font(FR, 11), cw - 20)):
        text(d, (x + 10, y + 26 + j * 14), ln, font(FR, 11), (230, 232, 240))


def draw_map(d):
    y0, y1 = 660, 832
    rrect(d, (10, y0, 1014, y1), CARD, outline=LINE)
    text(d, (20, y0 + 8), "WHERE IT HAPPENED", font(FB, 13), NAVY)
    mx, my, mw, mh = 18, 686, 648, 138
    d.rectangle([mx, my, mx + mw, my + mh], fill=MAPSEA)
    lon0, lon1, lat0, lat1 = -170, 190, 75, -60

    def px(lon, lat):
        return (mx + (lon - lon0) / (lon1 - lon0) * mw,
                my + (lat0 - lat) / (lat0 - lat1) * mh)

    for poly in CONTINENTS:
        d.polygon([px(lon, lat) for lon, lat in poly], fill=MAPLAND,
                  outline=(90, 140, 90))
    for n, label, lon, lat in PINS:
        cx, cy = px(lon, lat)
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED,
                  outline=(255, 255, 255), width=2)
        s = str(n)
        tw = d.textlength(s, font=font(FB, 9))
        text(d, (cx - tw / 2, cy - 6), s, font(FB, 9), (255, 255, 255))
    # legend: 2 columns x 7 rows
    lx = 684
    for i, (n, label, lon, lat) in enumerate(PINS):
        col, row = divmod(i, 7)
        x = lx + col * 168
        y = y0 + 34 + row * 22
        d.ellipse([x, y, x + 16, y + 16], fill=RED)
        s = str(n)
        tw = d.textlength(s, font=font(FB, 9))
        text(d, (x + 8 - tw / 2, y + 2), s, font(FB, 9), (255, 255, 255))
        text(d, (x + 21, y + 2), label, font(FR, 11), INK)


def draw_also(d):
    y0 = 838
    text(d, (16, y0), "ALSO ON 6 DECEMBER", font(FB, 13), NAVY)
    d.line([(16, y0 + 18), (1008, y0 + 18)], fill=GOLD, width=2)
    f = font(FR, 11)
    for i, item in enumerate(ALSO):
        col, row = divmod(i, 8)
        x = 16 + col * 500
        y = y0 + 24 + row * 11
        text(d, (x, y), "▪", font(FB, 11), GOLD)
        text(d, (x + 12, y), item, f, INK)


def draw_leftout(d):
    y0, y1 = 950, 990
    rrect(d, (10, y0, 1014, y1), (253, 238, 238), outline=(220, 150, 150))
    f = font(FR, 10)
    y = y0 + 4
    for ln in wrap(d, LEFT_OUT, f, 984):
        text(d, (20, y), ln, f, DARKRED)
        y += 12


def draw_footer(d):
    f = font(FR, 10)
    text(d, (16, 994), "Sources: Reuters · AP · Al Jazeera · Xinhua via AP · BBC · The Hindu · "
         "FIBA. All 30 stories happened or were first reported on 6 Dec 2026 "
         "in some time zone.",
         f, MUTE)
    text(d, (16, 1008), "Drawn from scratch, 6 Dec 2026. One day, one picture.",
         f, MUTE)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_header(d)
    draw_numbers(d)
    draw_leads(d)
    draw_cards(d)
    draw_map(d)
    draw_also(d)
    draw_leftout(d)
    draw_footer(d)
    img.save(os.path.join(HERE, "entry.png"), optimize=True)


if __name__ == "__main__":
    main()
