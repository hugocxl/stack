from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, fz, oval, rrect, seg

DESCRIPTION = "A document camera on an arm looks down at a curled receipt framed by four corner brackets."


def draw(s):
    W, D = 92, 76
    s.box(0, 0, 0, W, D, 5, 3)
    s.box(8, 6, 5, 10, 10, 64, 2)
    s.box(8, 6, 66, 52, 10, 6, 2)
    s.box(46, 4, 54, 16, 14, 12, 2)
    s.line([(54 + a, 11 + b, 54) for a, b in oval(0, 0, 4.4, 4.4, count=32)], DETAIL)
    top = fz(0, 0, 5)
    # The receipt lies under the lens, its far end curling up.
    teeth = [(36, 62)] + [(36 + i*3 + 1.5, 63.4 if i % 2 == 0 else 62) for i in range(11)] + [(69, 62), (69, 28), (36, 28)]
    s.face([top(u, v) for u, v in teeth], EDGE)
    s.face([(36, 28, 5), (69, 28, 5), (69, 24, 7.4), (36, 24, 7.4)], EDGE)
    for v in (33, 37, 41, 45):
        seg(s, top, (40, v), (58, v), DETAIL)
    seg(s, top, (40, 54), (64, 54), DETAIL)
    for (u, v, du, dv) in ((30, 20, 1, 1), (75, 20, -1, 1), (30, 70, 1, -1), (75, 70, -1, -1)):
        s.line([top(u + du*8, v), top(u, v), top(u, v + dv*8)], BOLD)
    s.line([(54, 11, 52), (52, 45, 6)], GUIDE, dashed=True)
