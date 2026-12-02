from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import front, line, plate, rrect

DESCRIPTION = "A split-flap locale display shows two rows of digit flaps, the separator flaps swapping a comma and a point between matching groups."


def draw(s):
    s.box(-4, -4, 0, 148, 30, 4, 2, DETAIL)
    s.box(0, 0, 4, 140, 22, 70, 4)
    f = front(0, 22, 4)
    rrect(s, f, 5, 5, 130, 60, 3, DETAIL)
    for row, v in enumerate((38, 10)):
        u = 10
        for k in range(8):
            if k in (2, 5):
                w = 7
            else:
                w = 13
            plate(s, front(u, 22, 4 + v), 0, 0, w, 20, 1.2, 1.2, EDGE)
            p = front(u, 23.3, 4 + v)
            line(s, p, [(0.5, 10), (w - .5, 10)], DETAIL)
            if k in (2, 5):
                comma = (k == 2) == (row == 0)
                if comma:
                    line(s, p, [(4, 6), (2.5, 1)], BOLD)
                else:
                    line(s, p, [(2.5, 3), (4.5, 3), (4.5, 5), (2.5, 5), (2.5, 3)], BOLD)
            u += w + 2
    s.box(130, 6, 74, 6, 6, 10, 1, DETAIL)
