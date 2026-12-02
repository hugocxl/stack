from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, frame, leg, lines, seg, slab, tilt

DESCRIPTION = "A flip chart on a tripod easel presents a customer result as a rising bar chart above two lines of summary."


def draw(s):
    at = tilt(0, 10, 30, 80)
    for x in (6, 70):
        s.tube([(x, 18, 0), at(x, 86)], 1.8, EDGE)
    s.tube([(38, -16, 0), at(38, 76)], 1.6, EDGE)
    s.box(-2, 6, 28, 80, 8, 3, 1)
    slab(s, at, [(0, 0), (76, 0), (76, 70), (0, 70)], 2)
    for k in range(4):
        x0 = 4 + k*3
        s.line([at(x0 + 4, 72 + k*.2), at(x0 + 4, 76)], DETAIL)
    s.box(-2, 7, 99, 80, 6, 4, 1.5)
    seg(s, at, [(10, 26), (10, 62), ], DETAIL)
    seg(s, at, [(10, 26), (66, 26)], DETAIL)
    for k, h in enumerate((10, 16, 22, 32)):
        u = 16 + k*12
        ink = BOLD if k == 3 else EDGE
        seg(s, at, [(u, 26), (u, 26 + h), (u + 8, 26 + h), (u + 8, 26)], ink)
    lines(s, at, 10, 16, (50, 36), 6, DETAIL)
