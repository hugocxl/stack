from scenes.redraws._s4 import *

DESCRIPTION = "Two incoming lanes merge on a paved apron before a gate booth whose striped boom barrier is raised."


def draw(s):
    s.box(0, -50, 0, 200, 100, 3, 3)
    g = G(0, 0, 3)
    for y in (-26, 26):
        path(s, g, smooth([(6, -y), (50, -y), (90, -y*.3), (120, 0)], 4), DETAIL, dashed=True)
    arrow2d(s, g, [(126, 0), (190, 0)], EDGE, 7)
    path(s, g, [(10, 0), (60, 0)], GUIDE)
    s.box(130, -48, 3, 34, 26, 48, 3)
    f = F(130, -22, 3)
    rect(s, f, 5, 22, 24, 18, 2, DETAIL)
    rect(s, f, 5, 4, 24, 12, 1, GUIDE)
    s.box(126, -52, 51, 42, 34, 5, 2)
    s.box(140, -16, 3, 14, 12, 30, 2)
    s.box(143, -18, 30, 8, 16, 6, 2)
    s.tube([(147, -10, 36), (147, 52, 110)], 3.2, BOLD)
    for k in range(1, 6, 2):
        a0, a1 = k/6, (k + 1)/6
        s.line([(147, -10 + 62*a0, 36 + 74*a0), (147, -10 + 62*a1, 36 + 74*a1)], BOLD)
    s.box(140, 40, 3, 14, 12, 22, 2)
