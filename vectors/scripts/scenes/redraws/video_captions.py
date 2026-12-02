from geometry import rounded
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, front

DESCRIPTION = "A flat-screen television on two feet plays a scene with a caption strip, a closed-caption key raised in its control bar."


def draw(s):
    for x in (16, 124):
        s.box(x - 10, -24, 0, 20, 28, 3, 2)
        s.box(x - 2, -10, 3, 4, 4, 10, 1)
    tv = front(s, 0, 0, 12)
    tv.plate(rounded(0, 0, 140, 84, 4), 6)
    g = tv.at(5, 5)
    g.rect(0, 0, 130, 74, 2, DETAIL)
    g.line([(0, 30), (30, 58), (54, 40), (80, 64), (130, 26)], GUIDE)
    g.circle(104, 58, 6, GUIDE)
    g.rect(24, 16, 82, 10, 2, EDGE)
    g.line([(30, 21), (100, 21)], BOLD)
    g.line([(4, 6), (100, 6)], DETAIL)
    k = g.key(108, 2.5, 16, 8, 1.6, 2)
    k.line([(112, 7.5), (114, 7.5)], BOLD)
    k.line([(117, 7.5), (120, 7.5)], BOLD)
    k.line([(112, 5), (118, 5)], BOLD)
    tv.circle(70, 2.5, 1, DETAIL)
