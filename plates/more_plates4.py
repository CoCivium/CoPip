"""CoPip plates, edition 1.14 (plates 48-54): the seven new hypotheses.

Same pen as make_plates.py: sepia ink on cream, jittered double strokes,
wash fills. Generic round-headed figures only (no known characters).
Drawn by code, not by hand.
"""
import math
from make_plates import Pen, INK, PAPER, WASH, frame
from more_plates3 import kid, label


def p_postcard(p):
    # H32: a postcard flying off over the rooftops, motion lines behind it
    frame(p)
    xs = 40
    for w_, h_ in ((80, 90), (70, 120), (95, 80), (60, 110), (90, 95), (75, 130), (70, 85)):
        top = 400 - h_
        roof = [(xs, 400), (xs, top), (xs + w_ / 2, top - 30), (xs + w_, top), (xs + w_, 400)]
        p.fill(roof, WASH, .6); p.poly(roof, w=1.8)
        win = [(xs + w_ / 2 - 9, top + 22), (xs + w_ / 2 + 9, top + 22), (xs + w_ / 2 + 9, top + 42), (xs + w_ / 2 - 9, top + 42)]
        p.fill(win, PAPER, 1); p.poly(win + [win[0]], w=1.1, double=False)
        xs += w_ + 2
        if xs > 520: break
    p.line([(40, 400), (560, 400)], w=1.8)
    # the postcard, tilted, high in the sky
    c, s = math.cos(math.radians(-14)), math.sin(math.radians(-14))
    def rot(x, y, cx=360, cy=150): return (cx + x * c - y * s, cy + x * s + y * c)
    card = [rot(-80, -50), rot(80, -50), rot(80, 50), rot(-80, 50)]
    p.fill(card, PAPER, 1); p.poly(card + [card[0]], w=2.6)
    p.line([rot(5, -40), rot(5, 40)], w=1.2, double=False)
    st = [rot(48, -40), rot(70, -40), rot(70, -16), rot(48, -16)]; p.fill(st, WASH, 1); p.poly(st + [st[0]], w=1.2, double=False)
    for k in range(3):
        p.line([rot(14, -2 + k * 14), rot(70, -2 + k * 14)], w=1, double=False, op=.8)
    for k in range(4):
        p.line([rot(-70, -30 + k * 14), rot(-8, -30 + k * 14)], w=.9, double=False, op=.6)
    # motion lines trailing back towards the houses
    for k in range(4):
        y0 = 175 + k * 18
        p.line([(250 - k * 10, y0), (170 - k * 25, y0 + 30 + k * 6)], w=1.2, double=False, op=.7)
    p.cloud(130, 90, .8)


def p_standing_with(p):
    # H34: one child on their own; another crossing to stand beside them; a grown-up coming from the side
    frame(p); p.ground(390, 40, 560)
    # a wall behind, with a few bricks
    p.line([(40, 250), (560, 250)], w=1.6)
    for row, y in enumerate((250, 222, 194)):
        off = 0 if row % 2 else 30
        for x in range(40 + off, 560, 60):
            p.line([(x, y), (x, y - 28)], w=.9, double=False, op=.6)
        p.line([(40, y - 28), (560, y - 28)], w=.9, double=False, op=.6)
    kid(p, 250, 390, 1.0)                  # the child on their own
    kid(p, 315, 390, 1.0)                  # the child who has come to stand with them
    for k in range(5):                     # footsteps across the ground, from the right
        x = 380 + k * 32
        p.ell(x, 405 + (k % 2) * 8, 6, 3.5, w=1, double=False)
    kid(p, 505, 390, 1.35)                 # a grown-up in charge, coming over


def p_pretend_phone(p):
    # H33 + CoGame 17: an old toy telephone beside a card with a small house drawn on it
    frame(p)
    tbl = [(40, 330), (560, 330), (560, 400), (40, 400)]; p.fill(tbl, WASH, .5); p.line([(40, 330), (560, 330)], w=2)
    p.hatch(tbl, 20, 12, .5)
    # toy phone body
    body = [(110, 330), (130, 250), (290, 250), (310, 330)]; p.fill(body, PAPER, 1); p.poly(body + [body[0]], w=2.6)
    dial = p.ell_pts(210, 292, 30, 22); p.fill(dial, WASH, 1); p.line(dial, w=2)
    for a in range(0, 360, 36):
        p.ell(210 + 20 * math.cos(math.radians(a)), 292 + 14 * math.sin(math.radians(a)), 3, 2.4, w=1, double=False)
    # handset resting on top
    hs = [(120, 236), (300, 236), (300, 214), (275, 214), (262, 228), (158, 228), (145, 214), (120, 214)]
    p.fill(hs, WASH, 1); p.poly(hs + [hs[0]], w=2.4)
    # curly cord
    pts = [(110 - 8 * math.sin(i / 2.0), 300 + i * 1.2) for i in range(0, 30)]
    p.line(pts, w=1.4, double=False)
    # wheels (it's a toy)
    for x in (140, 280):
        p.ell(x, 338, 11, 11, w=1.8)
    # the address card: a little house, and wavy lines for the words a child learns by heart
    card = [(360, 210), (530, 200), (536, 320), (366, 328)]; p.fill(card, PAPER, 1); p.poly(card + [card[0]], w=2.2)
    hs2 = [(385, 270), (385, 240), (405, 222), (425, 240), (425, 270)]; p.poly(hs2, w=1.6); p.line([(385, 270), (425, 270)], w=1.6)
    for k in range(3):
        y = 236 + k * 22
        p.line([(440 + j * 6, y + 3 * math.sin(j)) for j in range(13)], w=1.1, double=False)


def p_moving_box(p):
    # H38: a cardboard moving box, flaps open, a small potted plant sitting on top
    frame(p); p.ground(380, 40, 560)
    front = [(170, 380), (170, 250), (390, 250), (390, 380)]; p.fill(front, WASH, .9); p.poly(front + [front[0]], w=2.6)
    side = [(390, 380), (390, 250), (450, 220), (450, 345)]; p.fill(side, WASH, .6); p.poly(side, w=2.4)
    p.hatch(side, 70, 8, .6)
    # open flaps
    p.poly([(170, 250), (140, 205), (360, 205), (390, 250)], w=2)
    p.poly([(390, 250), (450, 220), (470, 180), (410, 205)], w=1.8)
    # tape and an arrow-up mark on the front
    p.line([(280, 250), (280, 300)], w=3, op=.6)
    p.line([(230, 345), (230, 310)], w=1.6); p.line([(220, 320), (230, 308), (240, 320)], w=1.6)
    # the pot and plant on top
    pot = [(250, 205), (310, 205), (302, 160), (258, 160)]; p.fill(pot, PAPER, 1); p.poly(pot + [pot[0]], w=2.2)
    p.line([(280, 160), (280, 95)], w=2)
    for side_, y in ((-1, 130), (1, 115), (-1, 100), (1, 88)):
        lf = p.ell_pts(280 + side_ * 20, y, 20, 8, rot=-25 * side_); p.fill(lf, WASH, 1); p.line(lf, w=1.6)


def p_wait_jar(p):
    # H37: a glass jar with a few coins and a paper note tied on, beside a calendar page
    frame(p); p.ground(380, 40, 560)
    jar = [(150, 380), (140, 200), (160, 175), (300, 175), (320, 200), (310, 380)]
    p.fill(jar, PAPER, .6); p.poly(jar + [jar[0]], w=2.6)
    lid = [(158, 175), (158, 155), (302, 155), (302, 175)]; p.fill(lid, WASH, 1); p.poly(lid + [lid[0]], w=2.2)
    for k, (x, y) in enumerate(((190, 370), (230, 366), (270, 370), (210, 352), (250, 350))):
        p.ell(x, y, 18, 6, w=1.6)
    p.line([(165, 230), (175, 300)], w=1, double=False, op=.5)  # glass shine
    # paper tag on a string
    p.line([(300, 180), (345, 215)], w=1.2, double=False)
    tag = [(340, 210), (400, 200), (408, 240), (348, 250)]; p.fill(tag, PAPER, 1); p.poly(tag + [tag[0]], w=1.8)
    label(p, 374, 233, "?", 28)
    # calendar page with one day ringed
    cal = [(420, 260), (540, 260), (540, 375), (420, 375)]; p.fill(cal, PAPER, 1); p.poly(cal + [cal[0]], w=2.2)
    p.line([(420, 284), (540, 284)], w=1.6)
    for r in range(3):
        for c in range(4):
            p.ell(437 + c * 29, 305 + r * 24, 3, 3, w=1, double=False)
    p.ell(466, 305, 13, 11, w=1.8)


def p_path_grass(p):
    # H36: a path worn through long grass, clear near the front, fainter further on
    frame(p)
    p.line([(40, 170), (560, 170)], w=1.4)  # horizon
    p.cloud(440, 90, .7)
    # path edges narrowing to the horizon
    p.line([(200, 424), (290, 172)], w=1.6); p.line([(420, 424), (310, 172)], w=1.6)
    # grass tufts either side, denser and taller near the front; a few on the far path (not yet walked)
    for _ in range(200):
        y = p.r.uniform(180, 420)
        t = (y - 170) / 250
        x = p.r.choice([p.r.uniform(40, 290 - 90 * t - 6), p.r.uniform(310 + 110 * t + 6, 560)])
        h = 6 + 22 * t
        p.line([(x, y), (x + p.r.uniform(-4, 4), y - h)], w=.9, double=False, op=.75)
    for _ in range(14):
        y = p.r.uniform(176, 230)
        t = (y - 170) / 250
        x = p.r.uniform(292 - 90 * t, 308 + 110 * t)
        p.line([(x, y), (x, y - 6)], w=.8, double=False, op=.6)
    # footprints on the clear part
    for k in range(5):
        y = 405 - k * 38; x = 300 + (8 if k % 2 else -8)
        p.ell(x, y, 6 - k * .6, 3.5 - k * .3, w=1, double=False)


def p_raised_hand(p):
    # H35: a child at a desk with one hand raised high
    frame(p); p.ground(400, 40, 560)
    desk = [(170, 300), (430, 300), (442, 318), (158, 318)]; p.fill(desk, WASH, 1); p.poly(desk + [desk[0]], w=2.4)
    p.line([(175, 318), (175, 400)], w=2.2); p.line([(425, 318), (425, 400)], w=2.2)
    bk = [(330, 296), (400, 290), (404, 300), (334, 304)]; p.fill(bk, PAPER, 1); p.poly(bk + [bk[0]], w=1.6)
    pen = [(220, 298), (270, 288)]; p.line(pen, w=2)
    kid(p, 300, 300, 1.1, arm=(14, -100), sit=True)
    # a small question mark by the hand
    q = p.ell_pts(370, 120, 14, 14, 200, 450); p.line(q, w=2); p.line([(370, 134), (370, 144)], w=2); p.ell(370, 155, 2.4, 2.4, w=1.8)


NEW4 = [
 ("plate48-the-postcard", "A postcard flying away over the rooftops, with little motion lines behind it", p_postcard),
 ("plate49-standing-with", "Two children standing side by side by a wall, one who was on their own and one who came over, with a grown-up coming to help", p_standing_with),
 ("plate50-the-pretend-phone", "A toy telephone beside a card with a little house drawn on it", p_pretend_phone),
 ("plate51-the-moving-box", "A cardboard moving box with its flaps open and a small potted plant sitting on top", p_moving_box),
 ("plate52-the-wait-a-day-jar", "A glass jar with a few coins in it and a paper note tied on, beside a calendar page", p_wait_jar),
 ("plate53-the-path-in-the-grass", "A path worn through long grass, clearer near the front", p_path_grass),
 ("plate54-the-raised-hand", "A child at a desk with one hand raised high", p_raised_hand),
]
