from math import cos, radians, sin

from scenes.redraws._s1 import BOLD, DETAIL, EDGE, cyl, rbox, rod_x, turned

DESCRIPTION = "A graduation mortarboard with a hanging tassel rests beside a rolled diploma tied with ribbon."


def ring_x(s, x, y, z, r, ink=DETAIL):
    s.line([(x, y + r*cos(radians(a)), z + r*sin(radians(a))) for a in range(-80, 181, 8)], ink)


def draw(s):
    turned(s, [(20, 0), (21, 8), (19, 16), (17, 18)], 0, 0, 0)
    rbox(s, (-30, -30, 18), (60, 0, 0), (0, 60, 0), (0, 0, 2.4), BOLD)
    cyl(s, 0, 0, 20.4, 3, 1.6, BOLD)
    s.line([(0, 0, 22), (24, 24, 21), (28, 28, 20.6)], EDGE)
    s.line([(28, 28, 20.6), (28, 28, 6)], EDGE)
    turned(s, [(.2, 0), (2.4, 2), (1.6, 10), (.2, 12)], 28, 28, -6, EDGE)
    rod_x(s, -10, 60, 56, 9, 9)
    s.line([(60.05, 56 + (8 - k*.055)*cos(radians(k*9)), 9 + (8 - k*.055)*sin(radians(k*9))) for k in range(120)], EDGE)
    for x in (22, 28):
        ring_x(s, x, 56, 9, 9.3, EDGE)
