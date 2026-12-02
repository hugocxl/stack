from scenes.redraws._s4 import *

DESCRIPTION = "A universal travel adapter shows a round three-pin socket on its face and a flat-pin plug lined up to enter it."


def draw(s):
    s.box(0, 0, 0, 74, 62, 62, 9)
    f = F(0, 62, 0)
    rect(s, f, 7, 7, 60, 48, 7, DETAIL)
    circle(s, f, 37, 31, 18, EDGE)
    for u, v in ((30, 36), (44, 36), (37, 23)):
        rect(s, f, u - 2, v - 3, 4, 6, 1.4, EDGE)
    side = R(74, 62, 0)
    for k in range(2):
        rect(s, side, 12 + k*20, 46, 12, 5, 1.5, DETAIL)
    rect(s, side, 10, 10, 40, 6, 3, DETAIL)
    for u in (24, 50):
        s.box(u - 3, -14, 28, 6, 14, 2, .5)
    s.box(18, 96, 16, 38, 26, 30, 6, BOLD)
    pf = F(18, 96, 16)
    for u in (12, 26):
        s.box(18 + u - 2, 84, 16 + 16, 4, 12, 7, .8)
    s.tube([(37, 122, 31), (37, 150, 31), (50, 170, 20)], 4)
    for u in (30, 44):
        s.line([(u, 62, 36), (u, 84, 36)], GUIDE, dashed=True)
