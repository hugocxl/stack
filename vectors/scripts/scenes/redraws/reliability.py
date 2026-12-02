from geometry import BOLD, DETAIL, EDGE, GUIDE
from scenes.redraws._kit import arrow
from scenes.redraws._s2 import front, line

DESCRIPTION = "A deck spans two stout piers, a weight on its midspan shown spreading its load down into both supports."


def draw(s):
    for x in (0, 96):
        s.box(x - 4, -4, 0, 32, 48, 5, 2, DETAIL)
        s.box(x, 0, 5, 24, 40, 38, 2)
        f = front(x, 40, 5)
        for v in (10, 20, 30):
            line(s, f, [(3, v), (21, v)], DETAIL)
    s.box(-8, -2, 43, 136, 44, 8, 2)
    f = front(-8, 42, 43)
    for k in range(9):
        line(s, f, [(8 + k*15, 2), (8 + k*15, 6)], DETAIL)
    s.box(50, 8, 51, 20, 24, 18, 2, BOLD)
    for x in (54, 66):
        s.line([(x, 20, 82), (x, 20, 72)], EDGE)
        s.line([(x - 3, 20, 75), (x, 20, 72), (x + 3, 20, 75)], EDGE)
