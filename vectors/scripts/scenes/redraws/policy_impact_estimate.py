from geometry import BOLD, DETAIL
from scenes.redraws._s6 import binder, panel

DESCRIPTION = "A policy binder has a chart page pulled up from its rings, its tallest estimate bar in bold."


def draw(s):
    c = binder(s, 0, 0, 0, tabs=(0, 2))
    p = panel(s, 6, 12, 50, 44, 52, .8)
    p.line([(5, 6), (39, 6)], DETAIL)
    for i, h in enumerate((14, 22, 30, 38)):
        p.box(7 + i*8.5, 6, 6, h, 0, BOLD if i == 3 else DETAIL)
    c.box(10, 46, 36, 18, 1.5)
    c.rows(14, 58, (26, 18), 5)
