from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, accordion

DESCRIPTION = "An open workbook lists three shape-marked questions on its left page and the matching completed answers on its right."


def mark(f, kind, x, y, ink=EDGE):
    if kind == 0:
        f.circle(x, y, 3, ink)
    elif kind == 1:
        f.loop([(x - 3, y - 3), (x + 3, y - 3), (x + 3, y + 3), (x - 3, y + 3)], ink)
    else:
        f.loop([(x - 3.4, y - 3), (x + 3.4, y - 3), (x, y + 3.4)], ink)


def draw(s):
    s.box(-4, -4, 0, 128, 108, 4, 3)
    (left, right), _ = accordion(s, 0, 0, 4, 2, 60, 100, -6)
    left.rules(8, 90, [30, 22], 5, DETAIL)
    right.rules(8, 90, [30, 22], 5, DETAIL)
    for i in range(3):
        v = 66 - i*22
        mark(left, i, 10, v)
        left.rules(18, v + 2, [32, 26], 5, GUIDE)
        mark(right, i, 10, v)
        right.rect(18, v - 4, 34, 9, 1.5, DETAIL)
        right.line([(21, v), (21 + 6 + i*5, v + 2), (32 + i*3, v - 2), (46, v + 1)], BOLD if i == 2 else EDGE)
