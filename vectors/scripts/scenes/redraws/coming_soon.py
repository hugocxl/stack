from math import sin

from scenes.redraws._s1 import BOLD, DETAIL, EDGE, badge, blk, front, seg

DESCRIPTION = "A small stage waits with its curtains drawn closed under a valance, a clock badge counting down to the reveal."


def draw(s):
    blk(s, 0, 0, 0, 120, 44, 12, 2)
    for x in (0, 112):
        blk(s, x, 30, 12, 8, 8, 86, 1)
    hem = [(8 + k*1.3, 36, 12 + 1.6*abs(sin(k*.7))) for k in range(81)]
    for half, (u0, u1) in enumerate(((8, 60), (60, 112))):
        pts = [p for p in hem if u0 <= p[0] <= u1]
        s.face(pts + [(u1, 36, 90), (u0, 36, 90)], EDGE)
        for u in range(u0 + 6, u1 - 2, 7):
            s.line([(u, 36.1, 16), (u, 36.1, 88)], DETAIL)
    s.line([(60, 36.2, 14), (60, 36.2, 88)], BOLD)
    blk(s, -4, 28, 88, 128, 12, 12, 1.5)
    seg(s, front(-4, 40, 88), [(4, 3), (124, 3)], DETAIL)
    badge(s, "clock", 104, 46, 24, 11)
