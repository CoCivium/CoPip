"""CoPip plates, edition 1.15 (plates 55-59): Part Five, "Getting ready", and Forkways.

Same pen as make_plates.py: sepia ink on cream, jittered double strokes,
wash fills. Generic round-headed figures only (no known characters).
Drawn by computer code, not by hand.

Usage: python more_plates5.py OUTDIR   (writes the five SVGs; PNG twins are made with rsvg-convert)
"""
import math, sys
from pathlib import Path
from make_plates import Pen, INK, PAPER, WASH, frame
from more_plates3 import kid, label


def p_kid_shows(p):
    # H39: a child holding up a drawing of a tree; two grown-ups look on
    frame(p); p.ground(390, 40, 560)
    kid(p, 300, 390, 1.0, arm=(10, -70))
    # the drawing, held up high in the raised hand
    pg = [(312, 168), (412, 160), (418, 236), (318, 244)]; p.fill(pg, PAPER, 1); p.poly(pg + [pg[0]], w=2.2)
    p.line([(365, 232), (365, 205)], w=1.8)
    p.ell(365, 192, 22, 17, w=1.8)
    p.ell(350, 188, 9, 7, w=1, double=False); p.ell(378, 186, 8, 6, w=1, double=False)
    kid(p, 150, 390, 1.35)   # a grown-up, looking on
    kid(p, 470, 390, 1.35)   # another grown-up


def p_covered_camera(p):
    # H40: a laptop with a small paper note over its camera, a closed curtain beside it
    frame(p)
    tbl = [(40, 340), (560, 340), (560, 400), (40, 400)]; p.fill(tbl, WASH, .5); p.line([(40, 340), (560, 340)], w=2)
    scr = [(150, 320), (150, 130), (400, 130), (400, 320)]; p.fill(scr, PAPER, 1); p.poly(scr + [scr[0]], w=2.6)
    inner = [(166, 304), (166, 152), (384, 152), (384, 304)]; p.fill(inner, WASH, .35); p.poly(inner + [inner[0]], w=1.2, double=False)
    base = [(120, 340), (150, 320), (400, 320), (430, 340)]; p.fill(base, WASH, .8); p.poly(base + [base[0]], w=2.2)
    # the camera dot, and a small paper note stuck over it
    note = [(262, 134), (290, 132), (291, 148), (263, 150)]; p.fill(note, PAPER, 1); p.poly(note + [note[0]], w=1.6)
    # a curtain, drawn, to the right
    p.line([(450, 60), (560, 60)], w=2.2)
    for k in range(5):
        x = 456 + k * 20
        p.line([(x + 4 * math.sin(j / 3.0), 64 + j * 12) for j in range(22)], w=1.3, double=False, op=.8)


def p_umbrella(p):
    # H41: a child under an umbrella while a flood of little papers rains down
    frame(p); p.ground(395, 40, 560)
    kid(p, 300, 395, 1.0, arm=(16, -62))
    # umbrella canopy, and its handle held in the raised hand (hand at x=333, y=241), clear of the head
    can = p.ell_pts(333, 200, 110, 60, 180, 360); p.fill(can + [(443, 200), (223, 200)], WASH, 1); p.line(can, w=2.6)
    for x in (223, 278, 333, 388):
        p.ell(x + 27.5, 200, 27.5, 10, 0, 180, w=1.4, double=False)
    p.line([(333, 200), (333, 246)], w=2)
    # many small papers falling, none landing under the umbrella
    for _ in range(46):
        x = p.r.uniform(50, 550); y = p.r.uniform(40, 380)
        if 205 < x < 460 and y > 130: continue
        a = math.radians(p.r.uniform(-35, 35)); c, s = math.cos(a), math.sin(a)
        pts = [(x + dx * c - dy * s, y + dx * s + dy * c) for dx, dy in ((-9, -6), (9, -6), (9, 6), (-9, 6))]
        p.fill(pts, PAPER, 1); p.poly(pts + [pts[0]], w=1.1, double=False)


def p_friend_and_tablet(p):
    # H42: two children playing catch; a tablet resting on a bench nearby, its screen quiet
    frame(p); p.ground(390, 40, 560)
    kid(p, 150, 390, 1.0, arm=(30, -40))
    kid(p, 440, 390, 1.0, arm=(-30, -40))
    # the ball in the air between them, with a dotted arc
    for k in range(9):
        t = k / 8.0; x = 190 + 210 * t; y = 230 - 90 * math.sin(math.pi * t)
        p.ell(x, y, 1.6, 1.6, w=1, double=False, op=.6)
    p.ell(300, 140, 13, 13, w=2.2)
    # a bench with a tablet lying on it, screen dark
    p.line([(250, 370), (350, 370)], w=2.4); p.line([(258, 370), (258, 392)], w=2); p.line([(342, 370), (342, 392)], w=2)
    tab = [(270, 366), (330, 366), (334, 356), (274, 356)]; p.fill(tab, WASH, 1); p.poly(tab + [tab[0]], w=1.6)


def p_forked_path(p):
    # Forkways: a path that splits in two, footprints going both ways, a little signpost at the fork
    frame(p)
    p.line([(40, 170), (560, 170)], w=1.4)
    p.cloud(130, 90, .7)
    # main path from the front, splitting at the middle
    p.line([(230, 424), (280, 290)], w=1.6); p.line([(380, 424), (320, 290)], w=1.6)
    p.line([(280, 290), (170, 172)], w=1.4); p.line([(300, 290), (200, 172)], w=1.2)
    p.line([(320, 290), (430, 172)], w=1.4); p.line([(300, 290), (400, 172)], w=1.2)
    for k in range(4):
        y = 405 - k * 30; p.ell(305 + (7 if k % 2 else -7), y, 6, 3.5, w=1, double=False)
    for k in range(3):
        t = (k + 1) / 4.0
        p.ell(290 - 100 * t, 285 - 110 * t, 5 - k, 3 - k * .5, w=1, double=False)
        p.ell(310 + 100 * t, 285 - 110 * t, 5 - k, 3 - k * .5, w=1, double=False)
    # signpost at the fork
    p.line([(300, 300), (300, 220)], w=2.2)
    a = [(300, 226), (250, 226), (240, 236), (250, 246), (300, 246)]; p.fill(a, PAPER, 1); p.poly(a + [a[0]], w=1.6)
    b = [(300, 230), (350, 230), (360, 240), (350, 250), (300, 250)]
    b = [(x, y - 26) for x, y in b]; p.fill(b, PAPER, 1); p.poly(b + [b[0]], w=1.6)
    # grass either side
    for _ in range(90):
        y = p.r.uniform(185, 420); x = p.r.choice([p.r.uniform(45, 200), p.r.uniform(420, 555)])
        h = 6 + 16 * (y - 170) / 250
        p.line([(x, y), (x + p.r.uniform(-3, 3), y - h)], w=.9, double=False, op=.7)


NEW5 = [
 ("plate55-the-drawing-held-up", "A child holding up a drawing of a tree while their two grown-ups look on", p_kid_shows),
 ("plate56-the-covered-camera", "A laptop with a small paper note stuck over its camera, a curtain drawn beside it", p_covered_camera),
 ("plate57-the-umbrella", "A child under an umbrella while a flood of little papers rains down all around", p_umbrella),
 ("plate58-catch-and-the-tablet", "Two children playing catch, a tablet lying quiet on a bench between them", p_friend_and_tablet),
 ("plate59-the-forked-path", "A path that splits in two at a small signpost, with footprints going both ways", p_forked_path),
]

if __name__ == "__main__":
    out = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    for i, (slug, title, fn) in enumerate(NEW5, 55):
        p = Pen(20261219 + i)
        fn(p)
        (out / f"{slug}.svg").write_text(p.svg(title), encoding="utf-8")
    print(len(NEW5), "plates")
