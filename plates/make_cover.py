"""CoPip cover art: same pen-and-ink style as the plates. Outputs cover-art.svg."""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import make_plates as mp
from make_plates import Pen, INK, PAPER, WASH

mp.W, mp.H = 700, 760


def art(p):
    # hill of soil with hatching
    hill = [(0, 560)] + [(x, 560 - 60 * math.sin(math.pi * x / 700)) for x in range(0, 701, 20)] + [(700, 560), (700, 760), (0, 760)]
    p.fill(hill, WASH, 0.55)
    p.hatch(hill, 28, 9, 0.8)
    p.line([(x, 560 - 60 * math.sin(math.pi * x / 700)) for x in range(0, 701, 20)], w=2.4)
    # the pip, half buried
    seed = p.ell_pts(350, 545, 40, 26, rot=-18)
    p.fill(seed, PAPER, 1)
    p.fill(seed, WASH, 0.9)
    p.line(seed, w=2.6)
    p.hatch(seed, 60, 4.5, 0.8)
    # tall stem, curling
    stem = [(352, 522), (346, 470), (356, 420), (344, 360), (354, 300), (348, 240), (352, 200)]
    p.line(stem, w=3.2)
    leaves = [(352, 205, 1, 95, 62), (352, 205, -1, 95, 62), (350, 330, 1, 70, 40), (348, 420, -1, 70, 40)]
    for (x, y, sd, L, Hh) in leaves:
        leaf = [(x, y), (x + sd * L * 0.45, y - Hh * 0.75), (x + sd * L, y - Hh * 0.35), (x + sd * L * 0.5, y + 6)]
        p.fill(leaf, WASH, 0.85)
        p.poly(leaf, w=2.2)
        p.line([(x, y), (x + sd * L * 0.85, y - Hh * 0.4)], w=1.0, double=False)
        p.hatch(leaf, 60 * sd, 6, 0.7)
    # sun
    p.ell(560, 120, 44, 44, w=2)
    for a in range(0, 360, 24):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        p.line([(560 + c * 56, 120 + s * 56), (560 + c * 78, 120 + s * 78)], w=1.5)
    p.cloud(150, 150, 1.2)
    # Moss the snail at the foot of the hill, looking up
    cx, cy = 175, 548
    body = [(cx - 40, cy + 14), (cx + 34, cy + 14), (cx + 46, cy - 2), (cx + 36, cy - 12), (cx - 30, cy + 2)]
    p.fill(body, PAPER, 1)
    p.poly(body, w=2.2)
    shell = p.ell_pts(cx - 6, cy - 16, 30, 30)
    p.fill(shell, WASH, 1)
    p.line(shell, w=2.4)
    p.line([(cx - 6 + math.cos(i * 0.22) * (30 - i * 0.35), cy - 16 + math.sin(i * 0.22) * (30 - i * 0.35)) for i in range(80)], w=1.6)
    for tip in [(cx + 50, cy - 62), (cx + 76, cy - 52)]:
        p.line([(cx + 36, cy - 8), tip], w=1.8)
        eye = p.ell_pts(tip[0], tip[1], 14, 14)
        p.fill(eye, PAPER, 1)
        p.line(eye, w=2)
        p.fill(p.ell_pts(tip[0] + 4, tip[1] - 4, 6.5, 6.5), INK, 1)
        p.fill(p.ell_pts(tip[0] + 6, tip[1] - 7, 2, 2), PAPER, 1)
    p.ell(cx + 40, cy + 2, 6, 3, 0, 180, w=1.4)


p = Pen(20261219)
art(p)
svg = p.svg("A tall sprout growing from a pip on a hill, with a small snail looking up at it")
Path(sys.argv[1] if len(sys.argv) > 1 else "cover-art.svg").write_text(svg, encoding="utf-8")
print("ok")
