from scenes.redraws._s4 import *

DESCRIPTION = "A vernier caliper stands over a machined block, its fixed jaw and bold sliding jaw closed on the block's two sides."


def draw(s):
    s.box(30, 0, 0, 70, 44, 34, 2)
    top = G(30, 44, 34)
    circle(s, top, 50, 30, 7, EDGE)
    circle(s, top, 50, 30, 4.5, DETAIL)
    fr = F(30, 44, 0)
    rect(s, fr, 6, 6, 58, 22, 2, GUIDE)
    for u in (14, 56):
        circle(s, fr, u, 17, 3, DETAIL)
    s.box(-10, 18, 42, 230, 8, 12, 2)
    f = F(-10, 26, 42)
    for k in range(50):
        u = 130 + k*1.8
        if u < 226:
            path(s, f, [(u, 12), (u, 9 if k % 5 else 6)], DETAIL)
    s.box(20, 18, 0, 10, 8, 54, 2)
    s.box(14, 18, 54, 10, 8, 14, 2)
    s.box(100, 18, 0, 10, 8, 54, 2, BOLD)
    s.box(106, 18, 54, 10, 8, 14, 2, BOLD)
    s.box(94, 14, 36, 46, 16, 24, 3, BOLD)
    sl = F(94, 30, 36)
    rect(s, sl, 4, 4, 38, 7, 1.5, DETAIL)
    for k in range(11):
        path(s, sl, [(6 + k*3.4, 20), (6 + k*3.4, 16 if k % 5 else 13)], EDGE)
    s.box(118, 30, 30, 10, 6, 6, 3)
