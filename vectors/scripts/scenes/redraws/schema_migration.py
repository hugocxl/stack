from math import cos, radians, sin

from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s7 import drawer_cabinet

DESCRIPTION = "A bold migration arrow arcs from a two-drawer schema cabinet to a revised three-drawer cabinet beside it."


def cabinet(s, x, drawers, ink=EDGE):
    from scenes.redraws._s2 import front, rrect
    h = drawers*20 + 6
    s.box(x, 0, 0, 46, 40, h, 3, ink)
    f = front(x, 40, 0)
    for i in range(drawers):
        rrect(s, f, 3, 3 + i*20, 40, 18, 1.5, EDGE)
        s.box(x + 17, 40, 3 + i*20 + 8, 12, 2.5, 3, 1.5)
        rrect(s, f, 8, 3 + i*20 + 12, 10, 3, .5, DETAIL)
    return h


def draw(s):
    cabinet(s, 0, 2)
    cabinet(s, 80, 3, BOLD)
    arc = [(63 + 36*cos(radians(a)), 20, 58 + 16*sin(radians(a))) for a in range(170, 9, -10)]
    s.line(arc, BOLD)
    tip = arc[-1]
    s.line([(tip[0] - 1, 20, tip[2] + 7), tip, (tip[0] - 7, 20, tip[2] + 1)], BOLD)
