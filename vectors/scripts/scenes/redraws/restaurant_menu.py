from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import circle, front, line, plate, rows, side

DESCRIPTION = "A two-panel restaurant menu stands folded at a right angle, a place setting on one panel and dish rows with price marks on the other."


def draw(s):
    w, h = 62, 92
    left = front(-w, 0, 0)
    plate(s, left, 0, 0, w, h, 2, 2)
    right = side(0, 0, 0)
    plate(s, right, 0, 0, w, h, 2, 2)
    rrect_ink = DETAIL
    for p in (left, right):
        line(s, p, [(5, 5), (w - 5, 5), (w - 5, h - 5), (5, h - 5), (5, 5)], DETAIL)
    # Place setting: plate, fork and knife.
    circle(s, left, 31, 56, 13, EDGE)
    circle(s, left, 31, 56, 8, DETAIL)
    line(s, left, [(12, 44), (12, 68)], BOLD)
    for du in (-2.5, 0, 2.5):
        line(s, left, [(12 + du, 62), (12 + du, 69)], BOLD)
    line(s, left, [(50, 44), (50, 69), (52.5, 64), (52.5, 56), (50, 56)], BOLD)
    rows(s, left, 14, 28, (34, 24), 7)
    # Dish rows with price marks.
    line(s, right, [(10, 78), (36, 78)], EDGE)
    for v in (62, 44, 26):
        line(s, right, [(10, v), (36, v)], EDGE)
        line(s, right, [(10, v - 5), (30, v - 5)], DETAIL)
        for k in range(4):
            line(s, right, [(39 + k*3, v), (40 + k*3, v)], DETAIL)
        circle(s, right, 53, v - 1, 2, EDGE)
