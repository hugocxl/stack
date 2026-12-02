from math import exp

from scenes.redraws._s3 import BOLD, EDGE

DESCRIPTION = "A grid of square measurement columns rises to a concentrated peak near one corner of its base plate."


def draw(s):
    n, c, g = 9, 10, 2
    size = n*(c + g) + g
    s.box(0, 0, 0, size, size, 4, 2)
    for j in range(n):
        for i in range(n):
            d = (i - 5.5)**2 + (j - 5)**2
            h = 3 + 62*exp(-d/4)
            peak = (i, j) == (6, 5)
            s.box(g + i*(c + g), g + j*(c + g), 4, c, c, h, .8, ink=BOLD if peak else EDGE)
