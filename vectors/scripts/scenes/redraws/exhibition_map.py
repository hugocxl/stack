from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, turned

DESCRIPTION = "A gallery floor relief shows four connected rooms, a pin standing over the plinth of the one selected show."


def wall(s, x0, y0, x1, y1, h=9, t=2.4, ink=EDGE):
    if y0 == y1:
        s.box(x0, y0, 4, x1 - x0, t, h, .6, ink=ink)
    else:
        s.box(x0, y0, 4, t, y1 - y0, h, .6, ink=ink)


def draw(s):
    s.box(0, 0, 0, 110, 80, 4, 2)
    # Far walls first, then the partitions with their door gaps, then the near walls.
    wall(s, 4, 4, 106, 4)
    wall(s, 4, 4, 4, 76)
    wall(s, 50, 6, 50, 22)
    wall(s, 50, 32, 50, 56)
    wall(s, 6, 40, 20, 40)
    wall(s, 30, 40, 50, 40)
    wall(s, 52, 40, 70, 40)
    wall(s, 80, 40, 104, 40)
    wall(s, 50, 64, 50, 76)
    s.line([(56, 46, 4), (100, 46, 4), (100, 72, 4), (56, 72, 4), (56, 46, 4)], BOLD)
    for x in (16, 32):
        s.box(x, 14, 4, 8, 8, 5, .8)
    s.box(76, 14, 4, 14, 6, 5, .8)
    s.line([(25, 44, 4), (25, 58, 4), (46, 58, 4)], GUIDE, dashed=True)
    s.line([(46, 27, 4), (58, 27, 4)], GUIDE, dashed=True)
    wall(s, 4, 76, 106, 76)
    wall(s, 106, 4, 106, 78)
    s.box(70, 54, 4, 16, 10, 7, 1, ink=BOLD)
    s.line([(78, 59, 11), (78, 59, 40)], BOLD)
    turned(s, [(.1, -9), (9, 0), (.1, 9)], 78, 59, 49, ink=BOLD, steps=3)
