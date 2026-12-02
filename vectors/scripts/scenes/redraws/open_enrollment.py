from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A schoolhouse with a mortarboard emblem over its entrance has one door swung wide open, under a plus badge.'


def draw(s):
    b = block(s, 0, 0, 0, 120, 60, 64)
    s.face([(-4, 30, 86), (124, 30, 86), (124, -4, 62), (-4, -4, 62)])
    s.face([(124, 64, 62), (124, -4, 62), (124, 30, 86)])
    s.face([(-4, 30, 86), (124, 30, 86), (124, 64, 62), (-4, 64, 62)])
    f = b.front
    f.face([(46, 0), (74, 0), (74, 42), (46, 42)])
    f.line([(47.5, 1), (47.5, 40.5), (72.5, 40.5)], GUIDE)
    f.rect(44, 0, 32, 44, 0, EDGE)
    lf = F(s, (74, 60 + 26, 0), (0, -1, 0), (0, 0, 1))
    lf.plate(rr(26, 42, .5), 2, BOLD)
    lf.circle(4, 21, 1.2, DETAIL)
    lf.rect(5, 26, 16, 10, 0, DETAIL)
    for x in (8, 88):
        for y in (12, 34):
            f.rect(x, y, 22, 14, 0, DETAIL)
            f.line([(x + 11, y), (x + 11, y + 14)], GUIDE)
    m = f.at(60, 54, 0)
    m.loop([(-12, 0), (0, -5), (12, 0), (0, 5)], BOLD)
    m.line([(-6, -2.5), (-6, -8), (6, -8), (6, -2.5)], BOLD)
    m.line([(10, -1), (10, -9)], BOLD)
    for k in range(3):
        b.side.rect(8 + k*18, 24, 12, 16, 0, DETAIL)
    badge(s, "plus", 128, 40, 40, 11)
