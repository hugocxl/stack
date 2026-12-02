from math import exp

from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import front, line, slab

DESCRIPTION = "A smooth density ridge stands on a board above a row of sample pegs clustered along its baseline."

SAMPLES = (14, 26, 33, 38, 41, 44, 47, 49, 52, 55, 58, 63, 70, 84, 97)


def density(u):
    return 6 + 52*exp(-((u - 48)/16)**2) + 14*exp(-((u - 88)/9)**2)


def draw(s):
    s.box(-6, -10, 0, 122, 48, 5, 3)
    outline = [(u, density(u)) for u in range(0, 111, 3)] + [(110, 0), (0, 0)]
    ridge = front(0, 8, 5)
    slab(s, ridge, outline, 6, EDGE)
    line(s, ridge, [(u, density(u)) for u in range(0, 111, 3)], BOLD)
    for u in SAMPLES:
        s.disk(u, 24, 5, 1.6, 1.6, 6, DETAIL)
