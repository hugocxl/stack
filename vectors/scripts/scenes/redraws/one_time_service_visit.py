from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = "A technician's toolbox stands with its lid open on a cantilever tray of tools, a single appointment tag tied to its handle."


def draw(s):
    b = block(s, 0, 0, 0, 110, 50, 40)
    b.front.rect(4, 4, 102, 32, 2, DETAIL)
    b.front.rect(46, 26, 18, 6, 1.5, EDGE)
    lid = lean(s, 0, 0, 40, 30)
    lid.plate(rr(110, 30, 2), 3)
    lid.rect(4, 4, 102, 22, 1.5, GUIDE)
    tr = block(s, 6, 22, 40, 98, 26, 8)
    tt = tr.top
    tt.line([(49, 0), (49, 26)], DETAIL)
    s.tube([(14, 34, 50), (40, 34, 50)], 1.8)
    s.tube([(40, 31, 50), (44, 34, 50), (40, 37, 50)], 1.4)
    s.tube([(60, 30, 49), (92, 38, 49)], 2.4)
    s.tube([(92, 38, 49), (98, 39.5, 49)], .9)
    for x in (40, 70):
        s.tube([(x, 25, 40), (x, 25, 56)], 1.6)
    s.tube([(40, 25, 56), (70, 25, 56)], 2)
    s.line([(68, 25, 56), (78, 50, 40)], DETAIL)
    tg = front(s, 72, 52, 22)
    tg.plate([(0, 0), (22, 0), (22, 16), (4, 16), (0, 12)], .8, BOLD)
    tg.circle(4.6, 11.6, 1.2, EDGE)
    tg.rect(8, 3, 11, 9, 1, EDGE)
    tg.line([(8, 9), (19, 9)], DETAIL)
