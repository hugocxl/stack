from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A phone in a desk dock shows a profile with a raised follow button, its plus outlined in bold.'


def draw(s):
    slab(s, -10, -14, 0, 74, 30, 10, 6)
    f = lean(s, 0, 0, 8, 12)
    sc, (w, h) = phone(s, f, 54, 104, 4)
    sc.rect(0, h - 34, w, 34, 0, GUIDE)
    sc.circle(w/2, h - 30, 11, EDGE)
    avatar(sc, w/2, h - 36, 16, EDGE)
    sc.rules(w/2 - 12, h - 50, [24, 16], 6)
    for i in range(3):
        sc.rect(4 + i*12, 22, 9, 9, 1, GUIDE)
    b = sc.raised(rr(30, 11, 5, w/2 - 15, 34), 2.4, BOLD)
    b.glyph("plus", w/2, 39.5, 3.4, BOLD)
