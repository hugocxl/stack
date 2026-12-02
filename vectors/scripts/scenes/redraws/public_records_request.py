from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import badge, block, front, side

DESCRIPTION = "A lidded archive records box with a hand hole and a filled label waits beside a clock badge."


def draw(s):
    block(s, 0, 0, 0, 70, 100, 50, 1)
    block(s, -2, -2, 42, 74, 104, 12, 1)
    f = front(s, -2, 102, 42)
    f.line([(0, 0), (74, 0)], DETAIL)
    sd = side(s, 70, 100, 0)
    sd.box(20, 22, 60, 22, 2, BOLD)
    sd.rows(26, 38, (40, 34, 26), 5)
    fr = front(s, 0, 100, 0)
    fr.box(22, 26, 26, 8, 4, EDGE)
    sd2 = side(s, 72, 102, 42)
    sd2.line([(4, 6), (100, 6)], DETAIL)
    badge(s, "clock", 92, 112, 18, 13)
