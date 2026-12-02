from scenes.redraws._s3 import BOLD, DETAIL, EDGE, circle, fy, panel, rrect, seg
from scenes.redraws._sf import left_face

DESCRIPTION = "A leather card wallet holds three membership cards staggered upright in its pockets, the front one raised."


def card(s, x, y, z, ink=EDGE):
    at = left_face(x, y, z)
    panel(s, at, 76, 48, 1, 4, ink)
    circle(s, at, 14, 34, 6, DETAIL)
    seg(s, at, (26, 37), (52, 37), ink if ink == BOLD else DETAIL)
    seg(s, at, (26, 31), (44, 31), DETAIL)
    rrect(s, at, 56, 26, 12, 9, 1.5, DETAIL)


def draw(s):
    s.box(0, 0, 0, 96, 24, 50, 3)
    card(s, 10, 6, 30)
    s.box(2, 10, 0, 92, 1.5, 34, .6)
    card(s, 10, 12, 18)
    s.box(2, 16, 0, 92, 1.5, 28, .6)
    card(s, 10, 18, 40, BOLD)
    s.box(0, 22, 0, 96, 4, 26, 2)
    f = fy(0, 26, 0)
    rrect(s, f, 4, 4, 88, 18, 2, DETAIL)
    for k in range(20):
        s.line([f(6 + k*4.4, 2.2), f(7.6 + k*4.4, 2.2)], DETAIL)
