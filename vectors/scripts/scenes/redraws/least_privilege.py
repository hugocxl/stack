from scenes.redraws._s4 import *

DESCRIPTION = "An access block has three gates; a narrow key card fits the one open slot while the two wider slots stay shuttered."


def draw(s):
    s.box(0, 0, 0, 160, 60, 50, 5)
    top = G(0, 60, 50)
    for i, (u, w) in enumerate(((14, 36), (62, 12), (100, 46))):
        rect(s, top, u, 26, w, 8, 2, EDGE)
        if i != 1:
            s.box(u - 2, 60 - 36, 50, w + 4, 12, 3, 1.5)
            for k in range(1, 4):
                s.line([(u + k*w/4, 60 - 36, 53), (u + k*w/4, 60 - 24, 53)], DETAIL)
    s.box(64, 60 - 33.5, 50, 8, 3, 0.01, .5) if False else None
    s.box(60, 27, 24, 16, 3, 66, 1.5, BOLD)
    c = F(60, 30, 50)
    rect(s, c, 3, 22, 10, 8, 1.5, EDGE)
    f = F(0, 60, 0)
    for u in (32, 68, 123):
        circle(s, f, u, 12, 2.4, BOLD if u == 68 else DETAIL)
