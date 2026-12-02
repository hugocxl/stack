from math import cos, radians, sin

from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, front, rr, seg, slab, top

DESCRIPTION = "A handheld scanner aims its beam at the barcode label on top of a taped shipping carton."


def draw(s):
    blk(s, 0, 0, 0, 70, 50, 38, 1.5)
    lid = top(0, 0, 38)
    for k in (-4, 4):
        seg(s, lid, [(35 + k, 0), (35 + k, 50)])
    s.line([(39, 50, 38), (39, 50, 28)], DETAIL)
    s.line([(31, 50, 38), (31, 50, 28)], DETAIL)
    rr(s, lid, 6, 20, 22, 24, 1.5, EDGE)
    for k, u in enumerate(range(9, 26, 2)):
        seg(s, lid, [(u, 26), (u, 40)], DETAIL if k % 3 else EDGE)
    seg(s, lid, [(5, 33), (29, 33)], BOLD)
    # The scanner gun, tipped nose-down in the x-z plane above the carton.
    a = radians(-38)
    rot = lambda u, v: (u*cos(a) - v*sin(a), u*sin(a) + v*cos(a))
    prof = [(0, 2), (2, 14), (34, 14), (40, 10), (40, -2), (18, -2), (16, -8), (15, -26), (6, -28), (2, -25), (4, -4)]
    gun = front(-16, 32, 74)
    at = lambda u, v: gun(*rot(u, v))
    nose = at(40, 4)
    s.line([nose, (16, 26, 38)], DETAIL)
    s.line([nose, (16, 40, 38)], DETAIL)
    slab(s, at, prof, 12)
    seg(s, at, [(19, -2), (18, -12)])
    seg(s, at, [(6, 8), (28, 8)])
    seg(s, at, [(37, 11), (37, 1)], BOLD)
