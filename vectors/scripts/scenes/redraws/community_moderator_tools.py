from math import cos, radians, sin

from scenes.redraws._s1 import BOLD, DETAIL, EDGE, cyl, rod_x, rod_y

DESCRIPTION = "A moderator's gavel rests on its round sound block, ready to call a discussion to order."


def ring_x(s, x, y, z, r, ink=DETAIL):
    s.line([(x, y + r*cos(radians(a)), z + r*sin(radians(a))) for a in range(-80, 181, 8)], ink)


def draw(s):
    cyl(s, 0, 0, 0, 26, 5)
    cyl(s, 0, 0, 5, 22, 3)
    rod_y(s, -2, 56, 12, 18, 2.6, EDGE)
    rod_y(s, 54, 60, 12, 18, 3.4, EDGE)
    rod_x(s, -6, 30, -2, 18, 9, BOLD)
    for x in (2, 22):
        ring_x(s, x, -2, 18, 9.2, BOLD)
    rod_x(s, 30, 33, -2, 18, 7, BOLD)
