from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, rod, top

DESCRIPTION = "A marked student worksheet lies flat under a mortarboard header with ticked answers, a teacher's red pencil across it and a star badge."


def draw(s):
    p = top(s, 0, 120, 0)
    p.plate([(0, 0), (92, 0), (92, 120), (0, 120)], 1.2)
    p.loop([(30, 104), (46, 110), (62, 104), (46, 98)], EDGE)
    p.line([(36, 101), (36, 96), (56, 96), (56, 101)], EDGE)
    for i in range(5):
        v = 82 - i*14
        p.line([(10, v), (60, v)], DETAIL)
        p.glyph("check" if i != 2 else "x", 72, v + 2, 4, BOLD)
    rod(s, (14, 28, 4), (84, 28, 4), 2.6)
    s.line([(14, 26, 4), (8, 28, 3), (14, 30, 4)], EDGE)
    badge(s, "star", 96, 124, 14, 12)
