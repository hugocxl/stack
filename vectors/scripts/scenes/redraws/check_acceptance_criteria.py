from scenes.redraws._s1 import BOLD, DETAIL, EDGE, badge, blk, circ, dotgrid, front, leg, rod_x, seg, top
from scenes.redraws._kit import coin

DESCRIPTION = "A dial indicator on a magnetic stand checks a machined part on a surface plate, with a check badge."


def draw(s):
    blk(s, 0, 0, 0, 110, 70, 10, 2)
    dotgrid(s, top(0, 0, 10), 8, 8, 9, 5, 12, .6)
    blk(s, 6, 8, 10, 22, 22, 14, 2)
    s.line([(6, 19, 24), (28, 19, 24)], DETAIL)
    leg(s, 17, 19, 24, 86, 2)
    s.box(13, 15, 76, 8, 8, 8, 1.5)
    rod_x(s, 17, 70, 19, 80, 1.6)
    blk(s, 54, 28, 10, 36, 28, 18, 1.5)
    seg(s, top(54, 28, 28), [(4, 14), (32, 14)], DETAIL)
    s.line([(72, 24, 70), (72, 24, 52)], EDGE)
    s.line([(72, 26, 52), (72, 42, 28)], BOLD)
    leg(s, 72, 24, 70, 80, 1.6)
    coin(s, 72, 27, 58, 12, 4)
    face = front(72, 27.1, 58)
    circ(s, face, 0, 0, 9.5, DETAIL)
    from math import cos, radians, sin
    for a in range(0, 360, 30):
        seg(s, face, [(8*cos(radians(a)), 8*sin(radians(a))), (9.5*cos(radians(a)), 9.5*sin(radians(a)))])
    seg(s, face, [(0, 0), (5, 6)], BOLD)
    badge(s, "check", 96, 60, 40, 11)
