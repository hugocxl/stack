from scenes.redraws._s4 import *

DESCRIPTION = "A tagged release package is cast inside a clear resin block, sealed so it can never be opened or changed."


def draw(s):
    s.box(-6, -6, 0, 132, 112, 6, 3)
    x0, y0, z0, W = 0, 0, 6, 120
    for a, b in (((0, 0, 0), (0, 0, 1)), ((W, 0, 0), (W, 0, 1)), ((0, 100, 0), (0, 100, 1)), ((W, 100, 0), (W, 100, 1))):
        pass
    for zz in (z0, z0 + 96):
        s.line([(0, 0, zz), (W, 0, zz), (W, 100, zz), (0, 100, zz), (0, 0, zz)], EDGE if zz > z0 else GUIDE)
    s.box(30, 26, 26, 60, 48, 44, 2)
    for k in (-4, 4):
        s.line([(60 + k, 26, 70), (60 + k, 74, 70), (60 + k, 74, 58)], DETAIL)
    f = F(30, 74, 26)
    rect(s, f, 8, 8, 26, 16, 1.5, DETAIL)
    path(s, f, [(14, 18), (11, 16), (14, 14)], EDGE)
    path(s, f, [(26, 18), (29, 16), (26, 14)], EDGE)
    path(s, f, [(22, 19), (18, 13)], EDGE)
    t = tag(s, R(90, 64, 34), 22, 12, .8, EDGE)
    for (px, py) in ((0, 100), (W, 100), (W, 0)):
        s.line([(px, py, z0), (px, py, z0 + 96)], EDGE)
    s.line([(0, 0, z0), (0, 0, z0 + 96)], GUIDE)
    s.line([(0, 100, z0 + 96), (W, 100, z0 + 96), (W, 0, z0 + 96)], BOLD)
    s.line([(0, 100, z0 + 96), (0, 100, z0), (W, 100, z0), (W, 100, z0 + 96)], BOLD)
    s.line([(W, 100, z0), (W, 0, z0), (W, 0, z0 + 96)], BOLD)
    s.line([(6, 100, z0 + 88), (22, 100, z0 + 72)], GUIDE)
    s.line([(14, 100, z0 + 90), (26, 100, z0 + 78)], GUIDE)
