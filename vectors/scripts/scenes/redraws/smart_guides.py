from geometry import rounded
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, rod, top

DESCRIPTION = "A drawing tablet lies flat with a selected shape held by four corner handles where two dotted alignment guides cross, its pen beside it."


def draw(s):
    t = top(s, 0, 100, 0)
    t.plate(rounded(0, 0, 150, 100, 8), 6)
    t.rect(8, 8, 134, 84, 3, DETAIL)
    t.line([(10, 50), (140, 50)], DETAIL, dashed=True)
    t.line([(75, 10), (75, 90)], DETAIL, dashed=True)
    t.rect(55, 36, 40, 28, 0, BOLD)
    for x, y in ((55, 36), (95, 36), (55, 64), (95, 64)):
        t.key(x - 3, y - 3, 6, 6, 1.4, .6)
    t.circle(75, 50, 2, BOLD)
    rod(s, (40, 112, 0), (130, 112, 0), 2.6)
    s.line([(40, 110, 0), (32, 112, 0), (40, 114, 0)], EDGE)
