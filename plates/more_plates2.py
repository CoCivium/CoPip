import math
from make_plates import Pen, INK, PAPER, WASH, frame

def p_magnifier(p):
    # H9 real or not: a magnifying glass over two leaves, one real, one paper
    frame(p); p.ground(380, 60, 540)
    l1 = [(150,330),(190,250),(240,300),(200,350)]; p.fill(l1, WASH, 1); p.poly(l1, w=2); p.line([(150,330),(240,300)], w=1, double=False)
    l2 = [(360,340),(400,260),(450,310),(410,360)]; p.fill(l2, PAPER, 1); p.poly(l2, w=2)
    p.line([(380,300),(430,330)], w=1, double=False, op=.6)
    g = p.ell_pts(410,180,70,70); p.fill(g, PAPER, .5); p.line(g, w=3)
    p.line([(460,230),(540,310)], w=7)
    for y in (160,180,200): p.line([(370,y),(395,y-6)], w=1, double=False, op=.5)

def p_two_desks(p):
    # H12 school is where you learn people: two kids at desks side by side, a note passing between
    frame(p); p.ground(390, 40, 560)
    for x in (110,330):
        cx = x+80
        sh = p.ell_pts(cx,282,46,30,180,360); p.fill(sh, PAPER, 1); p.line(sh, w=2.2)
        h = p.ell_pts(cx,225,30,32); p.fill(h, PAPER, 1); p.line(h, w=2.4)
        p.ell(cx-10,222,3,3,w=1.6); p.ell(cx+10,222,3,3,w=1.6)
        p.ell(cx,238,8,4,20,160,w=1.4,double=False)
        top = [(x,280),(x+160,280),(x+170,300),(x-10,300)]
        p.fill(top, WASH, 1); p.poly(top, w=2.4)
        p.line([(x+5,300),(x+5,390)], w=2.2); p.line([(x+155,300),(x+155,390)], w=2.2)
    n = [(296,262),(322,254),(330,272),(304,280)]; p.fill(n, PAPER, 1); p.poly(n, w=1.6)
    p.line([(300,268),(322,261)], w=.8, double=False)
    p.line([(245,255),(275,236),(305,248)], w=1, double=False, op=.6, amp=2)

def p_bridge_hands(p):
    # H21 friendships across a line: two mitten hands about to clasp across a dividing line
    frame(p)
    p.line([(300,50),(300,400)], w=1.6, amp=3)
    p.hatch([(40,330),(560,330),(560,400),(40,400)], 0, 7, .6)
    for d,col in ((-1,WASH),(1,PAPER)):
        cx = 300 + d*70
        palm = p.ell_pts(cx,230,52,36); p.fill(palm, col, 1); p.line(palm, w=2.4)
        th = p.ell_pts(cx-d*10,192,14,22,0,360,rot=d*25); p.fill(th, col, 1); p.line(th, w=2)
        sl = [(cx+d*40,215),(300+d*260,205),(300+d*260,255),(cx+d*40,250)]; p.fill(sl, col, 1); p.poly(sl, w=2.4)
        for y in (222,234,246): p.line([(cx-d*30,y),(cx-d*48,y)], w=1.2, double=False, op=.7)
    for i in range(3):
        p.ell(300,140-i*18,18+i*14,8,200,340,w=1.1, double=False, op=.7)

def p_round_table(p):
    # H23 good people disagree: one round table, two different dinners, two chairs
    frame(p); p.ground(390, 40, 560)
    for x,d in ((95,1),(505,-1)):
        p.line([(x,190),(x,385)], w=2.4)
        seat = [(x,300),(x+d*55,300),(x+d*55,312),(x,312)]; p.fill(seat, WASH, 1); p.poly(seat, w=2)
        p.line([(x+d*50,312),(x+d*50,385)], w=2.2)
        p.line([(x,215),(x+d*8,215)], w=1.6, double=False)
    t = p.ell_pts(300,250,170,40); p.fill(t, WASH, 1); p.line(t, w=2.6)
    p.line([(300,290),(300,380)], w=3); p.line([(250,385),(350,385)], w=2.4)
    a = p.ell_pts(220,245,40,12); p.fill(a, PAPER, 1); p.line(a, w=1.8)
    for x in (205,220,235): p.line([(x,240),(x+4,236)], w=1.4, double=False)
    b = p.ell_pts(380,245,40,12); p.fill(b, PAPER, 1); p.line(b, w=1.8)
    p.ell(380,243,14,5,w=1.2, double=False)

def p_sprout_and_bot(p):
    # H25 are synths alive: a small robot kneeling by a sprout, a question mark above
    frame(p); p.ground(380, 60, 540)
    p.line([(200,380),(200,300)], w=2); l = [(200,320),(170,295),(200,305)]; p.fill(l, WASH, 1); p.poly(l, w=1.6)
    r = [(200,305),(232,285),(205,300)]; p.fill(r, WASH, 1); p.poly(r, w=1.6)
    body = [(300,260),(400,260),(400,360),(300,360)]; p.fill(body, PAPER, 1); p.poly(body, w=2.6); p.hatch(body, 45, 10, .3)
    head = [(320,190),(380,190),(380,250),(320,250)]; p.fill(head, PAPER, 1); p.poly(head, w=2.4)
    p.ell(338,218,7,7,w=1.6); p.ell(362,218,7,7,w=1.6)
    p.line([(350,190),(350,165)], w=1.6); p.ell(350,160,5,5,w=1.4)
    p.line([(300,300),(240,330)], w=2.6)
    q = p.ell_pts(300,95,22,22,200,450); p.line(q, w=2.2); p.line([(300,117),(300,132)], w=2.2); p.ell(300,145,2.5,2.5,w=2)

def p_night_sky(p):
    # H26 is God real? people have wondered for ever: a small figure on a hill under many stars
    frame(p)
    hill = [(40,400),(40,340),(200,300),(380,320),(560,350),(560,400)]
    p.fill(hill, WASH, 1); p.poly(hill, w=2.2); p.hatch(hill, 20, 9, .5)
    p.ell(300,282,9,9,w=1.8); p.line([(300,291),(300,318)], w=1.8); p.line([(300,298),(285,280)], w=1.6)
    pts = [(90,80),(140,140),(210,70),(260,120),(350,60),(410,130),(470,80),(520,150),(160,210),(450,200),(330,170),(80,190),(530,60)]
    for x,y in pts:
        p.line([(x-6,y),(x+6,y)], w=1.3); p.line([(x,y-6),(x,y+6)], w=1.3)
    p.line([(210,70),(260,120),(350,60)], w=.8, double=False, op=.5)
    m = p.ell_pts(500,250,26,26); p.fill(m, PAPER, 1); p.line(m, w=1.8)

NEW2 = [
 ("plate36-the-magnifier","A magnifying glass held over two leaves, one real and one paper",p_magnifier),
 ("plate37-two-desks","Two school desks side by side, a folded note passing between them",p_two_desks),
 ("plate38-hands-across-the-line","Two hands reaching to meet across a dividing line",p_bridge_hands),
 ("plate39-the-round-table","A round table with two different dinners and two chairs",p_round_table),
 ("plate40-sprout-and-bot","A small robot kneeling by a sprout, a question mark above",p_sprout_and_bot),
 ("plate41-under-the-stars","A small figure on a hill looking up at many stars",p_night_sky),
]
