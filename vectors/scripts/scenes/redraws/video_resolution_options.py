from geometry import rounded
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, front, top

DESCRIPTION = "A television shows a small picture frame inside a full-screen frame, and a remote lies in front with its resolution key pressed."


def draw(s):
    for x in (16, 124):
        s.box(x - 10, -24, 0, 20, 28, 3, 2)
        s.box(x - 2, -10, 3, 4, 4, 10, 1)
    tv = front(s, 0, 0, 12)
    tv.plate(rounded(0, 0, 140, 84, 4), 6)
    g = tv.at(5, 5)
    g.rect(0, 0, 130, 74, 2, DETAIL)
    g.rect(8, 8, 114, 58, 1.5, EDGE, dashed=True)
    g.rect(40, 24, 50, 28, 1.5, BOLD)
    g.line([(40, 30), (54, 44), (64, 36), (76, 48), (90, 34)], DETAIL)
    rem = top(s, 56, 72, 0)
    rem.plate(rounded(0, 0, 50, 18, 7), 5)
    rem.circle(12, 9, 4, DETAIL)
    for i in range(3):
        rem.circle(24 + i*6, 12, 1.4, DETAIL)
        rem.circle(24 + i*6, 6, 1.4, DETAIL)
    rem.key(41, 5, 6, 8, 1.6, 2, BOLD)
