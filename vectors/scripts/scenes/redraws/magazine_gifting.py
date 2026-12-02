from scenes.redraws._s4 import *

DESCRIPTION = "A glossy magazine lies tied with a crossing ribbon finished in a tall bow."


def draw(s):
    s.box(0, 0, 0, 110, 140, 6, 2)
    c = G(0, 140, 6)
    rect(s, c, 8, 30, 94, 76, 2, DETAIL)
    photo(s, c, 8, 30, 94, 76, GUIDE, frame=False)
    rect(s, c, 8, 112, 60, 16, 2, EDGE)
    lines(s, c, 8, 18, [50], 6)
    s.box(66, -0.5, 0, 12, 141, 6.8, .5, BOLD)
    s.box(-0.5, 64, 0, 111, 12, 6.8, .5, BOLD)
    for d in (-1, 1):
        s.tube([(72, 70, 7), (72 + d*20, 70, 22), (72 + d*24, 70, 14), (72, 70, 8)], 2.2, BOLD)
    s.tube([(72, 70, 7), (66, 70, 0.5 + 6.8)], 2.2, BOLD) if False else None
    s.disk(72, 70, 6.8, 4, 4, 4, BOLD)
