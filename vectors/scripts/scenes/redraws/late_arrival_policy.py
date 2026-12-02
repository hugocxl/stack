from scenes.redraws._s4 import *

DESCRIPTION = "A desk clock shows its minute hand past the start mark beside a reservation ticket lying flat."


def draw(s):
    t = ticket(s, G(30, 100, 0), 120, 56, 1.5)
    lines(s, t, 10, 40, [48, 36], 7, EDGE)
    lines(s, t, 10, 20, [60], 6)
    for k in range(4):
        path(s, t, [(96 + k*5, 12), (96 + k*5, 44)], DETAIL)
    at = stopwatch.__globals__["F"](0, 30, 34)
    s.box(-20, 10, 0, 40, 24, 6, 3)
    slab(s, at, oval(0, 0, 32, 32, count=64)[:-1], 14)
    for k in range(12):
        a = radians(90 - k*30)
        s.line([at(26*cos(a), 26*sin(a)), at(30*cos(a), 30*sin(a))], DETAIL)
    path(s, at, arc(0, 0, 22, 90, 30, 10), GUIDE)
    s.line([at(0, 0), at(0, 15)], EDGE)
    a = radians(90 - 84)
    s.line([at(0, 0), at(25*cos(a), 25*sin(a))], BOLD)
    circle(s, at, 0, 0, 2, EDGE)
