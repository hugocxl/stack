from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import front, line


DESCRIPTION = "Two identical taped software cartons sit on matching pallets, joined by a thick equals sign lying on the floor between them."


def carton(s, x, ink=EDGE):
    for y in (0, 18, 36):
        s.box(x, y, 0, 52, 6, 4, .5, DETAIL)
    s.box(x, 0, 4, 52, 42, 3, .5)
    s.box(x + 4, 4, 7, 44, 34, 34, 1.5, ink)
    s.line([(x + 26, 4, 41), (x + 26, 38, 41), (x + 26, 38, 7)], DETAIL)
    f = front(x + 4, 38, 7)
    line(s, f, [(12, 14), (8, 18), (12, 22)], EDGE)
    line(s, f, [(19, 13), (24, 23)], EDGE)
    line(s, f, [(32, 14), (36, 18), (32, 22)], EDGE)


def draw(s):
    carton(s, 0)
    for y in (12, 24):
        s.box(62, y, 0, 18, 6, 4, 1.5, BOLD)
    carton(s, 90)
