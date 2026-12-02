from scenes.redraws._kit import arrow
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, top

DESCRIPTION = "A thick stack of densely ruled pages lies beside one small card with just two short lines, a bold arrow leading from stack to card."


def draw(s):
    for k in range(6):
        p = top(s, 0, 110, k*2)
        p.plate([(0, 0), (80, 0), (80, 110), (0, 110)], 2)
    for i in range(14):
        p.line([(8, 100 - i*6.5), (8 + (64 if i % 3 else 52), 100 - i*6.5)], DETAIL)
    c = top(s, 130, 70, 0)
    c.plate([(0, 0), (50, 0), (50, 60), (0, 60)], 2.4, BOLD)
    c.rules(8, 44, [34, 24], 9, EDGE)
    arrow(s, [(86, 55, 0), (124, 40, 0)], BOLD, 7)
