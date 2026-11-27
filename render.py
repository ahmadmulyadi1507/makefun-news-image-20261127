#!/usr/bin/env python3
"""Render the news-image-20261127 entry: a one-page front-page infographic
summing up Friday 27 November 2026's world news. Drawn from scratch with
PIL using flat shapes only -- no photos, no copied artwork. The program uses
no network. Output: entry.png, 1024x1024, well under 1 MiB."""

import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 231)
NAVY = (22, 35, 63)
GOLD = (201, 162, 39)
INK = (24, 28, 36)
GREY = (107, 101, 88)
CARD = (255, 255, 255)
BORDER = (216, 210, 196)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REGULAR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap: split text into lines no wider than max_w."""
    lines = []
    current = ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def star(draw, cx, cy, r_out, r_in, points, fill):
    """A filled star with the given number of points."""
    pts = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        angle = math.pi * i / points - math.pi / 2
        pts.append((cx + r * math.cos(angle), cy + r * math.sin(angle)))
    draw.polygon(pts, fill=fill)


def flame(draw, cx, cy, s, fill):
    """A simple teardrop flame centred at (cx, cy), scaled by s."""
    draw.polygon([(cx, cy - 26 * s), (cx + 14 * s, cy + 4 * s),
                  (cx + 6 * s, cy + 16 * s), (cx - 6 * s, cy + 16 * s),
                  (cx - 14 * s, cy + 4 * s)], fill=fill)
    draw.ellipse([cx - 10 * s, cy + 2 * s, cx + 10 * s, cy + 22 * s], fill=fill)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------------- header ----------------
d.rectangle([0, 0, W, 116], fill=NAVY)
d.rectangle([0, 116, W, 121], fill=GOLD)
f_date = font(BOLD, 25)
f_title = font(BOLD, 54)
date_line = "FRIDAY  -  27 NOVEMBER 2026"
d.text(((W - d.textlength(date_line, font=f_date)) / 2, 14),
       date_line, font=f_date, fill=GOLD)
title = "THE WORLD IN A DAY"
d.text(((W - d.textlength(title, font=f_title)) / 2, 46),
       title, font=f_title, fill=(255, 255, 255))

# ---------------- story cards ----------------
# (accent colour, headline, fact, pictogram key)
STORIES = [
    ((30, 60, 120), "NZ COALITION ONE SEAT SHORT",
     "Final count: 65 of 130 seats; Luxon needs Opportunity Party", "election"),
    ((178, 34, 34), "MAYON VOLCANO ERUPTS",
     "Ash cloud 3,000 m high; bigger eruption feared in Philippines", "volcano"),
    ((20, 90, 70), "SPACEX CLEARED FOR 1M SATELLITES",
     "US approves orbital data-centre fleet of up to a million", "satellites"),
    ((90, 60, 110), "THANKSGIVING STORM CUTS POWER",
     "724,000 without power in eastern US; 6,000 flights delayed", "storm"),
    ((120, 80, 30), "TRUMP: PUTIN WANTS A DEAL",
     "Trump says Putin 'would like to make a deal' on Ukraine", "deal"),
    ((196, 120, 20), "OIL SPILL OFF IBIZA",
     "Spain races to stop spill after ship capsizes off Ibiza", "oilspill"),
]

CARD_W, CARD_H, GAP, MARGIN = 480, 269, 16, 24
f_head = font(BOLD, 30)
f_fact = font(REGULAR, 20)
f_num = font(BOLD, 22)


def pic_election(x0, y0, w, h):
    # pale sky and lawn
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(214, 226, 238))
    d.rectangle([x0, y0 + 84, x0 + w, y0 + h], fill=(96, 140, 96))
    # parliament building: steps, columns, pediment
    bx, by = x0 + 150, y0 + 26
    d.rectangle([bx - 30, by + 56, bx + 210, by + 62], fill=(70, 80, 96))
    d.rectangle([bx - 20, by + 50, bx + 200, by + 56], fill=(90, 100, 116))
    for cx in range(bx, bx + 181, 45):
        d.rectangle([cx, by + 16, cx + 14, by + 50], fill=(235, 236, 240))
    d.rectangle([bx - 8, by + 8, bx + 188, by + 16], fill=(235, 236, 240))
    d.polygon([(bx - 16, by + 8), (bx + 90, by - 14), (bx + 196, by + 8)],
              fill=(178, 34, 34))
    d.ellipse([bx + 80, by - 8, bx + 100, by + 4], fill=(255, 214, 90))
    # ballot box in front with a checked ballot
    kx, ky = x0 + 380, y0 + 52
    d.rectangle([kx - 34, ky, kx + 34, ky + 44], fill=(255, 255, 255),
                outline=(30, 60, 120), width=3)
    d.rectangle([kx - 14, ky - 6, kx + 14, ky], fill=(30, 60, 120))
    d.polygon([(kx - 16, ky + 22), (kx - 6, ky + 32), (kx + 20, ky + 6)],
              fill=(20, 90, 70))
    # small flag on the left
    d.rectangle([x0 + 30, y0 + 14, x0 + 34, y0 + 84], fill=(90, 96, 106))
    d.rectangle([x0 + 34, y0 + 14, x0 + 96, y0 + 44], fill=(178, 34, 34))
    d.rectangle([x0 + 34, y0 + 14, x0 + 96, y0 + 24], fill=(255, 255, 255))
    d.rectangle([x0 + 34, y0 + 34, x0 + 96, y0 + 44], fill=(30, 60, 120))


def pic_volcano(x0, y0, w, h):
    # hazy sky and dark ground
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(196, 200, 208))
    d.rectangle([x0, y0 + 86, x0 + w, y0 + h], fill=(64, 58, 52))
    # volcano cone with crater
    vx = x0 + 240
    d.polygon([(vx - 150, y0 + 108), (vx - 46, y0 + 26), (vx + 46, y0 + 26),
               (vx + 150, y0 + 108)], fill=(96, 72, 58))
    d.polygon([(vx - 46, y0 + 26), (vx + 46, y0 + 26), (vx + 30, y0 + 40),
               (vx - 30, y0 + 40)], fill=(30, 24, 20))
    # lava streams down the cone
    d.polygon([(vx - 20, y0 + 40), (vx - 8, y0 + 40), (vx - 16, y0 + 78),
               (vx - 26, y0 + 78)], fill=(255, 110, 30))
    d.polygon([(vx + 6, y0 + 40), (vx + 18, y0 + 40), (vx + 30, y0 + 88),
               (vx + 16, y0 + 88)], fill=(255, 176, 32))
    # ash cloud puffs above the crater (y0 is the pictogram top: the
    # puffs must stay inside the pictogram, not at the page top)
    for ax, ay, ar in [(vx - 40, 6, 18), (vx - 8, 0, 22), (vx + 28, 8, 18),
                       (vx + 52, 14, 12), (vx - 64, 14, 12)]:
        d.ellipse([ax - ar, y0 + ay, ax + ar, y0 + ay + ar * 2],
                  fill=(140, 136, 130))
    # falling ash dots
    for ax, ay in [(60, 30), (110, 52), (400, 34), (440, 58), (330, 56)]:
        d.ellipse([x0 + ax, y0 + ay, x0 + ax + 4, y0 + ay + 4],
                  fill=(120, 116, 110))
    # small trees at the base
    for tx in [60, 420]:
        d.polygon([(x0 + tx, y0 + 108), (x0 + tx + 12, y0 + 78),
                   (x0 + tx + 24, y0 + 108)], fill=(40, 90, 60))


def pic_satellites(x0, y0, w, h):
    # night sky with stars
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(12, 16, 44))
    for sx, sy, r in [(40, 18, 3), (120, 44, 2), (210, 14, 3), (300, 30, 2),
                      (380, 16, 3), (440, 48, 2), (60, 78, 2), (160, 88, 2),
                      (330, 84, 3), (420, 76, 2)]:
        d.ellipse([x0 + sx - r, y0 + sy - r, x0 + sx + r, y0 + sy + r],
                  fill=(255, 255, 255))
    # Earth arc along the bottom
    d.ellipse([x0 + 60, y0 + 88, x0 + 420, y0 + 240], fill=(52, 110, 158))
    d.ellipse([x0 + 130, y0 + 96, x0 + 200, y0 + 128], fill=(40, 120, 70))
    d.ellipse([x0 + 280, y0 + 100, x0 + 350, y0 + 126], fill=(40, 120, 70))
    # the Earth is a dome: hide the part below the pictogram's bottom
    # edge so it never overlaps the headline and fact lines
    d.rectangle([x0, y0 + 108, x0 + w, y0 + 240], fill=CARD)
    # satellite one: body and solar panels
    sx, sy = x0 + 120, y0 + 40
    d.rectangle([sx - 60, sy - 8, sx - 16, sy + 8], fill=(30, 60, 120))
    d.rectangle([sx + 16, sy - 8, sx + 60, sy + 8], fill=(30, 60, 120))
    d.rectangle([sx - 16, sy - 12, sx + 16, sy + 12], fill=(200, 205, 214))
    d.rectangle([sx - 16, sy - 12, sx - 6, sy + 12], fill=(140, 148, 160))
    # satellite two, smaller and higher
    sx, sy = x0 + 350, y0 + 30
    d.rectangle([sx - 40, sy - 6, sx - 10, sy + 6], fill=(30, 60, 120))
    d.rectangle([sx + 10, sy - 6, sx + 40, sy + 6], fill=(30, 60, 120))
    d.rectangle([sx - 10, sy - 9, sx + 10, sy + 9], fill=(200, 205, 214))
    # signal arcs between them
    d.arc([x0 + 170, y0 + 8, x0 + 320, y0 + 78], start=200, end=340,
          fill=(255, 214, 90), width=3)
    star(d, x0 + 452, y0 + 22, 8, 3, 5, (255, 214, 90))


def pic_storm(x0, y0, w, h):
    # dark storm sky and wet ground
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(58, 62, 78))
    d.rectangle([x0, y0 + 88, x0 + w, y0 + h], fill=(38, 42, 54))
    # heavy cloud mass
    for cx, cy, rx, ry in [(150, 34, 70, 26), (240, 24, 80, 30),
                           (330, 38, 66, 24), (90, 44, 50, 20)]:
        d.ellipse([x0 + cx - rx, y0 + cy - ry, x0 + cx + rx, y0 + cy + ry],
                  fill=(40, 44, 58))
    d.ellipse([x0 + 380, y0 + 10, x0 + 440, y0 + 50], fill=(52, 56, 70))
    # lightning bolt
    d.polygon([(x0 + 250, y0 + 52), (x0 + 222, y0 + 92), (x0 + 240, y0 + 92),
               (x0 + 224, y0 + 108), (x0 + 268, y0 + 66), (x0 + 250, y0 + 66)],
              fill=(255, 214, 90))
    # rain slashes
    for rx in range(30, 460, 44):
        d.line([x0 + rx, y0 + 62, x0 + rx - 10, y0 + 82],
               fill=(160, 190, 220), width=2)
    # leaning power pole with a sagging line
    d.rectangle([x0 + 52, y0 + 52, x0 + 58, y0 + 108], fill=(30, 30, 34))
    d.rectangle([x0 + 36, y0 + 58, x0 + 74, y0 + 62], fill=(30, 30, 34))
    d.arc([x0 + 58, y0 + 40, x0 + 240, y0 + 96], start=20, end=160,
          fill=(20, 20, 22), width=2)


def pic_deal(x0, y0, w, h):
    # pale sky and floor
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(216, 228, 240))
    d.rectangle([x0, y0 + 92, x0 + w, y0 + h], fill=(180, 172, 150))
    # US flag on the left pole
    px = x0 + 70
    d.rectangle([px, y0 + 12, px + 4, y0 + 92], fill=(90, 96, 106))
    for i, col in enumerate([(178, 34, 34), (255, 255, 255), (178, 34, 34),
                             (255, 255, 255), (178, 34, 34),
                             (255, 255, 255), (178, 34, 34)]):
        d.rectangle([px + 4, y0 + 14 + i * 8, px + 104, y0 + 22 + i * 8],
                    fill=col)
    d.rectangle([px + 4, y0 + 14, px + 44, y0 + 38], fill=(30, 60, 120))
    for sx in range(px + 10, px + 42, 10):
        for sy in range(y0 + 18, y0 + 36, 8):
            d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
    # Russian flag on the right pole
    px = x0 + 410
    d.rectangle([px, y0 + 12, px + 4, y0 + 92], fill=(90, 96, 106))
    for i, col in enumerate([(255, 255, 255), (30, 60, 120), (178, 34, 34)]):
        d.rectangle([px - 100, y0 + 14 + i * 18, px, y0 + 32 + i * 18],
                    fill=col)
    # gold handshake seal in the middle
    cx, cy = x0 + 240, y0 + 48
    d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=(201, 162, 39),
              outline=(255, 255, 255), width=2)
    d.polygon([(cx - 12, cy + 2), (cx - 4, cy + 10), (cx + 14, cy - 10)],
              fill=(255, 255, 255))
    # olive branch under the seal
    d.arc([x0 + 200, y0 + 78, x0 + 280, y0 + 106], start=0, end=180,
          fill=(40, 100, 60), width=3)
    for lx, ly in [(208, 92), (224, 98), (256, 98), (272, 92)]:
        d.ellipse([x0 + lx - 5, y0 + ly - 3, x0 + lx + 5, y0 + ly + 3],
                  fill=(40, 100, 60))


def pic_oilspill(x0, y0, w, h):
    # grey sky and blue sea
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(190, 208, 224))
    d.rectangle([x0, y0 + 62, x0 + w, y0 + h], fill=(40, 90, 130))
    for wx in range(0, w, 60):
        d.arc([x0 + wx, y0 + 72, x0 + wx + 44, y0 + 86], start=0, end=180,
              fill=(140, 180, 210), width=2)
    # capsized ship: hull upside down, keel up
    sx = x0 + 200
    d.polygon([(sx - 110, y0 + 66), (sx + 110, y0 + 66), (sx + 88, y0 + 44),
               (sx - 88, y0 + 44)], fill=(38, 48, 66))
    d.rectangle([sx - 20, y0 + 30, sx + 20, y0 + 44], fill=(38, 48, 66))
    d.polygon([(sx - 20, y0 + 30), (sx + 20, y0 + 30), (sx, y0 + 18)],
              fill=(120, 128, 138))
    # propeller on a shaft at the stern, so it reads as part of the ship
    d.rectangle([sx + 96, y0 + 64, sx + 112, y0 + 69], fill=(120, 128, 138))
    d.ellipse([sx + 102, y0 + 58, sx + 124, y0 + 80], fill=(178, 34, 34))
    d.ellipse([sx + 110, y0 + 66, sx + 116, y0 + 72], fill=(90, 20, 20))
    # black oil slick patches on the water
    for ox, oy, ow in [(60, 84, 90), (300, 92, 110), (390, 80, 70)]:
        d.ellipse([x0 + ox, y0 + oy, x0 + ox + ow, y0 + oy + 14],
                  fill=(18, 18, 22))
    # orange containment boom floating across the slick
    for bx in range(40, 440, 36):
        d.rectangle([x0 + bx, y0 + 96, x0 + bx + 24, y0 + 104],
                    fill=(255, 140, 40))
    # rescue boat at the right
    bx = x0 + 380
    d.polygon([(bx - 40, y0 + 60), (bx + 40, y0 + 60), (bx + 28, y0 + 74),
               (bx - 28, y0 + 74)], fill=(255, 255, 255))
    d.rectangle([bx - 12, y0 + 46, bx + 12, y0 + 60], fill=(178, 34, 34))


PICS = {"election": pic_election, "volcano": pic_volcano,
        "satellites": pic_satellites, "storm": pic_storm,
        "deal": pic_deal, "oilspill": pic_oilspill}

for i, (accent, headline, fact, key) in enumerate(STORIES):
    col, row = i % 2, i // 2
    x0 = MARGIN + col * (CARD_W + GAP)
    y0 = 136 + row * (CARD_H + GAP)
    d.rectangle([x0, y0, x0 + CARD_W, y0 + CARD_H], fill=CARD,
                outline=BORDER, width=1)
    d.rectangle([x0, y0, x0 + CARD_W, y0 + 6], fill=accent)
    PICS[key](x0, y0 + 6, CARD_W, 108)
    # number badge
    bx, by = x0 + 14, y0 + 20
    d.ellipse([bx, by, bx + 34, by + 34], fill=accent)
    num = str(i + 1)
    d.text((bx + 17 - d.textlength(num, font=f_num) / 2, by + 4),
           num, font=f_num, fill=(255, 255, 255))
    # headline (max 2 lines) + fact (max 2 lines)
    head_lines = wrap(d, headline, f_head, CARD_W - 32)
    fact_lines = wrap(d, fact, f_fact, CARD_W - 32)
    print(f"card {i + 1}: headline {len(head_lines)} lines, "
          f"fact {len(fact_lines)} lines")
    ty = y0 + 126
    for ln in head_lines[:2]:
        d.text((x0 + 16, ty), ln, font=f_head, fill=INK)
        ty += 37
    ty = y0 + 126 + 76
    for ln in fact_lines[:2]:
        d.text((x0 + 16, ty), ln, font=f_fact, fill=GREY)
        ty += 24

# ---------------- footer ----------------
f_foot = font(REGULAR, 18)
foot = "Six stories, one day - 27 November 2026 - Reported 27 November 2026"
d.text(((W - d.textlength(foot, font=f_foot)) / 2, 988),
       foot, font=f_foot, fill=GREY)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
print("bytes:", os.path.getsize("entry.png"))
