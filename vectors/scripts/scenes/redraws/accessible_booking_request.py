from math import pi, sin

from scenes.redraws._s0 import BOLD, DETAIL, EDGE, circle, draw_on, slab, wheelchair_mark, xz

DESCRIPTION = "A notched reservation ticket stands in a desk holder, a wheelchair pictogram beside its perforated stub."


def draw(s):
    s.box(-6, -8, 0, 132, 20, 6, 3)
    notch = lambda u0, sign, v0, dv: [(u0 + sign*5*sin(a/10*pi), v0 + dv*a) for a in range(11)]
    outline = [(0, 0), (120, 0), *notch(120, -1, 22, 1), (120, 54), (0, 54), *notch(0, 1, 32, -1)]
    face = slab(s, xz(0, 4, 6), outline, 2.4)
    for k in range(9):
        draw_on(s, face, circle(88, 5 + k*5.5, .7, n=8), DETAIL)
    wheelchair_mark(s, face, 52, 14, 1.6)
    for k, length in enumerate((30, 22, 26)):
        draw_on(s, face, [(12, 40 - 8*k), (12 + length, 40 - 8*k)], EDGE if k == 0 else DETAIL)
    for k in range(4):
        draw_on(s, face, [(95, 40 - 7*k), (113 - (k % 2)*6, 40 - 7*k)], DETAIL)
