#!/usr/bin/env python3
"""Draw the 6 December 2026 world-news front page as entry.png (1024x1024).

Editorial vector style: bold shapes and large type only, so the page stays
legible when shrunk to about 300 pixels across. Run with Pillow available:
    python3 make_image.py
Writes entry.png next to this script. The grader never runs this file;
main.py copies the finished entry.png.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample factor, downscaled at the end for clean edges
W = 1024 * S
H = 1024 * S

CREAM = (247, 242, 231)
INK = (20, 20, 20)
RED = (193, 39, 45)
TEAL = (14, 90, 109)
TEAL_DARK = (9, 64, 78)
SEA = (32, 116, 140)
SAND = (232, 217, 176)
ORANGE = (232, 122, 26)
AMBER = (245, 178, 32)
GRAY = (105, 105, 105)
WHITE = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(f"{FONT_DIR}/{name}", size * S)


def sans_bold(size):
    return font("DejaVuSans-Bold.ttf", size)


def sans(size):
    return font("DejaVuSans.ttf", size)


def serif_bold(size):
    return font("DejaVuSerif-Bold.ttf", size)


def px(v):
    return int(v * S)


def box(x0, y0, x1, y1):
    return [px(x0), px(y0), px(x1), px(y1)]


def wrap(draw, text, fnt, max_width):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= px(max_width):
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, x, y, lines, fnt, fill, line_height):
    for line in lines:
        draw.text((px(x), px(y)), line, font=fnt, fill=fill)
        y += line_height
    return y


def centered(draw, y, text, fnt, fill, tracking=0):
    if tracking:
        widths = [draw.textlength(ch, font=fnt) for ch in text]
        total = sum(widths) + px(tracking) * (len(text) - 1)
        x = (W - total) / 2
        for ch, w in zip(text, widths):
            draw.text((x, px(y)), ch, font=fnt, fill=fill)
            x += w + px(tracking)
    else:
        w = draw.textlength(text, font=fnt)
        draw.text(((W - w) / 2, px(y)), text, font=fnt, fill=fill)


def flame(draw, cx, cy, scale, color):
    pts = [
        (cx, cy - 46 * scale),
        (cx + 16 * scale, cy - 14 * scale),
        (cx + 24 * scale, cy + 8 * scale),
        (cx + 12 * scale, cy + 30 * scale),
        (cx - 12 * scale, cy + 30 * scale),
        (cx - 24 * scale, cy + 8 * scale),
        (cx - 14 * scale, cy - 16 * scale),
    ]
    draw.polygon([(px(a), px(b)) for a, b in pts], fill=color)


def draw_tanker(draw, cx, cy, w, burning):
    """One small tanker silhouette centred at (cx, cy); cy is the deck line."""
    hull = [(cx - w / 2, cy), (cx + w / 2, cy),
            (cx + w * 0.38, cy + 16), (cx - w * 0.38, cy + 16)]
    draw.polygon([(px(a), px(b)) for a, b in hull], fill=INK)
    draw.rectangle(box(cx - w / 2 + 3, cy - 7, cx + w / 2 - 3, cy), fill=INK)
    draw.rectangle(box(cx + w * 0.22, cy - 20, cx + w * 0.42, cy - 7), fill=INK)
    draw.rectangle(box(cx - w * 0.28, cy - 13, cx + w * 0.08, cy - 7), fill=INK)
    if burning:
        flame(draw, cx - 13, cy - 24, 0.45, ORANGE)
        flame(draw, cx + 3, cy - 28, 0.55, RED)
        flame(draw, cx + 3, cy - 22, 0.32, AMBER)
        draw.ellipse(box(cx + 8, cy - 58, cx + 26, cy - 46), fill=GRAY)
        draw.ellipse(box(cx + 18, cy - 66, cx + 38, cy - 52), fill=GRAY)


def draw_lead_map(draw, x0, y0, x1, y1):
    """Stylised Strait of Hormuz: two shores, a channel, five tankers."""
    draw.rounded_rectangle(box(x0, y0, x1, y1), radius=px(14), fill=SEA)
    # Iran shore (top strip) and Oman shore (bottom strip); sea between them.
    iran = [(x0, y0), (x1, y0), (x1, y0 + 64), (x0 + 130, y0 + 138), (x0, y0 + 104)]
    oman = [(x0, y1), (x0, y1 - 84), (x0 + 190, y1 - 104), (x1, y1 - 72), (x1, y1)]
    draw.polygon([(px(a), px(b)) for a, b in iran], fill=SAND)
    draw.polygon([(px(a), px(b)) for a, b in oman], fill=SAND)
    draw.text((px(x0 + 22), px(y0 + 16)), "IRAN", font=sans_bold(30), fill=INK)
    draw.text((px(x1 - 118), px(y1 - 84)), "OMAN", font=sans_bold(30), fill=INK)
    # Five tankers in the channel, three of them burning, matching the
    # five-tanker claim in the headline. Staggered along the channel curve.
    tankers = [(668, 398, True), (734, 378, False), (800, 402, True),
               (866, 380, True), (932, 400, False)]
    for cx, cy, burning in tankers:
        draw_tanker(draw, cx, cy, 58, burning)
    # Waves on the sea below the hulls.
    for i, wx in enumerate(range(int(x0 + 26), int(x1 - 46), 62)):
        wy = y0 + 268 + (12 if i % 2 else 0)
        draw.arc(box(wx, wy, wx + 44, wy + 22), start=200, end=340, fill=WHITE, width=px(5))
    # Count badge.
    bx, by, r = x1 - 52, y0 + 52, 40
    draw.ellipse(box(bx - r, by - r, bx + r, by + r), fill=RED, outline=WHITE, width=px(5))
    f5 = sans_bold(56)
    w5 = draw.textlength("5", font=f5)
    draw.text((px(bx) - w5 / 2, px(by - 36)), "5", font=f5, fill=WHITE)
    # Caption bar naming the strait.
    draw.rectangle(box(x0, y1 - 46, x1, y1), fill=TEAL_DARK)
    label = "STRAIT OF HORMUZ"
    fl = sans_bold(25)
    wl = draw.textlength(label, font=fl)
    draw.text(((px(x0) + px(x1) - wl) / 2, px(y1 - 38)), label, font=fl, fill=WHITE)


def icon_tunnel(draw, x, y, size):
    draw.rounded_rectangle(box(x, y, x + size, y + size), radius=px(12), fill=(38, 38, 38))
    # Arch opening.
    draw.pieslice(box(x + 14, y + 22, x + size - 14, y + 96), start=180, end=360, fill=(12, 12, 12))
    draw.rectangle(box(x + 14, y + 58, x + size - 14, y + size - 12), fill=(12, 12, 12))
    # Truck silhouette.
    draw.rectangle(box(x + 30, y + 66, x + 76, y + 92), fill=AMBER)
    draw.rectangle(box(x + 76, y + 74, x + 92, y + 92), fill=AMBER)
    draw.ellipse(box(x + 38, y + 88, x + 52, y + 102), fill=WHITE)
    draw.ellipse(box(x + 72, y + 88, x + 86, y + 102), fill=WHITE)
    flame(draw, x + 52, y + 48, 0.62, ORANGE)
    flame(draw, x + 52, y + 52, 0.38, AMBER)
    draw.ellipse(box(x + 66, y + 26, x + 84, y + 40), fill=GRAY)
    draw.ellipse(box(x + 76, y + 16, x + 96, y + 32), fill=GRAY)


def icon_scales(draw, x, y, size):
    draw.rounded_rectangle(box(x, y, x + size, y + size), radius=px(12), fill=TEAL_DARK)
    cx = x + size / 2
    draw.rectangle(box(cx - 4, y + 20, cx + 4, y + 88), fill=WHITE)
    draw.rectangle(box(x + 18, y + 22, x + size - 18, y + 30), fill=WHITE)
    draw.ellipse(box(cx - 9, y + 12, cx + 9, y + 30), fill=AMBER)
    for pan_x in (x + 26, x + size - 26):
        draw.line([px(cx), px(y + 28), px(pan_x), px(y + 58)], fill=WHITE, width=px(4))
        draw.pieslice(box(pan_x - 20, y + 50, pan_x + 20, y + 78), start=0, end=180, fill=AMBER)
    draw.rectangle(box(cx - 24, y + 88, cx + 24, y + 96), fill=WHITE)
    # Target badge at the lower right: this panel is a firing-squad
    # execution, not a generic court story. Plain concentric rings.
    tx, ty = x + 86, y + 78
    draw.ellipse(box(tx - 16, ty - 16, tx + 16, ty + 16), fill=WHITE)
    draw.ellipse(box(tx - 11, ty - 11, tx + 11, ty + 11), fill=RED)
    draw.ellipse(box(tx - 7, ty - 7, tx + 7, ty + 7), fill=WHITE)
    draw.ellipse(box(tx - 3, ty - 3, tx + 3, ty + 3), fill=RED)


def icon_nuclear(draw, x, y, size):
    draw.rounded_rectangle(box(x, y, x + size, y + size), radius=px(12), fill=(24, 52, 92))
    for tx in (x + 18, x + 64):
        tower = [(tx, y + 96), (tx + 6, y + 44), (tx + 30, y + 44), (tx + 36, y + 96)]
        draw.polygon([(px(a), px(b)) for a, b in tower], fill=WHITE)
        draw.ellipse(box(tx + 4, y + 36, tx + 32, y + 48), fill=WHITE)
    bolt = [(x + 58, y + 12), (x + 42, y + 42), (x + 54, y + 42), (x + 48, y + 66),
            (x + 70, y + 34), (x + 58, y + 34)]
    draw.polygon([(px(a), px(b)) for a, b in bolt], fill=AMBER)
    draw.ellipse(box(x + 22, y + 18, x + 40, y + 30), fill=(200, 220, 240))
    draw.ellipse(box(x + 72, y + 14, x + 92, y + 28), fill=(200, 220, 240))


def icon_ballot(draw, x, y, size):
    draw.rounded_rectangle(box(x, y, x + size, y + size), radius=px(12), fill=(122, 32, 48))
    # Steel voting drum with a marble dropping in (Gambia votes with marbles).
    draw.rectangle(box(x + 30, y + 46, x + 90, y + 98), fill=WHITE)
    draw.ellipse(box(x + 30, y + 38, x + 90, y + 54), fill=AMBER)
    draw.ellipse(box(x + 30, y + 90, x + 90, y + 104), fill=(210, 210, 210))
    draw.rectangle(box(x + 50, y + 44, x + 70, y + 50), fill=INK)
    draw.ellipse(box(x + 52, y + 12, x + 68, y + 28), fill=AMBER, outline=WHITE, width=px(3))
    draw.line([px(x + 60), px(y + 30), px(x + 60), px(y + 42)], fill=WHITE, width=px(4))
    check = [(x + 44, y + 72), (x + 56, y + 84), (x + 78, y + 60)]
    draw.line([(px(a), px(b)) for a, b in check], fill=TEAL, width=px(7))


PANELS = [
    ("ASIA · CHINA", RED, "TUNNEL FIRE TOLL HITS 26",
     "Truck blaze trapped vehicles in Fujian tunnel.", icon_tunnel, True),
    ("AMERICAS · USA", TEAL, "FIRST EXECUTION SINCE 1961",
     "Firing squad executed Fort Hood shooter Hasan.", icon_scales, False),
    ("EUROPE · UKRAINE", (24, 52, 92), "TRUCE AT NUCLEAR PLANT",
     "Zaporizhzhia power back under IAEA truce.", icon_nuclear, True),
    ("AFRICA · GAMBIA", (122, 32, 48), "GAMBIA COUNTS VOTES",
     "Barrow seeks third term. Results Sunday night.", icon_ballot, False),
]


def main():
    img = Image.new("RGB", (W, H), CREAM)
    draw = ImageDraw.Draw(img)

    # Masthead.
    centered(draw, 20, "THE WORLD TODAY", serif_bold(76), INK)
    draw.rectangle(box(36, 106, 988, 111), fill=RED)
    centered(draw, 118, "SUNDAY 6 DECEMBER 2026", sans_bold(44), INK, tracking=2)

    # Lead story, left column.
    lx, lw = 36, 552
    draw.rounded_rectangle(box(lx, 170, lx + 322, 202), radius=px(8), fill=RED)
    draw.text((px(lx + 16), px(176)), "MIDDLE EAST · ENERGY", font=sans_bold(20), fill=WHITE)
    # Attribution kicker: the five-tanker claim is Iran's, not verified
    # fact, so it sits in the headline block, not only in the deck.
    draw.text((px(lx), px(210)), "IRAN SAYS", font=sans_bold(30), fill=RED)
    hy = 248
    for line, color in (("FIVE TANKERS", INK), ("BURN AT", INK), ("HORMUZ", RED)):
        draw.text((px(lx), px(hy)), line, font=sans_bold(62), fill=color)
        hy += 64
    sub1 = ("Iran says five oil tankers exploded in the strait. "
            "UK monitors reported ships hit near Fujairah.")
    y = draw_lines(draw, lx, hy + 2, wrap(draw, sub1, sans(23), lw), sans(23), INK, 29)
    sub2 = ("UN chief: deal if Iran reopens Hormuz and the US accepts "
            "inspected civilian enrichment.")
    draw_lines(draw, lx, y + 8, wrap(draw, sub2, sans_bold(21), lw), sans_bold(21), TEAL_DARK, 27)

    # Lead visual, right column.
    draw_lead_map(draw, 616, 170, 988, 574)

    # Divider between lead and panels.
    draw.rectangle(box(36, 586, 988, 591), fill=INK)
    draw.rectangle(box(509, 600, 514, 978), fill=(190, 182, 165))

    # Four supporting panels in a 2x2 grid.
    origins = [(36, 600), (530, 600), (36, 794), (530, 794)]
    for (tag, tag_color, headline, sub, icon, overnight), (ox, oy) in zip(PANELS, origins):
        icon(draw, ox + 2, oy + 30, 108)
        tx = ox + 124
        tw = 458 - 124
        draw.text((px(tx), px(oy + 4)), tag, font=sans_bold(20), fill=tag_color)
        if overnight:
            # Saturday events carried into the Sunday edition: say so.
            tag_w = draw.textlength(tag, font=sans_bold(20)) / S
            pill_x = tx + tag_w + 10
            pill_w = draw.textlength("OVERNIGHT", font=sans_bold(14)) / S + 16
            draw.rounded_rectangle(box(pill_x, oy + 3, pill_x + pill_w, oy + 25),
                                   radius=px(6), fill=INK)
            draw.text((px(pill_x + 8), px(oy + 6)), "OVERNIGHT",
                      font=sans_bold(14), fill=WHITE)
        y = draw_lines(draw, tx, oy + 30, wrap(draw, headline, sans_bold(33), tw),
                       sans_bold(33), INK, 38)
        draw_lines(draw, tx, y + 4, wrap(draw, sub, sans(26), tw), sans(26), (45, 45, 45), 31)

    # Footer.
    draw.rectangle(box(36, 984, 988, 988), fill=RED)
    centered(draw, 992, "Sources: Reuters · AP · AFP/CCTV · IAEA · UKMTO/IRNA — 6 December 2026",
             sans_bold(20), INK)

    img = img.resize((1024, 1024), Image.LANCZOS)
    out = Path(__file__).resolve().parent / "entry.png"
    img.save(out, format="PNG", optimize=True)
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
