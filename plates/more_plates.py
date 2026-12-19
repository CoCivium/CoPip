import math
from make_plates import Pen, INK, PAPER, WASH, frame

def p_controller(p):
    frame(p); p.ground(380, 60, 540)
    body = [(150,240),(450,240),(500,300),(470,360),(400,350),(350,320),(250,320),(200,350),(130,360),(100,300)]
    p.fill(body, WASH, .8); p.poly(body, w=2.6); p.hatch(body, 40, 9, .6)
    for dx,dy in [(0,-22),(0,22),(-22,0),(22,0)]:
        p.poly([(200+dx-10,280+dy-10),(200+dx+10,280+dy-10),(200+dx+10,280+dy+10),(200+dx-10,280+dy+10)], w=1.6)
    for x,y in [(390,262),(420,282),(390,302),(360,282)]:
        e=p.ell_pts(x,y,11,11); p.fill(e,PAPER,1); p.line(e,w=1.8)
    p.line([(300,240),(300,200),(330,150),(320,90)], w=1.4, amp=2.5)

def p_moon(p):
    frame(p)
    m = p.ell_pts(380,140,70,70); p.fill(m, WASH, 1); p.line(m, w=2.4)
    cut = p.ell_pts(410,120,62,62); p.fill(cut, PAPER, 1)
    for x,y in [(120,90),(200,150),(160,220),(500,250),(260,80),(90,170)]:
        p.line([(x-7,y),(x+7,y)],w=1.4); p.line([(x,y-7),(x,y+7)],w=1.4)
    pil = [(140,330),(460,330),(480,370),(120,370)]
    p.fill(pil, PAPER, 1); p.poly(pil, w=2.4)
    p.line([(170,345),(250,352),(330,346)], w=1, double=False, op=.6)
    p.hatch([(120,370),(480,370),(500,410),(100,410)], 0, 6, .8); p.poly([(120,370),(480,370),(500,410),(100,410)], w=2)

def p_alarm(p):
    frame(p)
    p.line([(40,70),(560,70)], w=2); p.hatch([(40,40),(560,40),(560,70),(40,70)], 0, 6, .7)
    a = p.ell_pts(300,95,70,22,0,180); p.fill(a, PAPER, 1); p.line(a+[a[0]], w=2.2)
    p.ell(300,100,8,5,w=1.4)
    for i in range(3):
        p.ell(300,150+i*14,40+i*22,10,200,340,w=1.2)
    t = [(240,330),(360,330),(360,400),(240,400)]
    p.fill(t, WASH, 1); p.poly(t, w=2.4)
    crust = p.ell_pts(300,330,60,26,180,360); p.fill(crust, WASH, 1); p.line(crust, w=2.4)
    p.hatch([(255,345),(345,345),(345,390),(255,390)], 45, 5, .9)
    for x in (270,300,330):
        p.line([(x,315),(x-6,290),(x+4,268),(x-4,248)], w=1, double=False, op=.6)
    p.ground(402, 120, 480)

def p_hat(p):
    frame(p); p.ground(380, 60, 540)
    brim = p.ell_pts(300,350,120,24); p.fill(brim, INK, .85); p.line(brim, w=2.4)
    crown = [(220,350),(230,180),(370,180),(380,350)]
    p.fill(crown, INK, .85); p.poly(crown, w=2.4)
    band = [(226,300),(374,300),(377,325),(223,325)]; p.fill(band, WASH, 1); p.poly(band, w=1.8)
    p.ell(300,180,70,14,w=2)
    p.line([(390,240),(500,150)], w=5); p.line([(490,158),(500,150)], w=5, col=PAPER, double=False)
    c = p.ell_pts(150,300,22,22); p.fill(c, WASH, 1); p.line(c, w=2); p.ell(150,300,14,14,w=1,double=False)
    for x,y in [(470,110),(520,140),(450,170),(530,95)]:
        p.line([(x-6,y),(x+6,y)],w=1.3); p.line([(x,y-6),(x,y+6)],w=1.3)

def p_globe(p):
    frame(p)
    g = p.ell_pts(300,200,110,110); p.fill(g, PAPER, 1); p.line(g, w=2.6)
    for lat in (-60,-30,0,30,60):
        r = 110*math.cos(math.radians(lat)); y = 200 - 110*math.sin(math.radians(lat))
        p.ell(300,y,r,r*0.18,w=1,double=False,op=.6)
    for lon in (0,40,80):
        p.ell(300,200,110*math.cos(math.radians(lon))+0.1,110,90,270,w=1,double=False,op=.6)
    land = [(250,140),(300,120),(330,150),(310,200),(270,190)]
    p.fill(land, WASH, 1); p.poly(land, w=1.6); p.hatch(land, 30, 5, .8)
    land2 = [(320,230),(360,215),(375,260),(340,285)]
    p.fill(land2, WASH, 1); p.poly(land2, w=1.6); p.hatch(land2, -30, 5, .8)
    p.ell(300,200,128,128,200,340,w=1.8)
    p.line([(300,328),(300,370)], w=3); p.poly([(240,370),(360,370),(380,395),(220,395)], w=2.2)

def p_leaf(p):
    frame(p); p.ground(390, 40, 560)
    p.line([(250,390),(260,300),(250,220)], w=6)
    for a,b in [((255,260),(180,200)),((255,240),(330,170)),((252,225),(220,150)),((256,300),(330,260))]:
        p.line([a,b], w=2.4)
    can = p.ell_pts(260,160,140,90); p.hatch(can, 60, 10, .55); p.line(can, w=1.4, double=False, op=.5)
    leaf = [(420,250),(440,240),(452,255),(438,270)]
    p.fill(leaf, WASH, 1); p.poly(leaf, w=1.8); p.line([(420,250),(452,262)], w=.9, double=False)
    p.line([(400,200),(415,215),(405,232),(420,248)], w=1, amp=2, double=False, op=.5)
    for x in (310,360,180):
        lf=[(x,385),(x+16,378),(x+24,388),(x+10,394)]; p.fill(lf,WASH,1); p.poly(lf,w=1.4)

def p_window(p):
    frame(p)
    p.hatch([(26,26),(574,26),(574,424),(26,424)], 50, 8, .5)
    wall = [(170,110),(430,110),(430,380),(170,380)]
    p.fill(wall, PAPER, 1); p.poly(wall, w=2.6)
    pane = [(205,145),(395,145),(395,345),(205,345)]
    p.fill(pane, WASH, 1); p.poly(pane, w=2.2)
    p.line([(300,145),(300,345)], w=2); p.line([(205,245),(395,245)], w=2)
    p.ell(250,320,14,22,180,360,w=1.8); p.line([(250,298),(250,288)], w=1.2)
    p.line([(250,286),(246,276),(254,270),(250,262)], w=1, double=False)
    p.line([(160,380),(440,380)], w=3)
    for x,y in [(480,80),(520,130),(90,90),(110,170)]:
        p.fill(p.ell_pts(x,y,3,3), PAPER, 1)
        p.line([(x-6,y),(x+6,y)],w=1.2,col=PAPER,double=False); p.line([(x,y-6),(x,y+6)],w=1.2,col=PAPER,double=False)

def p_ripples(p):
    frame(p)
    p.line([(40,150),(560,150)], w=1.2, double=False, op=.6)
    for i,(rx,ry) in enumerate([(30,8),(70,18),(120,30),(180,44),(250,60)]):
        p.ell(300,280,rx,ry,w=2.0-i*0.25,op=1-i*0.15)
    p.fill(p.ell_pts(300,200,6,9), WASH, 1); p.line(p.ell_pts(300,200,6,9), w=1.6)
    for x in (120,480):
        p.line([(x,150),(x-4,120),(x+3,95)], w=1.4); p.line([(x+10,150),(x+12,115)], w=1.2)

NEW = [
 ("plate20-the-controller","A game controller, with a thin line of thought rising from it",p_controller),
 ("plate21-moon-and-pillow","A crescent moon and stars over a pillow",p_moon),
 ("plate22-smoke-alarm-and-toast","A smoke alarm on the ceiling beeping at a slice of toast",p_alarm),
 ("plate23-the-magic-hat","A magician's top hat with a wand and a coin",p_hat),
 ("plate24-the-globe","A globe on a stand",p_globe),
 ("plate25-the-falling-leaf","A tree with one leaf falling and a few on the ground",p_leaf),
 ("plate26-the-lit-window","A lit window at night with a candle and stars",p_window),
 ("plate27-ripples","One drop falling into a still pond, ripples spreading",p_ripples),
]
