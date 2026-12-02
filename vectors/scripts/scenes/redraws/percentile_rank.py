from math import exp
from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, slab

DESCRIPTION = "A bell-curve histogram of wooden blocks stands on a base, one bar near the top percentile in bold with a flag."


def draw(s):
    base = slab(s, 0, 0, 0, 132, 36, 5, 3)
    base.line([(4, 30), (128, 30)], DETAIL, dashed=True)
    for i in range(11):
        h = 6 + 62*exp(-((i - 5)/2.6)**2)
        block(s, 6 + i*11.4, 10, 5, 9, 16, h, 0, BOLD if i == 8 else EDGE)
    h = 6 + 62*exp(-((8 - 5)/2.6)**2)
    x = 6 + 8*11.4 + 4.5
    s.line([(x, 18, 5 + h), (x, 18, 5 + h + 28)], BOLD)
    s.face([(x, 18, 5 + h + 28), (x + 16, 18, 5 + h + 28), (x + 12, 18, 5 + h + 23), (x + 16, 18, 5 + h + 18), (x, 18, 5 + h + 18)], BOLD)
