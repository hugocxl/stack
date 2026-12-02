from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import ground, line

DESCRIPTION = "A letterpress chase locks up three identical blocks of type, each a raised heading bar over body rows, the middle block set in bold."


def draw(s):
    s.box(0, 0, 0, 96, 120, 8, 2)
    s.box(6, 6, 2, 84, 108, 6.2, 1, DETAIL)
    for i in range(3):
        y = 10 + i*34
        ink = BOLD if i == 1 else EDGE
        s.box(12, y, 8, 72, 28, 3, 1, DETAIL)
        s.box(16, y + 18, 11, 40, 6, 3, 1, ink)
        for k in range(3):
            s.box(16, y + 4 + k*4.5, 11, (60, 54, 44)[k], 2.5, 1.5, .5, DETAIL)
    for y in (2, 112):
        s.box(70, y, 8, 18, 6, 4, 1)
