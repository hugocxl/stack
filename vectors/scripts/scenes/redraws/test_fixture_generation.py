from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, top

DESCRIPTION = "A pad of fixture sheets lies flat, its top sheet ruled into a grid of repeatable test records with one row bold, and a plus badge at its corner."


def draw(s):
    for k in range(4):
        t = top(s, 0, 120, k*1.6)
        t.plate([(0, 0), (96, 0), (96, 112), (88, 120), (0, 120)], 1.6)
    t.grid(6, 10, 84, 96, 4, 8, DETAIL)
    t.rect(6, 58, 84, 12, 0, BOLD)
    for j in range(8):
        for i in range(4):
            t.line([(9 + i*21, 16 + j*12), (9 + i*21 + 8 + (i*3 + j) % 6, 16 + j*12)], GUIDE)
    badge(s, "plus", 100, 124, 14, 12)
