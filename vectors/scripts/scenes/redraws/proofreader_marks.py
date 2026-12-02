from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import hcyl, sheet

DESCRIPTION = "A fountain pen lies on a typeset galley marked with a caret, a delete loop and margin ticks in bold."


def draw(s):
    f = sheet(s, 0, 0, 0, 84, 108, .8)
    for j in range(12):
        f.line([(10, 10 + j*7.5), (64 - (j % 4)*6, 10 + j*7.5)], DETAIL)
    f.line([(30, 33), (33, 28), (36, 33)], BOLD)
    f.line([(40, 47.5), (52, 47.5)], BOLD)
    f.line([(52, 47.5), (55, 44), (58, 47.5), (55, 50), (52, 47.5)], BOLD)
    f.line([(66, 47.5), (78, 47.5)], BOLD)
    f.line([(66, 31), (74, 31), (72, 28)], BOLD)
    hcyl(s, 20, 96, 2.2, 3.4, 52, "x")
    hcyl(s, 72, 96, 2.2, 2.6, 10, "x")
    s.line([(82, 96, 2.2), (88, 96, .8)], EDGE)
