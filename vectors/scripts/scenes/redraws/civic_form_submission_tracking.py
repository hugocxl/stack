from math import cos, radians, sin

from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, circ, front, leg, lines, prism, rr, seg, slab, squircle, top

DESCRIPTION = "A civic drop box takes a form through its slot while three status lamps on its front show progress."


def draw(s):
    for x, y in ((6, 6), (44, 6), (6, 34), (44, 34)):
        leg(s, x, y, 0, 12, 1.6)
    blk(s, 0, 0, 12, 50, 40, 50, 1.5)
    ring = [(25 + 25*cos(radians(a)), 40, 62 + 14*sin(radians(a))) for a in range(0, 181, 6)]
    prism(s, ring, (0, -40, 0))
    fr = front(0, 40, 12)
    rr(s, fr, 9, 40, 32, 5, 1.5, EDGE)
    rr(s, fr, 5, 4, 40, 30, 2, DETAIL)
    for k, u in enumerate((15, 25, 35)):
        circ(s, fr, u, 20, 3, EDGE)
        if k < 2:
            circ(s, fr, u, 20, 1.6, BOLD)
    seg(s, fr, [(15, 20), (35, 20)], DETAIL)
    seg(s, fr, [(18, 20), (22, 20)], EDGE)
    form = slab(s, top(13, 34, 54.5), squircle(24, 20, 1), .8, BOLD)
    lines(s, form, 4, 16, (14, 10, 16), 3.5, DETAIL)
