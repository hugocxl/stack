from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, fz, keys, rrect, seg, tilt

DESCRIPTION = "A treadmill with a slatted belt, side rails and an angled console waits for a first session."


def draw(s):
    W, D = 150, 56
    # Uprights and console at the front (+x end).
    for y in (4, D - 8):
        s.box(W - 24, y, 10, 6, 4, 76, 1)
    s.box(W - 34, 0, 82, 28, D, 8, 2)
    top = fz(W - 34, 0, 90)
    rrect(s, top, 4, 8, 20, D - 16, 2, EDGE)
    rrect(s, top, 7, 12, 14, 14, 1, DETAIL)
    keys(s, top, 2, 3, 8, 30, 5, 4, 1.4)
    s.line([top(9, 15), top(13, 20), top(17, 17), top(19, 23)], BOLD)
    # Deck and belt.
    s.box(0, 0, 0, W - 20, D, 12, 3)
    belt = fz(10, 8, 12)
    for k in range(18):
        seg(s, belt, (k*6, 0), (k*6, D - 16))
    s.line([belt(0, 0), belt(W - 40, 0), belt(W - 40, D - 16), belt(0, D - 16), belt(0, 0)], EDGE)
    for y in (2, D - 2):
        s.tube([(W - 24, y, 64), (W - 74, y, 64)], 1.6)
    f = fy(0, D, 0)
    seg(s, f, (6, 6), (40, 6))
