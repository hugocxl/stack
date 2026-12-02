from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, front

DESCRIPTION = "Three stepped rows of theatre seats are split by a center aisle, every seat taken up to the full count."


def seat(s, x, y, z, ink=EDGE):
    s.box(x, y + 12, z, 14, 4, 18, 1.5, ink)
    s.box(x, y, z + 6, 14, 14, 4, 1.5, ink)


def draw(s):
    rows = 3
    for r in range(rows):
        y, z = -r*24, r*10
        s.box(-6, y - 6, 0, 154, 24, z + 4, 1)
    for r in reversed(range(rows)):
        y, z = -r*24, r*10 + 4
        for k in range(8):
            x = k*17 + (14 if k >= 4 else 0)
            seat(s, x, y - 2, z, BOLD if (r, k) == (0, 5) else EDGE)
    s.line([(-6, 24, 0), (148, 24, 0)], GUIDE)
    s.line([(66, 22, 4), (66, -60, 24)], GUIDE, dashed=True)
