from math import cos, radians, sin

from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, circ, dotgrid, front, rod_y, rr, seg

DESCRIPTION = "A tabletop radio has a tuning dial and three settings knobs, the middle one turned to a new position."


def draw(s):
    for x in (6, 92):
        blk(s, x, 4, 0, 6, 30, 3, 1)
    blk(s, 0, 0, 3, 104, 36, 54, 6)
    s.tube([(20, 18, 57)] + [(52 - 32*cos(radians(a)), 18, 57 + 12*sin(radians(a))) for a in range(0, 181, 15)] + [(84, 18, 57)], 2.4, EDGE)
    fr = front(0, 36, 3)
    circ(s, fr, 26, 25, 18, EDGE)
    dotgrid(s, fr, 14, 13, 7, 7, 4, .6)
    rr(s, fr, 52, 32, 44, 14, 2, EDGE)
    for k in range(11):
        seg(s, fr, [(56 + k*3.6, 36), (56 + k*3.6, 38 + (2 if k % 5 == 0 else 0))], DETAIL)
    seg(s, fr, [(70, 34), (70, 44)], BOLD)
    for k, u in enumerate((58, 74, 90)):
        ink = BOLD if k == 1 else EDGE
        rod_y(s, 36, 41, u, 18, 5.5, ink)
        a = radians(60 if k == 1 else 100)
        s.line([(u, 41.05, 18), (u + 4.5*cos(a), 41.05, 18 + 4.5*sin(a))], ink)
