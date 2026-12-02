from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, top

DESCRIPTION = "A pad of preformatted template sheets lies flat, its top sheet showing a header band and columns, with a plus badge at its corner."


def draw(s):
    for k in range(5):
        t = top(s, 0, 120, k*1.6)
        t.plate([(0, 0), (92, 0), (92, 120), (0, 120)], 1.6)
    t.rect(6, 98, 80, 14, 2, BOLD)
    t.rules(10, 106, [40], 0, EDGE)
    for x in (6, 34, 62):
        t.rect(x, 10, 24, 80, 2, DETAIL)
        t.rules(x + 4, 82, [16, 12, 16, 10, 14, 16, 12], 9, GUIDE)
    badge(s, "plus", 96, 124, 14, 12)
