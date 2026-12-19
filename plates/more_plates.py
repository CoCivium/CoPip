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


def p_scales(p):
    frame(p); p.ground(390, 80, 520)
    p.line([(300,390),(300,120)], w=3); p.poly([(250,390),(350,390),(330,370),(270,370)], w=2)
    p.line([(170,150),(430,130)], w=2.6); p.ell(300,120,8,8,w=1.8)
    for (x,y),fill in [((170,150),0.9),((430,130),0.4)]:
        p.line([(x,y),(x-40,y+90)],w=1); p.line([(x,y),(x+40,y+90)],w=1)
        pan=p.ell_pts(x,y+90,48,12,0,180); p.fill(pan+[pan[0]],WASH,fill); p.line(pan+[pan[0]],w=2)
    for k in range(3): p.ell(160+k*12,232-k*4,9,6,w=1.4)
    p.ell(430,212,10,6,w=1.4)

def p_signpost(p):
    frame(p); p.ground(390, 60, 540)
    p.line([(300,390),(300,110)], w=5)
    for y,d,L in [(140,1,150),(190,-1,130),(240,1,110),(290,-1,150)]:
        x0=300; x1=300+d*L
        board=[(x0,y-14),(x1,y-14),(x1+d*18,y),(x1,y+14),(x0,y+14)]
        p.fill(board,WASH,.9); p.poly(board,w=2); p.hatch(board,0,6,.5)
    p.line([(80,390),(160,330),(260,300)], w=1.2, amp=2, double=False, op=.6)
    p.line([(520,390),(440,320),(340,300)], w=1.2, amp=2, double=False, op=.6)

def p_kettle(p):
    frame(p); p.ground(380, 80, 520)
    body=p.ell_pts(300,300,110,80,180,360)+[(410,370),(190,370)]
    p.fill(body,WASH,.8); p.poly(body,w=2.6); p.hatch(body,45,8,.6)
    p.line([(210,260),(240,190),(360,190),(390,260)],w=2.4)
    p.line([(410,300),(470,250),(490,230)],w=3)
    p.ell(300,220,24,8,w=1.8)
    for i in range(3):
        p.line([(495+i*10,220),(505+i*12,190),(495+i*10,160),(510+i*12,130)],w=1.2,double=False,op=.7)
    p.line([(520,120),(540,100)],w=1.4); p.line([(545,130),(565,120)],w=1.4)

def p_height(p):
    frame(p)
    door=[(220,50),(380,50),(380,420),(220,420)]; p.poly(door,w=2.6); p.hatch(door,90,14,.35)
    p.line([(380,50),(380,420)],w=4)
    for k,y in enumerate([380,340,300,262,226,196,170]):
        p.line([(380,y),(420,y)],w=1.8)
        p.line([(426,y-6),(440,y-6)],w=1,double=False)
    p.ell(470,260,22,22,w=1.6); p.line([(470,282),(470,350)],w=1.6); p.line([(470,300),(445,330)],w=1.4); p.line([(470,300),(495,330)],w=1.4)
    p.line([(470,350),(455,400)],w=1.4); p.line([(470,350),(485,400)],w=1.4)

def p_two_boats(p):
    frame(p)
    p.line([(40,300),(560,300)],w=1.6)
    for k in range(6): p.line([(60+k*80,320+k%2*20),(110+k*80,320+k%2*20)],w=1,double=False,op=.6)
    for x,s in [(170,1.0),(440,0.7)]:
        hull=[(x-50*s,300),(x+50*s,300),(x+35*s,322*1),(x-35*s,322)]; p.fill(hull,PAPER,1); p.poly(hull,w=2.2)
        sail=[(x,300),(x,300-110*s),(x+45*s,300)]; p.fill(sail,WASH,1); p.poly(sail,w=2)
    p.line([(230,280),(380,270)],w=1,amp=3,double=False,op=.5)
    p.cloud(300,110,0.8)

def p_pebbles(p):
    frame(p); p.ground(360, 60, 540)
    shapes=[(110,330,34,22,0),(185,336,22,16,20),(250,326,40,30,-10),(330,338,18,14,0),(395,328,30,26,30),(470,334,26,18,-20)]
    for i,(x,y,rx,ry,r) in enumerate(shapes):
        e=p.ell_pts(x,y,rx,ry,rot=r); p.fill(e,WASH if i%2 else PAPER,1); p.line(e,w=2)
        if i%3==0: p.hatch(e,45,5,.7)
        elif i%3==1: p.stipple(e,30)
    p.line([(80,250),(520,250)],w=1,amp=2,double=False,op=.4)

def p_toolbox(p):
    frame(p); p.ground(380, 80, 520)
    box=[(170,280),(430,280),(430,375),(170,375)]; p.fill(box,WASH,.9); p.poly(box,w=2.6); p.hatch(box,0,7,.6)
    p.line([(250,280),(250,250),(350,250),(350,280)],w=3)
    p.line([(200,280),(240,160)],w=4); p.ell(245,150,16,12,w=2)
    teeth=10; g=[]
    for i in range(teeth*2):
        a=math.radians(i*180/teeth); r=44 if i%2==0 else 34
        g.append((380+math.cos(a)*r,180+math.sin(a)*r))
    p.fill(g,PAPER,1); p.poly(g,w=2); p.ell(380,180,12,12,w=1.8)

def p_book_door(p):
    frame(p); p.ground(390, 60, 540)
    l=[(110,360),(300,330),(300,390),(110,410)]; r=[(300,330),(490,360),(490,410),(300,390)]
    for pg in (l,r): p.fill(pg,PAPER,1); p.poly(pg,w=2.2)
    for k in range(4): p.line([(130,370+k*8),(280,345+k*8)],w=.8,double=False,op=.5)
    door=[(340,330),(430,345),(430,170),(340,150)]; p.fill(door,WASH,1); p.poly(door,w=2.4); p.hatch(door,90,8,.6)
    p.ell(420,265,4,4,w=1.4)
    for x,y in [(220,180),(260,130),(470,110),(500,170)]:
        p.line([(x-6,y),(x+6,y)],w=1.3); p.line([(x,y-6),(x,y+6)],w=1.3)

NEW += [
 ("plate28-the-scales","A pair of balance scales, one side heavier",p_scales),
 ("plate29-the-signpost","A signpost with arrows pointing every way",p_signpost),
 ("plate30-the-kettle","A kettle whistling and steaming",p_kettle),
 ("plate31-the-height-marks","Height marks on a door frame, and a small child",p_height),
 ("plate32-two-boats","Two sailboats drifting apart on calm water",p_two_boats),
 ("plate33-the-pebbles","A row of pebbles, every one different",p_pebbles),
 ("plate34-toolbox-and-gear","A toolbox with a spanner and a gear",p_toolbox),
 ("plate35-the-book-door","An open book with a small door standing up from its pages",p_book_door),
]
