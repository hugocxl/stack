from geometry import BOLD, EDGE
from scenes.redraws._s6 import block, turned

DESCRIPTION = "A laboratory flask holds a first test batch beside a rack of test tubes, the liquid line in the flask in bold."


def draw(s):
    rack = block(s, 60, 10, 30, 76, 22, 3, 1)
    for x in (62, 130):
        block(s, x, 12, 0, 4, 18, 30)
    block(s, 60, 10, 0, 76, 22, 3, 1)
    for i in range(4):
        x = 72 + i*17
        turned(s, [(.1, 6), (4, 7), (5, 10), (5, 52), (5.6, 53)], x, 21, -2)
        rack.oval(x - 60, 11, 6.2, 6.2, EDGE)
    turned(s, [(.1, 0), (26, 0), (28, 3), (26, 12), (11, 40), (8, 46), (8, 64), (10, 66)], 20, 40, 0)
    s.line([(20 + 21*__import__("math").cos(a/57.3), 40 + 21*__import__("math").sin(a/57.3), 18) for a in range(-45, 136, 8)], BOLD)
