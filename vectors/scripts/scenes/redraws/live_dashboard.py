from scenes.redraws._s4 import *

DESCRIPTION = "Three differently shaped gauges, a round dial, a bar meter and a trend screen, rise from one control deck."


def draw(s):
    s.box(0, 0, 0, 200, 80, 14, 5)
    d = G(0, 80, 14)
    for k in range(6):
        rect(s, d, 12 + k*14, 14, 10, 10, 2, DETAIL)
    for k in range(3):
        s.box(120 + k*24, 12, 14, 14, 14, 4, 3)
    s.box(0, 0, 14, 200, 22, 64, 4)
    f = F(0, 22, 14)
    circle(s, f, 34, 32, 22, EDGE)
    for k in range(9):
        a = radians(200 - k*27.5)
        path(s, f, [(34 + 16*cos(a), 32 + 16*sin(a)), (34 + 19*cos(a), 32 + 19*sin(a))], DETAIL)
    path(s, f, [(34, 32), (48, 44)], BOLD)
    for k in range(6):
        rect(s, f, 72 + k*9, 10, 6, 8 + k*7, 1, DETAIL if k < 4 else EDGE)
    rect(s, f, 134, 10, 56, 44, 3, EDGE)
    path(s, f, [(138, 20), (148, 28), (158, 24), (168, 38), (178, 34), (186, 46)], BOLD)
