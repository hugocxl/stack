from math import cos, radians, sin

from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, arc_pts, front

DESCRIPTION = "A panel-mounted uptime gauge on a service agreement plaque holds its needle near the top of the dial, with a check badge."


def draw(s):
    p = front(s, 0, 0, 0)
    p.plate([(0, 0), (110, 0), (110, 120), (0, 120)], 8)
    for x, v in ((8, 8), (102, 8), (8, 112), (102, 112)):
        p.circle(x, v, 2, DETAIL)
    g = p.at(0, 0, 0).raised(arc_pts(55, 74, 34, 0, 360, 56)[:-1], 5)
    g.circle(55, 74, 30, DETAIL)
    for k in range(11):
        a = radians(210 - 24*k)
        g.line([(55 + 26*cos(a), 74 + 26*sin(a)), (55 + (20 if k % 5 == 0 else 23)*cos(a), 74 + (20 if k % 5 == 0 else 23)*sin(a))], DETAIL)
    g.line(arc_pts(55, 74, 28, -30, 18, 10), BOLD)
    a = radians(-12)
    g.line([(55, 74), (55 + 24*cos(a), 74 + 24*sin(a))], BOLD)
    g.circle(55, 74, 3, EDGE)
    p.rules(14, 30, [82, 70], 8)
    p.line([(14 + t, 14 + 3*((t*7) % 9 > 4)) for t in range(0, 40, 2)], EDGE)
    badge(s, "check", 110, 4, 112, 12)
