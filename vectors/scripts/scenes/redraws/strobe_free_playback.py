from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, player

DESCRIPTION = "A flat-screen player shows a play triangle above its control bar, and a slash badge stands over its raised flash-effects key."


def draw(s):
    g = player(s, 0, 0, 0, 150, 88)
    g.line([(0, 30), (34, 60), (60, 42), (90, 66), (140, 30)], GUIDE)
    g.loop([(60, 30), (60, 56), (84, 43)], BOLD)
    g.line([(4, 8), (100, 8)], DETAIL)
    k = g.key(110, 3, 18, 11, 2, 2)
    k.line([(121, 13), (115, 8), (121, 8), (116, 4)], EDGE)
    badge(s, "slash", 124, 8, 36, 11)
