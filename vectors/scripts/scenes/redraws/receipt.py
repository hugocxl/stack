from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, front, tilted

DESCRIPTION = "A countertop receipt printer feeds a printed receipt out of its slot, the total line in bold."


def draw(s):
    r = tilted(s, 24, 12, 40, 52, 70, 20, .6)
    for j in range(8):
        r.line([(6, 64 - j*6), (40 - (j % 3)*8, 64 - j*6)], DETAIL)
        r.line([(44, 64 - j*6), (48, 64 - j*6)], DETAIL)
    r.line([(6, 14), (48, 14)], BOLD)
    r.line([(6, 10), (48, 10)], BOLD)
    t = block(s, 0, 0, 0, 100, 76, 40, 8)
    t.box(20, 10, 60, 4, 1.5, EDGE)
    t.box(24, 40, 52, 26, 4, DETAIL)
    f = front(s, 0, 76, 0)
    f.oval(84, 20, 3, 3, BOLD)
    f.box(12, 10, 30, 8, 2, DETAIL)
