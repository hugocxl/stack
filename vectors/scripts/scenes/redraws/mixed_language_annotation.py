from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A printed page lies on the desk with a sticky note pressed onto it, its two handwritten rows in visibly different scripts, and a pen beside it.'


def draw(s):
    p = top(s, 0, 110, 0)
    p.raised(rr(84, 108, 1), 1.2)
    pg = p.at(0, 0, 1.2)
    pg.rules(8, 96, [60, 66, 52, 64, 58, 40, 62, 56, 48, 60, 30], 7.5)
    n = pg.at(34, 26, 0)
    nt = n.raised(rr(52, 46, 1.2), 2.2, BOLD)
    nt.line([(0, 30), (8, 46)], GUIDE)
    pts = []
    for i in range(40):
        t = i/39
        pts.append((6 + 38*t, 34 + 2.6*sin(t*28) + (1.2 if (i//6) % 2 else 0)))
    nt.line(pts, EDGE)
    for k in range(4):
        x = 6 + k*10.5
        nt.line([(x, 20), (x + 7, 20)], EDGE)
        nt.line([(x + 3.5, 23), (x + 3.5, 13)], EDGE)
        nt.line([(x + 1, 16), (x + 6, 16)], EDGE) if k % 2 else nt.line([(x + 1, 14), (x + 6, 18)], EDGE)
    nt.line([(6, 7), (30, 7)], GUIDE)
    s.tube([(100, 80, 2), (100, 0, 2)], 2.6)
    s.tube([(100, 80, 2), (100, 86, 2)], .9)
