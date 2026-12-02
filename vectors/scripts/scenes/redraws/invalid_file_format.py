from scenes.redraws._s4 import *

DESCRIPTION = "A memory-card reader has a narrow slot, and the oversized cartridge in front of it cannot fit, with an x badge."


def draw(s):
    s.box(0, 0, 0, 110, 70, 22, 6)
    top = G(0, 70, 22)
    circle(s, top, 96, 58, 2.4, EDGE)
    f = F(0, 70, 0)
    rect(s, f, 30, 9, 50, 4, 1.5, EDGE)
    s.box(10, 96, 0, 90, 56, 10, 3, BOLD)
    t = G(10, 152, 10)
    rect(s, t, 10, 14, 50, 30, 2, DETAIL)
    for k in range(8):
        rect(s, t, 66 + (k % 2)*0, 8 + k*5, 14, 2.6, .8, DETAIL)
    for u in (30, 80):
        s.line([(u, 70, 11), (u, 96, 11)], GUIDE, dashed=True)
    badge(s, "x", 112, 154, 22, 14)
