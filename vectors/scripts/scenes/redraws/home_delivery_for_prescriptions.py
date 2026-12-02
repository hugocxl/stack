from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, rrect, seg, turned
from scenes.redraws.find_a_clinic import _Face, medical_cross

DESCRIPTION = "A stapled pharmacy bag printed with a cross stands at the door beside a capped pill bottle."


def draw(s):
    W, D, H = 56, 30, 70
    s.solid([(0, 0), (W, 0), (W, D), (0, D)], 0, H)
    s.face([(0, D, H), (W, D, H), (W, D/2, H + 14), (0, D/2, H + 14)], EDGE)
    s.face([(0, D/2, H + 14), (W, D/2, H + 14), (W, D/2, H + 18), (0, D/2, H + 18)], EDGE)
    for x in (16, 40):
        s.line([(x, D/2 + .8, H + 12), (x, D/2 + .8, H + 16)], BOLD)
    f = fy(0, D, 0)
    medical_cross(_Face(s, f), W/2, 40, 10, BOLD)
    for v in (18, 13):
        seg(s, f, (12, v), (W - 12, v))
    s.line([(0, D, H), (W/2 - 4, D, H - 6)], DETAIL)
    turned(s, [(11, 0), (11, 34), (9, 36), (9, 38)], W + 22, D + 8, 0)
    turned(s, [(11, 0), (11, 9), (10, 10)], W + 22, D + 8, 38)
    from math import cos, radians, sin
    for z in (12, 24):
        s.line([(W + 22 + 11*cos(radians(a)), D + 8 + 11*sin(radians(a)), z) for a in range(0, 91, 5)], DETAIL)
