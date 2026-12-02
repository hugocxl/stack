from math import cos, radians, sin

from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s7 import rack

DESCRIPTION = "A bold curved arrow arcs back from the right server rack to an identical rack on the left as service fails back."


def draw(s):
    rack(s, 0, 0, units=4)
    rack(s, 96, 0, units=4)
    cx, top = 74, 82
    arc = [(cx + 48*cos(radians(a)), 23, top + 26*sin(radians(a))) for a in range(10, 171, 8)]
    s.line(arc, BOLD)
    tip = arc[-1]
    s.line([(tip[0] + 1, 23, tip[2] + 7), tip, (tip[0] + 7, 23, tip[2] - 1)], BOLD)
