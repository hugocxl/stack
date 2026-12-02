from geometry import BOLD, DETAIL, EDGE, GUIDE
from scenes.redraws._s2 import ground, line, rows, sheet

DESCRIPTION = "Two source pages lie behind a summary sheet, and dashed streams from each run forward and converge into one bold line on it."


def page(s, x, y, w=54, d=70):
    sheet(s, ground(x, y, 0), w, d, 2, 10)
    return ground(x, y, 2.05)


def draw(s):
    a = page(s, -40, -10)
    rows(s, a, 6, 58, (36, 28, 40, 32, 22, 34), 7)
    b = page(s, 40, -10)
    rows(s, b, 6, 58, (40, 30, 36, 24, 38, 28), 7)
    s.line([(-13, -10, 0), (-13, 18, 0), (27, 28, 0)], GUIDE, True)
    s.line([(67, -10, 0), (67, 18, 0), (27, 28, 0)], GUIDE, True)
    c = page(s, 0, 100, 54, 70)
    line(s, c, [(6, 58), (30, 58)], EDGE)
    rows(s, c, 6, 48, (40, 34, 42), 7, DETAIL)
    line(s, c, [(6, 22), (46, 22)], BOLD)
    line(s, c, [(6, 15), (30, 15)], DETAIL)
