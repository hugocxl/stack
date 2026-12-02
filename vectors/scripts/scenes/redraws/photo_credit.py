from geometry import BOLD, DETAIL
from scenes.redraws._s6 import panel, picture

DESCRIPTION = "A framed photograph hangs on a wall above a small caption plaque, the credit line in bold."


def draw(s):
    wall = panel(s, -14, 0, -10, 132, 108, 3)
    wall.line([(0, 10), (132, 10)], DETAIL)
    f = panel(s, 0, 6, 26, 84, 64, 5, 1)
    f.box(5, 5, 74, 54, 0, DETAIL)
    picture(f, 10, 10, 64, 44)
    p = panel(s, 64, 6, 6, 34, 14, 2.4, 1.5)
    p.line([(5, 9), (22, 9)], BOLD)
    p.line([(5, 5), (28, 5)], DETAIL)
