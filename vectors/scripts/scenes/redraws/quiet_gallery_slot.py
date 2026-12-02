from geometry import DETAIL
from scenes.redraws._s6 import badge, block, panel, picture

DESCRIPTION = "An empty gallery bench faces a single framed painting on the wall, with a moon badge for the quiet hour."


def draw(s):
    panel(s, -20, 0, 0, 160, 110, 3)
    f = panel(s, 20, 6, 40, 80, 56, 5, 1)
    picture(f, 6, 6, 68, 44)
    p = panel(s, 104, 4, 50, 14, 8, 1.4, 1)
    p.line([(3, 4), (11, 4)], DETAIL)
    for x in (24, 92):
        block(s, x, 70, 0, 6, 22, 18)
    block(s, 18, 68, 18, 86, 26, 5, 2)
    badge(s, "moon", 130, 100, 20, 13)
