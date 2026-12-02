from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, rod, top

DESCRIPTION = "Two matching parcels sit at separate dated marks along a roller conveyor, the second one bold and further down the line."


def draw(s):
    L = 200
    for y in (0, 46):
        rod(s, (0, y, 20), (L, y, 20), 2)
    for k in range(17):
        rod(s, (6 + k*12, 2, 20), (6 + k*12, 44, 20), 3)
    for x in (10, L - 10):
        for y in (0, 46):
            rod(s, (x, y, 0), (x, y, 20), 2)
    for x in (40, 140):
        s.line([(x, 52, 23), (x, 64, 23)], DETAIL)
        top(s, x - 8, 72, 23).rect(0, 0, 16, 6, 1.5, DETAIL)
    s.box(24, 4, 23, 34, 38, 28, 1.5)
    s.line([(41, 4, 51), (41, 42, 51)], DETAIL)
    s.box(124, 4, 23, 34, 38, 28, 1.5, BOLD)
    s.line([(141, 4, 51), (141, 42, 51)], DETAIL)
