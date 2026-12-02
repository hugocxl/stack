from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, panel, seg, tilt

DESCRIPTION = "A slanted writing desk holds a manuscript page with one line underlined, a pencil resting in its groove."


def draw(s):
    W, D = 110, 70
    s.face([(W, D, 0), (W, 0, 0), (W, 0, 34), (W, D, 10)], EDGE)
    s.face([(0, D, 0), (W, D, 0), (W, D, 10), (0, D, 10)], EDGE)
    top = lambda u, v: (u, D - v, 10 + v*24/D)
    s.face([top(u, v) for u, v in [(0, 0), (W, 0), (W, D), (0, D)]], EDGE)
    s.box(0, D - 2, 10, W, 4, 4, 1)
    page = lambda u, v: top(22 + u, 12 + v)
    s.face([page(u, v) for u, v in [(0, 0), (60, 0), (60, 54), (0, 54)]], EDGE)
    for k, v in enumerate(range(46, 6, -6)):
        seg(s, page, (6, v), (54 if k % 3 else 40, v))
    s.line([page(6, 26.5 - 1.6), page(48, 26.5 - 1.6)], BOLD)
    s.tube([(6, D + 2, 14.4), (70, D + 2, 14.4)], 1.6)
    s.solid([(70, D + .4), (76, D + 2), (70, D + 3.6)], 13, 2.8, crease=False)
