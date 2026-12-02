from math import cos, radians, sin

from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import Plane, circle, ground, line, plate, rows

DESCRIPTION = "A tent card with ruled cancellation terms stands on a laid table beside a plate and cutlery, an X badge at its corner."


def draw(s):
    s.box(0, 0, 0, 136, 90, 5, 3)
    s.box(4, 4, 5, 122, 82, .5, 2, DETAIL)
    s.disk(40, 52, 5.5, 20, 20, 2)
    s.ellipse(40, 52, 7.5, 13, 13, DETAIL)
    for x in (12, 16):
        s.box(x, 36, 5.5, 2, 32, 1, .5)
    s.box(66, 36, 5.5, 3, 32, 1, .8)
    s.disk(80, 40, 5.5, 5, 5, 14, DETAIL)
    a = radians(20)
    for sign in (1, -1):
        p = Plane((84, 22 + sign*0, 5.5), (1, 0, 0), (0, -sign*sin(a), cos(a)), (0, sign*cos(a), sin(a)))
        if sign == -1:
            plate(s, p, 0, 0, 44, 44, 1, 1.5, DETAIL)
    front_leaf = Plane((84, 22, 5.5), (1, 0, 0), (0, -sin(a), cos(a)), (0, cos(a), sin(a)))
    plate(s, front_leaf, 0, 0, 44, 44, 1, 1.5)
    circle(s, front_leaf, 22, 34, 5, EDGE)
    line(s, front_leaf, [(12, 31), (12, 38)], EDGE)
    line(s, front_leaf, [(32, 31), (32, 38)], EDGE)
    rows(s, front_leaf, 6, 22, (32, 26, 30), 5)
    badge(s, "x", 136, 30, 30, 11)
