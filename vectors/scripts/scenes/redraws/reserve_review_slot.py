from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import desk_pad, line, rrect
from scenes.redraws._s7 import magnifier_flat

DESCRIPTION = "A magnifier lies across a ring-bound desk calendar, its lens picking out one outlined time block in the week grid."


def draw(s):
    page = desk_pad(s)
    line(s, page, [(10, 82), (40, 82)], EDGE)
    for c in range(5):
        for r in range(4):
            u, v = 8 + c*15, 10 + r*16
            rrect(s, page, u, v, 12, 12, 1.5, DETAIL)
            if (c, r) in ((1, 2), (3, 0), (0, 0)):
                line(s, page, [(u + 3, v + 6), (u + 9, v + 6)], DETAIL)
    rrect(s, page, 53, 26, 12, 12, 1.5, BOLD)
    line(s, page, [(55.5, 32), (62.5, 32)], BOLD)
    magnifier_flat(s, page, 59, 32, 13, handle=(1, -1.2), length=24)
