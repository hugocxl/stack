from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A flatbed scanner stands open with its lid raised and a bare glass bed, only a dashed page outline waiting on it.'


def draw(s):
    b = slab(s, 0, 0, 0, 120, 90, 16, 4)
    t = b.top
    t.rect(8, 8, 104, 74, 1.5, EDGE)
    t.rect(14, 14, 64, 62, 1, BOLD, dashed=True)
    t.line([(8, 78), (112, 78)], GUIDE)
    b.front.rect(86, 5, 24, 6, 2, DETAIL)
    b.front.circle(80, 8, 2, DETAIL)
    lid = lean(s, 0, 0, 16, 18)
    lid.plate(rr(120, 80, 4), 6)
    lid.rect(8, 8, 104, 64, 2, GUIDE)
