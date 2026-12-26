"""CoPip plates: original retro pen-and-ink illustrations as SVG.

Pen-and-ink feel, drawn by code: jittered strokes, double ink pass, cross-hatching clipped
to shapes, sepia ink on cream paper. Deterministic (seeded per plate).
Standard library only. Usage: python make_plates.py OUTDIR
"""
import math, random, sys
from pathlib import Path

W, H = 600, 450
INK, PAPER, WASH = "#2b2118", "#f3ead6", "#d9c7a0"


class Pen:
    def __init__(self, seed):
        self.r = random.Random(seed)
        self.out = []
        self.defs = []
        self.nclip = 0

    # --- low level -----------------------------------------------------
    def _wob(self, pts, amp=1.4, step=6):
        """Resample a polyline and add smooth jitter."""
        res = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            d = math.hypot(x1 - x0, y1 - y0)
            n = max(2, int(d / step))
            for i in range(n):
                t = i / n
                res.append([x0 + (x1 - x0) * t, y0 + (y1 - y0) * t])
        res.append(list(pts[-1]))
        ph, f = self.r.random() * 6.28, self.r.uniform(0.05, 0.12)
        for i, p in enumerate(res):
            j = math.sin(i * f * 6 + ph) * amp * 0.6 + self.r.uniform(-amp, amp) * 0.4
            p[0] += j
            p[1] += math.cos(i * f * 5 + ph) * amp * 0.6 + self.r.uniform(-amp, amp) * 0.4
        return res

    def _d(self, pts):
        s = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
        for p in pts[1:]:
            s += f"L{p[0]:.1f},{p[1]:.1f}"
        return s

    def line(self, pts, w=2.2, amp=1.3, col=INK, op=1.0, double=True):
        self.out.append(f'<path d="{self._d(self._wob(pts, amp))}" fill="none" stroke="{col}" '
                        f'stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>')
        if double:
            self.out.append(f'<path d="{self._d(self._wob(pts, amp * 1.2))}" fill="none" stroke="{col}" '
                            f'stroke-width="{w * 0.45:.2f}" stroke-linecap="round" opacity="{op * 0.7:.2f}"/>')

    def poly(self, pts, **k):
        self.line(list(pts) + [pts[0]], **k)

    def ell_pts(self, cx, cy, rx, ry, a0=0, a1=360, rot=0, n=None):
        n = n or max(16, int((abs(a1 - a0) / 360) * (rx + ry) * 0.6))
        c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        pts = []
        for i in range(n + 1):
            a = math.radians(a0 + (a1 - a0) * i / n)
            x, y = rx * math.cos(a), ry * math.sin(a)
            pts.append((cx + x * c - y * s, cy + x * s + y * c))
        return pts

    def ell(self, cx, cy, rx, ry, a0=0, a1=360, rot=0, **k):
        self.line(self.ell_pts(cx, cy, rx, ry, a0, a1, rot), **k)

    def fill(self, pts, col=WASH, op=0.55):
        self.out.append(f'<path d="{self._d(pts)}Z" fill="{col}" opacity="{op}" stroke="none"/>')

    def hatch(self, pts, ang=45, gap=6, w=1.0, cross=False, op=0.85):
        """Parallel jittered strokes clipped to polygon pts."""
        self.nclip += 1
        cid = f"c{self.nclip}"
        self.defs.append(f'<clipPath id="{cid}"><path d="{self._d(pts)}Z"/></clipPath>')
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
        R = math.hypot(max(xs) - min(xs), max(ys) - min(ys)) / 2 + 10
        g = [f'<g clip-path="url(#{cid})">']
        for a in ([ang, ang + 90] if cross else [ang]):
            ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
            k = -R
            while k < R:
                p0 = (cx - ca * R - sa * k, cy - sa * R + ca * k)
                p1 = (cx + ca * R - sa * k, cy + sa * R + ca * k)
                d = self._d(self._wob([p0, p1], 0.7, 14))
                g.append(f'<path d="{d}" stroke="{INK}" stroke-width="{w}" fill="none" '
                         f'stroke-linecap="round" opacity="{op * self.r.uniform(0.7, 1):.2f}"/>')
                k += gap * self.r.uniform(0.85, 1.15)
        g.append("</g>")
        self.out.append("".join(g))

    def stipple(self, pts, n=120, rad=0.9):
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        self.nclip += 1
        cid = f"c{self.nclip}"
        self.defs.append(f'<clipPath id="{cid}"><path d="{self._d(pts)}Z"/></clipPath>')
        dots = "".join(f'<circle cx="{self.r.uniform(min(xs), max(xs)):.1f}" '
                       f'cy="{self.r.uniform(min(ys), max(ys)):.1f}" r="{rad * self.r.uniform(.6, 1.3):.2f}"/>'
                       for _ in range(n))
        self.out.append(f'<g clip-path="url(#{cid})" fill="{INK}" opacity="0.8">{dots}</g>')

    def ground(self, y, x0=40, x1=560):
        self.line([(x0, y), (x1, y)], w=1.8, amp=1.6)
        for _ in range(26):
            x = self.r.uniform(x0 + 10, x1 - 10)
            self.line([(x, y + self.r.uniform(6, 22)), (x + self.r.uniform(8, 26), y + self.r.uniform(6, 22))],
                      w=0.9, amp=0.5, double=False, op=0.7)

    def cloud(self, cx, cy, s=1.0):
        bumps = [(-40, 4, 22), (-15, -10, 26), (15, -12, 24), (40, 2, 20)]
        for dx, dy, r in bumps:
            self.ell(cx + dx * s, cy + dy * s, r * s, r * s * 0.85, 160, 380, w=1.6)
        self.line([(cx - 60 * s, cy + 16 * s), (cx + 58 * s, cy + 16 * s)], w=1.4)

    def svg(self, title):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
                f'role="img" aria-label="{title}"><title>{title}</title>'
                f'<defs>{"".join(self.defs)}</defs>'
                f'<rect width="{W}" height="{H}" fill="{PAPER}"/>'
                + "".join(self.out) + "</svg>")


def frame(p):
    p.poly([(18, 18), (582, 18), (582, 432), (18, 432)], w=1.6, amp=1.0)
    p.poly([(26, 26), (574, 26), (574, 424), (26, 424)], w=0.8, amp=0.8, double=False)


# --- plates ------------------------------------------------------------------
def p_seed(p):
    frame(p)
    soil = [(40, 250), (560, 250), (560, 410), (40, 410)]
    p.hatch(soil, 30, 7, 0.9)
    p.hatch(soil, -40, 14, 0.7)
    p.ground(250)
    seed = p.ell_pts(300, 345, 34, 22, rot=-20)
    p.fill(seed, PAPER, 1.0)
    p.fill(seed, WASH, 0.9)
    p.line(seed, w=2.4)
    p.hatch(seed, 60, 4, 0.8)
    for x0, x1 in [(310, 280), (290, 265), (322, 335)]:
        p.line([(x0, 360), ((x0 + x1) / 2, 385), (x1, 400)], w=1.2)
    p.line([(305, 326), (300, 290), (306, 252), (300, 210), (304, 170)], w=2.2)
    for side in (-1, 1):
        leaf = [(304, 175), (304 + side * 30, 150), (304 + side * 62, 158), (304 + side * 30, 178)]
        p.fill(leaf, WASH, 0.7)
        p.poly(leaf, w=1.8)
        p.line([(304, 175), (304 + side * 50, 160)], w=0.9, double=False)
    p.ell(470, 95, 34, 34, w=1.6)
    for a in range(0, 360, 30):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        p.line([(470 + c * 44, 95 + s * 44), (470 + c * 60, 95 + s * 60)], w=1.3)


def p_horn(p):
    frame(p)
    box = [(150, 300), (330, 300), (330, 370), (150, 370)]
    p.fill(box, WASH)
    p.poly(box, w=2.4)
    p.hatch([(150, 340), (330, 340), (330, 370), (150, 370)], 0, 5, 0.9)
    p.ell(240, 300, 80, 14, w=1.8)
    p.line([(240, 300), (240, 286)], w=2)
    p.line([(250, 292), (300, 250), (330, 190)], w=3)
    p.line([(262, 300), (308, 256), (342, 196)], w=2)
    p.ell(400, 140, 90, 70, rot=-30, w=2.4)
    p.line([(336, 194), (330, 186), (325, 200), (338, 200)], w=1.6)
    p.line([(330, 186), (330 + 60, 70)], w=1.4)
    p.line([(338, 200), (466, 194)], w=1.4)
    inner = p.ell_pts(400, 140, 60, 46, rot=-30)
    p.hatch(inner, -30, 5, 0.9, cross=True)
    for x, y, s in [(470, 260, 1), (520, 210, 0.8), (430, 320, 1.1), (110, 120, 0.9)]:
        p.ell(x, y, 9 * s, 7 * s, rot=-20, w=2)
        p.fill(p.ell_pts(x, y, 9 * s, 7 * s, rot=-20), INK, 0.9)
        p.line([(x + 8 * s, y - 2), (x + 8 * s, y - 40 * s), (x + 22 * s, y - 30 * s)], w=1.8)
    p.line([(120, 370), (360, 370)], w=1.6)
    p.ground(372, 60, 540)


def p_kite(p):
    frame(p)
    k = [(380, 60), (450, 120), (380, 220), (320, 120)]
    p.fill(k, WASH, 0.8)
    p.poly(k, w=2.4)
    p.line([(380, 60), (380, 220)], w=1.4)
    p.line([(320, 120), (450, 120)], w=1.4)
    p.hatch([(380, 60), (450, 120), (380, 120)], 45, 5, 0.8)
    p.hatch([(320, 120), (380, 220), (380, 120)], -45, 5, 0.8)
    tail = [(380, 220), (360, 260), (390, 300), (365, 340), (395, 380)]
    p.line(tail, w=1.4)
    for x, y in tail[1:]:
        p.line([(x - 8, y - 5), (x + 8, y + 5)], w=2)
        p.line([(x - 8, y + 5), (x + 8, y - 5)], w=2)
    p.line([(380, 220), (250, 300), (140, 380)], w=1.0, amp=2.5)
    p.cloud(150, 110, 1.0)
    p.cloud(500, 300, 0.7)
    p.ground(385, 40, 560)


def p_blocks(p):
    frame(p)
    p.ground(390, 40, 560)
    blocks = [(250, 340, 110, 50, 0), (265, 290, 80, 50, 3), (240, 240, 100, 50, -4),
              (270, 190, 70, 50, 5), (255, 140, 90, 50, -6), (280, 95, 50, 45, 8)]
    for i, (x, y, w, h, r) in enumerate(blocks):
        c, s = math.cos(math.radians(r)), math.sin(math.radians(r))
        cx, cy = x + w / 2, y + h / 2
        pts = [(cx + dx * c - dy * s, cy + dx * s + dy * c)
               for dx, dy in [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]]
        p.fill(pts, WASH if i % 2 else PAPER, 0.9)
        p.poly(pts, w=2.2)
        if i % 2 == 0:
            p.hatch(pts, 45 + r, 6, 0.9)
        else:
            p.hatch(pts, -45 + r, 9, 0.7)
    p.line([(250, 355), (215, 350)], w=1.2)
    p.line([(250, 368), (210, 372)], w=1.2)
    p.line([(360, 345), (395, 335)], w=1.2)
    for x in (200, 405):
        p.line([(x, 360), (x - 5 if x < 300 else x + 5, 360)], w=1, double=False)


def p_ladders(p):
    frame(p)
    p.ground(400, 40, 560)
    p.cloud(300, 75, 1.5)
    for (bx, tx) in [(180, 285), (420, 315)]:
        for off in (-18, 18):
            p.line([(bx + off, 400), (tx + off * 0.4, 100)], w=2.4)
        for i in range(1, 12):
            t = i / 12
            xa = bx - 18 + (tx - 7 - (bx - 18)) * t
            xb = bx + 18 + (tx + 7 - (bx + 18)) * t
            y = 400 - 300 * t
            p.line([(xa, y), (xb, y)], w=1.8)
    for x, y in [(110, 160), (490, 170), (520, 260), (80, 280)]:
        p.line([(x - 6, y), (x + 6, y)], w=1.4)
        p.line([(x, y - 6), (x, y + 6)], w=1.4)


def p_compass(p):
    frame(p)
    paper = [(70, 70), (530, 90), (520, 390), (80, 380)]
    p.fill(paper, WASH, 0.45)
    p.poly(paper, w=1.8)
    p.line([(120, 330), (180, 280), (220, 300), (260, 230), (330, 250)], w=1.0, amp=2.0)
    p.line([(330, 250), (360, 180), (420, 150), (460, 120)], w=1.0, amp=2.0)
    for x, y in [(160, 140), (190, 130), (175, 160)]:
        p.line([(x - 12, y + 10), (x, y - 10), (x + 12, y + 10)], w=1.3)
    p.line([(450, 110), (470, 130)], w=2.2)
    p.line([(470, 110), (450, 130)], w=2.2)
    p.ell(300, 240, 80, 80, w=2.6)
    p.ell(300, 240, 68, 68, w=1.0, double=False)
    ring = p.ell_pts(300, 240, 80, 80)
    for a in range(0, 360, 15):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        L = 10 if a % 90 == 0 else 5
        p.line([(300 + c * 68, 240 + s * 68), (300 + c * (68 - L), 240 + s * (68 - L))], w=1.0, double=False)
    north = [(300, 182), (312, 240), (300, 248), (288, 240)]
    p.fill(north, INK, 0.85)
    p.poly(north, w=1.6)
    south = [(300, 298), (312, 240), (300, 232), (288, 240)]
    p.poly(south, w=1.6)
    p.hatch(south, 90, 4, 0.8)
    p.ell(300, 240, 5, 5, w=1.6)


def p_flower(p):
    frame(p)
    slabs = [[(40, 300), (290, 300), (282, 420), (40, 420)], [(306, 300), (560, 300), (560, 420), (298, 420)]]
    for s in slabs:
        p.fill(s, WASH, 0.6)
        p.poly(s, w=2)
        p.stipple(s, 160)
    crack = [(294, 300), (289, 330), (298, 360), (291, 390), (296, 420)]
    p.line(crack, w=2.4)
    p.line([(292, 300), (296, 250), (290, 200), (298, 160)], w=2.0)
    for side, y in [(-1, 260), (1, 225)]:
        leaf = [(294, y), (294 + side * 28, y - 18), (294 + side * 50, y - 8), (294 + side * 24, y + 6)]
        p.fill(leaf, WASH, 0.8)
        p.poly(leaf, w=1.6)
    for a in range(0, 360, 45):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        pts = p.ell_pts(298 + c * 22, 140 + s * 22, 16, 9, rot=a)
        p.fill(pts, PAPER, 1)
        p.line(pts, w=1.6)
    p.ell(298, 140, 12, 12, w=2)
    p.stipple(p.ell_pts(298, 140, 12, 12), 40, 1.1)
    p.line([(80, 240), (150, 230), (200, 245)], w=1, amp=2, double=False, op=0.6)


def p_gift(p):
    frame(p)
    p.ground(380, 40, 560)
    box = [(200, 230), (400, 230), (400, 380), (200, 380)]
    p.fill(box, WASH, 0.7)
    p.poly(box, w=2.4)
    p.hatch([(200, 230), (285, 230), (285, 380), (200, 380)], 45, 6, 0.9)
    hx, hy, ang = 188, 226, math.radians(-16)
    base = [(0, 0), (224, 0), (224, -34), (0, -34)]
    rot = [(hx + x * math.cos(ang) - y * math.sin(ang), hy + x * math.sin(ang) + y * math.cos(ang))
           for x, y in base]
    p.fill(rot, PAPER, 1)
    p.poly(rot, w=2.4)
    p.hatch(rot, -30, 7, 0.8)
    p.line([(300, 230), (300, 380)], w=4)
    p.line([(300, 380), (330, 400), (380, 395), (440, 410), (500, 400)], w=3)
    p.line([(300, 230), (270, 210), (250, 225), (280, 236), (300, 230)], w=2)
    for _ in range(9):
        x, y = p.r.uniform(230, 400), p.r.uniform(50, 110)
        p.line([(x - 5, y), (x + 5, y)], w=1.2)
        p.line([(x, y - 5), (x, y + 5)], w=1.2)


def p_armchair(p):
    frame(p)
    p.ground(390, 40, 560)
    back = [(120, 140), (290, 140), (300, 300), (110, 300)]
    p.fill(back, WASH, 0.7)
    p.poly(back, w=2.6)
    p.hatch(back, 70, 8, 0.8)
    for x in (95, 315):
        arm = [(x - 20, 220), (x + 20, 215), (x + 18, 340), (x - 22, 340)]
        p.fill(arm, PAPER, 1)
        p.poly(arm, w=2.4)
        p.ell(x, 218, 22, 10, 180, 360, w=2)
    seat = [(110, 300), (300, 300), (310, 340), (100, 340)]
    p.fill(seat, PAPER, 1)
    p.poly(seat, w=2.4)
    for x in (100, 300):
        p.line([(x + 5, 340), (x + 8, 390)], w=2.6)
    tab = [(400, 280), (520, 280), (520, 292), (400, 292)]
    p.poly(tab, w=2.2)
    p.line([(415, 292), (418, 390)], w=2.2)
    p.line([(505, 292), (502, 390)], w=2.2)
    p.ell(430, 270, 20, 6, w=1.8)
    p.line([(412, 270), (416, 250), (444, 250), (448, 270)], w=1.8)
    p.ell(454, 260, 8, 7, -90, 90, w=1.6)
    for i in range(3):
        p.line([(424 + i * 7, 244), (420 + i * 7, 230), (426 + i * 7, 216)], w=0.9, double=False, op=0.7)
    glass = [(480, 220), (504, 220), (500, 280), (484, 280)]
    p.poly(glass, w=1.8)
    p.hatch([(482, 240), (502, 240), (500, 280), (484, 280)], 0, 4, 0.8)
    p.line([(496, 220), (508, 196)], w=1.4)


def p_clock(p):
    frame(p)
    for i, (y, amp) in enumerate([(300, 30), (330, 22)]):
        pts = [(40 + k * 13, y - amp * math.sin(k / 40 * math.pi) * (1 + 0.3 * math.sin(k / 6)))
               for k in range(41)]
        p.line(pts, w=1.8 - i * 0.4, amp=0.8)
        if i == 1:
            p.hatch(pts + [(560, 420), (40, 420)], 20, 7, 0.8)
    for a in range(200, 341, 14):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        p.line([(450 + c * 60, 290 + s * 60), (450 + c * 90, 290 + s * 90)], w=1.3)
    p.ell(450, 290, 45, 45, 180, 360, w=2)
    p.ell(220, 220, 70, 70, w=2.8)
    face = p.ell_pts(220, 220, 70, 70)
    p.fill(face, PAPER, 1)
    p.line(face, w=2.8)
    p.ell(220, 220, 60, 60, w=1, double=False)
    for h in range(12):
        a = math.radians(h * 30)
        p.line([(220 + math.cos(a) * 52, 220 + math.sin(a) * 52), (220 + math.cos(a) * 60, 220 + math.sin(a) * 60)],
               w=1.4, double=False)
    p.line([(220, 220), (220, 175)], w=2.4)
    p.line([(220, 220), (190, 238)], w=2.8)
    for side in (-1, 1):
        p.ell(220 + side * 52, 150, 26, 18, 180, 360, rot=side * 30, w=2.2)
        p.line([(220 + side * 40, 290), (220 + side * 56, 312)], w=2.4)
    p.line([(220, 150), (220, 140)], w=2)


def p_jar(p):
    frame(p)
    p.ground(395, 40, 560)
    body = [(230, 130), (370, 130), (385, 160), (385, 380), (370, 395), (230, 395), (215, 380), (215, 160)]
    p.fill(body, PAPER, 1)
    p.poly(body, w=2.4)
    lid = [(222, 100), (378, 100), (378, 130), (222, 130)]
    p.fill(lid, WASH, 0.9)
    p.poly(lid, w=2.4)
    p.hatch(lid, 90, 5, 1)
    p.line([(240, 170), (236, 260)], w=2.4, op=0.35, double=False)
    for _ in range(46):
        x, y = p.r.uniform(232, 368), p.r.uniform(240, 382)
        r = p.r.uniform(8, 14)
        p.ell(x, y, r, r * 0.8, rot=p.r.uniform(0, 180), w=1.4, double=False)
        for dx in (-3, 3):
            p.ell(x + dx, y, 1.4, 1.4, w=0.9, double=False)
    for x, y in [(430, 370), (460, 385)]:
        p.ell(x, y, 11, 8, w=1.6)
        p.ell(x - 3, y, 1.4, 1.4, w=0.9, double=False)
        p.ell(x + 3, y, 1.4, 1.4, w=0.9, double=False)


def p_window(p):
    frame(p)
    win = [(140, 70), (460, 70), (460, 360), (140, 360)]
    p.poly(win, w=3)
    p.line([(300, 70), (300, 360)], w=2.6)
    p.line([(140, 215), (460, 215)], w=2.6)
    left = [(140, 70), (300, 70), (300, 360), (140, 360)]
    p.hatch(left, 75, 9, 0.9)
    p.cloud(220, 120, 0.7)
    for _ in range(18):
        x, y = p.r.uniform(150, 290), p.r.uniform(150, 350)
        p.line([(x, y), (x - 4, y + 14)], w=1.3)
    p.ell(380, 140, 26, 26, w=1.8)
    for a in range(0, 360, 40):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        p.line([(380 + c * 34, 140 + s * 34), (380 + c * 46, 140 + s * 46)], w=1.2)
    p.line([(120, 360), (480, 360), (490, 380), (110, 380), (120, 360)], w=2.4)
    for x in (180, 400):
        pot = [(x - 18, 340), (x + 18, 340), (x + 13, 360), (x - 13, 360)]
        p.fill(pot, WASH, 1)
        p.poly(pot, w=1.8)
        p.line([(x, 340), (x - 4, 315), (x + 2, 300)], w=1.4)
        p.ell(x - 8, 320, 8, 4, rot=-30, w=1.2)


def p_boat(p):
    frame(p)
    pud = p.ell_pts(300, 330, 220, 55)
    p.fill(pud, WASH, 0.5)
    p.line(pud, w=1.8)
    for k in range(5):
        y = 315 + k * 9
        p.line([(140 + k * 10, y), (240, y + 2), (300, y - 2), (460 - k * 10, y)], w=0.9, double=False, op=0.7)
    hull = [(220, 300), (380, 300), (350, 330), (250, 330)]
    p.fill(hull, PAPER, 1)
    p.poly(hull, w=2.4)
    sail = [(300, 300), (300, 170), (360, 300)]
    p.fill(sail, PAPER, 1)
    p.poly(sail, w=2.2)
    p.hatch([(300, 300), (300, 170), (250, 300)], 60, 6, 0.9)
    p.poly([(300, 300), (300, 170), (250, 300)], w=2.2)
    p.ell(300, 342, 90, 8, w=1, double=False, op=0.6)
    p.cloud(460, 100, 0.8)


def p_teapot(p):
    frame(p)
    p.ground(380, 60, 540)
    body = p.ell_pts(300, 290, 110, 90)
    p.fill(body, WASH, 0.6)
    p.line(body, w=2.6)
    p.hatch(p.ell_pts(300, 290, 110, 90, 90, 270), 50, 7, 0.9)
    p.ell(300, 206, 50, 12, w=2)
    p.ell(300, 196, 12, 8, w=2)
    p.line([(192, 270), (150, 250), (130, 205), (142, 200), (160, 240), (195, 300)], w=2.4)
    p.line([(405, 255), (455, 250), (465, 300), (410, 330)], w=2.6)
    p.line([(405, 270), (440, 268), (446, 296), (410, 312)], w=1.6)
    for i in range(3):
        p.line([(140 + i * 12, 190), (130 + i * 12, 160), (142 + i * 12, 130), (132 + i * 12, 100)],
               w=1, double=False, op=0.6)


def p_key(p):
    frame(p)
    p.ell(180, 225, 60, 60, w=2.8)
    p.ell(180, 225, 30, 30, w=2)
    p.hatch(p.ell_pts(180, 225, 60, 60), 45, 6, 0.8)
    p.fill(p.ell_pts(180, 225, 30, 30), PAPER, 1)
    p.line(p.ell_pts(180, 225, 30, 30), w=2)
    p.line([(240, 215), (480, 215), (480, 235), (240, 235)], w=2.4)
    p.line([(420, 235), (420, 275), (440, 275), (440, 235)], w=2.2)
    p.line([(455, 235), (455, 262), (472, 262), (472, 235)], w=2.2)
    p.line([(140, 150), (160, 110), (200, 95)], w=1.2, amp=2, double=False)
    p.ell(200, 92, 8, 5, w=1.4)


def p_lantern(p):
    frame(p)
    p.ground(390, 60, 540)
    for a in range(0, 360, 20):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        p.line([(300 + c * 120, 250 + s * 120), (300 + c * 160, 250 + s * 160)], w=0.9, double=False, op=0.55)
    p.ell(300, 120, 22, 22, 180, 360, w=2.4)
    top = [(240, 150), (360, 150), (340, 125), (260, 125)]
    p.fill(top, INK, 0.85)
    p.poly(top, w=2.2)
    glass = [(250, 150), (350, 150), (350, 340), (250, 340)]
    p.fill(glass, PAPER, 1)
    p.poly(glass, w=2.6)
    for x in (275, 325):
        p.line([(x, 150), (x, 340)], w=1.4)
    base = [(238, 340), (362, 340), (352, 370), (248, 370)]
    p.fill(base, INK, 0.85)
    p.poly(base, w=2.2)
    flame = [(300, 300), (285, 270), (300, 215), (315, 270)]
    p.fill(flame, WASH, 1)
    p.poly(flame, w=1.8)
    teeth = 8
    gear = []
    for i in range(teeth * 2):
        a = math.radians(i * 180 / teeth)
        r = 18 if i % 2 == 0 else 13
        gear.append((300 + math.cos(a) * r, 315 + math.sin(a) * r))
    p.poly(gear, w=1.4)
    p.ell(300, 315, 5, 5, w=1.2)


def p_sandbox(p):
    frame(p)
    p.ground(380, 40, 560)
    box = [(110, 300), (430, 300), (470, 360), (70, 360)]
    sand = [(118, 306), (424, 306), (458, 354), (82, 354)]
    p.fill(box, WASH, 0.9)
    p.poly(box, w=2.6)
    p.stipple(sand, 260)
    p.poly([(70, 360), (470, 360), (470, 378), (70, 378)], w=2.2)
    p.hatch([(70, 360), (470, 360), (470, 378), (70, 378)], 90, 6, 0.9)
    for x in (190, 230):
        tw = [(x, 250), (x + 30, 250), (x + 30, 315), (x, 315)]
        p.fill(tw, PAPER, 1)
        p.poly(tw, w=2)
        p.stipple(tw, 40)
        for k in range(3):
            p.poly([(x + k * 10, 250), (x + k * 10 + 6, 250), (x + k * 10 + 6, 242), (x + k * 10, 242)], w=1.2)
    keep = [(220, 270), (290, 270), (290, 318), (220, 318)]
    p.fill(keep, PAPER, 1)
    p.poly(keep, w=2.2)
    p.stipple(keep, 50)
    p.line([(255, 318), (255, 298), (262, 292), (269, 298), (269, 318)], w=1.6)
    p.line([(255, 270), (255, 238)], w=1.4)
    p.poly([(255, 238), (275, 244), (255, 250)], w=1.4)
    p.line([(360, 330), (395, 255)], w=2.2)
    sp = [(352, 330), (372, 330), (366, 352), (350, 348)]
    p.fill(sp, INK, 0.8)
    p.poly(sp, w=1.6)
    for x in range(480, 560, 16):
        p.line([(x, 380), (x, 330)], w=1.8)
    p.line([(474, 340), (560, 340)], w=1.4)
    p.line([(474, 365), (560, 365)], w=1.4)
    p.poly([(500, 380), (520, 380), (520, 330), (500, 330)], w=2.4)
    p.ell(516, 352, 3, 3, w=1.4)
    p.cloud(150, 100, 0.8)


def p_snail(p):
    frame(p)
    hill = [(40, 400), (120, 330), (260, 230), (380, 150), (430, 130), (470, 150), (560, 220), (560, 400)]
    p.line(hill[:-1], w=2.2)
    p.hatch(hill, 25, 9, 0.7)
    p.line([(430, 130), (470, 150), (560, 220)], w=1.6)
    p.line([(470, 86), (560, 86)], w=1.2)
    for k in range(4):
        p.line([(480 + k * 18, 96 + k * 6), (500 + k * 18, 96 + k * 6)], w=0.9, double=False, op=0.7)
    trail = [(60, 392), (130, 334), (200, 282), (262, 236), (320, 196)]
    p.line(trail, w=7, col=WASH, op=1, double=False)
    p.line(trail, w=0.8, amp=0.8, double=False, op=0.6)
    cx, cy = 352, 168
    body = [(cx - 40, cy + 14), (cx + 34, cy + 14), (cx + 44, cy), (cx + 36, cy - 12), (cx - 30, cy + 2)]
    p.fill(body, PAPER, 1)
    p.poly(body, w=2)
    spiral = []
    for i in range(80):
        a = i * 0.22
        r = 28 - i * 0.33
        spiral.append((cx - 6 + math.cos(a) * r, cy - 14 + math.sin(a) * r))
    shell = p.ell_pts(cx - 6, cy - 14, 28, 28)
    p.fill(shell, WASH, 1)
    p.line(shell, w=2.4)
    p.line(spiral, w=1.6)
    for dx, tip in [(34, (cx + 40, cy - 46)), (40, (cx + 68, cy - 38))]:
        p.line([(cx + dx, cy - 8), tip], w=1.8)
        eye = p.ell_pts(tip[0], tip[1], 13, 13)
        p.fill(eye, PAPER, 1)
        p.line(eye, w=2)
        p.fill(p.ell_pts(tip[0] + 2, tip[1] + 2, 6, 6), INK, 1)
        p.fill(p.ell_pts(tip[0] + 4, tip[1] - 1, 1.8, 1.8), PAPER, 1)
    p.ell(cx + 38, cy + 2, 5, 3, 0, 180, w=1.4)


def p_park(p):
    frame(p)
    p.ground(380, 40, 560)
    p.line([(300, 60), (300, 400)], w=1.0, amp=2.0, double=False, op=0.5)
    cage = [(80, 230), (220, 230), (220, 370), (80, 370)]
    p.fill(cage, WASH, 0.35)
    p.poly(cage, w=2.4)
    for x in range(94, 220, 14):
        p.line([(x, 230), (x, 370)], w=1.4)
    p.line([(80, 230), (150, 205), (220, 230)], w=2)
    for bx in (110, 180):
        p.poly([(bx - 8, 330), (bx + 8, 330), (bx + 8, 368), (bx - 8, 368)], w=1.4)
    p.hatch([(172, 345), (188, 345), (188, 368), (172, 368)], 90, 3, 0.9)
    p.ell(140, 360, 14, 8, w=1.8)
    p.ell(127, 354, 5, 5, w=1.4)
    p.line([(154, 360), (168, 366)], w=1.2)
    hill = [(320, 380), (380, 320), (460, 300), (540, 330), (560, 380)]
    p.line(hill, w=1.8)
    p.hatch(hill + [(560, 380), (320, 380)], 30, 10, 0.6)
    p.ell(400, 362, 22, 18, 180, 360, w=2.2)
    p.fill(p.ell_pts(400, 362, 12, 10, 180, 360), INK, 0.85)
    p.ell(500, 250, 34, 34, w=2.2)
    for a in range(0, 360, 45):
        c, s_ = math.cos(math.radians(a)), math.sin(math.radians(a))
        p.line([(500, 250), (500 + c * 34, 250 + s_ * 34)], w=1.1)
    p.line([(500, 250), (500, 300)], w=2)
    p.ell(450, 372, 9, 9, w=1.6)
    p.hatch(p.ell_pts(450, 372, 9, 9), 45, 3, 0.8)
    for (mx, my, flip) in [(350, 364, 1), (520, 368, -1), (470, 316, 1)]:
        p.ell(mx, my, 12, 7, w=1.6)
        p.ell(mx + flip * 11, my - 5, 4, 4, w=1.2)
        p.line([(mx - flip * 12, my), (mx - flip * 24, my - 8)], w=1.0)
    p.ell(400, 140, 28, 28, w=1.6)
    for a in range(0, 360, 30):
        c, s_ = math.cos(math.radians(a)), math.sin(math.radians(a))
        p.line([(400 + c * 36, 140 + s_ * 36), (400 + c * 50, 140 + s_ * 50)], w=1.2)


PLATES = [
    ("plate01-the-pip", "A pip in the soil, sprouting", p_seed),
    ("plate02-the-music-horn", "An old horn record player with notes floating out", p_horn),
    ("plate03-the-kite", "A kite flying on a long, loose string", p_kite),
    ("plate04-the-wobbly-tower", "A tower of blocks with a wobbling bottom block", p_blocks),
    ("plate05-two-ladders", "Two ladders leaning on each other, reaching a cloud", p_ladders),
    ("plate06-the-compass", "A compass on an old map", p_compass),
    ("plate07-flower-in-the-crack", "A flower growing through a crack in the pavement", p_flower),
    ("plate08-the-gift", "A gift box with its lid lifting and ribbon loose", p_gift),
    ("plate09-the-armchair", "An armchair beside a table with a teacup and a glass of juice", p_armchair),
    ("plate10-the-alarm-clock", "An alarm clock before a sunrise over hills", p_clock),
    ("plate11-the-button-jar", "A jar full of buttons", p_jar),
    ("plate12-the-window", "A window with rain on one side and sun on the other", p_window),
    ("plate13-the-paper-boat", "A paper boat on a puddle", p_boat),
    ("plate14-the-teapot", "A teapot with steam curling up", p_teapot),
    ("plate15-the-old-key", "An old key", p_key),
    ("plate16-the-lantern", "A glowing lantern with a little gear inside", p_lantern),
    ("plate17-the-sandbox", "A sandcastle in a sandbox, with a little gate in the fence beside it", p_sandbox),
    ("plate18-moss-the-snail", "A small snail with big eyes near the top of a hill, a silver trail behind, the sea far off", p_snail),
    ("plate19-the-park", "A small bare cage on one side; on the other, an open garden with tunnels, a ball and a wheel", p_park),
]


def main(out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    from more_plates import NEW
    from more_plates2 import NEW2
    from more_plates3 import NEW3
    from more_plates4 import NEW4
    from more_plates5 import NEW5
    allp = PLATES + NEW + NEW2 + NEW3 + NEW4 + NEW5
    for i, (slug, title, fn) in enumerate(allp, 1):
        p = Pen(20261219 + i)
        fn(p)
        (out / f"{slug}.svg").write_text(p.svg(title), encoding="utf-8")
    print(len(allp), "plates")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "plates")
