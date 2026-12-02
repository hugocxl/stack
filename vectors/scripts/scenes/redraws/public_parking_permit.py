from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, panel

DESCRIPTION = "A street parking sign on its post shows a bold P, with a permit-holders plate fixed below it."


def draw(s):
    block(s, -10, -10, 0, 24, 24, 4, 2)
    block(s, -2, -2, 4, 8, 8, 120)
    f = panel(s, -24, 6.5, 74, 56, 52, 2, 3)
    f.box(4, 4, 48, 44, 2, DETAIL)
    p = [(18, 12), (18, 40), (32, 40), (38, 34), (38, 30), (32, 25), (18, 25)]
    f.line(p, BOLD)
    g = panel(s, -24, 6.5, 46, 56, 24, 2, 2)
    g.box(6, 6, 16, 12, 1.5, EDGE)
    g.rows(28, 16, (20, 16), 6)
    for zz in (100, 58):
        s.line([(-2, 7, zz), (6, 7, zz)], DETAIL)
