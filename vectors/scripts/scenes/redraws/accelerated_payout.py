from scenes.redraws._kit import badge
from scenes.redraws._s0 import DETAIL, EDGE, GUIDE, circle, draw_on, loop, rounded, xy, xz

DESCRIPTION = "A banded bundle of banknotes with a medallion on the top note races forward over speed lines, an arrow badge at its front."


def draw(s):
    for x0, y0, length in ((-60, 14, 40), (-52, 32, 30), (-64, 50, 46)):
        s.line([(x0, y0, 0), (x0 + length, y0, 0)], GUIDE)
    for k in range(7):
        s.box(k*.6, k*.3, k*2.2, 96, 56, 2.2, 2)
    z = 7*2.2
    top = xy(3.6, 1.8, z)
    draw_on(s, top, loop(rounded(5, 5, 86, 46, 2)), DETAIL)
    draw_on(s, top, circle(62, 28, 13), EDGE)
    draw_on(s, top, circle(62, 28, 9), DETAIL)
    for k in range(4):
        draw_on(s, top, [(12, 12 + k*4), (24, 12 + k*4)], DETAIL)
        draw_on(s, top, [(72, 34 + k*4), (84, 34 + k*4)], DETAIL)
    band = xy(3.6, 1.8, z + .05)
    draw_on(s, band, [(24, -.6), (24, 56.6)], EDGE)
    draw_on(s, band, [(36, -.6), (36, 56.6)], EDGE)
    front = xz(0, 58.1, 0)
    draw_on(s, front, [(28, 0), (28, z)], EDGE)
    draw_on(s, front, [(40, 0), (40, z)], EDGE)
    badge(s, "arrow", 110, 58, 14, 11)
