from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, fx, fy, rrect, seg, turned

DESCRIPTION = "A trade-show booth frame with a back wall, side wall, header light bar and a counter is being fitted with its last panel."


def draw(s):
    W, D, H = 120, 80, 96
    s.box(0, 0, 0, W, D, 3, 1)
    s.box(0, 0, 3, W, 4, H, .6)
    s.box(0, 4, 3, 4, D - 4, H, .6)
    back = fy(0, 4, 3)
    for u in (40, 80):
        seg(s, back, (u, 0), (u, H), DETAIL)
    rrect(s, back, 46, 40, 28, 30, 1.5, EDGE)
    rrect(s, back, 50, 44, 20, 22, 1, DETAIL)
    side = fx(4, D, 3)
    seg(s, side, (38, 0), (38, H))
    s.box(0, 0, H + 3, W, 10, 8, 1)
    for x in (24, 60, 96):
        s.box(x - 3, 10, H - 2, 6, 6, 5, 1)
        s.line([(x, 13, H - 2), (x - 8, 30, 50)], GUIDE)
    # Counter.
    s.box(30, 46, 3, 60, 22, 36, 1.5)
    s.box(28, 44, 39, 64, 26, 3, 1)
    rrect(s, fy(30, 68, 3), 6, 6, 48, 24, 1.5, DETAIL)
    # The last panel leans against the counter, ready to fit.
    s.face([(W + 4, 20, 3), (W + 4, 60, 3), (W - 8, 60, 88), (W - 8, 20, 88)], BOLD)
    turned(s, [(.1, 0), (6, 1), (6, 8), (.1, 9)], 60, 57, 42)
