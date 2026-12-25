"""CoPip plates, edition 1.13: friends and finding kids nearby (plates 42-45).

Same pen as make_plates.py: sepia ink on cream, jittered double strokes,
wash fills. Generic round-headed figures only (no known characters).
"""
from make_plates import Pen, INK, PAPER, WASH, frame


def kid(p, cx, base, s=1.0, arm=None, sit=False):
    """A generic child: round head, dot eyes, small smile, simple body and legs.
    base = y of the feet (or of the seat if sit). arm = (dx, dy) for one raised hand."""
    hip = base - (0 if sit else 46 * s)
    sh = base - (0 if sit else 46 * s) - 52 * s
    body = [(cx - 20 * s, hip), (cx - 16 * s, sh), (cx + 16 * s, sh), (cx + 20 * s, hip)]
    p.fill(body, WASH, 1); p.poly(body + [body[0]], w=2.2)
    hy = sh - 24 * s
    h = p.ell_pts(cx, hy, 22 * s, 23 * s); p.fill(h, PAPER, 1); p.line(h, w=2.3)
    p.ell(cx - 8 * s, hy - 2 * s, 2.6 * s, 2.6 * s, w=1.5); p.ell(cx + 8 * s, hy - 2 * s, 2.6 * s, 2.6 * s, w=1.5)
    p.ell(cx, hy + 9 * s, 7 * s, 3.5 * s, 20, 160, w=1.3, double=False)
    if sit:
        p.line([(cx - 10 * s, hip), (cx - 10 * s + 30 * s, hip), (cx + 20 * s, hip + 40 * s)], w=2)
        p.line([(cx + 8 * s, hip), (cx + 34 * s, hip), (cx + 32 * s, hip + 40 * s)], w=2)
    else:
        p.line([(cx - 9 * s, hip), (cx - 12 * s, base)], w=2.2); p.line([(cx + 9 * s, hip), (cx + 12 * s, base)], w=2.2)
    left = arm is not None and arm[0] < 0
    if left:
        p.line([(cx - 17 * s, sh + 6 * s), (cx - 17 * s + arm[0] * s, sh + 6 * s + arm[1] * s)], w=2)
    else:
        p.line([(cx - 17 * s, sh + 6 * s), (cx - 28 * s, sh + 40 * s)], w=2)
    if arm and not left:
        p.line([(cx + 17 * s, sh + 6 * s), (cx + 17 * s + arm[0] * s, sh + 6 * s + arm[1] * s)], w=2)
    else:
        p.line([(cx + 17 * s, sh + 6 * s), (cx + 28 * s, sh + 40 * s)], w=2)
    return hy


def p_can_i_play(p):
    # H30: one child on a park bench with their grown-up, another arriving with a ball, a small "?" between them
    frame(p); p.ground(385, 40, 560)
    # tree
    p.line([(500, 385), (500, 230)], w=3); tr = p.ell_pts(500, 180, 60, 62); p.fill(tr, WASH, .8); p.line(tr, w=2.2)
    p.hatch(tr, 30, 9, .5)
    # bench
    seat = [(110, 300), (330, 300), (330, 314), (110, 314)]; p.fill(seat, WASH, 1); p.poly(seat + [seat[0]], w=2.4)
    back = [(110, 240), (330, 240), (330, 256), (110, 256)]; p.fill(back, WASH, 1); p.poly(back + [back[0]], w=2.2)
    for x in (125, 315):
        p.line([(x, 256), (x, 300)], w=2); p.line([(x, 314), (x, 385)], w=2.4)
    kid(p, 165, 300, 1.3, sit=True)
    kid(p, 280, 300, 1.0, sit=True)  # the child; the larger figure at 165 is their own grown-up, sitting with them
    # arriving child, holding a ball out
    hy = kid(p, 395, 385, 1.0, arm=(40, -10))
    b = p.ell_pts(455, 280, 17, 17); p.fill(b, PAPER, 1); p.line(b, w=2); p.line([(440, 274), (470, 286)], w=1, double=False)
    # small question mark between them
    q = p.ell_pts(345, 175, 16, 16, 200, 450); p.line(q, w=2.2); p.line([(345, 191), (345, 203)], w=2.2); p.ell(345, 215, 2.5, 2.5, w=2)


def p_club_table(p):
    # H31: a library club table with a chess board, books and three children; shelves behind
    frame(p)
    for y in (70, 130, 190):
        p.line([(50, y), (550, y)], w=1.8)
        x = 58
        while x < 540:
            wdt = p.r.uniform(10, 22); hgt = p.r.uniform(36, 52)
            bk = [(x, y), (x, y - hgt), (x + wdt, y - hgt), (x + wdt, y)]
            if p.r.random() < .45: p.fill(bk, WASH, 1)
            p.poly(bk, w=1.1, double=False); x += wdt + p.r.uniform(1, 6)
    for cx in (140, 260, 380):
        kid(p, cx, 352, .95)
    # the club's grown-up, standing at the end of the table: new kids meet with a grown-up in charge
    kid(p, 500, 400, 1.25)
    top = [(70, 300), (440, 300), (458, 330), (52, 330)]; p.fill(top, WASH, 1); p.poly(top + [top[0]], w=2.6)
    p.line([(77, 330), (77, 400)], w=2.4); p.line([(433, 330), (433, 400)], w=2.4)
    cb = [(220, 306), (300, 306), (306, 322), (214, 322)]; p.fill(cb, PAPER, 1); p.poly(cb + [cb[0]], w=1.6)
    for i in range(1, 4):
        p.line([(220 + i * 20 - 1, 306), (214 + i * 23, 322)], w=.8, double=False)
    p.line([(217, 314), (303, 314)], w=.8, double=False)
    for x in (100, 355):
        bk = [(x, 304), (x + 50, 304), (x + 54, 318), (x - 4, 318)]; p.fill(bk, PAPER, 1); p.poly(bk + [bk[0]], w=1.6)
        p.line([(x + 25, 304), (x + 25, 318)], w=1, double=False)


def p_map_plan(p):
    # H31 + CoGame 14: a child and a grown-up making a plan on a map of the neighbourhood
    frame(p); p.ground(395, 40, 560)
    # grown-up (bigger) and child either side of a low table
    kid(p, 120, 395, 1.45, arm=(52, 30))
    kid(p, 480, 395, 1.0, arm=(-48, 22))
    top = [(180, 330), (420, 330), (432, 346), (168, 346)]; p.fill(top, WASH, 1); p.poly(top + [top[0]], w=2.4)
    p.line([(185, 346), (185, 395)], w=2.2); p.line([(415, 346), (415, 395)], w=2.2)
    # the map, seen from above, propped up so it reads on a phone
    m = [(210, 170), (390, 170), (395, 322), (205, 322)]; p.fill(m, PAPER, 1); p.poly(m + [m[0]], w=2.4)
    p.line([(212, 250), (393, 238)], w=1.2, double=False, op=.7)
    p.line([(300, 172), (296, 320)], w=1.2, double=False, op=.7)
    # home, tree, a small building, dotted path between them
    hs = [(228, 300), (228, 280), (240, 268), (252, 280), (252, 300)]; p.poly(hs + [hs[0]], w=1.6)
    t = p.ell_pts(360, 205, 14, 14); p.fill(t, WASH, 1); p.line(t, w=1.4); p.line([(360, 219), (360, 230)], w=1.4)
    bl = [(320, 290), (370, 290), (370, 265), (345, 254), (320, 265)]; p.fill(bl, WASH, 1); p.poly(bl + [bl[0]], w=1.6)
    for i in range(10):
        x = 255 + i * 8; y = 290 - i * 0.5
        p.line([(x, y), (x + 3.5, y)], w=1.4, double=False)
    p.ell(345, 240, 5, 5, w=1.6)
    p.line([(345, 245), (345, 254)], w=1.4, double=False)


def p_leave_and_tell(p):
    # safety rule: if anything feels wrong, leave and tell. The child and their own grown-up,
    # holding hands, walk away from the park together in daylight, towards home.
    import math
    frame(p); p.ground(385, 40, 560)
    # the park behind them on the left: a low rounded fence, an open gate and a tree
    for x in range(50, 190, 22):
        p.line([(x, 385), (x, 322)], w=1.5); p.ell(x, 320, 4, 4, w=1.1, double=False)
    p.line([(46, 338), (190, 338)], w=1.3); p.line([(46, 366), (190, 366)], w=1.3)
    p.line([(192, 385), (192, 318)], w=2.2)
    g = [(194, 385), (194, 326), (232, 340), (232, 392)]; p.poly(g, w=1.6)
    p.line([(120, 322), (120, 250)], w=2.6); tr = p.ell_pts(120, 205, 52, 50); p.fill(tr, WASH, .8); p.line(tr, w=2.1)
    p.hatch(tr, 30, 9, .5)
    # home on the right, where they are going
    hs = [(480, 385), (480, 300), (515, 262), (550, 300), (550, 385)]; p.fill(hs, WASH, .7); p.poly(hs, w=2.2)
    dr = [(506, 385), (506, 345), (524, 345), (524, 385)]; p.fill(dr, PAPER, 1); p.poly(dr, w=1.6)
    # child (left) and grown-up (right), side by side, hands joined low between them
    ck, gu, hand = 320, 405, (356, 330)
    kid(p, ck, 385, 1.0, arm=(hand[0] - (ck + 17), hand[1] - (385 - 98 + 6)))
    gs = 1.4
    kid(p, gu, 385, gs, arm=((hand[0] - (gu - 17 * gs)) / gs, (hand[1] - (385 - 98 * gs + 6 * gs)) / gs))
    hh = p.ell_pts(hand[0], hand[1], 8, 7); p.fill(hh, PAPER, 1); p.line(hh, w=2)
    # a small sun: daylight, calm
    for a in range(0, 360, 45):
        r0, r1 = 26, 38
        p.line([(300 + r0 * math.cos(math.radians(a)), 95 + r0 * math.sin(math.radians(a))),
                (300 + r1 * math.cos(math.radians(a)), 95 + r1 * math.sin(math.radians(a)))], w=1.2, double=False)
    s = p.ell_pts(300, 95, 20, 20); p.line(s, w=1.8)


def label(p, x, y, txt, size=26):
    p.out.append(f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="middle" font-family="Georgia, \'Times New Roman\', serif" '
                 f'font-size="{size}" fill="{INK}">{txt}</text>')


def node(p, x, y, r, lines, fill=PAPER, size=24):
    c = p.ell_pts(x, y, r, r * 0.86); p.fill(c, fill, 1); p.line(c, w=2.6)
    n = len(lines)
    for i, t in enumerate(lines):
        label(p, x, y + 8 + (i - (n - 1) / 2) * (size + 2), t, size)


def arrow(p, a, b, ra, rb, both=False):
    import math
    (x0, y0), (x1, y1) = a, b
    d = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / d, (y1 - y0) / d
    s = (x0 + ux * (ra + 8), y0 + uy * (ra + 8)); e = (x1 - ux * (rb + 8), y1 - uy * (rb + 8))
    p.line([s, e], w=2.2)
    def head(pt, ux, uy):
        px, py = -uy, ux
        p.line([(pt[0] - ux * 16 + px * 9, pt[1] - uy * 16 + py * 9), pt, (pt[0] - ux * 16 - px * 9, pt[1] - uy * 16 - py * 9)], w=2.2)
    head(e, ux, uy)
    if both: head(s, -ux, -uy)


def p_relagram_path(p):
    # Pip's map 1: me -> say hi -> ask one back -> play together -> friend
    frame(p)
    pts = [((100, 125), 66, ["me"], WASH), ((300, 125), 72, ["say", "hi"], PAPER), ((500, 125), 76, ["ask one", "back"], PAPER),
           ((420, 320), 78, ["play", "together"], PAPER), ((170, 320), 78, ["friend!"], WASH)]
    for i in range(len(pts) - 1):
        arrow(p, pts[i][0], pts[i + 1][0], pts[i][1], pts[i + 1][1])
    for (xy, r, t, f) in pts:
        node(p, xy[0], xy[1], r, t, f, 29 if len(t) > 1 else 33)


def p_relagram_circle(p):
    # Pip's map 2: me in the middle, linked both ways to family, neighbours, club friends, trusted grown-ups
    frame(p)
    c = (300, 225)
    around = [((128, 110), ["family"]), ((472, 110), ["neighbours"]), ((128, 340), ["club", "friends"]), ((472, 340), ["trusted", "grown-ups"])]
    for xy, t in around:
        arrow(p, c, xy, 64, 86, both=True)
    node(p, c[0], c[1], 64, ["me"], WASH, 36)
    for xy, t in around:
        node(p, xy[0], xy[1], 86, t, PAPER, 27)


NEW3 = [
 ("plate42-can-i-play", "A child on a park bench beside their grown-up, and another child arriving with a ball, a question mark between them", p_can_i_play),
 ("plate43-the-club-table", "Three children at a library club table with a chess board and books, the club's grown-up standing nearby, shelves behind", p_club_table),
 ("plate44-the-map-plan", "A child and a grown-up making a plan together on a map of the neighbourhood", p_map_plan),
 ("plate45-leave-and-tell", "A child and their own grown-up holding hands, walking home together from the park in daylight", p_leave_and_tell),
 ("plate46-pips-map-making-a-friend", "Pip's map: me, then say hi, then ask one back, then play together, then friend", p_relagram_path),
 ("plate47-pips-map-my-people", "Pip's map: me in the middle, joined both ways to family, neighbours, club friends and trusted grown-ups", p_relagram_circle),
]
