from math import cos, radians, sin
from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import Face, block, hcyl

DESCRIPTION = "A stopwatch stands beside a histogram of timing blocks, its hand and the slowest bar in bold."


def draw(s):
    for i, h in enumerate((10, 24, 34, 28, 18, 12, 8, 14)):
        block(s, 54 + i*12, 20, 0, 10, 14, h, 0, BOLD if i == 7 else EDGE)
    hcyl(s, 22, 20, 34, 32, 10, "y")
    block(s, 18, 22, 66, 8, 6, 6, 1)
    block(s, 15, 21, 72, 14, 8, 4, 2)
    f = Face(s, (22, 30, 34), (1, 0, 0), (0, 0, 1))
    f.oval(0, 0, 27, 27, DETAIL)
    for a in range(0, 360, 30):
        f.line([(23*cos(radians(a)), 23*sin(radians(a))), (26*cos(radians(a)), 26*sin(radians(a)))], DETAIL)
    f.line([(0, 0), (16*cos(radians(30)), 16*sin(radians(30)))], BOLD)
    f.oval(0, 0, 2, 2, BOLD)
