from scenes.redraws._s4 import *

DESCRIPTION = "A tall instrument locker holds a guitar behind its glass door, with a keypad lock lit beside the handle."


def draw(s):
    s.box(0, 0, 0, 80, 50, 150, 3)
    f = F(0, 50, 0)
    rect(s, f, 6, 6, 68, 138, 2, EDGE)
    rect(s, f, 12, 30, 44, 108, 2, DETAIL)
    g = F(0, 40, 0)
    loop(s, g, smooth([(34, 34), (22, 40), (22, 56), (28, 64), (24, 74), (28, 86), (40, 88), (52, 86), (56, 74),
                       (52, 64), (58, 56), (58, 40), (46, 34)], 3, closed=True), EDGE)
    circle(s, g, 40, 64, 5, DETAIL)
    s.box(37, 37, 86, 6, 3, 44, 1)
    s.box(35, 37, 128, 10, 3, 10, 2)
    path(s, g, [(38, 44), (42, 44)], DETAIL)
    s.box(62, 50, 70, 8, 4, 20, 2)
    s.box(60, 50, 98, 12, 4, 24, 2, BOLD)
    kp = F(60, 54, 98)
    for r in range(3):
        for c in range(2):
            circle(s, kp, 3.5 + c*5, 5 + r*5, 1.1, EDGE)
    circle(s, kp, 6, 20, 1.2, BOLD)
    path(s, f, [(16, 132), (30, 120)], GUIDE)
