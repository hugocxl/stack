from scenes.redraws._s4 import *

DESCRIPTION = "A vernier caliper lies flat with its sliding jaw closed against a machined block, its scales lined up."


def draw(s):
    s.box(70, 30, 0, 64, 40, 24, 2)
    tb = G(70, 70, 24)
    circle(s, tb, 32, 20, 8, EDGE)
    circle(s, tb, 32, 20, 5, DETAIL)
    rect(s, F(70, 70, 0), 6, 6, 52, 12, 2, GUIDE)
    s.box(0, 0, 0, 220, 20, 6, 2)
    t = G(0, 20, 6)
    for k in range(40):
        path(s, t, [(150 + k*1.6, 20), (150 + k*1.6, 15)], GUIDE) if False else None
    for k in range(42):
        u = 140 + k*1.8
    for k in range(30):
        u = 140 + k*2.6
        path(s, t, [(u, 20), (u, 16 if k % 5 else 12)], DETAIL)
    s.box(52, 0, 0, 18, 72, 6, 2)
    s.box(134, -6, 0, 30, 32, 10, 3, BOLD)
    s.box(134, 20, 0, 18, 52, 6, 2, BOLD)
    tt = G(134, 26, 10)
    for k in range(10):
        path(s, tt, [(4 + k*2.4, 4), (4 + k*2.4, 8 if k % 5 else 11)], EDGE)
    s.disk(150, -10, 4, 5, 5, 8)
