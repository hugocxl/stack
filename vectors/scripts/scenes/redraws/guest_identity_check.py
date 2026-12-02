from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, circle, fz, rrect, seg

DESCRIPTION = "An open passport lies face-down on a document scanner, the photo page lit by the scan bar."


def draw(s):
    W, D = 110, 76
    s.box(0, 0, 0, W, D, 14, 4)
    top = fz(0, 0, 14)
    rrect(s, top, 8, 8, W - 16, D - 22, 2, EDGE)
    for k in range(3):
        circle(s, top, W - 30 + k*8, D - 7, 1.6, BOLD if k == 0 else DETAIL)
    # The open passport: two leaves, the photo page down on the glass.
    s.box(18, 14, 14, 36, 48, 2, 1.5)
    s.box(56, 14, 14, 36, 48, 2, 1.5)
    page = fz(56, 14, 16)
    rrect(s, page, 4, 6, 12, 15, 1, DETAIL)
    for v in (8, 12, 16, 20):
        seg(s, page, (19, v), (32, v))
    for v in (32, 36, 40):
        seg(s, page, (4, v), (32, v))
    left = fz(18, 14, 16)
    circle(s, left, 18, 24, 7, DETAIL)
    s.box(10, 30, 14.2, W - 20, 3, 1, .5, ink=BOLD)
