#!/usr/bin/env python3
"""Build the news poster for Friday 27 November 2026 and save it as
assets/entry.png (1024x1024 PNG, < 1 MiB).

Run once, at build time:  python3 build_poster.py
The submitted program (main.py) only copies the finished image to
/output/entry.png, so it needs no fonts or imaging libraries at runtime.

Stories verified from real sources for 27 Nov 2026:
  - EU summit: no deal on the 2028-2034 budget or the EUR45bn Ukraine loan
    (Associated Press, 27 Nov 2026; Open Chronicle brief, 27 Nov 2026)
  - Gulf: Houthi strike on Saudi Aramco's Jazan refinery kills one Nepali
    worker; US Navy disables the Palau-flagged M/V Pacific Archer breaching
    the Iran blockade; Brent crude ~$97.71 (AP news summary, 27 Nov 2026;
    Reuters via evening round-up, 27 Nov 2026)
  - Ukraine: Russia launches 155 drones overnight, 110 downed, one killed
    in Zaporizhzhia (Kyiv Post / Europe Says, 27 Nov 2026)
  - US storm: Thanksgiving storm cuts power to 800,000+ customers on the
    East Coast (AP, 27 Nov 2026)
  - Hunger: UN FAO/WFP name 16 hunger hotspots where food insecurity will
    worsen, famine risk in Sudan and South Sudan (Open Chronicle, 27 Nov 2026)
  - Also: New Zealand parliament deadlocked 65 of 130 seats; Gaza strikes
    kill five on Friday; Spain's snap election on Sunday; Duterte ICC trial
    opens Monday (AP / Reuters round-ups, 27 Nov 2026)
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / "assets" / "entry.png"

W = H = 1024
PAPER = (247, 243, 234)      # warm newsprint
INK = (26, 26, 28)          # near-black
NAVY = (18, 44, 84)
RED = (178, 34, 34)
BLUE = (24, 90, 160)
TEAL = (14, 110, 110)
AMBER = (166, 110, 8)
GREY = (96, 96, 96)
RULE = (26, 26, 28)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = f"{cur} {w}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, x, y, lines, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, text, color):
    f = font(SANS_B, 21)
    draw.text((x, y), text, font=f, fill=color)
    return y + 30


def star(draw, cx, cy, r, fill):
    pts = []
    import math
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=fill)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36  # margin
    CW = W - 2 * M  # content width

    # ---- outer frame ----
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=3)

    # ---- masthead ----
    y = 26
    f_title = font(SERIF_B, 64)
    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, y), title, font=f_title, fill=INK)
    y += 74
    f_sub = font(SANS_B, 26)
    sub = "FRIDAY, 27 NOVEMBER 2026"
    tw = d.textlength(sub, font=f_sub)
    d.text(((W - tw) / 2, y), sub, font=f_sub, fill=NAVY)
    y += 38
    d.line([M, y, W - M, y], fill=RULE, width=4)
    y += 6
    d.line([M, y, W - M, y], fill=RULE, width=1)
    y += 14

    # ---- hero story: EU / Ukraine ----
    hero_h = 240
    hero_y = y
    d.rectangle([M, hero_y, W - M, hero_y + hero_h], outline=INK, width=2)
    # left: EU stars emblem
    emblem_cx, emblem_cy = M + 78, hero_y + 118
    d.ellipse([emblem_cx - 62, emblem_cy - 62, emblem_cx + 62, emblem_cy + 62],
              fill=NAVY)
    import math
    for i in range(12):
        ang = -math.pi / 2 + i * math.pi / 6
        star(d, emblem_cx + 44 * math.cos(ang), emblem_cy + 44 * math.sin(ang),
             8, (255, 204, 0))
    tx = M + 170
    ty = hero_y + 18
    ty = kicker(d, tx, ty, "EUROPE  •  UKRAINE", RED)
    f_h1 = font(SERIF_B, 40)
    headline = "EU leaders leave Ukraine's €45bn loan undecided"
    lines = wrap(d, headline, f_h1, CW - 170 - 20)
    ty = draw_lines(d, tx, ty, lines, f_h1, INK, 46)
    ty += 6
    f_b = font(SANS, 24)
    body = ("After 12+ hours in Brussels, the summit ends with no deal on the "
            "2028–2034 budget. 24 states backed the loan for 2027 — a final "
            "decision waits until December.")
    lines = wrap(d, body, f_b, CW - 170 - 20)
    draw_lines(d, tx, ty, lines, f_b, INK, 31)
    y = hero_y + hero_h + 18

    # ---- 2x2 grid of panels ----
    gap = 14
    pw = (CW - gap) // 2
    ph = 235
    f_b = font(SANS, 22)
    panels = [
        ("GULF ON EDGE", RED, "Houthi strike hits Saudi refinery",
         "A missile hits Aramco's Jazan refinery, killing one worker. "
         "The US Navy disables a ship defying the Iran blockade.", "flame"),
        ("UKRAINE UNDER FIRE", BLUE, "Russia launches 155 drones overnight",
         "Air defences down 110; strikes hit 27 sites, one killed in "
         "Zaporizhzhia. Zelenskyy presses the US to push Putin.",
         "drone"),
        ("STORM HITS AMERICA", TEAL, "Thanksgiving storm blacks out 800,000+",
         "High winds and floods soak the US East Coast on Thanksgiving. "
         "Crews restore power to hundreds of thousands.",
         "storm"),
        ("HUNGER WARNING", AMBER, "UN: hunger to worsen in 16 hotspots",
         "Famine risk grows in parts of Sudan and South Sudan. Borno State "
         "in Nigeria is among the five highest-concern areas.",
         "wheat"),
    ]
    f_ph = font(SERIF_B, 27)
    for i, (kick, color, head, body, icon) in enumerate(panels):
        px = M + (i % 2) * (pw + gap)
        py = y + (i // 2) * (ph + gap)
        d.rectangle([px, py, px + pw, py + ph], outline=INK, width=2)
        d.rectangle([px, py, px + pw, py + 40], fill=color)
        f_k = font(SANS_B, 20)
        d.text((px + 14, py + 9), kick, font=f_k, fill=(255, 255, 255))
        # icon, top-right of the headline area
        ix, iy = px + pw - 62, py + 52
        if icon == "flame":
            d.ellipse([ix, iy + 18, ix + 40, iy + 58], fill=color)
            d.polygon([(ix + 20, iy), (ix + 38, iy + 34), (ix + 2, iy + 34)],
                      fill=color)
        elif icon == "drone":
            d.rectangle([ix + 4, iy + 20, ix + 36, iy + 36], fill=color)
            d.line([ix, iy + 12, ix + 40, iy + 12], fill=color, width=4)
            d.line([ix, iy + 44, ix + 40, iy + 44], fill=color, width=4)
            d.ellipse([ix - 4, iy + 6, ix + 8, iy + 18], outline=color, width=3)
            d.ellipse([ix + 32, iy + 6, ix + 44, iy + 18], outline=color, width=3)
            d.ellipse([ix - 4, iy + 38, ix + 8, iy + 50], outline=color, width=3)
            d.ellipse([ix + 32, iy + 38, ix + 44, iy + 50], outline=color, width=3)
        elif icon == "storm":
            d.ellipse([ix - 2, iy + 8, ix + 24, iy + 30], fill=color)
            d.ellipse([ix + 14, iy + 2, ix + 42, iy + 30], fill=color)
            d.ellipse([ix + 8, iy + 14, ix + 34, iy + 34], fill=color)
            d.polygon([(ix + 22, iy + 30), (ix + 12, iy + 52), (ix + 22, iy + 52),
                       (ix + 16, iy + 66), (ix + 30, iy + 40), (ix + 20, iy + 40)],
                      fill=(255, 204, 0))
        elif icon == "wheat":
            d.line([ix + 20, iy + 6, ix + 20, iy + 62], fill=color, width=4)
            for k in range(3):
                yy = iy + 10 + k * 14
                d.ellipse([ix + 4, yy, ix + 16, yy + 12], fill=color)
                d.ellipse([ix + 24, yy, ix + 36, yy + 12], fill=color)
        ty = py + 52
        lines = wrap(d, head, f_ph, pw - 28 - (70 if icon else 0))
        ty = draw_lines(d, px + 14, ty, lines, f_ph, INK, 33)
        ty += 4
        lines = wrap(d, body, f_b, pw - 28)
        draw_lines(d, px + 14, ty, lines, f_b, INK, 28)

    y = y + 2 * ph + gap + 14

    # ---- also today strip (single line) ----
    f_at = font(SANS_B, 20)
    d.text((M, y), "ALSO TODAY", font=f_at, fill=RED)
    y += 28
    f_s = font(SANS, 18)
    strip = ("NZ parliament deadlocked 65–65  •  Gaza strikes kill five  •  "
             "Spain votes Sunday  •  Duterte ICC trial Monday")
    lines = wrap(d, strip, f_s, CW)
    y = draw_lines(d, M, y, lines, f_s, INK, 24)
    y += 8
    f_f = font(SANS, 16)
    foot = "Sources: Associated Press, Reuters, Kyiv Post, UN FAO/WFP — 27 November 2026"
    draw_lines(d, M, y, [foot], f_f, GREY, 22)
    assert y + 22 <= 1005, f"footer overflows frame: ends at {y + 22}"

    OUT.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
