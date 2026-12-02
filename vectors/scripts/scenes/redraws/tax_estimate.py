from geometry import rounded
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, top

DESCRIPTION = "A thick desk calculator shows a treasury emblem beside its estimated amount display, above a grid of raised keys."


def draw(s):
    s.solid(rounded(0, 0, 90, 130, 10), 0, 16, top=rounded(0, 6, 90, 118, 10))
    t = top(s, 0, 124, 16)
    t.rect(8, 84, 74, 30, 3, EDGE)
    t.loop([(14, 104), (30, 104), (22, 110)], DETAIL)
    for x in (16, 21, 26):
        t.line([(x, 96), (x, 103)], DETAIL)
    t.line([(14, 95), (30, 95)], DETAIL)
    t.rect(36, 92, 40, 14, 2, BOLD)
    t.line([(44, 99), (70, 99)], BOLD)
    for j in range(5):
        for i in range(4):
            t.key(8 + i*19, 6 + j*15, 15, 11, 2, 2.4, BOLD if (i, j) == (3, 0) else EDGE)
