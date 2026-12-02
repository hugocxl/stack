from math import exp

from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import front, line, plate

DESCRIPTION = "A row of bars on a plinth rises in an S-shaped staircase and levels off, traced along their tops by a bold curve."


def cdf(u):
    return 1/(1 + exp(-(u - 50)/10))


def draw(s):
    s.box(-4, 0, 0, 118, 20, 5, 3)
    for i in range(11):
        x = 2 + i*10
        h = 4 + 70*cdf(x + 4)
        s.box(x, 6, 5, 8, 8, h, 1, DETAIL if i != 5 else EDGE)
    face = front(0, 14.1, 5)
    line(s, face, [(u, 4 + 70*cdf(u)) for u in range(0, 113, 2)], BOLD)
