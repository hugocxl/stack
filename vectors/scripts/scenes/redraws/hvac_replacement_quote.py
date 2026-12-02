from scenes.redraws._s4 import *
from scenes.redraws._sf import currency

DESCRIPTION = "An outdoor air-conditioning condenser with a finned casing and a top fan grille carries a hanging price tag."


def draw(s):
    s.box(-4, -4, 0, 92, 92, 5, 3)
    s.box(0, 0, 5, 84, 84, 64, 4)
    top = G(0, 84, 69)
    for r in (34, 26, 18):
        circle(s, top, 42, 42, r, DETAIL)
    circle(s, top, 42, 42, 6, EDGE)
    for a in (20, 140, 260):
        path(s, top, [(42 + 6*cos(radians(a)), 42 + 6*sin(radians(a))),
                      (42 + 30*cos(radians(a + 28)), 42 + 30*sin(radians(a + 28)))], DETAIL)
    front, side = F(0, 84, 5), R(84, 84, 5)
    for k in range(13):
        u = 8 + k*5.6
        path(s, front, [(u, 8), (u, 56)], DETAIL)
        path(s, side, [(u, 8), (u, 56)], DETAIL)
    rect(s, side, 6, 4, 72, 56, 2, GUIDE)
    s.line([(84, 76, 66), (84, 70, 60), (84, 64, 38)], EDGE)
    t = R(84.5, 68, 12)
    out = [(0, 26), (5, 32), (11, 32), (16, 26), (16, 0), (0, 0)]
    slab(s, t, out, 1.5, BOLD)
    circle(s, t, 8, 27, 1.8, EDGE)
    currency(s, t, 4.6, BOLD)
    t2 = lambda u, v: t(u + 8, v + 13)
    currency(s, t2, 5.5, BOLD)
    lines(s, t, 3, 5, [10], 4, DETAIL)
