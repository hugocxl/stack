from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, front, hcyl, wedge

DESCRIPTION = "A video camera on a tripod records a lectern on stage, its red record light in bold."


def draw(s):
    block(s, -10, -10, 0, 70, 50, 6, 1)
    block(s, 6, 4, 6, 36, 26, 60)
    front(s, 6, 30, 6).box(5, 8, 26, 44, 1, DETAIL)
    top = wedge(s, 2, 0, 66, 44, 34, 4, 12)
    top.raise_(6, 8, 32, 20, .6)
    for dx, dy in ((-14, -6), (14, -6), (0, 14)):
        s.tube([(100 + dx, 70 + dy, 0), (100, 70, 54)], 1.3, EDGE)
    block(s, 92, 64, 54, 16, 12, 4, 1)
    hcyl(s, 100, 34, 70, 9, 16, "y")
    block(s, 86, 50, 58, 28, 40, 24, 4)
    s.disk(110, 84, 82, 2.4, 2.4, 2, BOLD)
