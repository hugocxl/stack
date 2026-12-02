from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import front, line, rows, side
from scenes.redraws._s7 import drawer_cabinet

DESCRIPTION = "The middle drawer of a three-drawer module cabinet slides out of line, a tall two-ended reorder arrow printed on the cabinet's side."


def draw(s):
    def contents(z, y0, y1):
        for k in range(3):
            s.box(10 + k*16, y0 + 8, z, 12, y1 - y0 - 12, 6, 1.5, DETAIL)

    f, drawer = drawer_cabinet(s, w=70, d=60, drawers=3, dh=24, out=1, pull=30, contents=contents)
    rows(s, front(3, 60, 0), 8, 14, (24,), 6)
    rows(s, front(3, 60, 0), 8, 62, (24,), 6)
    sd = side(70, 60, 0)
    line(s, sd, [(30, 10), (30, 66)], BOLD)
    line(s, sd, [(25, 15), (30, 10), (35, 15)], BOLD)
    line(s, sd, [(25, 61), (30, 66), (35, 61)], BOLD)
