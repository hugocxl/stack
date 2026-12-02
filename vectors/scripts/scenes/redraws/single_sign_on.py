from geometry import rounded
from scenes.redraws._kit import arrow
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, front, ring_plate, top

DESCRIPTION = "One key lies on the desk with three guide lines branching from it to three small app screens standing in a row."


def draw(s):
    for i in range(3):
        x = i*60
        s.box(x + 6, -14, 0, 36, 18, 4, 2)
        f = front(s, x, 0, 4)
        f.plate(rounded(0, 0, 48, 36, 4), 4)
        f.line([(0, 28), (48, 28)], DETAIL)
        f.circle(5, 32, 1, DETAIL)
        f.rules(6, 20, [30, 22], 6, GUIDE)
    for i in range(3):
        arrow(s, [(84, 104, 0), (84, 64, 0), (24 + i*60, 64, 0), (24 + i*60, 10, 0)], DETAIL, 5)
    k = top(s, 50, 140, 0)
    ring_plate(k, 12, 12, 12, 5, 3, BOLD)
    k.plate([(24, 9), (70, 9), (70, 15), (24, 15)], 3, BOLD)
    k.plate([(56, 15), (62, 15), (62, 22), (56, 22)], 3, BOLD)
    k.plate([(64, 15), (70, 15), (70, 20), (64, 20)], 3, BOLD)
