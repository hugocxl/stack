from scenes.redraws._kit import arrow
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, cylinder, front, side

DESCRIPTION = "A model house with windows and a door turns on a round display turntable, a curved arrow orbiting it a full turn."


def draw(s):
    from math import cos, radians, sin
    cylinder(s, 0, 0, 0, 74, 8)
    s.ellipse(0, 0, 8, 64, 64, GUIDE)
    pts = [(80*cos(radians(a)), 80*sin(radians(a)), 4) for a in range(-200, 120, 6)]
    arrow(s, pts, BOLD, 7)
    from scenes.redraws._sf import house
    f = house(s, -30, -24, 8, 60, 48, 34, 24, 4)
    fr = front(s, -30, 24, 8)
    fr.rect(24, 0, 12, 20, 1, EDGE)
    fr.circle(33, 10, .8, DETAIL)
    for x in (6, 44):
        fr.rect(x, 14, 10, 10, 1, DETAIL)
        fr.line([(x + 5, 14), (x + 5, 24)], GUIDE)
    sd = side(s, 30, 24, 8)
    sd.rect(14, 12, 18, 12, 1, DETAIL)
