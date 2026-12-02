from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import ground, line

DESCRIPTION = "Two metal type sorts stand on a composing stick, the same letter A cast at a large and a small size, beside a short reflowed line of type."


def letter_a(s, x, y, z, w, d, ink):
    top = ground(x, y + d, z)
    line(s, top, [(w*.18, d*.15), (w*.5, d*.85), (w*.82, d*.15)], ink)
    line(s, top, [(w*.32, d*.42), (w*.68, d*.42)], ink)


def draw(s):
    s.box(0, 0, 0, 150, 40, 4, 2)
    s.box(0, 0, 4, 150, 4, 12, 1)
    s.box(0, 0, 4, 4, 40, 12, 1)
    s.box(8, 6, 4, 46, 30, 40, 1.5, BOLD)
    letter_a(s, 12, 8, 44, 38, 26, BOLD)
    s.box(62, 6, 4, 22, 16, 30, 1.2)
    letter_a(s, 64, 7, 34, 18, 14, EDGE)
    for i, x in enumerate((92, 106, 116, 128)):
        w = (12, 8, 10, 14)[i]
        s.box(x, 6, 4, w, 12, 24, 1, DETAIL)
    s.box(146, 0, 4, 4, 40, 12, 1)
