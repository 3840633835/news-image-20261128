#!/usr/bin/env python3
"""Draw the front page for Saturday 28 November 2026.

One 1024x1024 RGB PNG, drawn from scratch with Pillow and the bundled
DejaVu fonts. No network, no timestamps, no randomness: run it twice
and the bytes are identical.

Layout (1024 x 1024, 22 px margins):
  masthead -> lead story (Kunar school blast) -> two big scenes
  (Riyadh missiles, drone-war record) -> ten small scenes (5 x 2)
  -> briefs in four region columns -> stat strip -> world map +
  DATE CHECK box.
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")

W, H = 1024, 1024
M = 22                      # page margin
CW = W - 2 * M              # content width: 980

PAPER = (247, 242, 232)
INK = (24, 22, 18)
RULE = (24, 22, 18)
MUTED = (96, 90, 80)
RED = (178, 34, 28)
BLUE = (28, 62, 110)
TEAL = (16, 96, 92)
GOLD = (176, 132, 24)
SKY = (168, 196, 222)


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(text, fnt, maxw, draw):
    """Greedy word wrap; returns a list of lines that fit maxw."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= maxw or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill=INK, leading=None, align="left", width=None):
    """Draw wrapped lines; returns the y just below the block."""
    if leading is None:
        leading = fnt.size + 3
    for line in lines:
        if align == "center" and width is not None:
            lx = x + (width - draw.textlength(line, font=fnt)) / 2
        else:
            lx = x
        draw.text((lx, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x, y, w, width=2, fill=RULE):
    draw.line([(x, y), (x + w, y)], fill=fill, width=width)


def sky_band(draw, box, top, bottom):
    """Vertical sky gradient inside box."""
    x0, y0, x1, y1 = box
    steps = max(1, y1 - y0)
    for i in range(steps):
        t = i / steps
        c = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        draw.line([(x0, y0 + i), (x1, y0 + i)], fill=c)


def smoke(draw, cx, cy, r, colour=(120, 116, 108)):
    for dx, dy, rr in [(-r, 0, r), (0, -r * 0.7, int(r * 1.15)),
                       (r * 0.9, -r * 0.2, int(r * 0.9)),
                       (r * 0.3, -r * 1.5, int(r * 0.95)),
                       (-r * 0.5, -r * 1.6, int(r * 0.8))]:
        draw.ellipse([cx + dx - rr, cy + dy - rr, cx + dx + rr, cy + dy + rr],
                     fill=colour)


def burst(draw, cx, cy, r, colour=(255, 176, 32)):
    pts = []
    for i in range(12):
        ang = i * 30
        import math
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(math.radians(ang)),
                    cy + rr * math.sin(math.radians(ang))))
    draw.polygon(pts, fill=colour)
    draw.ellipse([cx - r * 0.35, cy - r * 0.35, cx + r * 0.35, cy + r * 0.35],
                 fill=(255, 236, 180))


# ---------------------------------------------------------------- scenes
def scene_kunar(draw, x, y, w, h):
    sky_band(draw, (x, y, x + w, y + h), (214, 196, 168), (238, 222, 196))
    # mountains
    draw.polygon([(x, y + h), (x + w * 0.22, y + h * 0.34), (x + w * 0.45, y + h)],
                 fill=(150, 128, 96))
    draw.polygon([(x + w * 0.4, y + h), (x + w * 0.68, y + h * 0.22),
                  (x + w, y + h)], fill=(132, 110, 82))
    draw.polygon([(x + w * 0.60, y + h * 0.36), (x + w * 0.68, y + h * 0.22),
                  (x + w * 0.76, y + h * 0.36)], fill=(240, 236, 226))
    # ground
    draw.rectangle([x, y + h * 0.78, x + w, y + h], fill=(188, 158, 118))
    # school building
    bx, by, bw, bh = x + w * 0.08, y + h * 0.46, w * 0.42, h * 0.34
    draw.rectangle([bx, by, bx + bw, by + bh], fill=(244, 238, 222))
    draw.polygon([(bx - 6, by), (bx + bw / 2, by - h * 0.16),
                  (bx + bw + 6, by)], fill=(178, 34, 28))
    for i in range(4):
        wx = bx + bw * (0.10 + i * 0.22)
        draw.rectangle([wx, by + bh * 0.22, wx + bw * 0.12, by + bh * 0.62],
                       fill=(52, 84, 120))
    draw.rectangle([bx + bw * 0.45, by + bh * 0.55, bx + bw * 0.58, by + bh],
                   fill=(90, 60, 30))
    # blast smoke over the depot, right side
    smoke(draw, x + w * 0.78, y + h * 0.62, h * 0.13)
    burst(draw, x + w * 0.78, y + h * 0.52, h * 0.10)
    draw.rectangle([x + w * 0.70, y + h * 0.74, x + w * 0.88, y + h * 0.80],
                   fill=(70, 60, 50))


def scene_riyadh(draw, x, y, w, h):
    sky_band(draw, (x, y, x + w, y + h), (38, 52, 92), (196, 110, 70))
    # city skyline
    for bx, bw, bh in [(0.02, 0.10, 0.42), (0.14, 0.07, 0.58), (0.23, 0.12, 0.38),
                       (0.37, 0.06, 0.62), (0.45, 0.11, 0.46), (0.58, 0.08, 0.55),
                       (0.68, 0.12, 0.40), (0.82, 0.09, 0.52), (0.92, 0.07, 0.36)]:
        draw.rectangle([x + w * bx, y + h - h * bh, x + w * (bx + bw), y + h],
                       fill=(28, 30, 52))
        for wy in range(3):
            for wx in range(2):
                draw.rectangle([x + w * (bx + 0.015 + wx * 0.035),
                                y + h - h * bh + 5 + wy * 9,
                                x + w * (bx + 0.035 + wx * 0.035),
                                y + h - h * bh + 11 + wy * 9],
                               fill=(255, 214, 120))
    # incoming missile streak + interceptor burst
    draw.line([(x + w * 0.96, y + h * 0.06), (x + w * 0.62, y + h * 0.42)],
              fill=(255, 240, 200), width=3)
    draw.ellipse([x + w * 0.94, y + h * 0.02, x + w * 0.99, y + h * 0.10],
                 fill=(255, 120, 40))
    burst(draw, x + w * 0.60, y + h * 0.44, h * 0.11)
    draw.line([(x + w * 0.30, y + h * 0.98), (x + w * 0.60, y + h * 0.46)],
              fill=(255, 240, 200), width=2)


def scene_drones(draw, x, y, w, h):
    sky_band(draw, (x, y, x + w, y + h), (10, 14, 34), (40, 52, 88))
    draw.ellipse([x + w * 0.82, y + h * 0.10, x + w * 0.90, y + h * 0.24],
                 fill=(232, 230, 210))
    # searchlights
    for bx in (0.18, 0.55):
        draw.polygon([(x + w * bx, y + h), (x + w * (bx - 0.10), y + h * 0.12),
                      (x + w * (bx - 0.04), y + h * 0.12)], fill=(255, 246, 200))
    # drone swarm: dots with red trails
    import math
    for i, (dx, dy) in enumerate([(0.12, 0.30), (0.25, 0.18), (0.38, 0.32),
                                  (0.50, 0.16), (0.64, 0.28), (0.74, 0.20),
                                  (0.30, 0.44), (0.55, 0.40), (0.85, 0.42),
                                  (0.18, 0.55), (0.45, 0.58), (0.70, 0.52)]):
        cx, cy = x + w * dx, y + h * dy
        draw.line([(cx - 14, cy + 5), (cx, cy)], fill=(255, 80, 60), width=2)
        draw.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(255, 220, 180))
    burst(draw, x + w * 0.42, y + h * 0.62, h * 0.10)
    burst(draw, x + w * 0.78, y + h * 0.66, h * 0.08, colour=(255, 140, 40))
    # city silhouette
    for bx, bw, bh in [(0.0, 0.16, 0.16), (0.18, 0.12, 0.22), (0.32, 0.14, 0.14),
                       (0.48, 0.10, 0.20), (0.60, 0.16, 0.15), (0.78, 0.12, 0.21),
                       (0.92, 0.08, 0.13)]:
        draw.rectangle([x + w * bx, y + h - h * bh, x + w * (bx + bw), y + h],
                       fill=(8, 10, 22))


def scene_myanmar(draw, x, y, w, h):
    sky_band(draw, (x, y, x + w, y + h), (150, 190, 220), (226, 232, 214))
    draw.polygon([(x, y + h), (x + w * 0.3, y + h * 0.42), (x + w * 0.62, y + h)],
                 fill=(96, 138, 88))
    draw.rectangle([x, y + h * 0.78, x + w, y + h], fill=(146, 178, 110))
    # wedding pavilion
    px, py, pw = x + w * 0.18, y + h * 0.48, w * 0.5
    draw.polygon([(px, py), (px + pw / 2, py - h * 0.22), (px + pw, py)],
                 fill=(214, 90, 130))
    for cx in (px + pw * 0.12, px + pw * 0.88):
        draw.line([(cx, py), (cx, py + h * 0.30)], fill=(120, 80, 50), width=3)
    draw.rectangle([px, py, px + pw, py + h * 0.06], fill=(250, 244, 230))
    smoke(draw, x + w * 0.80, y + h * 0.55, h * 0.10)


def scene_taiwan(draw, x, y, w, h):
    sky_band(draw, (x, y, x + w, y + h), (120, 170, 215), (214, 228, 240))
    # island
    draw.polygon([(x + w * 0.55, y + h * 0.88), (x + w * 0.62, y + h * 0.30),
                  (x + w * 0.72, y + h * 0.18), (x + w * 0.80, y + h * 0.42),
                  (x + w * 0.78, y + h * 0.88)], fill=(96, 150, 96))
    # sea
    draw.rectangle([x, y + h * 0.82, x + w, y + h], fill=(52, 110, 165))
    # ballot box
    draw.rectangle([x + w * 0.10, y + h * 0.52, x + w * 0.44, y + h * 0.86],
                   fill=(178, 34, 28))
    draw.rectangle([x + w * 0.06, y + h * 0.44, x + w * 0.48, y + h * 0.54],
                   fill=(140, 22, 20))
    draw.rectangle([x + w * 0.24, y + h * 0.30, x + w * 0.30, y + h * 0.46],
                   fill=(250, 250, 244))
    # jets overhead
    for jx, jy in [(0.55, 0.16), (0.72, 0.10), (0.88, 0.20)]:
        draw.polygon([(x + w * jx, y + h * jy), (x + w * (jx + 0.10), y + h * (jy + 0.02)),
                      (x + w * jx, y + h * (jy + 0.05))], fill=(60, 60, 70))


def scene_victoria(draw, x, y, w, h):
    sky_band(draw, (x, y, x + w, y + h), (140, 180, 215), (228, 232, 236))
    # parliament building
    draw.rectangle([x + w * 0.12, y + h * 0.42, x + w * 0.88, y + h * 0.88],
                   fill=(226, 218, 200))
    draw.polygon([(x + w * 0.08, y + h * 0.42), (x + w * 0.50, y + h * 0.16),
                  (x + w * 0.92, y + h * 0.42)], fill=(196, 178, 146))
    for i in range(5):
        cx = x + w * (0.20 + i * 0.15)
        draw.rectangle([cx, y + h * 0.48, cx + w * 0.05, y + h * 0.88],
                       fill=(250, 246, 236))
    draw.rectangle([x, y + h * 0.88, x + w, y + h], fill=(110, 150, 100))
    # ballot paper flying in
    draw.rectangle([x + w * 0.68, y + h * 0.06, x + w * 0.86, y + h * 0.22],
                   fill=(255, 255, 255))
    draw.line([(x + w * 0.71, y + h * 0.10), (x + w * 0.83, y + h * 0.10)],
              fill=INK, width=2)
    draw.line([(x + w * 0.71, y + h * 0.15), (x + w * 0.80, y + h * 0.15)],
              fill=INK, width=2)


def scene_spain(draw, x, y, w, h):
    sky_band(draw, (x, y, x + w, y + h), (150, 190, 225), (240, 232, 210))
    # Madrid skyline
    for bx, bw, bh in [(0.55, 0.10, 0.45), (0.67, 0.08, 0.60), (0.77, 0.12, 0.40),
                       (0.90, 0.08, 0.52)]:
        draw.rectangle([x + w * bx, y + h - h * bh, x + w * (bx + bw), y + h],
                       fill=(90, 90, 105))
    # Spanish flag stripes + ballot box
    draw.rectangle([x + w * 0.08, y + h * 0.30, x + w * 0.46, y + h * 0.42],
                   fill=(200, 30, 30))
    draw.rectangle([x + w * 0.08, y + h * 0.42, x + w * 0.46, y + h * 0.60],
                   fill=(255, 204, 0))
    draw.rectangle([x + w * 0.08, y + h * 0.60, x + w * 0.46, y + h * 0.72],
                   fill=(200, 30, 30))
    draw.rectangle([x + w * 0.16, y + h * 0.72, x + w * 0.38, y + h * 0.90],
                   fill=(60, 60, 80))
    draw.rectangle([x, y + h * 0.90, x + w, y + h], fill=(120, 140, 110))


def scene_gaza(draw, x, y, w, h):
    sky_band(draw, (x, y, x + w, y + h), (200, 190, 170), (238, 230, 214))
    # damaged blocks
    draw.rectangle([x, y + h * 0.55, x + w * 0.34, y + h], fill=(150, 138, 122))
    draw.rectangle([x + w * 0.36, y + h * 0.68, x + w * 0.62, y + h], fill=(130, 118, 102))
    draw.rectangle([x + w * 0.64, y + h * 0.48, x + w, y + h], fill=(160, 148, 132))
    # clinic with cross
    cx, cy, cw, ch = x + w * 0.30, y + h * 0.30, w * 0.40, h * 0.42
    draw.rectangle([cx, cy, cx + cw, cy + ch], fill=(250, 250, 246))
    draw.rectangle([cx + cw * 0.44, cy + ch * 0.16, cx + cw * 0.56, cy + ch * 0.62],
                   fill=(200, 30, 30))
    draw.rectangle([cx + cw * 0.28, cy + ch * 0.32, cx + cw * 0.72, cy + ch * 0.46],
                   fill=(200, 30, 30))
    smoke(draw, x + w * 0.82, y + h * 0.40, h * 0.09, colour=(140, 134, 126))


def scene_ship(draw, x, y, w, h):
    sky_band(draw, (x, y, x + w, y + h), (150, 190, 220), (220, 232, 240))
    draw.rectangle([x, y + h * 0.62, x + w, y + h], fill=(36, 84, 130))
    for i in range(3):
        draw.line([(x + w * 0.05, y + h * (0.70 + i * 0.09)),
                   (x + w * 0.95, y + h * (0.70 + i * 0.09))],
                  fill=(120, 170, 210), width=2)
    # cargo ship
    draw.rectangle([x + w * 0.10, y + h * 0.46, x + w * 0.62, y + h * 0.64],
                   fill=(40, 44, 60))
    for i in range(3):
        draw.rectangle([x + w * (0.14 + i * 0.14), y + h * 0.34,
                        x + w * (0.24 + i * 0.14), y + h * 0.46],
                       fill=(190, 60, 40 + i * 20))
    # warship + helicopter
    draw.polygon([(x + w * 0.68, y + h * 0.58), (x + w * 0.96, y + h * 0.58),
                  (x + w * 0.90, y + h * 0.66), (x + w * 0.72, y + h * 0.66)],
                 fill=(90, 96, 110))
    draw.rectangle([x + w * 0.78, y + h * 0.44, x + w * 0.84, y + h * 0.58],
                   fill=(90, 96, 110))
    draw.ellipse([x + w * 0.40, y + h * 0.10, x + w * 0.58, y + h * 0.20],
                 fill=(70, 70, 80))
    draw.line([(x + w * 0.34, y + h * 0.14), (x + w * 0.64, y + h * 0.14)],
              fill=(70, 70, 80), width=3)


def scene_falklands(draw, x, y, w, h):
    sky_band(draw, (x, y, x + w, y + h), (140, 180, 215), (214, 228, 238))
    draw.rectangle([x, y + h * 0.66, x + w, y + h], fill=(30, 80, 125))
    for i in range(3):
        draw.line([(x + w * 0.04, y + h * (0.72 + i * 0.08)),
                   (x + w * 0.96, y + h * (0.72 + i * 0.08))],
                  fill=(110, 165, 205), width=2)
    # oil rig
    draw.rectangle([x + w * 0.30, y + h * 0.34, x + w * 0.70, y + h * 0.44],
                   fill=(200, 150, 60))
    for lx in (0.34, 0.46, 0.58):
        draw.line([(x + w * lx, y + h * 0.44), (x + w * (lx - 0.04), y + h * 0.68)],
                  fill=(120, 100, 60), width=3)
        draw.line([(x + w * lx, y + h * 0.44), (x + w * (lx + 0.06), y + h * 0.68)],
                  fill=(120, 100, 60), width=3)
    draw.rectangle([x + w * 0.44, y + h * 0.16, x + w * 0.56, y + h * 0.34],
                   fill=(160, 120, 50))
    # gavel stamp: scales of justice
    draw.line([(x + w * 0.82, y + h * 0.18), (x + w * 0.82, y + h * 0.52)],
              fill=(60, 50, 40), width=3)
    draw.line([(x + w * 0.70, y + h * 0.22), (x + w * 0.94, y + h * 0.22)],
              fill=(60, 50, 40), width=3)
    for sx in (0.70, 0.94):
        draw.line([(x + w * sx, y + h * 0.22), (x + w * sx, y + h * 0.40)],
                  fill=(60, 50, 40), width=2)
        draw.polygon([(x + w * (sx - 0.06), y + h * 0.40), (x + w * (sx + 0.06), y + h * 0.40),
                      (x + w * sx, y + h * 0.50)], fill=(176, 132, 24))


def scene_peru(draw, x, y, w, h):
    sky_band(draw, (x, y, x + w, y + h), (160, 200, 225), (232, 236, 228))
    draw.polygon([(x, y + h), (x + w * 0.28, y + h * 0.30), (x + w * 0.55, y + h)],
                 fill=(70, 110, 70))
    draw.polygon([(x + w * 0.45, y + h), (x + w * 0.75, y + h * 0.22),
                  (x + w, y + h)], fill=(52, 92, 58))
    draw.rectangle([x, y + h * 0.80, x + w, y + h], fill=(96, 140, 80))
    # helicopter
    hx, hy = x + w * 0.30, y + h * 0.30
    draw.ellipse([hx, hy, hx + w * 0.30, hy + h * 0.22], fill=(60, 70, 60))
    draw.rectangle([hx + w * 0.28, hy + h * 0.06, hx + w * 0.52, hy + h * 0.14],
                   fill=(60, 70, 60))
    draw.line([(hx - w * 0.06, hy + h * 0.02), (hx + w * 0.36, hy + h * 0.02)],
              fill=(40, 40, 40), width=3)
    smoke(draw, x + w * 0.78, y + h * 0.62, h * 0.09, colour=(110, 106, 100))


def scene_flood(draw, x, y, w, h):
    sky_band(draw, (x, y, x + w, y + h), (120, 130, 150), (190, 195, 200))
    # houses half-submerged
    for hx, hw in [(0.06, 0.26), (0.38, 0.24), (0.68, 0.26)]:
        draw.rectangle([x + w * hx, y + h * 0.30, x + w * (hx + hw), y + h * 0.66],
                       fill=(214, 190, 150))
        draw.polygon([(x + w * (hx - 0.02), y + h * 0.30),
                      (x + w * (hx + hw / 2), y + h * 0.16),
                      (x + w * (hx + hw + 0.02), y + h * 0.30)],
                     fill=(150, 60, 50))
        draw.rectangle([x + w * (hx + 0.08), y + h * 0.44,
                        x + w * (hx + 0.16), y + h * 0.60], fill=(60, 80, 110))
    # flood water
    draw.rectangle([x, y + h * 0.62, x + w, y + h], fill=(70, 120, 160))
    for i in range(4):
        draw.line([(x + w * 0.05, y + h * (0.70 + i * 0.07)),
                   (x + w * 0.95, y + h * (0.70 + i * 0.07))],
                  fill=(150, 200, 230), width=2)
    # rain
    for rx in (0.15, 0.35, 0.55, 0.75, 0.9):
        draw.line([(x + w * rx, y + h * 0.06), (x + w * (rx - 0.03), y + h * 0.22)],
                  fill=(200, 210, 220), width=2)


def scene_kenya(draw, x, y, w, h):
    sky_band(draw, (x, y, x + w, y + h), (150, 180, 210), (230, 230, 225))
    # courthouse
    draw.rectangle([x + w * 0.10, y + h * 0.40, x + w * 0.90, y + h * 0.88],
                   fill=(228, 220, 202))
    draw.polygon([(x + w * 0.06, y + h * 0.40), (x + w * 0.50, y + h * 0.14),
                  (x + w * 0.94, y + h * 0.40)], fill=(198, 180, 148))
    for i in range(4):
        cx = x + w * (0.18 + i * 0.18)
        draw.rectangle([cx, y + h * 0.46, cx + w * 0.06, y + h * 0.88],
                       fill=(250, 246, 236))
    draw.rectangle([x, y + h * 0.88, x + w, y + h], fill=(120, 140, 100))
    # gavel
    draw.rectangle([x + w * 0.60, y + h * 0.06, x + w * 0.86, y + h * 0.16],
                   fill=(90, 60, 30))
    draw.rectangle([x + w * 0.72, y + h * 0.14, x + w * 0.75, y + h * 0.30],
                   fill=(120, 90, 50))


# ---------------------------------------------------------------- layout
def draw_page():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([M - 6, M - 6, W - M + 6, H - M + 6], outline=RULE, width=2)

    # ---- masthead
    y = M + 4
    d.text((M, y), "THE WORLD", font=SERIF_B(46), fill=INK)
    d.text((M + 352, y + 8), "SATURDAY 28 NOVEMBER 2026", font=SANS_B(21), fill=RED)
    d.text((M + 352, y + 34), "ONE IMAGE  ·  THE DAY'S NEWS  ·  40 STORIES",
           font=SANS_B(13), fill=MUTED)
    d.text((W - M - 150, y + 8), "No. 332  ·  $0.00", font=SANS(12), fill=MUTED)
    d.text((W - M - 150, y + 30), "ALL THE NEWS", font=SANS_B(12), fill=MUTED)
    d.text((W - M - 150, y + 46), "THAT FITS", font=SANS_B(12), fill=MUTED)
    y += 56
    rule(d, M, y, CW, 3)
    y += 6

    # ---- lead: Kunar school blast
    lead_h = 196
    d.text((M, y), "BLAST BESIDE A SCHOOL KILLS 10 CHILDREN",
           font=SERIF_B(24), fill=INK)
    y += 30
    sub = ("An explosives depot blew up beside a primary and middle school in "
           "Asadabad, Kunar — 10 pupils dead, about 110 hurt, most of them children.")
    y = text_block(d, M, y, wrap(sub, SANS(13), CW, d), SANS(13), leading=16)
    y += 4
    scene_kunar(d, M, y, CW, 72)
    y += 72 + 4
    d.text((M, y), "KUNAR, AFGHANISTAN — Taliban officials blame negligence at a mining-"
           "explosives depot. Toll may rise.  BBC / Al Jazeera / Guardian",
           font=SANS(10), fill=MUTED)
    y += 16
    rule(d, M, y, CW, 2)
    y += 8

    # ---- second row: two big scenes
    row2_h = 136
    half = (CW - 14) // 2
    # Riyadh
    x0 = M
    d.text((x0, y), "MISSILES OVER RIYADH", font=SERIF_B(19), fill=INK)
    yy = text_block(d, x0, y + 24,
                    wrap("Saudi air defences stop a Houthi cruise missile aimed at the "
                         "capital — the third weapon fired at the kingdom in 72 hours. "
                         "Houthis claim Riyadh airport, a Jazan refinery and two power "
                         "stations; 86 Saudi-led strikes in 24 hours.",
                         SANS(11), half, d), SANS(11), leading=14)
    scene_riyadh(d, x0, yy + 2, half, row2_h - (yy + 2 - y) - 14)
    d.text((x0, y + row2_h - 12), "RIYADH / SANAA — CLAIM on both sides",
           font=SANS_B(9), fill=MUTED)
    # Drones
    x1 = M + half + 14
    d.text((x1, y), "DRONE WAR: 1,246 CLAIMED DOWN", font=SERIF_B(19), fill=INK)
    yy = text_block(d, x1, y + 24,
                    wrap("Russia says it shot down 1,246 Ukrainian drones overnight — a "
                         "record CLAIM, unverified. Ukraine: 162 Russian drones, 141 "
                         "downed; 9 killed, 7 in Nizhyn. Kyiv says a laser downed a "
                         "jet drone for the first time.",
                         SANS(11), half, d), SANS(11), leading=14)
    scene_drones(d, x1, yy + 2, half, row2_h - (yy + 2 - y) - 14)
    d.text((x1, y + row2_h - 12), "KYIV / MOSCOW — figures are each side's own",
           font=SANS_B(9), fill=MUTED)
    y += row2_h + 8
    rule(d, M, y, CW, 2)
    y += 8

    # ---- ten small scenes, 5 x 2
    small = [
        ("MYANMAR WEDDING HIT", "~20 killed as airstrikes hit a wedding venue and a market",
         scene_myanmar),
        ("TAIWAN VOTES", "KMT holds Taipei; DPP gains. China sends 33 jets, 8 ships",
         scene_taiwan),
        ("VICTORIA TURNS", "Labor out after 12 years; Jess Wilson, first woman premier",
         scene_victoria),
        ("SPAIN VOTES SUNDAY", "Snap election: PP leads polls; Vox may enter government",
         scene_spain),
        ("GAZA: MSF STAFF KILLED", "Strike kills 2 clinic staff; MSF toll 17. Israel: Hamas men",
         scene_gaza),
        ("SHIP DISABLED", "US strikes the Pacific Archer, saying it ran an Iran blockade",
         scene_ship),
        ("FALKLANDS OIL", "Tribunal rejects Argentina's bid to halt drilling, 18–3",
         scene_falklands),
        ("PERU CRASH", "Army helicopter down in the VRAEM valley; 8 dead, pilot lives",
         scene_peru),
        ("EL NIÑO FLOODS", "Rains flood Peru and Ecuador; 34 dead in Ecuador since Aug",
         scene_flood),
        ("KENYA CULT VERDICT", "Mackenzie guilty over 123 more starvation deaths",
         scene_kenya),
    ]
    cell_w = (CW - 4 * 10) // 5
    cell_h = 96
    for idx, (head, cap, fn) in enumerate(small):
        col, row = idx % 5, idx // 5
        cx = M + col * (cell_w + 10)
        cy = y + row * (cell_h + 8)
        fn(d, cx, cy, cell_w, 52)
        cy2 = text_block(d, cx, cy + 56,
                         wrap(head, SANS_B(10), cell_w, d), SANS_B(10),
                         leading=12)
        text_block(d, cx, cy2,
                   wrap(cap, SANS(9), cell_w, d), SANS(9), fill=MUTED,
                   leading=11)
    y += 2 * cell_h + 8 + 6
    rule(d, M, y, CW, 2)
    y += 6

    # ---- briefs in four columns
    d.text((M, y), "THE DAY IN BRIEF", font=SERIF_B(15), fill=INK)
    y += 20
    cols = [
        ("EUROPE", [
            "Zelensky calls Trump–Putin friendship “strange”; Kyiv wants a "
            "front-line ceasefire.",
            "EU leaders fail to agree the 2028–2034 budget; Ukraine loan in limbo.",
            "Tirana protests turn violent: tear gas, water cannon, 30 hurt.",
            "Germany approves its biggest defence spend since the Cold War.",
            "S&P cuts France's outlook to negative; A+ rating kept.",
            "UK pensions dept confirms a cyber-attack; services go offline.",
            "UK net migration falls to 77,000 — lowest in about 30 years.",
        ]),
        ("MIDEAST & AFRICA", [
            "Netanyahu offers rotating premiership — Eisenkot would serve first.",
            "Uganda starts Africa's first mRNA Ebola vaccine trial.",
            "Uganda to pull troops from Lubero, DR Congo, after militia row.",
            "Turkey detains 9 in a third wave of the Halk TV probe.",
            "UN: hunger will deepen in 16 countries in six months.",
            "Gaza winter storms wreck shelters; 1m+ displaced exposed.",
            "COP31 climate summit ends in failure after extended talks.",
        ]),
        ("AMERICAS", [
            "Canada's top court largely upholds Quebec's religious-symbols ban.",
            "Canada seeks 25 years for poison seller Kenneth Law.",
            "Brazil: Lula picks banker Trabuco as finance minister.",
            "Venezuela to repeal the law barring opposition from office.",
            "Mexico files a formal complaint over US DEA tip lines.",
            "Costa Rica bars UN rapporteur Francesca Albanese.",
        ]),
        ("ASIA, SCIENCE & SPORT", [
            "Denisovan remains and an unknown archaic lineage found in S. China.",
            "N. Korean hackers launder a $6.3bn crypto haul — largest heist ever.",
            "Event Horizon Telescope images a black-hole jet in detail.",
            "NASA's Escapade probes photograph Earth on their way to Mars.",
            "Malinin sets a short-program world record: 114.81, NHK Trophy.",
            "Macy's parade marches two days late after storm postponement.",
            "US women qualify for the 2027 World Cup with an 8–0 win.",
        ]),
    ]
    col_w = (CW - 3 * 14) // 4
    brief_top = y
    max_y = y
    for ci, (gname, items) in enumerate(cols):
        cx = M + ci * (col_w + 14)
        yy = brief_top
        d.text((cx, yy), gname, font=SANS_B(11), fill=RED)
        yy += 15
        rule(d, cx, yy, col_w, 1, fill=MUTED)
        yy += 5
        for it in items:
            yy = text_block(d, cx, yy, wrap("•  " + it, SANS(10), col_w, d),
                            SANS(10), leading=11)
            yy += 1
        max_y = max(max_y, yy)
    y = max_y + 4
    rule(d, M, y, CW, 2)
    y += 6

    # ---- stat strip
    stats = [("1,246", "drones Russia says it downed"),
             ("10 + 110", "Kunar pupils killed / hurt"),
             ("123", "more deaths: Mackenzie guilty"),
             ("77,000", "UK net migration, 30-yr low"),
             ("114.81", "Malinin world record"),
             ("$91", "Brent crude a barrel")]
    sw = CW // 6
    for i, (num, lab) in enumerate(stats):
        sx = M + i * sw
        d.text((sx + 4, y), num, font=SANS_B(16), fill=RED)
        text_block(d, sx + 4, y + 19, wrap(lab, SANS(9), sw - 8, d),
                   SANS(9), fill=MUTED, leading=11)
    y += 38
    rule(d, M, y, CW, 2)
    y += 6

    # ---- world map + DATE CHECK
    map_x, map_w = M, 640
    map_y, map_h = y, H - M - y - 4
    d.text((map_x, map_y), "WHERE IT HAPPENED", font=SERIF_B(13), fill=INK)
    my = map_y + 18
    mh = map_h - 18 - 14
    d.rectangle([map_x, my, map_x + map_w, my + mh], fill=(214, 228, 240),
                outline=RULE)
    # continents (lon/lat polygons, equirectangular)
    def proj(lon, lat):
        px = map_x + (lon + 180) / 360.0 * map_w
        py = my + (75 - lat) / 130.0 * mh
        return (px, py)

    continents = [
        [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70),
         (-80, 73), (-75, 62), (-70, 44), (-76, 36), (-81, 26), (-90, 21),
         (-97, 16), (-105, 20), (-115, 30), (-125, 40), (-125, 49), (-140, 60),
         (-155, 58), (-165, 60)],
        [(-55, 60), (-45, 60), (-40, 65), (-30, 68), (-25, 70), (-35, 76),
         (-55, 76), (-60, 70)],
        [(-80, 9), (-72, 12), (-62, 10), (-52, 5), (-50, 0), (-44, -3),
         (-35, -8), (-40, -20), (-48, -28), (-58, -38), (-65, -45), (-70, -54),
         (-73, -50), (-73, -37), (-70, -20), (-80, -5), (-81, 5)],
        [(-17, 15), (-10, 30), (-5, 35), (10, 37), (20, 32), (32, 31),
         (35, 28), (40, 15), (43, 11), (48, 11), (51, 10), (44, 0), (40, -10),
         (35, -20), (32, -29), (26, -34), (19, -35), (15, -27), (12, -18),
         (9, -1), (-8, 4), (-13, 8), (-17, 15)],
        [(-10, 36), (-9, 43), (-2, 48), (-4, 50), (0, 51), (5, 53), (8, 57),
         (10, 59), (5, 60), (5, 62), (12, 65), (18, 69), (25, 71), (32, 70),
         (40, 68), (50, 69), (60, 69), (70, 72), (80, 73), (90, 75), (100, 77),
         (110, 76), (120, 73), (130, 72), (140, 72), (150, 70), (160, 69),
         (170, 67), (178, 65), (170, 60), (162, 56), (158, 52), (150, 59),
         (142, 50), (140, 40), (135, 35), (130, 33), (127, 35), (122, 38),
         (120, 32), (122, 28), (115, 23), (108, 18), (105, 10), (100, 8),
         (98, 12), (95, 16), (92, 21), (89, 22), (86, 20), (80, 13), (77, 8),
         (75, 12), (72, 20), (66, 25), (61, 25), (57, 26), (52, 26), (50, 29),
         (48, 30), (44, 29), (40, 31), (36, 36), (30, 36), (26, 38), (23, 36),
         (19, 40), (15, 44), (12, 44), (8, 44), (3, 43), (0, 40), (-2, 37),
         (-6, 36), (-9, 37)],
        [(113, -22), (114, -30), (115, -35), (120, -34), (124, -33), (129, -32),
         (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (147, -39),
         (150, -37), (153, -32), (153, -27), (150, -22), (146, -19), (142, -15),
         (142, -11), (136, -12), (132, -12), (130, -13), (126, -14), (122, -17),
         (118, -20), (113, -22)],
    ]
    for poly in continents:
        d.polygon([proj(lon, lat) for lon, lat in poly], fill=(196, 200, 170),
                  outline=(120, 125, 105))
    pins = [
        (70.9, 34.9, "1 Kunar"), (46.7, 24.7, "2 Riyadh"), (31.9, 51.0, "3 Nizhyn"),
        (97.0, 19.6, "4 Myanmar"), (34.5, 31.5, "5 Gaza"), (121.6, 25.0, "6 Taipei"),
        (145.0, -37.8, "7 Melbourne"), (-3.7, 40.4, "8 Madrid"),
        (-59.0, -51.7, "9 Falklands"), (-73.9, -12.0, "10 VRAEM"),
        (39.7, -4.05, "11 Mombasa"), (32.5, 0.05, "12 Entebbe"),
    ]
    for i, (lon, lat, lab) in enumerate(pins, 1):
        px, py = proj(lon, lat)
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED, outline=(255, 255, 255))
        d.text((px - 3, py - 5), str(i), font=SANS_B(8), fill=(255, 255, 255))
    # map key under the map
    ky = my + mh + 3
    key = "1 Kunar  2 Riyadh  3 Nizhyn  4 Myanmar  5 Gaza  6 Taipei  7 Melbourne  " \
          "8 Madrid  9 Falklands  10 VRAEM  11 Mombasa  12 Entebbe"
    d.text((map_x, ky), key, font=SANS(9), fill=MUTED)

    # DATE CHECK box, right of the map
    bx = map_x + map_w + 14
    bw = W - M - bx
    d.rectangle([bx, map_y, bx + bw, H - M - 4], outline=RED, width=2)
    d.rectangle([bx, map_y, bx + bw, map_y + 22], fill=RED)
    d.text((bx + 8, map_y + 4), "DATE CHECK — NOT 28 NOV", font=SANS_B(12),
           fill=(255, 255, 255))
    yy = map_y + 30
    yy = text_block(d, bx + 8, yy,
                    wrap("These big stories are NOT 28 Nov news:",
                         SANS(9), bw - 16, d), SANS(9), leading=12)
    yy += 3
    for item in [
        "Germany €556bn 2027 budget — passed Thu 27 Nov.",
        "Kuwait drone attack, 2 Italians killed — Thu 26 Nov.",
        "Norse Atlantic bankruptcy — filed Fri 27 Nov.",
        "Argentina money-printing ban — voted Thu 26 Nov.",
        "Cloud One hack — intrusion found weeks earlier.",
    ]:
        yy = text_block(d, bx + 8, yy, wrap("✕  " + item, SANS(9), bw - 16, d),
                        SANS(9), leading=12)
        yy += 2
    d.text((bx + 8, H - M - 20),
           "All other stories happened or were first reported 28 Nov 2026.",
           font=SANS_B(8), fill=MUTED)

    return img


def main():
    img = draw_page()
    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG")
    print("wrote", out, img.size, img.mode)


if __name__ == "__main__":
    main()
