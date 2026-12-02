from scenes.redraws._s4 import *

DESCRIPTION = "A rack patch panel accepts three keyed plugs in its matching ports while one mismatched plug is held outside."


def draw(s):
    for x in (-8, 192):
        s.box(x, -4, 0, 8, 44, 60, 1)
    s.box(0, 0, 10, 192, 30, 40, 3)
    f = F(0, 30, 10)
    rect(s, f, 6, 6, 180, 28, 2, DETAIL)
    for k in range(8):
        u = 16 + k*21
        rect(s, f, u, 14, 13, 11, 1.5, EDGE)
        path(s, f, [(u + 4, 25), (u + 4, 22), (u + 9, 22), (u + 9, 25)], DETAIL)
        circle(s, f, u + 6.5, 30, 1.2, DETAIL)
    for k in (0, 2, 5):
        u = 16 + k*21
        s.box(u + 1, 30, 25, 11, 14, 9, 2)
        s.tube([(u + 6.5, 44, 29.5), (u + 6.5, 60, 29.5), (u + 6.5, 74, 6)], 2)
    u = 16 + 6*21
    s.box(u + 1, 62, 18, 11, 14, 14, 2, BOLD)
    s.box(u + 4, 58, 21, 5, 4, 3, 1, BOLD)
    s.tube([(u + 6.5, 76, 25), (u + 6.5, 92, 25)], 2, BOLD)
    s.line([(u + 6.5, 32, 26), (u + 6.5, 56, 26)], GUIDE, dashed=True)
    badge(s, "x", u + 30, 80, 46, 10)
