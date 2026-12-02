from math import cos, radians, sin

from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, circ, rbox, seg, slab, top

DESCRIPTION = "A paper guillotine's raised blade arm lines up to trim the sides of a landscape print without touching its peak."


def draw(s):
    blk(s, 0, 0, 0, 100, 80, 5, 1.5)
    deck = top(0, 0, 5)
    for k in range(1, 8):
        seg(s, deck, [(k*12, 2), (k*12, 6)], DETAIL)
        seg(s, deck, [(2, k*10), (6, k*10)], DETAIL)
    photo = slab(s, top(14, 14, 5.6), [(0, 0), (76, 0), (76, 52), (0, 52)], .6)
    seg(s, photo, [(0, 16), (18, 30), (38, 44), (52, 28), (64, 34), (76, 22)], DETAIL)
    circ(s, photo, 62, 42, 4, DETAIL)
    for u in (10, 66):
        seg(s, photo, [(u, 0), (u, 52)], DETAIL, dashed=True)
    a = radians(34)
    rbox(s, (100, 2, 5), (4, 0, 0), (0, 86*cos(a), 86*sin(a)), (0, 0, 3), BOLD)
    hx, hy, hz = 102, 2 + 86*cos(a), 5 + 86*sin(a)
    s.tube([(hx, hy - 6, hz - 3), (hx + 12, hy - 6, hz - 3)], 3, BOLD)
    s.box(96, 0, 5, 8, 8, 8, 2)
