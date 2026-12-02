from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A proofreading copy holder props up a printed page under its line-guide bar, where a sticky note pressed beside one line carries two handwritten rows in visibly different scripts.'


def draw(s):
    b = slab(s, 0, 0, 0, 120, 60, 8, 4)
    b.front.line([(6, 4), (114, 4)], GUIDE)
    tray_ = block(s, 4, 46, 8, 112, 12, 5)
    tray_.top.line([(4, 6), (108, 6)], DETAIL)
    s.tube([(20, 52, 15), (70, 52, 15)], 2)
    s.tube([(70, 52, 15), (76, 52, 15)], 1)
    s.face([(54, 6, 8), (66, 6, 8), (66, 4, 64), (54, 4, 64)])
    f = lean(s, 2, 46, 13, 22)
    f.plate(rr(116, 100, 3), 4)
    pg = f.at(10, 6, .01)
    pg.face(rr(96, 88, 1))
    pg.rules(8, 80, [60, 70, 54, 64, 58, 40, 62, 56, 48, 60, 50], 7)
    g = f.at(0, 38, 0)
    gb = g.raised(rr(116, 9, 2), 3)
    gb.line([(10, 4.5), (106, 4.5)], DETAIL)
    for x in (6, 110):
        gb.circle(x, 4.5, 1.6, EDGE)
    n = f.at(52, 52, .02)
    nt = n.raised(rr(54, 40, 1.2), 2, BOLD)
    nt.line([(0, 30), (54, 30)], GUIDE)
    nt.line([(-14, -16), (0, 6)], BOLD)
    nt.circle(-14, -16, 1.6, BOLD)
    pts = []
    for i in range(48):
        q = i/47
        pts.append((6 + 42*q, 22 + 2.6*sin(q*30) + (1.2 if (i//7) % 2 else 0)))
    nt.line(pts, EDGE)
    for k in range(4):
        x = 7 + k*11
        nt.line([(x, 13), (x + 7, 13)], EDGE)
        nt.line([(x + 3.5, 16), (x + 3.5, 5)], EDGE)
        if k % 2:
            nt.line([(x + 1, 9), (x + 6, 9)], EDGE)
        else:
            nt.line([(x + .5, 7), (x + 3.5, 10.5), (x + 6.5, 7)], EDGE)
