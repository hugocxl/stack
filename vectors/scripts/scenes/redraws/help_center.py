from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, panel, rrect, seg, tilt
from scenes.redraws._sf import plate

DESCRIPTION = "An open toolkit case holds a screwdriver, wrench and pliers in fitted foam, with tabbed quick-reference cards in its lid."


def draw(s):
    W, D = 120, 70
    lid = tilt(0, 0, 18, 96)
    plate(s, lid, [(0, 0), (W, 0), (W, 60), (0, 60)], 3, (0, -1, 0))
    rrect(s, lid, 6, 6, W - 12, 48, 2, DETAIL)
    for k in range(4):
        rrect(s, lid, 12 + k*26, 38, 20, 10, 1, BOLD if k == 1 else DETAIL)
        rrect(s, lid, 12 + k*26, 14, 20, 24, 1, DETAIL)
    s.box(0, 0, 0, W, D, 18, 3)
    top = lambda u, v: (u, v, 18)
    s.line([top(5, 5), top(W - 5, 5), top(W - 5, D - 5), top(5, D - 5), top(5, 5)], DETAIL)
    # Tools lying in foam cutouts.
    s.box(12, 14, 15, 70, 6, 4, 3)
    s.box(82, 13, 15, 22, 8, 5, 3)
    s.box(12, 32, 16, 74, 6, 3, 1.5)
    s.box(84, 29, 16, 14, 12, 3, 2)
    s.box(14, 48, 16, 60, 5, 3, 1.5)
    s.box(14, 55, 16, 60, 5, 3, 1.5)
    s.box(74, 46, 16, 22, 16, 4, 3)
    f = fy(0, D, 0)
    rrect(s, f, W/2 - 14, 6, 28, 6, 2, EDGE)
    for x in (16, W - 26):
        rrect(s, f, x, 10, 10, 5, 1, DETAIL)
