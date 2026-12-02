from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, rrect, seg

DESCRIPTION = "A low cabinet has its two sliding doors pushed over the side bays, leaving only the middle bay open."


def draw(s):
    W, D, H = 150, 44, 60
    s.box(0, 0, 0, W, D, H, 2)
    s.box(-2, -2, H, W + 4, D + 4, 4, 1.5)
    # The open middle bay, recessed into the front.
    f = fy(0, D, 0)
    s.line([f(50, 4), f(50, H - 4), f(100, H - 4)], DETAIL)
    s.line([(50, 10, 4), (100, 10, 4)], DETAIL)
    s.box(52, 12, 26, 46, 30, 2, .6)
    s.box(58, 18, 28, 10, 14, 18, 1)
    s.box(72, 20, 28, 20, 12, 8, 1, ink=BOLD)
    # The sliding doors, in front of the side bays.
    for x in (2, 98):
        s.box(x, D, 2, 50, 3, H - 4, 1)
        d = fy(x, D + 3, 2)
        rrect(s, d, 6, 6, 38, H - 16, 1.5, DETAIL)
        seg(s, d, (40 if x == 2 else 8, 22), (40 if x == 2 else 8, 34), EDGE)
    s.line([(2, D + 4, 1), (W - 2, D + 4, 1)], DETAIL)
