from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, fy, fz, seg

DESCRIPTION = "A long slotted timeline rail carries sliding event markers of different heights, a new marker being slotted in."


def marker(s, x, h, ink=EDGE):
    s.box(x - 3, 8, 8, 6, 8, h, .8, ink=ink)
    s.box(x - 7, 6, 8 + h, 14, 12, 4, 1.2, ink=ink)


def draw(s):
    L = 170
    s.box(0, 0, 0, L, 24, 8, 2)
    top = fz(0, 0, 8)
    s.line([top(4, 12), top(L - 4, 12)], DETAIL)
    f = fy(0, 24, 0)
    for k in range(0, 34):
        seg(s, f, (4 + k*5, 6 - (2 if k % 5 == 0 else 0)), (4 + k*5, 7), DETAIL)
    for x, h in ((20, 16), (52, 28), (78, 12), (128, 22), (154, 14)):
        marker(s, x, h)
    s.line([(104, 12, 10), (104, 12, 40)], GUIDE, dashed=True)
    s.box(101, 8, 48, 6, 8, 20, .8, ink=BOLD)
    s.box(97, 6, 68, 14, 12, 4, 1.2, ink=BOLD)
