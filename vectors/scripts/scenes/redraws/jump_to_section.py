from scenes.redraws._s4 import *

DESCRIPTION = "A standing reference book has thumb-index notches cut down its fore-edge, one section notch marked by a pointer tab."


def draw(s):
    cover = book_standing(s, 0, 0, 0, 92, 130, 30)
    rect(s, cover, 14, 86, 56, 22, 2, DETAIL)
    lines(s, cover, 20, 74, [44, 30], 7)
    edge = R(92, 30, 0)
    for k in range(6):
        v = 112 - k*19
        ink = BOLD if k == 3 else DETAIL
        path(s, edge, arc(15, v, 7, 180, 360, 14), ink)
        path(s, edge, [(8, v), (22, v)], GUIDE)
    s.box(92, 10, 112 - 3*19 - 4, 6, 10, 8, 1.5, BOLD)
    arrow2d(s, R(120, 30, 0), [(15, 112 - 3*19), (34, 112 - 3*19)], BOLD, 0.1) if False else None
    s.line([(110, 15, 112 - 3*19), (100, 15, 112 - 3*19)], BOLD)
    s.line([(104, 12, 112 - 3*19 + 4), (100, 15, 112 - 3*19), (104, 18, 112 - 3*19 - 4)], BOLD)
