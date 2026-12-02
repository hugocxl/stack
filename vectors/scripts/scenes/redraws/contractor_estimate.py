from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, circ, lines, seg, slab, squircle, top
from scenes.redraws._sf import currency

DESCRIPTION = "A tape measure lies extended across a contractor's estimate slip whose currency total is marked in bold."


def draw(s):
    sheet = slab(s, top(0, 0, .8), squircle(70, 90, 1.5), .8)
    lines(s, sheet, 8, 82, (30, 20), 6, EDGE)
    for k in range(3):
        seg(s, sheet, [(8, 58 - k*9), (40, 58 - k*9)])
        seg(s, sheet, [(50, 58 - k*9), (62, 58 - k*9)])
    seg(s, sheet, [(8, 22), (62, 22)], EDGE)
    currency(s, lambda u, v: (50 + u, 14 - v, .9), 5, BOLD)
    seg(s, sheet, [(56, 10), (64, 10)], BOLD)
    tape = top(36, 68, 9)
    slab(s, tape, [(0, 0), (84, 0), (84, 8), (0, 8)], .5)
    for k in range(0, 84, 4):
        seg(s, tape, [(k, 8), (k, 6 if k % 20 else 3.5)], DETAIL)
    blk(s, 120, 66, 6, 2, 12, 5, .5)
    s.disk(26, 72, 0, 16, 16, 16)
    s.ellipse(26, 72, 16, 10, 10, DETAIL)
    circ(s, top(26, 72, 16), 0, 0, 3, EDGE)
    blk(s, 32, 64, 0, 10, 16, 11, 1.5)
