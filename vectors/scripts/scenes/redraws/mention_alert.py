from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A phone stands in a desk dock while a raised notification banner with an at sign slides down its screen.'


def draw(s):
    slab(s, -10, -14, 0, 74, 30, 10, 6)
    f = lean(s, 0, 0, 8, 12)
    sc, (w, h) = phone(s, f, 54, 104, 4)
    for i in range(3):
        sc.rect(4, 8 + i*16, w - 8, 11, 2, GUIDE)
        sc.circle(9, 13.5 + i*16, 2.4, GUIDE)
    n = sc.at(0, 0, 0)
    bn = n.raised(rr(w + 6, 22, 5, -3, h - 30), 2.6, BOLD)
    bn.rect(1, h - 25, 12, 12, 3, EDGE)
    at_sign(bn, 7, h - 19, 4.2, BOLD)
    bn.rules(17, h - 15, [24, 16], 5)
