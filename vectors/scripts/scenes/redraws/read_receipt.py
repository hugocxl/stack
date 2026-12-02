from geometry import DETAIL, EDGE
from scenes.redraws._s6 import badge, prism, slab

DESCRIPTION = "An opened envelope lies flat with its flap folded back and the letter drawn out, beside a check badge."


def draw(s):
    e = slab(s, 0, 0, 0, 100, 64, 2.5, 1)
    prism(s, [(0, 0, 2.5), (100, 0, 2.5), (50, -30, 2.5)], (0, 0, .6), EDGE)
    l = slab(s, 10, -16, 2.5, 80, 62, .8)
    l.rows(8, 8, (50, 60, 54, 40), 6)
    l.rows(8, 36, (58, 30), 6)
    pocket = [(0, 64, 3.3), (0, 18, 3.3), (50, 40, 3.3), (100, 18, 3.3), (100, 64, 3.3)]
    s.face(pocket, EDGE)
    s.line([(0, 64, 3.3), (40, 40, 3.3)], DETAIL)
    del e
    badge(s, "check", 116, 66, 16, 13)
