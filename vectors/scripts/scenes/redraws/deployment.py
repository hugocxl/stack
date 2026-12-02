from geometry import BOLD, DETAIL, EDGE, GUIDE
from scenes.redraws._kit import arrow
from scenes.redraws._s2 import front, line, side

DESCRIPTION = "A sealed software carton rises out of an open launch hatch, an upward arrow leading it."


def draw(s):
    s.box(-30, -30, 0, 100, 100, 6, 4)
    s.face([(-6, -6, 6), (46, -6, 6), (46, 46, 6), (-6, 46, 6)], DETAIL)
    s.line([(-6, 46, 6), (-6, 46, 4), (46, 46, 4), (46, -6, 4), (46, -6, 6)], DETAIL)
    for x, y in ((0, 40), (40, 40), (40, 0)):
        s.line([(x, y, 6), (x, y, 26)], GUIDE, True)
    s.box(0, 0, 30, 40, 40, 34, 2)
    s.line([(20, 0, 64), (20, 40, 64), (20, 40, 30)], DETAIL)
    face = front(0, 40, 30)
    line(s, face, [(8, 16), (4, 12), (8, 8)], EDGE)
    line(s, face, [(14, 6), (18, 18)], EDGE)
    line(s, face, [(24, 16), (28, 12), (24, 8)], EDGE)
    arrow(s, [(20, 20, 68), (20, 20, 98)], BOLD, head=8)
