from math import exp

from scenes.redraws._kit import warning
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, hatch, lean

DESCRIPTION = "A chart board on an easel plots a loss distribution trailing into a long right tail, shaded at its far end, with a warning triangle."


def draw(s):
    s.box(0, -30, 0, 150, 40, 4, 3)
    b = lean(s, 0, 4, 4, 14)
    b.plate([(0, 0), (150, 0), (150, 96), (0, 96)], 5)
    b.line([(10, 10), (140, 10)], EDGE)
    b.line([(10, 10), (10, 88)], EDGE)
    f = lambda x: 10 + 70*exp(-((x - 40)/14)**2) + 8*exp(-(x - 40)/50)*(x > 40)
    b.line([(x, f(x)) for x in range(12, 140, 2)], BOLD)
    for x in range(104, 140, 4):
        b.line([(x, 10), (x, f(x))], DETAIL)
    warning(s, 128, 14, 4, 30)
