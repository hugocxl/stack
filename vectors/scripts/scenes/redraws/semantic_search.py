from math import cos, radians, sin

from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import circle, ground, line, rod_x
from scenes.redraws._s7 import glyph_on

DESCRIPTION = "A telescope on a tripod points along a star chart laid on the floor, which marks a ringed planet, a crescent moon and a rocket as related finds."


def draw(s):
    s.box(0, 0, 0, 130, 90, 2, 3, DETAIL)
    chart = ground(0, 90, 2)
    # Ringed planet, crescent moon and rocket as small solids on the chart.
    s.disk(92, 34, 2, 9, 9, 12, BOLD)
    s.ellipse(92, 34, 8, 16, 16, BOLD)
    from scenes.redraws._kit import _strokes
    from scenes.redraws._s2 import slab
    moon = [(106 + a*9, 66 + b*9) for a, b in _strokes("moon", 1)[0]][:-1]
    slab(s, ground(0, 90, 8), moon, 6, EDGE)
    s.disk(66, 70, 2, 4, 4, 14, EDGE)
    s.solid([(66 + 4*cos(radians(a)), 70 + 4*sin(radians(a))) for a in range(0, 360, 20)], 16, 7,
            [(66 + .3*cos(radians(a)), 70 + .3*sin(radians(a))) for a in range(0, 360, 20)])
    for dx in (-5, 5):
        s.box(66 + dx - .8, 69, 2, 1.6, 2, 6, .3, DETAIL)
    for u, v in ((20, 70), (40, 80), (110, 80), (120, 40), (80, 10)):
        circle(s, chart, u, v, 1, DETAIL)
    line(s, chart, [(92, 56), (106, 24)], DETAIL, dashed=True)
    line(s, chart, [(92, 56), (66, 20)], DETAIL, dashed=True)
    # Tripod and telescope tilted up along the x axis.
    hub = (30, 44, 44)
    for x, y in ((14, 30), (46, 30), (30, 66)):
        s.tube([(x, y, 2), hub], 1.3)
    s.disk(30, 44, 42, 4, 4, 4)
    a = radians(20)
    p0 = (8, 44, 44 - 22*sin(a))
    p1 = (8 + 76*cos(a), 44, 44 - 22*sin(a) + 76*sin(a))
    s.tube([p0, p1], 5, EDGE)
    s.tube([p1, (p1[0] + 10*cos(a), 44, p1[2] + 10*sin(a))], 7, BOLD)
    s.tube([(p0[0] - 6*cos(a), 44, p0[2] - 6*sin(a)), p0], 3)
