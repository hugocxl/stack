from math import sin

from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, rod, top

DESCRIPTION = "A proofreading card lies flat with a wavy underline beneath one short run of type, and a pencil rests beside it."


def draw(s):
    c = top(s, 0, 80, 0)
    c.plate(__import__("geometry").rounded(0, 0, 130, 80, 4), 2.4)
    for i in range(5):
        v = 66 - i*12
        c.line([(10, v), (10 + (100 if i % 2 else 84), v)], GUIDE if i != 2 else DETAIL)
    c.rect(36, 38, 40, 9, 1.5, EDGE)
    c.line([(36 + t, 35 + 1.6*sin(t)) for t in range(0, 41)], BOLD)
    rod(s, (10, 96, 3), (120, 96, 3), 3.2)
    rod(s, (120, 96, 3), (128, 96, 3), 3.6, DETAIL)
    s.line([(10, 93, 3), (2, 96, 2), (10, 99, 3)], EDGE)
