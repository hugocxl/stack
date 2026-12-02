from scenes.redraws._s4 import *

DESCRIPTION = "A print on a light box is hazy on one side of a sliding comparison bar and crisp on the other."


def draw(s):
    s.box(0, 0, 0, 150, 100, 12, 5)
    top = G(0, 100, 12)
    rect(s, top, 6, 6, 138, 88, 3, GUIDE)
    p = sheet(s, 12, 10, 12, 126, 80, fold=0, depth=1.2)
    split = 62
    ridge = [(3, 14), (24, 44), (40, 28), (56, 50), (78, 36), (96, 58), (112, 34), (123, 22)]
    hazy = [q for q in ridge if q[0] <= split] + [(split, 41.3)]
    crisp = [(split, 41.3)] + [q for q in ridge if q[0] > split]
    path(s, p, hazy, GUIDE, dashed=True)
    path(s, p, crisp, BOLD)
    circle(s, p, 100, 64, 7, EDGE)
    circle(s, p, 30, 62, 7, GUIDE)
    path(s, p, [(split + 6, 14), (88, 26), (122, 12)], DETAIL)
    path(s, p, [(4, 8), (30, 18), (split - 4, 10)], GUIDE, dashed=True)
    x = 12 + split
    s.box(x - 2, 4, 13.2, 4, 92, 3, 1)
    s.box(x - 7, 92, 13.2, 14, 12, 9, 4, BOLD)
